"""Freemium tier gating and INR 99 Pro Pass license validation for PrepForge AI."""

from __future__ import annotations

import hmac
from dataclasses import dataclass

import streamlit as st

from core.config import (
    FREE_QUESTION_COUNT,
    FREE_SESSION_KIT_LIMIT,
    PRO_QUESTION_COUNTS,
)


@dataclass(frozen=True)
class LicenseState:
    """Current user tier and session quota status."""

    is_pro: bool
    kits_generated: int
    free_limit: int

    @property
    def free_kits_remaining(self) -> int:
        if self.is_pro:
            return 999
        return max(0, self.free_limit - self.kits_generated)


def init_monetization_state() -> None:
    """Initialize session-state keys used by monetization gating."""
    if "prepforge_is_pro" not in st.session_state:
        st.session_state["prepforge_is_pro"] = False
    if "prepforge_pro_key" not in st.session_state:
        st.session_state["prepforge_pro_key"] = ""
    if "prepforge_kits_generated" not in st.session_state:
        st.session_state["prepforge_kits_generated"] = 0
    if "prepforge_generated_hashes" not in st.session_state:
        st.session_state["prepforge_generated_hashes"] = set()


def get_license_state() -> LicenseState:
    """Return current LicenseState from session state."""
    init_monetization_state()
    return LicenseState(
        is_pro=bool(st.session_state.get("prepforge_is_pro", False)),
        kits_generated=int(st.session_state.get("prepforge_kits_generated", 0)),
        free_limit=FREE_SESSION_KIT_LIMIT,
    )


def validate_license_key(entered_key: str, valid_keys: tuple[str, ...]) -> bool:
    """Validate license key in constant time against configured Pro Pass keys."""
    candidate = (entered_key or "").strip().upper()
    if not candidate or not valid_keys:
        return False

    for valid in valid_keys:
        normalized_valid = valid.strip().upper()
        if normalized_valid and hmac.compare_digest(candidate, normalized_valid):
            return True
    return False


def activate_pro_pass(entered_key: str, valid_keys: tuple[str, ...]) -> tuple[bool, str]:
    """Attempt to activate Pro Pass using a user-entered license key."""
    init_monetization_state()
    if not valid_keys:
        return (
            False,
            "Pro Pass keys are not configured for this workspace yet. Check App Secrets.",
        )

    if validate_license_key(entered_key, valid_keys):
        st.session_state["prepforge_is_pro"] = True
        st.session_state["prepforge_pro_key"] = entered_key.strip().upper()
        return True, "Pro Pass unlocked! Full 25-30Q mocks, Mistake Autopsy, and PDF export are active."

    return False, "Invalid Pro Pass key. Please double-check your key or complete checkout."


def deactivate_pro_pass() -> None:
    """Reset Pro Pass status back to Free Tier for the current session."""
    st.session_state["prepforge_is_pro"] = False
    st.session_state["prepforge_pro_key"] = ""


def allowed_question_counts(is_pro: bool) -> list[int]:
    """Return selectable mock test question counts for the active tier."""
    if is_pro:
        return list(PRO_QUESTION_COUNTS)
    return [FREE_QUESTION_COUNT]


def can_generate_kit(
    *,
    is_pro: bool,
    kits_generated: int,
    is_demo: bool,
    kit_signature: str = "",
) -> tuple[bool, str]:
    """Enforce Free Tier session cap while keeping Demo Samples unlimited."""
    if is_demo or is_pro:
        return True, ""

    existing_signatures = st.session_state.get("prepforge_generated_hashes", set())
    if kit_signature and kit_signature in existing_signatures:
        return True, ""

    if kits_generated >= FREE_SESSION_KIT_LIMIT:
        return (
            False,
            f"Free Tier includes {FREE_SESSION_KIT_LIMIT} custom Study Kit per session "
            "(plus unlimited Demo Samples). Unlock Pro Pass (Rs. 99) for unlimited custom Study Kits.",
        )

    return True, ""


def record_kit_generation(*, is_demo: bool, kit_signature: str) -> None:
    """Record a newly generated custom Study Kit toward the Free session quota."""
    init_monetization_state()
    if is_demo:
        return
    signatures = st.session_state.get("prepforge_generated_hashes", set())
    if kit_signature not in signatures:
        signatures = set(signatures)
        signatures.add(kit_signature)
        st.session_state["prepforge_generated_hashes"] = signatures
        st.session_state["prepforge_kits_generated"] = (
            int(st.session_state.get("prepforge_kits_generated", 0)) + 1
        )
