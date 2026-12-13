"""Resilient Google GenAI text-only generation engine with caching and fallback."""

from __future__ import annotations

import hashlib
import json
import random
import time
from typing import TypeVar

import streamlit as st
from google import genai
from google.genai import errors as genai_errors
from google.genai import types
from pydantic import BaseModel

from core.config import (
    FALLBACK_MODEL,
    MAX_OUTPUT_TOKENS,
    MIN_REQUEST_INTERVAL_SEC,
    MODEL_CHAIN,
    PRIMARY_MODEL,
    TRACK_COLLEGE,
    TRACK_DEV,
    TRACK_GOVT,
)
from core.demo_kits import get_demo_study_kit
from core.schemas import MistakeAutopsy, StudyKit

TModel = TypeVar("TModel", bound=BaseModel)

SYSTEM_INSTRUCTION = """You are PrepForge AI, an expert exam strategist, university professor, and senior CS mentor.
Generate rigorous, syllabus-accurate study material strictly grounded in the user's provided material.
Follow every field specification carefully:
- Keep MCQ stems crisp, unambiguous, and exam-realistic with plausible distractors.
- Keep each MCQ explanation to 1-2 sharp sentences so total output stays concise and complete.
- Never prefix MCQ options with A), B), C), or D).
- Always assign concise 2-4 word subtopic labels so accuracy analytics group cleanly.
- Never fabricate citations or irrelevant trivia."""


def _is_retryable_or_rate_limit(exc: Exception) -> bool:
    msg = str(exc).lower()
    markers = (
        "429",
        "resource_exhausted",
        "quota",
        "rate",
        "too many requests",
        "503",
        "unavailable",
        "overloaded",
        "timeout",
        "timed out",
    )
    return any(marker in msg for marker in markers)


def _pace_requests() -> None:
    """Prevent rapid-fire duplicate clicks from tripping free-tier RPM limits."""
    try:
        last_ts = float(st.session_state.get("_prepforge_last_call_ts", 0.0))
        elapsed = time.time() - last_ts
        if elapsed < MIN_REQUEST_INTERVAL_SEC:
            time.sleep(MIN_REQUEST_INTERVAL_SEC - elapsed)
        st.session_state["_prepforge_last_call_ts"] = time.time()
    except Exception:
        pass


def _generate_structured(
    *,
    api_key: str,
    instruction_text: str,
    schema_cls: type[TModel],
    temperature: float = 0.25,
) -> tuple[TModel, str]:
    """Execute structured generation with exponential backoff and model fallback."""
    if not api_key or not api_key.strip():
        raise RuntimeError(
            "Gemini service key is not configured. Add GEMINI_API_KEY in App Secrets to analyze custom notes."
        )

    _pace_requests()
    client = genai.Client(api_key=api_key.strip())
    last_error: Exception | None = None

    for model_name in MODEL_CHAIN:
        for attempt in range(3):
            try:
                config = types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    temperature=temperature,
                    max_output_tokens=MAX_OUTPUT_TOKENS,
                    response_mime_type="application/json",
                    response_schema=schema_cls,
                    thinking_config=types.ThinkingConfig(thinking_budget=0),
                )
                response = client.models.generate_content(
                    model=model_name,
                    contents=instruction_text,
                    config=config,
                )

                if getattr(response, "parsed", None) is not None:
                    validated = schema_cls.model_validate(response.parsed)
                    return validated, model_name
                if getattr(response, "text", None):
                    validated = schema_cls.model_validate_json(response.text)
                    return validated, model_name

                raise RuntimeError("Empty structured response received from study engine.")
            except genai_errors.APIError as exc:
                last_error = exc
                if _is_retryable_or_rate_limit(exc):
                    if attempt < 2:
                        delay = (1.5 * (2**attempt)) + random.uniform(0.1, 0.5)
                        time.sleep(delay)
                        continue
                    # Switch to fallback model (gemini-2.5-flash -> gemini-2.5-flash-lite)
                    break
                raise RuntimeError(
                    "Study engine rejected the request. Please verify your Gemini service key and try again."
                ) from exc
            except Exception as exc:
                last_error = exc
                if _is_retryable_or_rate_limit(exc):
                    if attempt < 2:
                        delay = (1.5 * (2**attempt)) + random.uniform(0.1, 0.5)
                        time.sleep(delay)
                        continue
                    break
                raise RuntimeError(
                    f"Could not complete study kit synthesis cleanly: {exc}"
                ) from exc

    raise RuntimeError(
        "Free-tier generation capacity is temporarily busy across both standard and lite engines. "
        f"Please wait ~30 seconds and retry. ({type(last_error).__name__ if last_error else 'Busy'})"
    )


def _build_track_instruction(
    *,
    track: str,
    difficulty: str,
    num_questions: int,
    source_text: str,
) -> str:
    if track == TRACK_GOVT:
        track_rules = f"""
TARGET TRACK: Govt Exam Mode (SSC / RRB / Banking / State PSC)
Generate:
1. mock_test: Exactly {num_questions} competitive-exam MCQs at '{difficulty}' difficulty, testing factual recall, conceptual traps, and numerical speed shortcuts. Set recommended_minutes = {max(10, num_questions)}.
2. unit_cheat_sheets: 2-4 crisp high-yield revision sheets with formulas, articles/dates, and negative-marking traps.
3. flashcards: 6-8 ultra-short active-recall cards.
4. Leave subjective_questions, dry_run_challenges, viva_qa, and seven_day_plan as empty lists [].
"""
    elif track == TRACK_COLLEGE:
        track_rules = f"""
TARGET TRACK: College Semester Mode
Generate:
1. unit_cheat_sheets: 3-4 unit-wise university cheat sheets covering definitions, core theorems/mechanisms, and exam keywords.
2. subjective_questions: 4-6 predicted university exam questions (mix of marks=5 and marks=10) with structured, point-wise model answers, examiner keywords, and scoring tips.
3. flashcards: 8-10 active-recall flashcards for fast pre-exam revision.
4. mock_test: Exactly {num_questions} concept-check MCQs at '{difficulty}' difficulty mapped to unit subtopics. Set recommended_minutes = {max(10, num_questions)}.
5. Leave dry_run_challenges, viva_qa, and seven_day_plan as empty lists [].
"""
    else:
        track_rules = f"""
TARGET TRACK: 1st/2nd-Year Dev Mode (DSA / CS Core / Viva)
Generate:
1. mock_test: Exactly {num_questions} coding & CS-core MCQs at '{difficulty}' difficulty covering edge cases, time/space complexity, and debugging. Set recommended_minutes = {max(10, num_questions)}.
2. dry_run_challenges: 3 practical code challenges (mix of 'Dry Run Output', 'Bug Hunt', and 'Complexity Trap') with concise 6-16 line code snippets and step-by-step walkthroughs.
3. viva_qa: 4 crisp lab/interview viva Q&A items with likely follow-up traps.
4. seven_day_plan: Complete 7-day mastery roadmap (day 1 through day 7) tailored to the topic.
5. unit_cheat_sheets: 2-3 coding pattern & complexity summary sheets.
6. flashcards: 5-6 quick concept/syntax flashcards.
7. Leave subjective_questions as an empty list [].
"""

    return f"""Build a complete StudyKit with track="{track}".
{track_rules}
Base all questions, cheat sheets, and drills strictly on the study material below:

--- STUDY MATERIAL START ---
{source_text}
--- STUDY MATERIAL END ---"""


@st.cache_data(show_spinner=False, max_entries=64, ttl=3600)
def _cached_generate_study_kit(
    track: str,
    content_hash: str,
    difficulty: str,
    num_questions: int,
    _source_text: str,
    _api_key: str,
) -> tuple[dict, str]:
    """Cached study kit synthesis keyed strictly by (track, content_hash, difficulty, num_questions)."""
    instruction = _build_track_instruction(
        track=track,
        difficulty=difficulty,
        num_questions=num_questions,
        source_text=_source_text,
    )
    kit, used_model = _generate_structured(
        api_key=_api_key,
        instruction_text=instruction,
        schema_cls=StudyKit,
        temperature=0.25,
    )
    # Guarantee requested track matches selected mode cleanly
    payload = kit.model_dump()
    payload["track"] = track
    return payload, used_model


def generate_study_kit(
    *,
    track: str,
    content_hash: str,
    difficulty: str,
    num_questions: int,
    source_text: str,
    api_key: str,
    demo_id: str | None = None,
) -> tuple[StudyKit, str]:
    """Return a validated StudyKit using zero-cost demo presets or cached Gemini synthesis."""
    preset = get_demo_study_kit(
        demo_id=demo_id,
        track=track,
        difficulty=difficulty,
        num_questions=num_questions,
    )
    if preset is not None:
        return preset, "instant-demo"

    payload, used_model = _cached_generate_study_kit(
        track,
        content_hash,
        difficulty,
        num_questions,
        source_text,
        api_key,
    )
    return StudyKit.model_validate(payload), used_model


@st.cache_data(show_spinner=False, max_entries=64, ttl=3600)
def _cached_generate_autopsy(
    track: str,
    content_hash: str,
    mistakes_hash: str,
    accuracy_pct: float,
    _wrong_items_json: str,
    _weak_subtopics: tuple[str, ...],
    _api_key: str,
) -> tuple[dict, str]:
    """Cached Mistake Autopsy keyed by track, source hash, and wrong-answer signature."""
    instruction = f"""Perform a focused Mistake Autopsy for a student in '{track}' mode.
Overall attempt accuracy: {accuracy_pct:.1f}%
Weakest subtopics: {', '.join(_weak_subtopics) if _weak_subtopics else 'Mixed'}

Below are ONLY the questions the student got WRONG (never invent unseen errors):
{_wrong_items_json}

Generate:
1. A sharp headline_diagnosis & accuracy_verdict.
2. priority_weak_subtopics ranked by urgency.
3. targeted_fixes for each missed item (why_missed, correction_rule, 30-second micro_drill).
4. one_page_revision_plan (5-7 ordered recovery steps)."""

    autopsy, used_model = _generate_structured(
        api_key=_api_key,
        instruction_text=instruction,
        schema_cls=MistakeAutopsy,
        temperature=0.2,
    )
    return autopsy.model_dump(), used_model


def generate_mistake_autopsy(
    *,
    track: str,
    content_hash: str,
    wrong_items_payload: list[dict[str, str]],
    accuracy_pct: float,
    weak_subtopics: list[str],
    api_key: str,
) -> tuple[MistakeAutopsy, str]:
    """Generate a targeted Mistake Autopsy sending ONLY missed items to Gemini."""
    serialized = json.dumps(wrong_items_payload, sort_keys=True, ensure_ascii=True)
    mistakes_hash = hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    payload, used_model = _cached_generate_autopsy(
        track,
        content_hash,
        mistakes_hash,
        round(accuracy_pct, 1),
        serialized,
        tuple(weak_subtopics),
        api_key,
    )
    return MistakeAutopsy.model_validate(payload), used_model
