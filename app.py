"""PrepForge AI — Streamlit entrypoint, navigation, and session orchestration."""

from __future__ import annotations

import streamlit as st

from core.analytics import TestSummary
from core.config import (
    APP_NAME,
    DIFFICULTY_OPTIONS,
    FREE_QUESTION_COUNT,
    TRACK_COLLEGE,
    TRACK_DEV,
    TRACK_GOVT,
    load_settings,
)
from core.llm_engine import generate_study_kit
from core.monetization import (
    allowed_question_counts,
    can_generate_kit,
    get_license_state,
    init_monetization_state,
    record_kit_generation,
)
from core.parser import (
    DEMO_SAMPLES,
    ParsedDocument,
    get_demo_sample,
    parse_pasted_text,
    parse_uploaded_file,
)
from core.schemas import MistakeAutopsy, StudyKit
from ui.components import (
    render_analytics_and_autopsy,
    render_cheat_sheets,
    render_dev_mastery_hub,
    render_flashcard_viewer,
    render_hero_header,
    render_pro_sidebar,
    render_quiz_runner,
    render_setup_banner,
    render_subjective_bank,
    render_track_selector,
)
from ui.styles import inject_styles

TRACK_PLACEHOLDERS = {
    TRACK_GOVT: (
        "Paste your SSC/RRB/Banking/PSC topic or notes here (e.g., 'Fundamental Rights Articles 12-35, "
        "Money Bill Art 110, Ratio & Percentage traps')..."
    ),
    TRACK_COLLEGE: (
        "Paste your semester syllabus units or lecture notes here (e.g., 'Unit 2 Deadlocks & Banker Algorithm, "
        "Unit 3 Normalization 1NF to BCNF & ACID Properties')..."
    ),
    TRACK_DEV: (
        "Paste a CS/DSA topic or Python/C++/Java code snippet here (e.g., 'Sliding Window, Kadane Algorithm, "
        "Backtracking subsets, or paste a function to dry-run and debug')..."
    ),
}


def _init_session_state() -> None:
    init_monetization_state()
    defaults = {
        "prepforge_track": TRACK_GOVT,
        "prepforge_kit": None,
        "prepforge_kit_sig": "",
        "prepforge_content_hash": "",
        "prepforge_demo_id": None,
        "prepforge_source_name": "",
        "prepforge_source_note": "",
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def _activate_study_kit(
    *,
    doc: ParsedDocument,
    track: str,
    difficulty: str,
    num_questions: int,
    api_key: str,
) -> tuple[bool, str]:
    """Generate or retrieve StudyKit and bind it to the active workspace state."""
    kit_sig = f"{track}:{doc.content_hash[:12]}:{difficulty}:{num_questions}"
    kit, _ = generate_study_kit(
        track=track,
        content_hash=doc.content_hash,
        difficulty=difficulty,
        num_questions=num_questions,
        source_text=doc.text,
        api_key=api_key,
        demo_id=doc.demo_id,
    )

    record_kit_generation(is_demo=bool(doc.demo_id), kit_signature=kit_sig)

    st.session_state["prepforge_track"] = track
    st.session_state["prepforge_kit"] = kit
    st.session_state["prepforge_kit_sig"] = kit_sig
    st.session_state["prepforge_content_hash"] = doc.content_hash
    st.session_state["prepforge_demo_id"] = doc.demo_id
    st.session_state["prepforge_source_name"] = doc.source_name
    st.session_state["prepforge_source_note"] = (
        f"Condensed long document ({doc.original_chars:,} -> {doc.final_chars:,} chars) to fit fast-study budget."
        if doc.was_trimmed
        else f"Loaded {doc.final_chars:,} chars from {doc.source_type}."
    )
    return True, ""


def _render_demo_launcher(api_key: str) -> None:
    """Render 1-click Instant Demo Sample launcher cards (zero cost, unlimited)."""
    st.markdown("#### Instant 1-Click Demo Samples (Zero Setup)")
    st.caption("Try any track right away without uploading files or using custom study credits.")
    demo_cols = st.columns(3, gap="medium")
    active_track = st.session_state["prepforge_track"]

    for col, demo_spec in zip(demo_cols, DEMO_SAMPLES.values()):
        is_match = demo_spec.track == active_track
        with col:
            with st.container(border=True):
                st.caption(demo_spec.badge)
                st.markdown(f"**{demo_spec.title}**")
                st.caption(demo_spec.description)
                if st.button(
                    "Launch Demo Kit",
                    key=f"demo_btn_{demo_spec.demo_id}",
                    type="primary" if is_match else "secondary",
                    use_container_width=True,
                ):
                    doc = get_demo_sample(demo_spec.demo_id)
                    _activate_study_kit(
                        doc=doc,
                        track=demo_spec.track,
                        difficulty=DIFFICULTY_OPTIONS[0],
                        num_questions=FREE_QUESTION_COUNT,
                        api_key=api_key,
                    )
                    st.rerun()


def _render_custom_builder(settings, license_state) -> None:
    """Render Upload / Paste Study Material builder."""
    active_track = st.session_state["prepforge_track"]
    st.markdown("#### 2. Upload Your Notes / Syllabus or Paste a Topic")

    in_tab1, in_tab2 = st.tabs(["Upload File (PDF / DOCX / TXT)", "Paste Notes, Syllabus or Code"])
    uploaded_file = None
    pasted_text = ""

    with in_tab1:
        uploaded_file = st.file_uploader(
            "Upload lecture notes, exam PDF, or syllabus (max 10 MB)",
            type=["pdf", "docx", "txt", "md", "py", "java", "cpp", "c", "js", "ts", "sql"],
            key="study_file_uploader",
        )
    with in_tab2:
        pasted_text = st.text_area(
            "Paste study notes, unit syllabus, or code",
            height=165,
            placeholder=TRACK_PLACEHOLDERS[active_track],
            key="study_text_input",
        )

    c_diff, c_qcount, c_btn = st.columns([1.3, 1.3, 1.4])
    with c_diff:
        difficulty = st.selectbox(
            "Challenge Level",
            options=list(DIFFICULTY_OPTIONS),
            index=0,
            key="difficulty_select",
        )
    with c_qcount:
        q_options = allowed_question_counts(license_state.is_pro)
        num_questions = st.selectbox(
            "Mock Test Length",
            options=q_options,
            format_func=lambda n: f"{n} Questions" + (" (Full Mock)" if n >= 25 else ""),
            key="qcount_select",
        )
        if not license_state.is_pro:
            st.caption("Pro Pass (Rs. 99) unlocks 15, 25 & 30-question full mocks.")
    with c_btn:
        st.markdown("<div style='height:1.7rem'></div>", unsafe_allow_html=True)
        generate_clicked = st.button(
            f"Forge {active_track} Kit",
            type="primary",
            use_container_width=True,
        )

    if not generate_clicked:
        return

    try:
        if uploaded_file is not None:
            doc = parse_uploaded_file(uploaded_file)
        else:
            doc = parse_pasted_text(pasted_text)
    except ValueError as exc:
        st.warning(str(exc))
        return

    kit_sig = f"{active_track}:{doc.content_hash[:12]}:{difficulty}:{num_questions}"
    allowed, gate_reason = can_generate_kit(
        is_pro=license_state.is_pro,
        kits_generated=license_state.kits_generated,
        is_demo=False,
        kit_signature=kit_sig,
    )
    if not allowed:
        st.warning(gate_reason)
        st.link_button(
            "Unlock Pro Pass (Rs. 99)",
            url=settings.checkout_url,
            type="primary",
        )
        return

    if not settings.has_api_key:
        st.error(
            "Custom note generation requires a configured Gemini service key in App Secrets. "
            "Try any of the 3 Instant Demo Samples above while offline!"
        )
        return

    with st.spinner(f"Building your {active_track} Study Kit ({num_questions} questions + revision pack)..."):
        try:
            _activate_study_kit(
                doc=doc,
                track=active_track,
                difficulty=difficulty,
                num_questions=int(num_questions),
                api_key=settings.gemini_api_key,
            )
            st.rerun()
        except Exception as exc:
            st.error(str(exc))


def _render_study_workspace(
    *,
    kit: StudyKit,
    kit_signature: str,
    content_hash: str,
    demo_id: str | None,
    settings,
    license_state,
) -> tuple[TestSummary | None, MistakeAutopsy | None]:
    """Render track-adapted workspace tabs for the active StudyKit."""
    st.divider()
    head_l, head_r = st.columns([4, 1])
    with head_l:
        st.markdown(f"### {kit.kit_title}")
        st.caption(
            f"Track: **{kit.track}**  |  Source: **{st.session_state.get('prepforge_source_name', 'Study Pack')}**  "
            f"|  {st.session_state.get('prepforge_source_note', '')}"
        )
        st.markdown(kit.overview)
    with head_r:
        if st.button("New Study Kit", use_container_width=True):
            st.session_state["prepforge_kit"] = None
            st.session_state["prepforge_kit_sig"] = ""
            st.rerun()

    default_neg = 0.25 if kit.track == TRACK_GOVT else 0.0
    summary_key = f"test_summary_{kit_signature}"
    autopsy_key = f"autopsy_{kit_signature}"

    if kit.track == TRACK_COLLEGE:
        t_cheat, t_subj, t_flash, t_quiz, t_stats = st.tabs(
            [
                "Unit Cheat Sheets",
                "5 & 10-Mark Answers",
                "Active-Recall Flashcards",
                "Self-Check Quiz",
                "Score Analytics & Autopsy",
            ]
        )
        with t_cheat:
            render_cheat_sheets(kit)
        with t_subj:
            render_subjective_bank(kit, kit_signature)
        with t_flash:
            render_flashcard_viewer(kit.flashcards, kit_signature)
        with t_quiz:
            render_quiz_runner(
                kit=kit,
                kit_signature=kit_signature,
                default_negative_mark=default_neg,
            )
        with t_stats:
            render_analytics_and_autopsy(
                kit=kit,
                kit_signature=kit_signature,
                summary=st.session_state.get(summary_key),
                content_hash=content_hash,
                demo_id=demo_id,
                settings=settings,
                license_state=license_state,
            )

    elif kit.track == TRACK_DEV:
        t_dev, t_quiz, t_notes, t_stats = st.tabs(
            [
                "Dry-Run, Viva & 7-Day Plan",
                "Timed CS Mock Test",
                "Pattern Cheat Sheets & Flashcards",
                "Score Analytics & Autopsy",
            ]
        )
        with t_dev:
            render_dev_mastery_hub(kit, kit_signature)
        with t_quiz:
            render_quiz_runner(
                kit=kit,
                kit_signature=kit_signature,
                default_negative_mark=default_neg,
            )
        with t_notes:
            render_cheat_sheets(kit)
            st.divider()
            st.markdown("#### Quick CS Flashcards")
            render_flashcard_viewer(kit.flashcards, kit_signature)
        with t_stats:
            render_analytics_and_autopsy(
                kit=kit,
                kit_signature=kit_signature,
                summary=st.session_state.get(summary_key),
                content_hash=content_hash,
                demo_id=demo_id,
                settings=settings,
                license_state=license_state,
            )

    else:
        t_quiz, t_stats, t_notes, t_flash = st.tabs(
            [
                "Timed Mock Test",
                "Score Analytics & Autopsy",
                "High-Yield Cheat Sheets",
                "Active-Recall Flashcards",
            ]
        )
        with t_quiz:
            render_quiz_runner(
                kit=kit,
                kit_signature=kit_signature,
                default_negative_mark=default_neg,
            )
        with t_stats:
            render_analytics_and_autopsy(
                kit=kit,
                kit_signature=kit_signature,
                summary=st.session_state.get(summary_key),
                content_hash=content_hash,
                demo_id=demo_id,
                settings=settings,
                license_state=license_state,
            )
        with t_notes:
            render_cheat_sheets(kit)
        with t_flash:
            render_flashcard_viewer(kit.flashcards, kit_signature)

    return st.session_state.get(summary_key), st.session_state.get(autopsy_key)


def main() -> None:
    """Run PrepForge AI Streamlit application."""
    st.set_page_config(
        page_title=f"{APP_NAME} — Exam, Semester & Coding Mastery",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_styles()
    _init_session_state()

    settings = load_settings()
    license_state = get_license_state()

    render_hero_header(license_state)
    if not settings.has_api_key:
        render_setup_banner()

    chosen_track = render_track_selector(st.session_state["prepforge_track"])
    if chosen_track != st.session_state["prepforge_track"]:
        st.session_state["prepforge_track"] = chosen_track
        st.rerun()

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
    _render_demo_launcher(settings.gemini_api_key)

    st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)
    _render_custom_builder(settings, license_state)

    active_kit: StudyKit | None = st.session_state.get("prepforge_kit")
    current_summary: TestSummary | None = None
    current_autopsy: MistakeAutopsy | None = None

    if active_kit is not None:
        current_summary, current_autopsy = _render_study_workspace(
            kit=active_kit,
            kit_signature=st.session_state["prepforge_kit_sig"],
            content_hash=st.session_state["prepforge_content_hash"],
            demo_id=st.session_state.get("prepforge_demo_id"),
            settings=settings,
            license_state=license_state,
        )

    # Render sidebar after workspace so PDF download immediately reflects fresh test/autopsy state
    render_pro_sidebar(
        settings=settings,
        license_state=license_state,
        active_kit=active_kit,
        summary=current_summary,
        autopsy=current_autopsy,
    )


if __name__ == "__main__":
    main()
