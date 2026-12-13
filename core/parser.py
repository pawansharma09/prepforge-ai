"""Local document text extraction, budget trimming, and bundled instant-demo samples."""

from __future__ import annotations

import hashlib
import io
import re
from dataclasses import dataclass
from typing import Any

from docx import Document
from pypdf import PdfReader

from core.config import (
    MAX_INPUT_CHARS,
    MIN_INPUT_CHARS,
    TRACK_COLLEGE,
    TRACK_DEV,
    TRACK_GOVT,
)


@dataclass(frozen=True)
class ParsedDocument:
    """Normalized study source text ready for deterministic caching and generation."""

    text: str
    source_name: str
    source_type: str
    original_chars: int
    final_chars: int
    was_trimmed: bool
    content_hash: str
    demo_id: str | None = None


@dataclass(frozen=True)
class DemoSampleSpec:
    """Metadata and study source text for a 1-click bundled demo sample."""

    demo_id: str
    track: str
    title: str
    badge: str
    description: str
    content: str


DEMO_SAMPLES: dict[str, DemoSampleSpec] = {
    "govt_polity_quant": DemoSampleSpec(
        demo_id="govt_polity_quant",
        track=TRACK_GOVT,
        title="SSC / PSC: Indian Polity & Quant High-Yield Pack",
        badge="Govt Exam Demo",
        description="Articles 12-35, Constitutional Writs, Money Bill & Amendments + Ratio, Profit/Loss & Time-Work shortcuts.",
        content="""GOVT EXAM HIGH-YIELD NOTES: INDIAN POLITY & QUANTITATIVE APTITUDE

PART A: INDIAN POLITY (SSC CGL / RRB NTPC / STATE PSC)
1. Fundamental Rights (Part III, Articles 12 to 35):
- Article 14: Equality before law and equal protection of laws.
- Article 17: Abolition of Untouchability and prohibition of its practice in any form.
- Article 19: Six freedoms of speech, assembly, association, movement, residence, and profession.
- Article 21: Protection of life and personal liberty (expanded via judicial interpretation).
- Article 21A: Right to free and compulsory elementary education (6-14 years), added by 86th Amendment Act 2002.
- Article 32: Right to Constitutional Remedies (called the Heart and Soul of the Constitution by Dr. B.R. Ambedkar). Five Writs: Habeas Corpus (produce body), Mandamus (command public duty), Prohibition (stop lower court), Certiorari (quash order/transfer), Quo Warranto (challenge authority of office).

2. Parliament & Key Amendments:
- Article 110 defines Money Bill. The Speaker of the Lok Sabha has final authority to certify a bill as a Money Bill. Rajya Sabha cannot amend or reject a Money Bill and must return it within 14 days.
- 42nd Amendment (1976): Added words Socialist, Secular, Integrity to Preamble; inserted Fundamental Duties (Part IVA, Article 51A) on recommendation of Swaran Singh Committee.
- 44th Amendment (1978): Removed Right to Property from Fundamental Rights and placed it as a Legal Right under Article 300A.
- 61st Amendment (1988): Reduced voting age for Lok Sabha and Assembly elections from 21 years to 18 years.
- 73rd & 74th Amendments (1992): Constitutional status to Panchayati Raj (11th Schedule) and Municipalities (12th Schedule).

PART B: QUANTITATIVE APTITUDE FORMULAS & TRAPS
1. Successive Percentage Change:
- Two successive percentage changes of +x% and +y% give net change = x + y + (xy)/100 %.
- For +x% followed by -x%, there is always a net decrease of (x^2 / 100)%.
2. Markup, Discount & Profit:
- If markup is M% above Cost Price and discount is D% on Marked Price, Net Profit% = M - D - (M*D)/100.
- Discount is always calculated on Marked Price (MP), whereas Profit/Loss% is calculated on Cost Price (CP).
3. Ratio Combining:
- Given A:B and B:C, equalize the common term B using LCM to find A:B:C directly.
4. Time & Work (LCM Efficiency Method):
- Total Work = LCM of individual days. Efficiency = Total Work / Days. Combined Days = Total Work / Sum of Efficiencies.
5. Average Speed for Equal Distances:
- When two equal distances are covered at speeds u and v, Average Speed = 2uv / (u + v) (Harmonic Mean, NOT arithmetic mean).""",
    ),
    "college_os_dbms": DemoSampleSpec(
        demo_id="college_os_dbms",
        track=TRACK_COLLEGE,
        title="B.Tech Sem IV: Operating Systems & DBMS Syllabus",
        badge="Semester Demo",
        description="CPU Scheduling, Deadlocks & Banker's Algo, Virtual Memory + Normalization (1NF-BCNF), ACID & 2PL.",
        content="""UNIVERSITY SEMESTER IV SYLLABUS & LECTURE NOTES: OPERATING SYSTEMS & DBMS

UNIT 1: CPU SCHEDULING & PROCESS SYNCHRONIZATION
- Process states: New, Ready, Running, Waiting/Blocked, Terminated. PCB stores PID, program counter, registers, memory limits.
- Scheduling algorithms: FCFS (convoy effect), Shortest Job First / SJF (provably minimum average waiting time for non-preemptive set, risk of starvation), Round Robin (time quantum balancing response time vs context-switch overhead), Priority Scheduling (aging prevents starvation).
- Critical Section Problem: Requires Mutual Exclusion, Progress, and Bounded Waiting.
- Semaphores: Counting semaphore for resource pools; Binary semaphore (mutex) initialized to 1 for mutual exclusion.

UNIT 2: DEADLOCKS & MEMORY MANAGEMENT
- Four Necessary Coffman Conditions for Deadlock: (1) Mutual Exclusion, (2) Hold and Wait, (3) No Preemption, (4) Circular Wait.
- Handling strategies: Deadlock Prevention (break one Coffman condition), Deadlock Avoidance (Banker's Algorithm checks Safe State before allocation), Deadlock Detection & Recovery.
- Virtual Memory: Demand paging loads pages on page fault. Thrashing occurs when working-set exceeds physical frames and CPU spends more time paging than executing.
- Page Replacement: Optimal (theoretical baseline), LRU (good locality), FIFO (suffers from Belady's anomaly where increasing frames increases page faults).

UNIT 3: DBMS NORMALIZATION & FUNCTIONAL DEPENDENCIES
- Anomaly types in unnormalized tables: Insertion, Update, and Deletion anomalies.
- 1NF: Atomic attribute values, no repeating groups.
- 2NF: In 1NF and no partial dependency (non-prime attribute depending on part of a composite candidate key).
- 3NF: In 2NF and no transitive dependency of non-prime attributes on candidate keys (for X -> Y, either X is superkey or Y is prime attribute).
- BCNF (Boyce-Codd Normal Form): Stronger than 3NF; for every non-trivial dependency X -> Y, X MUST be a superkey.

UNIT 4: TRANSACTIONS, ACID & CONCURRENCY CONTROL
- ACID properties: Atomicity (all-or-nothing, managed by recovery manager), Consistency (valid state transitions), Isolation (concurrent execution appears serial), Durability (committed updates survive crashes via WAL logs).
- Concurrency issues: Dirty Read, Non-Repeatable Read, Phantom Read.
- Two-Phase Locking (2PL): Growing phase (acquire locks only) and Shrinking phase (release locks only). Guarantees conflict serializability. Strict 2PL holds exclusive locks until commit to avoid cascading aborts.
- Keys: Primary Key (unique + NOT NULL), UNIQUE constraint (unique, allows NULL), Foreign Key (referential integrity).""",
    ),
    "dev_dsa_arrays": DemoSampleSpec(
        demo_id="dev_dsa_arrays",
        track=TRACK_DEV,
        title="CS Core & DSA: Arrays, Sliding Window & Recursion",
        badge="Dev Mode Demo",
        description="Two Pointers, Prefix Sum + HashMap, Kadane edge cases, Recursion/Backtracking & Big-O traps.",
        content="""1ST/2ND-YEAR CODING & DSA MASTERY NOTES: ARRAYS, PATTERNS & RECURSION

1. TWO POINTERS & ARRAY ROTATION
- Sorted array pair-sum / deduplication / palindrome checks use opposite-end or slow-fast pointers in O(N) time and O(1) auxiliary space.
- Binary Search Overflow Trap: Always compute mid = low + (high - low) // 2 instead of (low + high) // 2 to avoid 32-bit signed integer overflow in C++/Java.
- Array Reversal Rotation Trick: Rotate array left by k positions (k = k % n) in O(N) time, O(1) space by reversing [0..k-1], [k..n-1], then [0..n-1].

2. SLIDING WINDOW VS PREFIX SUM + HASHMAP
- Sliding Window works in O(N) when window condition is monotonic (e.g. subarray sum <= K with strictly non-negative integers).
- TRAP: Standard shrinking Sliding Window FAILS when negative numbers exist because removing left elements can increase the sum.
- Solution with negatives: Prefix Sum + HashMap storing earliest index of each prefix sum gives O(N) time and O(N) space for exact sum K.

3. KADANE'S ALGORITHM (MAXIMUM SUBARRAY SUM)
- Naive Kadane resetting curr_sum = 0 fails when ALL elements are negative (returns 0 instead of largest negative value).
- Correct non-empty formulation: curr_sum = max(arr[i], curr_sum + arr[i]); best = max(best, curr_sum).

4. RECURSION, BACKTRACKING & COMPLEXITY ANALYSIS
- Every recursive routine requires a deterministic base case and strict progress toward it.
- Subset / Power-set generation over N elements explores a binary include/exclude decision tree producing 2^N subsets (O(N * 2^N) when copying subsets).
- Backtracking template: choose -> recurse -> un-choose (undo mutation / unmark visited). Forgetting state cleanup or visited tracking in cyclic graphs causes StackOverflow / RecursionError.
- Merge Sort: Recurrence T(N) = 2T(N/2) + O(N) -> O(N log N) time across best/average/worst cases, and O(N) auxiliary space for merging (plus O(log N) recursion stack).
- Naive Recursive Fibonacci: T(N) = T(N-1) + T(N-2) + O(1) -> exponential O(2^N) time due to overlapping subproblems; memoization / DP cuts it to O(N).""",
    ),
}


def compute_content_hash(text: str) -> str:
    """Return deterministic SHA-256 hash of normalized source text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalize_and_budget_text(
    raw_text: str,
    max_chars: int = MAX_INPUT_CHARS,
) -> tuple[str, int, bool]:
    """Clean whitespace and trim safely to stay within free-tier reading budgets."""
    cleaned_lines = [line.rstrip() for line in raw_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    normalized = "\n".join(cleaned_lines)
    normalized = re.sub(r"\n{3,}", "\n\n", normalized).strip()
    original_chars = len(normalized)

    if original_chars <= max_chars:
        return normalized, original_chars, False

    marker = "\n\n[... Middle section condensed to fit quick-study length limit ...]\n\n"
    usable_budget = max_chars - len(marker)
    head_budget = int(usable_budget * 0.65)
    tail_budget = usable_budget - head_budget

    head_slice = normalized[:head_budget]
    head_break = head_slice.rfind("\n")
    if head_break > int(head_budget * 0.7):
        head_slice = head_slice[:head_break]

    tail_slice = normalized[-tail_budget:]
    tail_break = tail_slice.find("\n")
    if 0 <= tail_break < int(tail_budget * 0.3):
        tail_slice = tail_slice[tail_break + 1 :]

    trimmed = f"{head_slice.strip()}{marker}{tail_slice.strip()}"
    return trimmed, original_chars, True


def extract_text_from_pdf(raw_bytes: bytes) -> str:
    """Extract clean text from a PDF file locally using pypdf."""
    try:
        reader = PdfReader(io.BytesIO(raw_bytes))
    except Exception as exc:
        raise ValueError("Unable to read this PDF file. Please verify it is a valid PDF.") from exc

    if reader.is_encrypted:
        try:
            reader.decrypt("")
        except Exception as exc:
            raise ValueError(
                "This PDF is password-protected. Please upload an unlocked PDF or paste your notes."
            ) from exc

    pages: list[str] = []
    for idx, page in enumerate(reader.pages, start=1):
        try:
            page_text = (page.extract_text() or "").strip()
        except Exception:
            page_text = ""
        if page_text:
            pages.append(f"--- Page {idx} ---\n{page_text}")

    return "\n\n".join(pages)


def extract_text_from_docx(raw_bytes: bytes) -> str:
    """Extract paragraph and table text cleanly from a DOCX document."""
    try:
        doc = Document(io.BytesIO(raw_bytes))
    except Exception as exc:
        raise ValueError("Unable to open this Word document (.docx). Please check the file.") from exc

    blocks: list[str] = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            blocks.append(text)

    for table in doc.tables:
        for row in table.rows:
            cells = [cell.text.strip().replace("\n", " ") for cell in row.cells]
            row_line = " | ".join(c for c in cells if c)
            if row_line:
                blocks.append(row_line)

    return "\n".join(blocks)


def extract_text_from_plain(raw_bytes: bytes) -> str:
    """Decode plain text, markdown, or source code files cleanly."""
    for encoding in ("utf-8-sig", "utf-8", "utf-16", "cp1252", "latin-1"):
        try:
            return raw_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw_bytes.decode("utf-8", errors="ignore")


def parse_uploaded_file(uploaded_file: Any) -> ParsedDocument:
    """Extract and budget-normalize text from a Streamlit UploadedFile."""
    filename = getattr(uploaded_file, "name", "uploaded_notes.txt")
    lower_name = filename.lower()
    raw_bytes = uploaded_file.getvalue()

    if not raw_bytes:
        raise ValueError("The uploaded file is empty.")

    if lower_name.endswith(".pdf"):
        raw_text = extract_text_from_pdf(raw_bytes)
        source_type = "PDF Document"
    elif lower_name.endswith(".docx"):
        raw_text = extract_text_from_docx(raw_bytes)
        source_type = "Word Document"
    elif lower_name.endswith((".txt", ".md", ".py", ".java", ".cpp", ".c", ".js", ".ts", ".sql")):
        raw_text = extract_text_from_plain(raw_bytes)
        source_type = "Text / Code File"
    else:
        raise ValueError("Unsupported file format. Please upload a PDF, DOCX, or TXT/code file.")

    normalized, original_chars, was_trimmed = normalize_and_budget_text(raw_text)
    if len(normalized) < MIN_INPUT_CHARS:
        raise ValueError(
            "Too little readable text was found in this file (scanned image PDFs cannot be read directly). "
            "Please upload a text-based PDF/DOCX or paste your topic below."
        )

    return ParsedDocument(
        text=normalized,
        source_name=filename,
        source_type=source_type,
        original_chars=original_chars,
        final_chars=len(normalized),
        was_trimmed=was_trimmed,
        content_hash=compute_content_hash(normalized),
        demo_id=None,
    )


def parse_pasted_text(raw_text: str, source_name: str = "Pasted Topic / Notes") -> ParsedDocument:
    """Normalize and validate pasted study notes, syllabus, or code snippets."""
    normalized, original_chars, was_trimmed = normalize_and_budget_text(raw_text or "")
    if len(normalized) < MIN_INPUT_CHARS:
        raise ValueError(
            f"Please enter at least {MIN_INPUT_CHARS} characters of notes, syllabus topics, or code."
        )

    return ParsedDocument(
        text=normalized,
        source_name=source_name,
        source_type="Pasted Notes",
        original_chars=original_chars,
        final_chars=len(normalized),
        was_trimmed=was_trimmed,
        content_hash=compute_content_hash(normalized),
        demo_id=None,
    )


def get_demo_sample(demo_id: str) -> ParsedDocument:
    """Return a pre-bundled instant demo sample as a ParsedDocument."""
    if demo_id not in DEMO_SAMPLES:
        raise KeyError(f"Unknown demo sample: {demo_id}")
    spec = DEMO_SAMPLES[demo_id]
    normalized, original_chars, was_trimmed = normalize_and_budget_text(spec.content)
    return ParsedDocument(
        text=normalized,
        source_name=spec.title,
        source_type="Instant Demo Sample",
        original_chars=original_chars,
        final_chars=len(normalized),
        was_trimmed=was_trimmed,
        content_hash=compute_content_hash(normalized),
        demo_id=spec.demo_id,
    )
