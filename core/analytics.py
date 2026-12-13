"""Mock test grading, negative-marking analytics, and targeted Mistake Autopsy runner."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from core.demo_kits import build_demo_autopsy
from core.llm_engine import generate_mistake_autopsy
from core.schemas import MistakeAutopsy, MockTest


@dataclass(frozen=True)
class QuestionResult:
    """Graded outcome for a single mock test MCQ."""

    question_number: int
    subtopic: str
    question: str
    options: list[str]
    selected_index: int | None
    correct_index: int
    status: str  # "Correct" | "Wrong" | "Skipped"
    marks_awarded: float
    explanation: str

    @property
    def selected_option_text(self) -> str:
        if self.selected_index is None or not (0 <= self.selected_index < len(self.options)):
            return "Unattempted"
        return self.options[self.selected_index]

    @property
    def correct_option_text(self) -> str:
        if 0 <= self.correct_index < len(self.options):
            return self.options[self.correct_index]
        return ""


@dataclass(frozen=True)
class SubtopicStat:
    """Aggregated accuracy and score breakdown for one subtopic."""

    subtopic: str
    total: int
    correct: int
    wrong: int
    skipped: int
    accuracy_pct: float
    net_marks: float
    max_marks: float


@dataclass(frozen=True)
class TestSummary:
    """Complete evaluation summary for a submitted mock test."""

    total_questions: int
    attempted: int
    correct_count: int
    wrong_count: int
    skipped_count: int
    negative_mark: float
    raw_score: float
    max_score: float
    score_pct: float
    accuracy_pct: float
    time_taken_sec: int
    weak_subtopics: list[str]
    subtopic_stats: list[SubtopicStat]
    question_results: list[QuestionResult]
    wrong_items: list[QuestionResult]


def evaluate_mock_test(
    mock_test: MockTest,
    answers: dict[int, int | None],
    negative_mark: float,
    time_taken_sec: int,
) -> TestSummary:
    """Grade answers locally with configurable negative marking and subtopic aggregation."""
    results: list[QuestionResult] = []
    wrong_items: list[QuestionResult] = []
    grouped: dict[str, dict[str, float | int]] = defaultdict(
        lambda: {"total": 0, "correct": 0, "wrong": 0, "skipped": 0, "net": 0.0}
    )

    correct_count = 0
    wrong_count = 0
    skipped_count = 0
    raw_score = 0.0

    for item in mock_test.questions:
        qnum = item.question_number
        selected = answers.get(qnum)
        bucket = grouped[item.subtopic]
        bucket["total"] = int(bucket["total"]) + 1

        if selected is None:
            status = "Skipped"
            marks = 0.0
            skipped_count += 1
            bucket["skipped"] = int(bucket["skipped"]) + 1
        elif selected == item.correct_index:
            status = "Correct"
            marks = 1.0
            correct_count += 1
            bucket["correct"] = int(bucket["correct"]) + 1
        else:
            status = "Wrong"
            marks = -float(negative_mark)
            wrong_count += 1
            bucket["wrong"] = int(bucket["wrong"]) + 1

        raw_score += marks
        bucket["net"] = float(bucket["net"]) + marks

        res = QuestionResult(
            question_number=qnum,
            subtopic=item.subtopic,
            question=item.question,
            options=item.options,
            selected_index=selected,
            correct_index=item.correct_index,
            status=status,
            marks_awarded=round(marks, 2),
            explanation=item.explanation,
        )
        results.append(res)
        if status == "Wrong":
            wrong_items.append(res)

    total_questions = len(mock_test.questions)
    attempted = correct_count + wrong_count
    max_score = float(total_questions)
    raw_score = round(raw_score, 2)
    score_pct = round((raw_score / max_score) * 100.0, 1) if max_score > 0 else 0.0
    accuracy_pct = round((correct_count / attempted) * 100.0, 1) if attempted > 0 else 0.0

    subtopic_stats: list[SubtopicStat] = []
    for subtopic, data in grouped.items():
        s_total = int(data["total"])
        s_correct = int(data["correct"])
        s_wrong = int(data["wrong"])
        s_skipped = int(data["skipped"])
        s_attempted = s_correct + s_wrong
        s_acc = round((s_correct / s_attempted) * 100.0, 1) if s_attempted > 0 else 0.0
        subtopic_stats.append(
            SubtopicStat(
                subtopic=subtopic,
                total=s_total,
                correct=s_correct,
                wrong=s_wrong,
                skipped=s_skipped,
                accuracy_pct=s_acc,
                net_marks=round(float(data["net"]), 2),
                max_marks=float(s_total),
            )
        )

    # Weakest subtopics first: prioritize wrong answers and low accuracy
    subtopic_stats.sort(key=lambda s: (s.accuracy_pct, -s.wrong, s.subtopic))
    weak_subtopics = [
        s.subtopic for s in subtopic_stats if s.wrong > 0 or (s.skipped == s.total)
    ]

    return TestSummary(
        total_questions=total_questions,
        attempted=attempted,
        correct_count=correct_count,
        wrong_count=wrong_count,
        skipped_count=skipped_count,
        negative_mark=float(negative_mark),
        raw_score=raw_score,
        max_score=max_score,
        score_pct=score_pct,
        accuracy_pct=accuracy_pct,
        time_taken_sec=max(0, int(time_taken_sec)),
        weak_subtopics=weak_subtopics,
        subtopic_stats=subtopic_stats,
        question_results=results,
        wrong_items=wrong_items,
    )


def run_mistake_autopsy(
    *,
    summary: TestSummary,
    track: str,
    content_hash: str,
    api_key: str,
    demo_id: str | None = None,
) -> tuple[MistakeAutopsy, str]:
    """Run targeted Mistake Autopsy using ONLY missed questions."""
    if summary.wrong_count == 0:
        if summary.attempted == 0:
            return (
                MistakeAutopsy(
                    headline_diagnosis="No wrong answers recorded yet.",
                    accuracy_verdict="You skipped all questions in this run. Attempt the quiz to unlock targeted error diagnosis.",
                    priority_weak_subtopics=[s.subtopic for s in summary.subtopic_stats[:3]],
                    targeted_fixes=[],
                    one_page_revision_plan=[
                        "1. Review the High-Yield Cheat Sheets tab before starting.",
                        "2. Attempt confident questions first and leave uncertain guesses blank under negative marking.",
                    ],
                ),
                "local-summary",
            )
        return (
            MistakeAutopsy(
                headline_diagnosis="Clean Sweep! 100% Accuracy on Attempted Questions.",
                accuracy_verdict=(
                    f"You answered {summary.correct_count} out of {summary.attempted} attempted questions "
                    "correctly with zero negative-marking penalties."
                ),
                priority_weak_subtopics=[],
                targeted_fixes=[],
                one_page_revision_plan=[
                    "1. Lock in today's concepts with one rapid pass over the Active-Recall Flashcards.",
                    "2. Increase difficulty to 'High Yield (Hard)' or expand to a 25-question full mock.",
                    "3. Download your Revision PDF to retain key formulas and traps before exam day.",
                ],
            ),
            "local-summary",
        )

    wrong_payload = [
        {
            "subtopic": item.subtopic,
            "question": item.question,
            "selected_option": item.selected_option_text,
            "correct_option": item.correct_option_text,
            "explanation": item.explanation,
        }
        for item in summary.wrong_items
    ]

    if not api_key.strip() and demo_id:
        return (
            build_demo_autopsy(
                wrong_items=wrong_payload,
                accuracy_pct=summary.accuracy_pct,
                weak_subtopics=summary.weak_subtopics,
            ),
            "instant-demo",
        )

    return generate_mistake_autopsy(
        track=track,
        content_hash=content_hash,
        wrong_items_payload=wrong_payload,
        accuracy_pct=summary.accuracy_pct,
        weak_subtopics=summary.weak_subtopics,
        api_key=api_key,
    )
