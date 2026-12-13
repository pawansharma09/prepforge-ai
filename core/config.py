"""Configuration, free-tier model routing, and secret resolution for PrepForge AI."""

from __future__ import annotations

import os
from dataclasses import dataclass

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "PrepForge AI"
APP_TAGLINE = "AI Exam, Semester & Coding Mastery Engine"

# Target study tracks
TRACK_GOVT = "Govt Exam"
TRACK_COLLEGE = "College Semester"
TRACK_DEV = "1st/2nd-Year Dev"
TRACKS = (TRACK_GOVT, TRACK_COLLEGE, TRACK_DEV)

# Google AI Studio Free Tier text-only models
PRIMARY_MODEL = "gemini-4-hydrogen"
FALLBACK_MODEL = "gemini-3.5-flash-lite"
MODEL_CHAIN = (PRIMARY_MODEL, FALLBACK_MODEL)

# Token-budget & character safety limits for free-tier TPM compliance
MAX_INPUT_CHARS = 22_000
MIN_INPUT_CHARS = 30
MAX_OUTPUT_TOKENS = 14_000
MIN_REQUEST_INTERVAL_SEC = 1.5

# Plan & test configuration
FREE_QUESTION_COUNT = 10
PRO_QUESTION_COUNTS = (10, 15, 25, 30)
FREE_SESSION_KIT_LIMIT = 1
NEGATIVE_MARKING_OPTIONS = (0.0, 0.25, 0.33)
DIFFICULTY_OPTIONS = ("Exam Standard", "High Yield (Hard)", "Foundation (Easy)")
DEFAULT_CHECKOUT_URL = "https://rzp.io/l/prepforge-pro-99"


@dataclass(frozen=True)
class AppSettings:
    """Resolved runtime settings from Streamlit Secrets or environment variables."""

    gemini_api_key: str
    pro_license_keys: tuple[str, ...]
    checkout_url: str

    @property
    def has_api_key(self) -> bool:
        return bool(self.gemini_api_key and self.gemini_api_key.strip())


def _read_secret_raw(key: str, default: object = "") -> object:
    """Read from st.secrets safely without crashing when secrets.toml is absent."""
    try:
        if key in st.secrets:
            return st.secrets[key]
    except Exception:
        pass
    return os.getenv(key, default if isinstance(default, str) else "")


def _read_secret_str(key: str, default: str = "") -> str:
    raw = _read_secret_raw(key, default)
    if raw is None:
        return default
    val = str(raw).strip()
    return val if val else default


def _parse_license_keys(raw: object) -> tuple[str, ...]:
    if not raw:
        return ()
    if isinstance(raw, (list, tuple, set)):
        items = [str(item).strip() for item in raw]
    else:
        items = [part.strip() for part in str(raw).split(",")]
    return tuple(k for k in items if k)


def load_settings() -> AppSettings:
    """Load runtime configuration cleanly from st.secrets with os.getenv fallback."""
    gemini_key = _read_secret_str("GEMINI_API_KEY")
    # Ignore obvious template placeholders if copied verbatim without editing
    if "replace-with-your" in gemini_key.lower():
        gemini_key = ""

    raw_keys = _read_secret_raw("PRO_LICENSE_KEYS", "")
    license_keys = _parse_license_keys(raw_keys)
    checkout_url = _read_secret_str("CHECKOUT_URL", DEFAULT_CHECKOUT_URL)

    return AppSettings(
        gemini_api_key=gemini_key,
        pro_license_keys=license_keys,
        checkout_url=checkout_url,
    )
