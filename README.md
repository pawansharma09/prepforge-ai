# PrepForge AI — Exam, Semester & Coding Mastery Engine

**PrepForge AI** is a modular, production-ready EdTech SaaS application built with **Python**, **Streamlit**, **Pydantic v2**, **Altair**, **`fpdf2`**, and the official **`google-genai` SDK**—engineered to run 100% on the **Google AI Studio Free Tier** (`gemini-2.5-flash` with automatic `gemini-2.5-flash-lite` fallback).

---

## Key Features (3-in-1 Mastery Engine)

| Track | Designed For | Core Deliverables |
| :--- | :--- | :--- |
| **Govt Exam Mode** | SSC, RRB, Banking, State PSC | Timed mock tests, configurable negative marking (`0`, `-0.25`, `-0.33`), subtopic accuracy breakdown, high-yield revision sheets & flashcards |
| **College Semester Mode** | B.Tech, B.Sc, University Exams | Unit-wise cheat sheets, predicted **5-mark & 10-mark university questions** with structured model answers, active-recall flip flashcards & self-check MCQs |
| **1st/2nd-Year Dev Mode** | DSA, OS, DBMS, OOPs, Lab Viva | CS/coding MCQs, interactive **Dry-Run & Bug-Hunting** challenges, lab/interview **Viva Q&A**, and a concrete **7-Day Mastery Plan** |

### Built-In Freemium Monetization (`Pro Pass — Rs. 99`)
- **Free Tier**: 10-question mock tests, 1 custom Study Kit per session, and **unlimited 1-click Instant Demo Samples**.
- **Pro Pass (`PRO_LICENSE_KEYS`)**: Unlocks **15 / 25 / 30-question full mocks**, unlimited custom Study Kits, targeted **AI Mistake Autopsy**, and printable mobile **Revision & Mistake Sheet PDF** exports.

---

## System Architecture

```mermaid
flowchart TD
    UI["Streamlit EdTech UI (app.py & ui/)"] -->|"1. Select Track & Upload PDF/DOCX/TXT"| PARSER["Local Parser & Budget Trimmer (core/parser.py)"]
    UI -->|"1-Click Demo"| DEMOKITS["Bundled Instant Demo Kits (core/demo_kits.py)"]
    PARSER -->|"SHA-256 Hash + Trimmed Text"| CACHE{"Streamlit @st.cache_data"}
    CACHE -->|"Cache Hit (0 calls)"| SCHEMA["Pydantic v2 StudyKit (core/schemas.py)"]
    CACHE -->|"Cache Miss"| GEMINI["Resilient GenAI Engine (core/llm_engine.py)"]
    GEMINI -->|"Primary"| FLASH["gemini-2.5-flash (Text JSON Schema)"]
    FLASH -->|"429 Rate Limit / Backoff"| LITE["gemini-2.5-flash-lite Fallback"]
    FLASH --> SCHEMA
    LITE --> SCHEMA
    SCHEMA --> QUIZ["Timed Mock Runner & Negative Marking (core/analytics.py)"]
    QUIZ -->|"Wrong Answers Only (Pro)"| AUTOPSY["Targeted Mistake Autopsy"]
    SCHEMA --> PDF["Mobile Revision Sheet PDF (core/exporter.py / fpdf2)"]
    AUTOPSY --> PDF
    GATE["License Gate & Session Quota (core/monetization.py)"] -->|"st.secrets PRO_LICENSE_KEYS"| UI
```

---

## Repository Layout

```text
prepforge-ai/
├── .streamlit/
│   ├── config.toml               # Dark-slate theme & 10 MB upload cap
│   └── secrets.toml.example      # Template for Streamlit Cloud Secrets
├── core/
│   ├── config.py                 # Secret resolution, free-tier models, limits
│   ├── schemas.py                # Strict Pydantic v2 structured output models
│   ├── parser.py                 # Local PDF/DOCX/TXT parser & 3 demo samples
│   ├── demo_kits.py              # Zero-cost pre-built demo Study Kits
│   ├── llm_engine.py             # google-genai pipeline, backoff, fallback & cache
│   ├── analytics.py              # Negative-marking grading & Mistake Autopsy
│   ├── exporter.py               # fpdf2 printable mobile Revision PDF builder
│   └── monetization.py           # Free vs INR 99 Pro Pass license gating
├── ui/
│   ├── styles.py                 # Dark-slate EdTech CSS & chrome cleanup
│   └── components.py             # Track cards, quiz timer, flip cards, Altair charts
├── app.py                        # Main Streamlit entrypoint
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Local Setup & Running

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure secrets locally** (optional — all 3 Instant Demo Samples work even without a key):
   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```
   Edit `.streamlit/secrets.toml` with your free key from [Google AI Studio](https://aistudio.google.com/apikey):
   ```toml
   GEMINI_API_KEY = "AIzaSy..."
   PRO_LICENSE_KEYS = "PREP-PRO-99-DEMO,PREP-PRO-VIP-2026"
   CHECKOUT_URL = "https://rzp.io/l/prepforge-pro-99"
   ```

3. **Launch the app**:
   ```bash
   streamlit run app.py
   ```

---

## Deploying to Streamlit Community Cloud

1. Push the `prepforge-ai/` repository to GitHub (`.gitignore` strictly excludes `.streamlit/secrets.toml` and `.env`).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select your repository, branch, and set **Main file path** to `app.py`.
4. Open **Advanced settings → Secrets** and paste:
   ```toml
   GEMINI_API_KEY = "your_google_ai_studio_key"
   PRO_LICENSE_KEYS = "KEY1,KEY2,KEY3"
   CHECKOUT_URL = "https://your-razorpay-or-gumroad-link"
   ```
5. Click **Deploy!** — PrepForge AI runs completely on the free tier with zero server maintenance.
