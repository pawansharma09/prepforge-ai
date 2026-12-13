"""Reusable commercial UI components for PrepForge AI (zero developer jargon)."""

from __future__ import annotations

import html
import time

import altair as alt
import pandas as pd
import streamlit as st

from core.analytics import TestSummary, evaluate_mock_test, run_mistake_autopsy
from core.config import (
    APP_NAME,
    APP_TAGLINE,
    FREE_SESSION_KIT_LIMIT,
    NEGATIVE_MARKING_OPTIONS,
    TRACK_COLLEGE,
    TRACK_DEV,
    TRACK_GOVT,
    AppSettings,
)
from core.exporter import build_revision_pdf
from core.monetization import (
    LicenseState,
    activate_pro_pass,
    deactivate_pro_pass,
)
from core.schemas import Flashcard, MistakeAutopsy, StudyKit

TRACK_METADATA = {
    TRACK_GOVT: {
        "badge": "SSC / RRB / Banking / PSC",
        "title": "Govt Exam Mode",
        "desc": "Timed exam-pattern mock tests with negative marking (-0.25 / -0.33), subtopic accuracy, and crisp revision notes.",
    },
    TRACK_COLLEGE: {
        "badge": "University / B.Tech / Degree",
        "title": "College Semester Mode",
        "desc": "Turns lecture notes or syllabus PDFs into unit cheat sheets, 5 & 10-mark model answers, and flip flashcards.",
    },
    TRACK_DEV: {
        "badge": "DSA / CS Core / Lab Viva",
        "title": "1st/2nd-Year Dev Mode",
        "desc": "Converts coding topics or pasted code into MCQs, dry-run bug hunts, viva Q&A, and a 7-day mastery plan.",
    },
}


def _esc(text: object) -> str:
    return html.escape(str(text if text is not None else ""))


def _format_duration(seconds: int) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins:02d}:{secs:02d}"


def render_hero_header(license_state: LicenseState) -> None:
    """Render top brand banner with active Free/Pro badge."""
    if license_state.is_pro:
        badge_html = '<span class="pf-pill pf-pill-pro">PRO PASS ACTIVE</span>'
    else:
        badge_html = (
            f'<span class="pf-pill pf-pill-free">'
            f'FREE TIER &bull; {license_state.free_kits_remaining}/{FREE_SESSION_KIT_LIMIT} Custom Kit Left'
            f"</span>"
        )

    st.markdown(
        f"""
        <div class="pf-hero">
            <div class="pf-hero-top">
                <h1 class="pf-brand">{_esc(APP_NAME)}</h1>
                {badge_html}
            </div>
            <p class="pf-subtitle">{_esc(APP_TAGLINE)} &mdash; Turn raw PDFs, lecture slides, or coding topics into timed practice, targeted mistake recovery, and mobile revision sheets.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_setup_banner() -> None:
    """Show clean non-crashing setup notice when Gemini service key is absent."""
    st.markdown(
        """
        <div class="pf-setup-banner">
            <strong>Demo-Ready Setup Notice:</strong> Live custom-file generation is paused because the workspace Gemini secret is not configured yet.
            All <strong>3 Instant Demo Samples</strong> work right away at zero cost! Workspace owners can add their Google AI Studio secret under
            <code>Streamlit App Settings &rarr; Secrets</code> (see <code>.streamlit/secrets.toml.example</code>) to enable custom PDF/DOCX uploads.
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_track_selector(active_track: str) -> str:
    """Render 3-in-1 interactive track selector cards on the landing screen."""
    st.markdown("#### 1. Choose Your Target Mastery Track")
    cols = st.columns(3, gap="medium")
    selected_track = active_track

    for col, track_key in zip(cols, (TRACK_GOVT, TRACK_COLLEGE, TRACK_DEV)):
        meta = TRACK_METADATA[track_key]
        is_active = track_key == active_track
        card_cls = "pf-track-card pf-track-card-active" if is_active else "pf-track-card"
        with col:
            st.markdown(
                f"""
                <div class="{card_cls}">
                    <div class="pf-track-badge">{_esc(meta["badge"])}</div>
                    <div class="pf-track-title">{_esc(meta["title"])}</div>
                    <div class="pf-track-desc">{_esc(meta["desc"])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            btn_label = "Selected Track" if is_active else f"Select {meta['title']}"
            if st.button(
                btn_label,
                key=f"track_btn_{track_key}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                selected_track = track_key

    return selected_track


def render_pro_sidebar(
    *,
    settings: AppSettings,
    license_state: LicenseState,
    active_kit: StudyKit | None,
    summary: TestSummary | None,
    autopsy: MistakeAutopsy | None,
) -> None:
    """Render sidebar with Pro Pass unlock, usage meter, and PDF export."""
    with st.sidebar:
        st.markdown(f"### {APP_NAME}")
        if license_state.is_pro:
            st.success("Pro Pass Active (Rs. 99 Unlocked)")
            st.caption("25-30Q full mocks, Mistake Autopsy, and Revision PDF exports are unlocked.")
            if st.button("Switch Back to Free View", use_container_width=True):
                deactivate_pro_pass()
                st.rerun()
        else:
            st.info(
                f"**Free Tier Usage:** {license_state.kits_generated}/{license_state.free_limit} custom Study Kit used this session.\n\n"
                "Instant Demo Samples remain unlimited!"
            )

            with st.container(border=True):
                st.markdown("#### Unlock Pro Pass &mdash; Rs. 99")
                st.markdown(
                    "- Full **25-30 Question** mock tests\n"
                    "- AI **Mistake Autopsy** & recovery plan\n"
                    "- Printable **Mobile Revision PDF**\n"
                    "- Unlimited custom Study Kits"
                )
                st.link_button(
                    "Get Pro Pass (Rs. 99)",
                    url=settings.checkout_url,
                    type="primary",
                    use_container_width=True,
                )
                entered_key = st.text_input(
                    "Already purchased? Enter License Key",
                    placeholder="e.g. PREP-PRO-...",
                    key="sidebar_license_input",
                )
                if st.button("Activate Pro Pass", use_container_width=True):
                    ok, msg = activate_pro_pass(entered_key, settings.pro_license_keys)
                    if ok:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

        st.divider()
        st.markdown("#### Printable Revision Sheet")
        if active_kit is None:
            st.caption("Generate or load a Study Kit to prepare your mobile-friendly Revision PDF.")
        elif not license_state.is_pro:
            st.caption("Unlock Pro Pass (Rs. 99) above to download your Revision & Mistake PDF.")
        else:
            pdf_bytes = build_revision_pdf(
                kit=active_kit,
                summary=summary,
                autopsy=autopsy,
            )
            safe_slug = "".join(
                ch.lower() if ch.isalnum() else "_" for ch in active_kit.kit_title[:32]
            ).strip("_")
            st.download_button(
                label="Download Revision & Mistake PDF",
                data=pdf_bytes,
                file_name=f"prepforge_{safe_slug or 'revision_sheet'}.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True,
            )


def render_kpi_strip(cards: list[tuple[str, str, str]]) -> None:
    """Render responsive row of dark-slate KPI summary cards."""
    items_html = []
    for label, value, sub in cards:
        items_html.append(
            f"""
            <div class="pf-kpi-card">
                <div class="pf-kpi-label">{_esc(label)}</div>
                <div class="pf-kpi-value">{_esc(value)}</div>
                <div class="pf-kpi-sub">{_esc(sub)}</div>
            </div>
            """
        )
    st.markdown(f'<div class="pf-kpi-grid">{"".join(items_html)}</div>', unsafe_allow_html=True)


@st.fragment(run_every=1)
def _render_live_timer_banner(started_at: float, total_seconds: int, total_questions: int) -> None:
    """Update only the live exam clock without disturbing radio selections."""
    elapsed = int(time.time() - started_at)
    remaining = max(0, total_seconds - elapsed)
    is_low = remaining <= 60
    color = "#FCA5A5" if is_low else "#93C5FD"
    status_label = "Time Up - Submit When Ready" if remaining == 0 else "Timed Mock In Progress"

    st.markdown(
        f"""
        <div class="pf-timer-bar">
            <div>
                <strong style="color:#F8FAFC;">{_esc(status_label)}</strong>
                <span style="color:#94A3B8; font-size:0.86rem; margin-left:0.6rem;">{total_questions} Questions</span>
            </div>
            <div class="pf-timer-clock" style="color:{color};">
                Remaining {_format_duration(remaining)} &nbsp;|&nbsp; Elapsed {_format_duration(elapsed)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_quiz_runner(
    *,
    kit: StudyKit,
    kit_signature: str,
    default_negative_mark: float,
) -> TestSummary | None:
    """Render interactive timed mock test runner with negative marking and instant review."""
    mock_test = kit.mock_test
    questions = mock_test.questions
    if not questions:
        st.info("No questions available in this Study Kit.")
        return None

    neg_key = f"neg_mark_{kit_signature}"
    started_key = f"test_started_{kit_signature}"
    submitted_key = f"test_submitted_{kit_signature}"
    summary_key = f"test_summary_{kit_signature}"

    if started_key not in st.session_state:
        st.session_state[started_key] = time.time()
    if submitted_key not in st.session_state:
        st.session_state[submitted_key] = False

    ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([2, 1.4, 1.2])
    with ctrl_col1:
        st.markdown(f"#### {_esc(mock_test.title)}")
    with ctrl_col2:
        neg_labels = {
            0.0: "No Negative Marking (0)",
            0.25: "Negative Marking (-0.25)",
            0.33: "Negative Marking (-0.33)",
        }
        default_idx = (
            NEGATIVE_MARKING_OPTIONS.index(default_negative_mark)
            if default_negative_mark in NEGATIVE_MARKING_OPTIONS
            else 0
        )
        negative_mark = st.selectbox(
            "Marking Scheme",
            options=list(NEGATIVE_MARKING_OPTIONS),
            index=default_idx,
            format_func=lambda v: neg_labels.get(v, f"-{v}"),
            key=neg_key,
            disabled=bool(st.session_state[submitted_key]),
        )
    with ctrl_col3:
        st.markdown("<div style='height:1.7rem'></div>", unsafe_allow_html=True)
        if st.button("Reset / Retake Test", key=f"reset_{kit_signature}", use_container_width=True):
            st.session_state[started_key] = time.time()
            st.session_state[submitted_key] = False
            st.session_state.pop(summary_key, None)
            st.session_state.pop(f"autopsy_{kit_signature}", None)
            for q in questions:
                st.session_state.pop(f"q_{kit_signature}_{q.question_number}", None)
            st.rerun()

    is_submitted = bool(st.session_state[submitted_key])
    total_budget_sec = mock_test.recommended_minutes * 60

    if not is_submitted:
        _render_live_timer_banner(
            started_at=float(st.session_state[started_key]),
            total_seconds=total_budget_sec,
            total_questions=len(questions),
        )

    skip_label = "Leave Unattempted (0 marks)"
    answers: dict[int, int | None] = {}
    answered_count = 0

    for q in questions:
        diff_cls = (
            "pf-tag-green"
            if q.difficulty == "Easy"
            else ("pf-tag-amber" if q.difficulty == "Medium" else "pf-tag-red")
        )
        st.markdown(
            f"""
            <div class="pf-card">
                <div class="pf-q-header">
                    <span style="font-weight:700; color:#F8FAFC;">Question {q.question_number} of {len(questions)}</span>
                    <div>
                        <span class="pf-tag">{_esc(q.subtopic)}</span>
                        <span class="pf-tag {diff_cls}" style="margin-left:0.3rem;">{_esc(q.difficulty)}</span>
                    </div>
                </div>
                <div style="font-size:1rem; color:#F8FAFC; line-height:1.5;">{_esc(q.question)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        choices = [f"{chr(65 + idx)}) {opt}" for idx, opt in enumerate(q.options)] + [skip_label]
        radio_key = f"q_{kit_signature}_{q.question_number}"
        picked = st.radio(
            label=f"Select answer for Q{q.question_number}",
            options=list(range(len(choices))),
            index=4,
            format_func=lambda idx, opts=choices: opts[idx],
            key=radio_key,
            label_visibility="collapsed",
            disabled=is_submitted,
        )
        if picked is not None and picked < 4:
            answers[q.question_number] = int(picked)
            answered_count += 1
        else:
            answers[q.question_number] = None

    if not is_submitted:
        st.progress(
            answered_count / len(questions),
            text=f"Answered {answered_count} of {len(questions)} questions ({len(questions) - answered_count} unattempted)",
        )
        if st.button(
            "Submit Mock Test & View Accuracy Analytics",
            type="primary",
            key=f"submit_{kit_signature}",
            use_container_width=True,
        ):
            elapsed_sec = int(time.time() - float(st.session_state[started_key]))
            summary = evaluate_mock_test(
                mock_test=mock_test,
                answers=answers,
                negative_mark=float(negative_mark),
                time_taken_sec=elapsed_sec,
            )
            st.session_state[summary_key] = summary
            st.session_state[submitted_key] = True
            st.rerun()
        return None

    summary: TestSummary | None = st.session_state.get(summary_key)
    if summary is not None:
        st.success(
            f"Test Submitted in {_format_duration(summary.time_taken_sec)}! "
            f"Net Score: {summary.raw_score:.2f} / {summary.max_score:.0f} ({summary.score_pct:.1f}%)"
        )
        with st.expander("Detailed Answer Key & Explanations", expanded=True):
            for res in summary.question_results:
                if res.status == "Correct":
                    st.markdown(
                        f"**Q{res.question_number} ({res.subtopic})** &mdash; "
                        f":green[Correct (+{res.marks_awarded:.2f})]"
                    )
                elif res.status == "Wrong":
                    st.markdown(
                        f"**Q{res.question_number} ({res.subtopic})** &mdash; "
                        f":red[Wrong ({res.marks_awarded:.2f})] | "
                        f"Your Choice: `{res.selected_option_text}` | "
                        f"Correct: **{res.correct_option_text}**"
                    )
                else:
                    st.markdown(
                        f"**Q{res.question_number} ({res.subtopic})** &mdash; "
                        f":gray[Skipped (0.00)] | Correct: **{res.correct_option_text}**"
                    )
                st.caption(res.explanation)
                st.divider()

    return summary


def render_analytics_and_autopsy(
    *,
    kit: StudyKit,
    kit_signature: str,
    summary: TestSummary | None,
    content_hash: str,
    demo_id: str | None,
    settings: AppSettings,
    license_state: LicenseState,
) -> MistakeAutopsy | None:
    """Render subtopic accuracy chart, KPI cards, and Pro-gated AI Mistake Autopsy."""
    if summary is None:
        st.info(
            "Complete and submit the **Timed Mock Test** first to unlock your score card, "
            "subtopic accuracy chart, and targeted Mistake Autopsy."
        )
        return None

    weakest_label = summary.weak_subtopics[0] if summary.weak_subtopics else "None (All Strong)"
    render_kpi_strip(
        [
            ("Net Score", f"{summary.raw_score:.2f} / {summary.max_score:.0f}", f"{summary.score_pct:.1f}% overall"),
            ("Attempt Accuracy", f"{summary.accuracy_pct:.1f}%", f"{summary.correct_count} right / {summary.attempted} attempted"),
            ("Negative Penalty", f"-{summary.wrong_count * summary.negative_mark:.2f}", f"{summary.wrong_count} wrong, {summary.skipped_count} skipped"),
            ("Priority Focus", weakest_label, f"Time: {_format_duration(summary.time_taken_sec)}"),
        ]
    )

    st.markdown("#### Accuracy Breakdown by Subtopic")
    df = pd.DataFrame(
        [
            {
                "Subtopic": s.subtopic,
                "Accuracy (%)": s.accuracy_pct,
                "Correct": s.correct,
                "Wrong": s.wrong,
                "Skipped": s.skipped,
                "Net Marks": s.net_marks,
                "Band": "Strong" if s.accuracy_pct >= 75 else ("Needs Polish" if s.accuracy_pct >= 45 else "Weak"),
            }
            for s in summary.subtopic_stats
        ]
    )

    if not df.empty:
        chart = (
            alt.Chart(df)
            .mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6, size=24)
            .encode(
                x=alt.X("Accuracy (%):Q", scale=alt.Scale(domain=[0, 100]), title="Attempt Accuracy (%)"),
                y=alt.Y("Subtopic:N", sort="x", title=None),
                color=alt.Color(
                    "Band:N",
                    scale=alt.Scale(
                        domain=["Strong", "Needs Polish", "Weak"],
                        range=["#10B981", "#F59E0B", "#EF4444"],
                    ),
                    legend=alt.Legend(title="Mastery Band"),
                ),
                tooltip=["Subtopic", "Accuracy (%)", "Correct", "Wrong", "Skipped", "Net Marks"],
            )
            .properties(height=max(200, len(df) * 38))
            .configure_view(strokeWidth=0)
            .configure_axis(labelColor="#CBD5E1", titleColor="#94A3B8", gridColor="rgba(148,163,184,0.12)")
            .configure_legend(labelColor="#CBD5E1", titleColor="#94A3B8")
        )
        st.altair_chart(chart, use_container_width=True)
        st.dataframe(df.drop(columns=["Band"]), use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("#### AI Mistake Autopsy & 1-Page Recovery Plan")
    autopsy_key = f"autopsy_{kit_signature}"

    if not license_state.is_pro:
        st.markdown(
            f"""
            <div class="pf-pro-lock-box">
                <strong style="color:#F8FAFC; font-size:1.05rem;">Pro Pass Feature &mdash; Unlock for Rs. 99</strong>
                <p style="color:#CBD5E1; margin:0.45rem 0 0.65rem 0; font-size:0.92rem;">
                    You missed <strong>{summary.wrong_count}</strong> question(s). Pro Pass isolates ONLY your missed traps to generate
                    personalized root-cause fixes, 30-second micro-drills, and a printable Revision &amp; Mistake Sheet PDF.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        col_cta, _ = st.columns([1.4, 2])
        with col_cta:
            st.link_button(
                "Unlock Pro Pass (Rs. 99)",
                url=settings.checkout_url,
                type="primary",
                use_container_width=True,
            )
        return None

    existing_autopsy: MistakeAutopsy | None = st.session_state.get(autopsy_key)
    if existing_autopsy is None:
        if st.button(
            f"Run Mistake Autopsy on {summary.wrong_count} Missed Question(s)",
            type="primary",
            key=f"run_autopsy_{kit_signature}",
        ):
            with st.spinner("Diagnosing your missed concepts and building a 1-page recovery plan..."):
                try:
                    autopsy_obj, _ = run_mistake_autopsy(
                        summary=summary,
                        track=kit.track,
                        content_hash=content_hash,
                        api_key=settings.gemini_api_key,
                        demo_id=demo_id,
                    )
                    st.session_state[autopsy_key] = autopsy_obj
                    st.rerun()
                except Exception as exc:
                    st.error(str(exc))
                    return None
        return None

    st.markdown(
        f"""
        <div class="pf-card" style="border-color: rgba(16, 185, 129, 0.4);">
            <div style="font-size:1.08rem; font-weight:700; color:#6EE7B7; margin-bottom:0.35rem;">
                {_esc(existing_autopsy.headline_diagnosis)}
            </div>
            <div style="color:#E2E8F0; font-size:0.93rem;">{_esc(existing_autopsy.accuracy_verdict)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if existing_autopsy.targeted_fixes:
        for idx, fix in enumerate(existing_autopsy.targeted_fixes, start=1):
            with st.expander(f"Fix #{idx} [{fix.subtopic}]: {fix.question_summary}", expanded=True):
                st.markdown(f"**Why Missed / Trap:** {fix.why_missed}")
                st.markdown(f"**Correction Rule:** {fix.correction_rule}")
                st.info(f"**30-Second Micro-Drill:** {fix.micro_drill}")

    if existing_autopsy.one_page_revision_plan:
        st.markdown("##### 1-Page Weak-Area Recovery Plan")
        for step in existing_autopsy.one_page_revision_plan:
            st.markdown(f"- {step}")

    return existing_autopsy


def render_cheat_sheets(kit: StudyKit) -> None:
    """Render high-yield unit cheat sheets and common traps."""
    if not kit.unit_cheat_sheets:
        st.info("No cheat sheet units generated for this kit.")
        return

    for unit in kit.unit_cheat_sheets:
        with st.expander(unit.unit_title, expanded=True):
            st.markdown(unit.summary)
            col_a, col_b = st.columns(2, gap="medium")
            with col_a:
                st.markdown("**High-Yield Exam Takeaways**")
                for pt in unit.high_yield_points:
                    st.markdown(f"- {pt}")
            with col_b:
                st.markdown("**Common Traps to Avoid**")
                for trap in unit.common_traps:
                    st.markdown(f"- :orange[{trap}]")


def render_flashcard_viewer(flashcards: list[Flashcard], kit_signature: str) -> None:
    """Render interactive active-recall flip flashcard viewer."""
    if not flashcards:
        st.info("No flashcards available for this kit.")
        return

    idx_key = f"fc_idx_{kit_signature}"
    flip_key = f"fc_flip_{kit_signature}"
    mastered_key = f"fc_mastered_{kit_signature}"

    if idx_key not in st.session_state:
        st.session_state[idx_key] = 0
    if flip_key not in st.session_state:
        st.session_state[flip_key] = False
    if mastered_key not in st.session_state:
        st.session_state[mastered_key] = set()

    total = len(flashcards)
    idx = int(st.session_state[idx_key]) % total
    card = flashcards[idx]
    is_flipped = bool(st.session_state[flip_key])
    mastered: set[int] = set(st.session_state[mastered_key])

    st.progress((idx + 1) / total, text=f"Card {idx + 1} of {total}  |  Mastered: {len(mastered)}/{total}")

    if not is_flipped:
        st.markdown(
            f"""
            <div class="pf-flashcard">
                <div class="pf-flash-side">FRONT &bull; {_esc(card.subtopic)}</div>
                <div class="pf-flash-main">{_esc(card.front)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="pf-flashcard pf-flashcard-back">
                <div class="pf-flash-side" style="color:#6EE7B7;">ANSWER &bull; {_esc(card.subtopic)}</div>
                <div class="pf-flash-main">{_esc(card.back)}</div>
                <div class="pf-flash-cue"><strong>Memory Cue:</strong> {_esc(card.memory_cue)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("Previous", key=f"fc_prev_{kit_signature}", use_container_width=True):
            st.session_state[idx_key] = (idx - 1) % total
            st.session_state[flip_key] = False
            st.rerun()
    with c2:
        flip_text = "Show Question" if is_flipped else "Flip Card"
        if st.button(flip_text, type="primary", key=f"fc_toggle_{kit_signature}", use_container_width=True):
            st.session_state[flip_key] = not is_flipped
            st.rerun()
    with c3:
        got_label = "Mastered" if idx in mastered else "Mark Mastered"
        if st.button(got_label, key=f"fc_got_{kit_signature}", use_container_width=True):
            if idx in mastered:
                mastered.remove(idx)
            else:
                mastered.add(idx)
            st.session_state[mastered_key] = mastered
            st.rerun()
    with c4:
        if st.button("Next", key=f"fc_next_{kit_signature}", use_container_width=True):
            st.session_state[idx_key] = (idx + 1) % total
            st.session_state[flip_key] = False
            st.rerun()


def render_subjective_bank(kit: StudyKit, kit_signature: str) -> None:
    """Render predicted 5-mark and 10-mark university questions with model answers."""
    questions = kit.subjective_questions
    if not questions:
        st.info("Switch to **College Semester Mode** to generate 5-mark & 10-mark university answers.")
        return

    filter_choice = st.radio(
        "Filter by Marks Weightage",
        options=["All Questions", "10-Mark Long Answers", "5-Mark Short Answers"],
        horizontal=True,
        key=f"subj_filter_{kit_signature}",
    )

    filtered = [
        q
        for q in questions
        if filter_choice == "All Questions"
        or (filter_choice.startswith("10") and q.marks == 10)
        or (filter_choice.startswith("5") and q.marks == 5)
    ]

    for idx, item in enumerate(filtered, start=1):
        with st.expander(f"Q{idx} [{item.marks} Marks | {item.unit_name}]: {item.question}", expanded=(idx == 1)):
            st.markdown("**Structured Model Answer**")
            st.markdown(item.structured_answer.replace("\n", "  \n"))
            if item.key_points:
                st.markdown("**Examiner-Checked Keywords & Diagrams**")
                for kw in item.key_points:
                    st.markdown(f"- {kw}")
            st.info(f"**Scoring Tip:** {item.examiner_tip}")


def render_dev_mastery_hub(kit: StudyKit, kit_signature: str) -> None:
    """Render dry-run/bug-hunt challenges, viva Q&A, and 7-day mastery plan."""
    if not (kit.dry_run_challenges or kit.viva_qa or kit.seven_day_plan):
        st.info("Switch to **1st/2nd-Year Dev Mode** to unlock Dry-Run challenges, Viva Q&A, and 7-Day Mastery Plans.")
        return

    if kit.dry_run_challenges:
        st.markdown("#### Dry-Run & Bug-Hunting Challenges")
        for idx, ch in enumerate(kit.dry_run_challenges, start=1):
            st.markdown(
                f"""
                <div class="pf-card">
                    <div class="pf-q-header">
                        <strong style="color:#F8FAFC;">Challenge {idx}: {_esc(ch.title)}</strong>
                        <div>
                            <span class="pf-tag pf-tag-amber">{_esc(ch.challenge_type)}</span>
                            <span class="pf-tag" style="margin-left:0.3rem;">{_esc(ch.subtopic)}</span>
                        </div>
                    </div>
                    <div style="color:#CBD5E1; font-size:0.94rem;">{_esc(ch.challenge_question)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.code(ch.code_snippet, language="python")
            with st.expander(f"Reveal Solution & Walkthrough (#{idx})"):
                st.success(f"**Answer:** {ch.expected_answer}")
                st.markdown(ch.walkthrough)

    if kit.viva_qa:
        st.divider()
        st.markdown("#### CS Lab & Interview Viva Q&A")
        for idx, vq in enumerate(kit.viva_qa, start=1):
            with st.expander(f"Viva #{idx} [{vq.subtopic}]: {vq.question}", expanded=(idx == 1)):
                st.markdown(f"**Model Answer:** {vq.model_answer}")
                st.warning(f"**Likely Follow-Up Trap:** {vq.follow_up_trap}")

    if kit.seven_day_plan:
        st.divider()
        st.markdown("#### 7-Day Coding Mastery Plan")
        for day_item in kit.seven_day_plan:
            with st.container(border=True):
                st.markdown(f"**Day {day_item.day}: {day_item.focus_area}**")
                for t in day_item.tasks:
                    st.markdown(f"- {t}")
                st.caption(f"Daily Target: {day_item.practice_target}")
