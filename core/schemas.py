"""Strict Pydantic v2 schemas for deterministic structured output in PrepForge AI."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class MCQItem(BaseModel):
    """Single multiple-choice question with 4 options and concise explanation."""

    question_number: int = Field(ge=1)
    subtopic: str = Field(description="Concise 2-4 word subtopic label for accuracy analytics")
    difficulty: Literal["Easy", "Medium", "Hard"]
    question: str = Field(description="Clear, unambiguous exam-grade question stem")
    options: list[str] = Field(
        description="Exactly 4 concise answer choices without A)/B)/C)/D) prefixes"
    )
    correct_index: int = Field(
        ge=0, le=3, description="Zero-based index (0 to 3) of the correct option"
    )
    explanation: str = Field(
        description="1-2 crisp sentences explaining the correct concept and trap to avoid"
    )

    @field_validator("options")
    @classmethod
    def validate_four_options(cls, value: list[str]) -> list[str]:
        cleaned = [str(opt).strip() for opt in value if str(opt).strip()]
        if len(cleaned) < 4:
            raise ValueError("Each MCQ must include 4 non-empty options.")
        return cleaned[:4]


class MockTest(BaseModel):
    """Timed mock test bundle containing exam-aligned MCQs."""

    title: str
    recommended_minutes: int = Field(ge=5, le=90)
    subtopics: list[str] = Field(description="List of distinct subtopics covered in the test")
    questions: list[MCQItem]


class Flashcard(BaseModel):
    """Active-recall flashcard for rapid revision."""

    subtopic: str
    front: str = Field(description="Concise question, theorem, article, or concept trigger")
    back: str = Field(description="Direct, high-yield answer or definition")
    memory_cue: str = Field(description="Short mnemonic, formula, or mental hook")


class SubjectiveQuestion(BaseModel):
    """Predicted 5-mark or 10-mark university exam question with structured model answer."""

    marks: int = Field(
        ge=5,
        le=10,
        description="University question weightage: use 5 for 5-mark or 10 for 10-mark",
    )
    unit_name: str
    question: str
    structured_answer: str = Field(
        description="Well-structured university model answer with numbered points and headings"
    )
    key_points: list[str] = Field(
        description="3-5 keywords or diagram steps examiners look for"
    )
    examiner_tip: str = Field(description="Practical scoring tip for full marks")

    @field_validator("marks")
    @classmethod
    def snap_to_university_marks(cls, value: int) -> int:
        return 10 if value >= 8 else 5


class CheatSheetUnit(BaseModel):
    """High-yield condensed unit or topic cheat sheet."""

    unit_title: str
    summary: str = Field(description="2-3 sentence crisp conceptual synthesis")
    high_yield_points: list[str] = Field(
        description="4-6 exam-critical facts, formulas, definitions, or rules"
    )
    common_traps: list[str] = Field(
        description="2-3 frequent misconceptions or negative-marking traps"
    )


class DryRunChallenge(BaseModel):
    """Coding dry-run, output prediction, or bug-hunting exercise for Dev Mode."""

    title: str
    subtopic: str
    challenge_type: Literal["Dry Run Output", "Bug Hunt", "Complexity Trap"]
    code_snippet: str = Field(description="Clean 6-18 line code snippet to trace or debug")
    challenge_question: str
    expected_answer: str
    walkthrough: str = Field(description="Step-by-step dry run or bug fix explanation")


class VivaQA(BaseModel):
    """Practical viva voce question and model answer for CS labs and interviews."""

    subtopic: str
    question: str
    model_answer: str
    follow_up_trap: str = Field(description="Typical cross-question examiners ask next")


class DayPlanItem(BaseModel):
    """Single day in a 7-day coding mastery roadmap."""

    day: int = Field(ge=1, le=7)
    focus_area: str
    tasks: list[str] = Field(description="2-4 concrete daily study/coding actions")
    practice_target: str


class MistakeFix(BaseModel):
    """Targeted diagnosis and micro-drill for a single missed question."""

    subtopic: str
    question_summary: str
    why_missed: str = Field(description="Root misconception or exam trap behind the error")
    correction_rule: str = Field(description="Reusable rule or shortcut to prevent repeats")
    micro_drill: str = Field(description="Quick 30-second verification task")


class MistakeAutopsy(BaseModel):
    """Targeted AI recovery analysis generated exclusively from wrong test answers."""

    headline_diagnosis: str = Field(
        description="One-line executive summary of the student's core error pattern"
    )
    accuracy_verdict: str
    priority_weak_subtopics: list[str]
    targeted_fixes: list[MistakeFix]
    one_page_revision_plan: list[str] = Field(
        description="5-7 ordered recovery steps for a focused 1-page revision sheet"
    )


class StudyKit(BaseModel):
    """Complete track-tailored study kit generated by PrepForge AI."""

    track: Literal["Govt Exam", "College Semester", "1st/2nd-Year Dev"]
    kit_title: str
    overview: str
    unit_cheat_sheets: list[CheatSheetUnit]
    mock_test: MockTest
    flashcards: list[Flashcard]
    subjective_questions: list[SubjectiveQuestion] = Field(default_factory=list)
    dry_run_challenges: list[DryRunChallenge] = Field(default_factory=list)
    viva_qa: list[VivaQA] = Field(default_factory=list)
    seven_day_plan: list[DayPlanItem] = Field(default_factory=list)

    @model_validator(mode="after")
    def normalize_question_numbers(self) -> "StudyKit":
        for idx, item in enumerate(self.mock_test.questions, start=1):
            item.question_number = idx
        if not self.mock_test.subtopics and self.mock_test.questions:
            seen: list[str] = []
            for q in self.mock_test.questions:
                if q.subtopic not in seen:
                    seen.append(q.subtopic)
            self.mock_test.subtopics = seen
        return self
