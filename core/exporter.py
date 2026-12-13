"""Mobile-friendly printable Revision & Mistake Sheet PDF exporter using fpdf2."""

from __future__ import annotations

import re
from datetime import datetime

from fpdf import FPDF, XPos, YPos

from core.analytics import TestSummary
from core.schemas import MistakeAutopsy, StudyKit

_CHAR_REPLACEMENTS = {
    "—": "-",
    "–": "-",
    "−": "-",
    "’": "'",
    "‘": "'",
    "“": '"',
    "”": '"',
    "•": "-",
    "‣": "-",
    "→": "->",
    "←": "<-",
    "↔": "<->",
    "⇒": "=>",
    "≥": ">=",
    "≤": "<=",
    "≠": "!=",
    "≈": "~=",
    "×": "x",
    "÷": "/",
    "₹": "Rs.",
    "²": "^2",
    "³": "^3",
    "°": " deg",
    "\u00a0": " ",
}


def _pdf_safe_text(value: str) -> str:
    """Normalize text for built-in PDF Helvetica fonts and guard ultra-long words."""
    if not value:
        return ""
    text = str(value)
    for src, dst in _CHAR_REPLACEMENTS.items():
        text = text.replace(src, dst)
    # Strip any remaining non-latin-1 characters gracefully
    text = text.encode("latin-1", errors="ignore").decode("latin-1")
    # Insert soft breaks inside unusually long unbroken tokens (e.g. URLs)
    text = re.sub(r"(\S{60})", r"\1 ", text)
    return text.strip()


class _RevisionPDF(FPDF):
    """Custom A4 PDF document with clean EdTech branding and page numbers."""

    def __init__(self, kit_title: str, track: str) -> None:
        super().__init__(orientation="P", unit="mm", format="A4")
        self.kit_title = _pdf_safe_text(kit_title)
        self.track = _pdf_safe_text(track)
        self.set_auto_page_break(auto=True, margin=15)
        self.set_margins(14, 14, 14)

    def header(self) -> None:
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "B", 8.5)
        self.set_text_color(100, 116, 139)
        self.cell(
            0,
            6,
            f"PrepForge AI | {self.track} | {self.kit_title[:65]}",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.set_draw_color(226, 232, 240)
        self.line(14, self.get_y(), 196, self.get_y())
        self.ln(3)

    def footer(self) -> None:
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(148, 163, 184)
        self.cell(0, 8, f"PrepForge AI Revision Sheet  |  Page {self.page_no()}", align="C")

    def section_heading(self, title: str) -> None:
        self.ln(3)
        self.set_fill_color(241, 245, 249)
        self.set_text_color(15, 23, 42)
        self.set_font("Helvetica", "B", 11.5)
        self.cell(
            0,
            8,
            f"  {_pdf_safe_text(title)}",
            fill=True,
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(2)

    def subheading(self, title: str) -> None:
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(30, 58, 138)
        self.multi_cell(0, 5.5, _pdf_safe_text(title), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def body_text(self, text: str, bold: bool = False) -> None:
        self.set_font("Helvetica", "B" if bold else "", 9.5)
        self.set_text_color(30, 41, 59)
        self.multi_cell(0, 5.2, _pdf_safe_text(text), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def bullet_item(self, text: str) -> None:
        self.set_font("Helvetica", "", 9.3)
        self.set_text_color(51, 65, 85)
        self.multi_cell(0, 5.0, f"  - {_pdf_safe_text(text)}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def build_revision_pdf(
    *,
    kit: StudyKit,
    summary: TestSummary | None = None,
    autopsy: MistakeAutopsy | None = None,
) -> bytes:
    """Compile a clean, printable Revision & Mistake Sheet PDF in bytes."""
    pdf = _RevisionPDF(kit_title=kit.kit_title, track=kit.track)
    pdf.add_page()

    # Hero Masthead Banner
    pdf.set_fill_color(15, 23, 42)
    pdf.rect(14, 14, 182, 26, style="F")
    pdf.set_xy(18, 17)
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(248, 250, 252)
    pdf.cell(0, 7, "PrepForge AI - Revision & Mistake Sheet", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_x(18)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(148, 163, 184)
    stamp = datetime.now().strftime("%d %b %Y")
    pdf.cell(
        0,
        6,
        _pdf_safe_text(f"Track: {kit.track}  |  {kit.kit_title}  |  Generated {stamp}"),
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )
    pdf.set_y(44)
    pdf.body_text(kit.overview)

    # 1. Mock Test Score & Weak Area Snapshot
    if summary is not None:
        pdf.section_heading("1. Mock Test Performance & Weak Subtopics")
        neg_label = f"-{summary.negative_mark:.2f}" if summary.negative_mark > 0 else "0 (No Penalty)"
        pdf.body_text(
            f"Net Score: {summary.raw_score:.2f} / {summary.max_score:.0f} ({summary.score_pct:.1f}%)   |   "
            f"Accuracy: {summary.accuracy_pct:.1f}%   |   "
            f"Correct: {summary.correct_count}  Wrong: {summary.wrong_count}  Skipped: {summary.skipped_count}   |   "
            f"Negative Marking: {neg_label}",
            bold=True,
        )
        pdf.ln(1)
        for stat in summary.subtopic_stats:
            pdf.bullet_item(
                f"{stat.subtopic}: {stat.accuracy_pct:.0f}% accuracy "
                f"({stat.correct} correct, {stat.wrong} wrong, {stat.skipped} skipped | Net {stat.net_marks:.2f})"
            )

    # 2. AI Mistake Autopsy & 1-Page Recovery Plan
    if autopsy is not None:
        pdf.section_heading("2. Mistake Autopsy & Recovery Plan")
        pdf.subheading(autopsy.headline_diagnosis)
        pdf.body_text(autopsy.accuracy_verdict)
        if autopsy.targeted_fixes:
            pdf.ln(1)
            for idx, fix in enumerate(autopsy.targeted_fixes, start=1):
                pdf.subheading(f"Fix #{idx} [{fix.subtopic}]: {fix.question_summary}")
                pdf.bullet_item(f"Root Trap: {fix.why_missed}")
                pdf.bullet_item(f"Correction Rule: {fix.correction_rule}")
                pdf.bullet_item(f"30s Micro-Drill: {fix.micro_drill}")
                pdf.ln(1)
        if autopsy.one_page_revision_plan:
            pdf.subheading("Focused Recovery Checklist")
            for step in autopsy.one_page_revision_plan:
                pdf.bullet_item(step)

    # 3. High-Yield Revision Cheat Sheets
    if kit.unit_cheat_sheets:
        pdf.section_heading("3. High-Yield Revision Cheat Sheets")
        for unit in kit.unit_cheat_sheets:
            pdf.subheading(unit.unit_title)
            pdf.body_text(unit.summary)
            for pt in unit.high_yield_points:
                pdf.bullet_item(pt)
            for trap in unit.common_traps:
                pdf.bullet_item(f"[Exam Trap] {trap}")
            pdf.ln(1.5)

    # 4. Track-Specific Modules (Subjective Questions OR Dev Challenges & 7-Day Plan)
    if kit.subjective_questions:
        pdf.section_heading("4. Predicted University Questions & Model Answers")
        for idx, sq in enumerate(kit.subjective_questions, start=1):
            pdf.subheading(f"Q{idx} ({sq.marks} Marks | {sq.unit_name}): {sq.question}")
            pdf.body_text(sq.structured_answer)
            if sq.key_points:
                pdf.bullet_item("Examiner Keywords: " + ", ".join(sq.key_points))
            pdf.bullet_item(f"Scoring Tip: {sq.examiner_tip}")
            pdf.ln(1.5)

    if kit.dry_run_challenges:
        pdf.section_heading("4A. Dry-Run & Bug-Hunting Drills")
        for ch in kit.dry_run_challenges:
            pdf.subheading(f"[{ch.challenge_type}] {ch.title} ({ch.subtopic})")
            pdf.set_font("Courier", "", 8.5)
            pdf.set_text_color(15, 23, 42)
            pdf.multi_cell(0, 4.4, _pdf_safe_text(ch.code_snippet), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.body_text(f"Challenge: {ch.challenge_question}", bold=True)
            pdf.bullet_item(f"Expected Answer: {ch.expected_answer}")
            pdf.bullet_item(f"Walkthrough: {ch.walkthrough}")
            pdf.ln(1.5)

    if kit.viva_qa:
        pdf.section_heading("4B. Lab & Interview Viva Q&A")
        for vq in kit.viva_qa:
            pdf.subheading(f"[{vq.subtopic}] {vq.question}")
            pdf.body_text(vq.model_answer)
            pdf.bullet_item(vq.follow_up_trap)
            pdf.ln(1)

    if kit.seven_day_plan:
        pdf.section_heading("4C. 7-Day Mastery Roadmap")
        for day_item in kit.seven_day_plan:
            pdf.subheading(f"Day {day_item.day}: {day_item.focus_area}")
            for task in day_item.tasks:
                pdf.bullet_item(task)
            pdf.bullet_item(f"Daily Target: {day_item.practice_target}")

    # 5. Active-Recall Flashcards Recap
    if kit.flashcards:
        pdf.section_heading("5. Rapid Active-Recall Flashcards")
        for idx, fc in enumerate(kit.flashcards, start=1):
            pdf.body_text(f"{idx}. [{fc.subtopic}] Q: {fc.front}", bold=True)
            pdf.bullet_item(f"Answer: {fc.back}  (Cue: {fc.memory_cue})")

    return bytes(pdf.output())
