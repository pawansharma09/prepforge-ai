"""Modern dark-slate EdTech SaaS styling for PrepForge AI."""

from __future__ import annotations

import streamlit as st

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --pf-bg: #0B1120;
    --pf-surface: #111827;
    --pf-card: #162032;
    --pf-border: rgba(148, 163, 184, 0.16);
    --pf-primary: #3B82F6;
    --pf-indigo: #6366F1;
    --pf-emerald: #10B981;
    --pf-amber: #F59E0B;
    --pf-rose: #EF4444;
    --pf-text: #F8FAFC;
    --pf-muted: #94A3B8;
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background: radial-gradient(circle at 12% 8%, rgba(59, 130, 246, 0.12), transparent 34%),
                radial-gradient(circle at 88% 12%, rgba(99, 102, 241, 0.10), transparent 32%),
                #0B1120;
    color: #F8FAFC;
}

/* Hide default Streamlit menu, footer, and deploy button while preserving sidebar toggle */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
.stDeployButton { display: none !important; }
header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 3rem;
    max-width: 1180px;
}

/* Hero masthead */
.pf-hero {
    background: linear-gradient(135deg, rgba(22, 32, 50, 0.96), rgba(15, 23, 42, 0.96));
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 18px;
    padding: 1.45rem 1.7rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 18px 40px rgba(2, 6, 23, 0.45);
}

.pf-hero-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin-bottom: 0.45rem;
}

.pf-brand {
    font-size: 1.75rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    background: linear-gradient(90deg, #F8FAFC 0%, #93C5FD 60%, #A5B4FC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}

.pf-subtitle {
    color: #94A3B8;
    font-size: 0.96rem;
    line-height: 1.5;
    margin: 0;
}

.pf-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.28rem 0.78rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
}

.pf-pill-free {
    background: rgba(59, 130, 246, 0.14);
    color: #93C5FD;
    border: 1px solid rgba(59, 130, 246, 0.35);
}

.pf-pill-pro {
    background: linear-gradient(90deg, rgba(16, 185, 129, 0.22), rgba(59, 130, 246, 0.22));
    color: #6EE7B7;
    border: 1px solid rgba(16, 185, 129, 0.48);
}

/* 3-in-1 Track selector cards */
.pf-track-card {
    background: #111827;
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 14px;
    padding: 1rem 1.1rem;
    min-height: 124px;
    transition: all 0.2s ease;
}

.pf-track-card-active {
    background: linear-gradient(155deg, rgba(37, 99, 235, 0.20), rgba(17, 24, 39, 0.95));
    border: 1.5px solid #3B82F6;
    box-shadow: 0 0 0 1px rgba(59, 130, 246, 0.35), 0 12px 24px rgba(15, 23, 42, 0.45);
}

.pf-track-badge {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #60A5FA;
    margin-bottom: 0.25rem;
}

.pf-track-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 0.3rem;
}

.pf-track-desc {
    font-size: 0.83rem;
    color: #94A3B8;
    line-height: 1.45;
}

/* KPI Strip */
.pf-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 0.85rem;
    margin: 0.85rem 0 1.25rem 0;
}

.pf-kpi-card {
    background: #111827;
    border: 1px solid rgba(148, 163, 184, 0.16);
    border-radius: 12px;
    padding: 0.9rem 1rem;
}

.pf-kpi-label {
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94A3B8;
    margin-bottom: 0.25rem;
}

.pf-kpi-value {
    font-size: 1.45rem;
    font-weight: 800;
    color: #F8FAFC;
    line-height: 1.15;
}

.pf-kpi-sub {
    font-size: 0.76rem;
    color: #64748B;
    margin-top: 0.25rem;
}

/* Content Cards & Quiz Cards */
.pf-card {
    background: #111827;
    border: 1px solid rgba(148, 163, 184, 0.16);
    border-radius: 14px;
    padding: 1.1rem 1.25rem;
    margin-bottom: 0.85rem;
}

.pf-q-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
}

.pf-tag {
    display: inline-block;
    padding: 0.18rem 0.6rem;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 600;
    background: rgba(99, 102, 241, 0.16);
    color: #C7D2FE;
    border: 1px solid rgba(99, 102, 241, 0.35);
}

.pf-tag-green {
    background: rgba(16, 185, 129, 0.16);
    color: #6EE7B7;
    border-color: rgba(16, 185, 129, 0.4);
}

.pf-tag-red {
    background: rgba(239, 68, 68, 0.16);
    color: #FCA5A5;
    border-color: rgba(239, 68, 68, 0.4);
}

.pf-tag-amber {
    background: rgba(245, 158, 11, 0.16);
    color: #FCD34D;
    border-color: rgba(245, 158, 11, 0.4);
}

/* Flashcard Flip Stage */
.pf-flashcard {
    background: linear-gradient(145deg, #162032, #0F172A);
    border: 1.5px solid rgba(99, 102, 241, 0.42);
    border-radius: 16px;
    padding: 2rem 1.75rem;
    min-height: 215px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-shadow: 0 16px 32px rgba(2, 6, 23, 0.45);
    margin: 0.75rem 0;
}

.pf-flashcard-back {
    background: linear-gradient(145deg, rgba(16, 185, 129, 0.12), #0F172A);
    border-color: rgba(16, 185, 129, 0.45);
}

.pf-flash-side {
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #93C5FD;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

.pf-flash-main {
    font-size: 1.18rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.5;
}

.pf-flash-cue {
    margin-top: 0.9rem;
    padding: 0.55rem 0.85rem;
    border-radius: 10px;
    background: rgba(245, 158, 11, 0.12);
    border: 1px solid rgba(245, 158, 11, 0.30);
    color: #FDE68A;
    font-size: 0.86rem;
}

/* Setup & Pro Paywall Banners */
.pf-setup-banner {
    background: rgba(245, 158, 11, 0.10);
    border: 1px solid rgba(245, 158, 11, 0.38);
    border-radius: 12px;
    padding: 0.95rem 1.15rem;
    margin-bottom: 1rem;
    color: #FEF3C7;
    font-size: 0.9rem;
    line-height: 1.48;
}

.pf-pro-lock-box {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.92), rgba(15, 23, 42, 0.95));
    border: 1px dashed rgba(99, 102, 241, 0.55);
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    margin: 0.75rem 0;
}

/* Timer bar */
.pf-timer-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #162032;
    border: 1px solid rgba(59, 130, 246, 0.32);
    border-radius: 12px;
    padding: 0.65rem 1rem;
    margin-bottom: 0.85rem;
}

.pf-timer-clock {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem;
    font-weight: 700;
    color: #93C5FD;
}

/* Tabs polish */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.45rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px 10px 0 0;
    padding: 0.55rem 0.95rem;
    font-weight: 600;
    color: #94A3B8;
}

.stTabs [aria-selected="true"] {
    color: #F8FAFC !important;
    background: rgba(59, 130, 246, 0.14);
}
</style>
"""


def inject_styles() -> None:
    """Apply custom dark-slate EdTech CSS to the Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
