"""Pre-built instant demo Study Kits for zero-cost 1-click visitor testing."""

from __future__ import annotations

from core.config import (
    DIFFICULTY_OPTIONS,
    FREE_QUESTION_COUNT,
    TRACK_COLLEGE,
    TRACK_DEV,
    TRACK_GOVT,
)
from core.schemas import (
    CheatSheetUnit,
    DayPlanItem,
    DryRunChallenge,
    Flashcard,
    MCQItem,
    MistakeAutopsy,
    MistakeFix,
    MockTest,
    StudyKit,
    SubjectiveQuestion,
    VivaQA,
)


def _govt_demo_kit() -> StudyKit:
    questions = [
        MCQItem(
            question_number=1,
            subtopic="Fundamental Rights",
            difficulty="Easy",
            question="Which Article of the Indian Constitution explicitly abolishes untouchability and forbids its practice in any form?",
            options=["Article 15", "Article 17", "Article 21", "Article 24"],
            correct_index=1,
            explanation="Article 17 abolishes untouchability under Right to Equality; Article 15 prohibits discrimination and Article 24 bars child labour in hazardous jobs.",
        ),
        MCQItem(
            question_number=2,
            subtopic="Constitutional Writs",
            difficulty="Medium",
            question="Which writ is issued by a higher court to command a public official to perform a mandatory public duty they have refused to execute?",
            options=["Habeas Corpus", "Mandamus", "Quo Warranto", "Certiorari"],
            correct_index=1,
            explanation="Mandamus literally means 'we command' and enforces performance of public duties; Quo Warranto challenges illegal holding of public office.",
        ),
        MCQItem(
            question_number=3,
            subtopic="Parliament & Money Bill",
            difficulty="Easy",
            question="Under Article 110, who has the final authority to certify whether a Bill is a Money Bill?",
            options=[
                "President of India",
                "Union Finance Minister",
                "Speaker of the Lok Sabha",
                "Chairman of the Rajya Sabha",
            ],
            correct_index=2,
            explanation="The Speaker of the Lok Sabha certifies a Money Bill, and that decision cannot be questioned in any court or House.",
        ),
        MCQItem(
            question_number=4,
            subtopic="Constitutional Amendments",
            difficulty="Medium",
            question="Which Constitutional Amendment reduced the voting age for Lok Sabha and State Assembly elections from 21 years to 18 years?",
            options=[
                "42nd Amendment Act",
                "44th Amendment Act",
                "61st Amendment Act",
                "86th Amendment Act",
            ],
            correct_index=2,
            explanation="The 61st Amendment Act (1988) lowered the voting age to 18; the 86th Amendment inserted Article 21A (Right to Elementary Education).",
        ),
        MCQItem(
            question_number=5,
            subtopic="Constitutional Amendments",
            difficulty="Medium",
            question="The 44th Amendment Act (1978) removed the Right to Property from Fundamental Rights and placed it under which Article?",
            options=["Article 265", "Article 300A", "Article 323A", "Article 356"],
            correct_index=1,
            explanation="Right to Property became a Legal/Constitutional Right under Article 300A in Part XII via the 44th Amendment.",
        ),
        MCQItem(
            question_number=6,
            subtopic="Percentage Traps",
            difficulty="Easy",
            question="A candidate's salary is first increased by 20% and then decreased by 20%. What is the net percentage change in salary?",
            options=["No change (0%)", "2% decrease", "4% decrease", "4% increase"],
            correct_index=2,
            explanation="Successive +x% and -x% changes always result in a net loss of (x^2 / 100)% = (400 / 100)% = 4% decrease.",
        ),
        MCQItem(
            question_number=7,
            subtopic="Profit & Discount",
            difficulty="Medium",
            question="A trader marks goods 40% above cost price and allows a 25% discount on the marked price. What is the net profit percentage?",
            options=["5% profit", "10% profit", "15% profit", "12.5% profit"],
            correct_index=0,
            explanation="Let CP = 100 -> MP = 140 -> SP = 140 * 0.75 = 105. Net profit = 5% (or formula: 40 - 25 - (40*25)/100 = 5%).",
        ),
        MCQItem(
            question_number=8,
            subtopic="Time & Work",
            difficulty="Easy",
            question="A can complete a project in 12 days and B can complete the same project in 18 days. Working together, in how many days will they finish it?",
            options=["6.5 days", "7.2 days", "8.0 days", "15.0 days"],
            correct_index=1,
            explanation="Using LCM(12, 18) = 36 units: A does 3/day and B does 2/day, so combined rate = 5 units/day -> 36/5 = 7.2 days.",
        ),
        MCQItem(
            question_number=9,
            subtopic="Ratio & Proportion",
            difficulty="Easy",
            question="If A : B = 2 : 3 and B : C = 4 : 5, what is the combined ratio A : B : C?",
            options=["6 : 12 : 15", "8 : 12 : 15", "8 : 10 : 15", "2 : 7 : 5"],
            correct_index=1,
            explanation="Equalize B using LCM(3, 4) = 12: multiply A:B by 4 -> 8:12, and B:C by 3 -> 12:15, giving 8 : 12 : 15.",
        ),
        MCQItem(
            question_number=10,
            subtopic="Speed & Distance",
            difficulty="Hard",
            question="A train travels from Station P to Q at 40 km/h and returns from Q to P along the same route at 60 km/h. What is its average speed for the round trip?",
            options=["50 km/h", "48 km/h", "52 km/h", "46 km/h"],
            correct_index=1,
            explanation="For equal distances, average speed is the harmonic mean 2uv/(u+v) = (2*40*60)/(40+60) = 4800/100 = 48 km/h — never average speeds directly as 50!",
        ),
    ]
    return StudyKit(
        track=TRACK_GOVT,
        kit_title="SSC / Banking / PSC: Polity & Quant High-Yield Mock",
        overview="Exam-pattern practice set blending high-frequency Constitutional Polity articles and Amendments with classic Quant negative-marking traps.",
        unit_cheat_sheets=[
            CheatSheetUnit(
                unit_title="Fundamental Rights & Writs (Articles 12-35)",
                summary="Article 32 empowers citizens to move the Supreme Court directly via five writs when Fundamental Rights are infringed.",
                high_yield_points=[
                    "Art 14: Equality before law | Art 17: Abolition of Untouchability | Art 21A: Free elementary education (86th Amend).",
                    "Habeas Corpus: Release unlawfully detained person | Mandamus: Command public officer to act.",
                    "Prohibition stops an ongoing lower court excess; Certiorari quashes an already passed order.",
                    "Quo Warranto verifies whether a public office holder has legal authority to hold the post.",
                ],
                common_traps=[
                    "Confusing Prohibition (preventive, during proceedings) with Certiorari (curative + preventive, after order).",
                    "Assuming Rajya Sabha can amend a Money Bill — it can only suggest non-binding recommendations within 14 days.",
                ],
            ),
            CheatSheetUnit(
                unit_title="Quant Speed Formulas & Negative-Marking Traps",
                summary="High-speed shortcuts eliminate arithmetic errors under 60-second-per-question exam pressure.",
                high_yield_points=[
                    "Successive +x% and -x% always yields a net decrease of (x^2 / 100)%.",
                    "Markup M% & Discount D%: Net Profit% = M - D - (M*D)/100.",
                    "Time & Work: Assume Total Work = LCM of days to avoid fraction arithmetic.",
                    "Equal-distance average speed = 2uv / (u + v) km/h.",
                ],
                common_traps=[
                    "Taking arithmetic mean (u+v)/2 for round-trip average speed when distances are equal.",
                    "Calculating discount on Cost Price instead of Marked Price.",
                ],
            ),
        ],
        mock_test=MockTest(
            title="Polity & Quant Rapid Mastery Mock (10 Qs)",
            recommended_minutes=10,
            subtopics=[
                "Fundamental Rights",
                "Constitutional Writs",
                "Parliament & Money Bill",
                "Constitutional Amendments",
                "Percentage Traps",
                "Profit & Discount",
                "Time & Work",
                "Ratio & Proportion",
                "Speed & Distance",
            ],
            questions=questions,
        ),
        flashcards=[
            Flashcard(
                subtopic="Constitutional Writs",
                front="Which writ literally means 'by what authority' and challenges usurpation of public office?",
                back="Quo Warranto",
                memory_cue="Quo = Questioning the seat/office authority",
            ),
            Flashcard(
                subtopic="Constitutional Amendments",
                front="Which Amendment is nicknamed the 'Mini Constitution' and added Socialist, Secular, Integrity?",
                back="42nd Constitutional Amendment Act, 1976",
                memory_cue="42nd (1976) added Duties (51A) + 3 Preamble words",
            ),
            Flashcard(
                subtopic="Parliament & Money Bill",
                front="Maximum days Rajya Sabha can hold a Money Bill (Article 110)?",
                back="14 days — after 14 days it is deemed passed by both Houses.",
                memory_cue="110 = 14 days max delay",
            ),
            Flashcard(
                subtopic="Speed & Distance",
                front="Average speed formula when traveling equal distances at u km/h and v km/h?",
                back="2uv / (u + v)",
                memory_cue="Harmonic mean whenever distance is constant",
            ),
            Flashcard(
                subtopic="Profit & Discount",
                front="Direct formula for profit% with Markup M% and Discount D%?",
                back="M - D - (M * D) / 100",
                memory_cue="Same as successive change with +M and -D",
            ),
            Flashcard(
                subtopic="Fundamental Rights",
                front="Which Fundamental Right cannot be suspended even during a National Emergency (Art 359)?",
                back="Articles 20 and 21 (Protection in respect of conviction & Life and Personal Liberty)",
                memory_cue="44th Amendment protected 20 & 21 permanently",
            ),
        ],
    )


def _college_demo_kit() -> StudyKit:
    questions = [
        MCQItem(
            question_number=1,
            subtopic="Deadlocks",
            difficulty="Easy",
            question="Which of the following is NOT one of the four Coffman necessary conditions for a deadlock to occur?",
            options=["Mutual Exclusion", "Hold and Wait", "Preemption", "Circular Wait"],
            correct_index=2,
            explanation="The third Coffman condition is 'No Preemption' (resources cannot be forcibly taken away), not Preemption.",
        ),
        MCQItem(
            question_number=2,
            subtopic="CPU Scheduling",
            difficulty="Easy",
            question="Which scheduling algorithm is provably optimal in minimizing average waiting time for a static batch of non-preemptive processes?",
            options=["First-Come First-Served", "Shortest Job First", "Round Robin", "Priority Scheduling"],
            correct_index=1,
            explanation="SJF minimizes average waiting time by clearing shorter jobs first, though it requires burst-time estimation and risks starvation.",
        ),
        MCQItem(
            question_number=3,
            subtopic="Virtual Memory",
            difficulty="Medium",
            question="Belady's Anomaly—where allocating more physical memory frames causes MORE page faults—can happen under which policy?",
            options=["Optimal Replacement", "Least Recently Used (LRU)", "First-In First-Out (FIFO)", "Clock / Second-Chance Stack"],
            correct_index=2,
            explanation="FIFO does not satisfy the stack property, so adding frames can paradoxically raise page faults; LRU and Optimal are stack algorithms.",
        ),
        MCQItem(
            question_number=4,
            subtopic="Process Synchronization",
            difficulty="Easy",
            question="A binary semaphore initialized to 1 is primarily used to guarantee which critical-section requirement?",
            options=["Deadlock Freedom", "Mutual Exclusion", "Throughput Maximization", "Context Switch Elimination"],
            correct_index=1,
            explanation="Wait() decrements 1 to 0 on entry and Signal() restores 1 on exit, allowing at most one process in the critical section at a time.",
        ),
        MCQItem(
            question_number=5,
            subtopic="Virtual Memory",
            difficulty="Medium",
            question="What best describes 'Thrashing' in an operating system?",
            options=[
                "CPU remains idle because all jobs are I/O-bound",
                "System spends more time swapping pages between disk and RAM than executing instructions",
                "Kernel deadlocks while updating the process control block",
                "Disk fragmentation causes slow sequential reads",
            ],
            correct_index=1,
            explanation="When active working sets exceed available RAM frames, processes constantly page-fault and CPU utilization collapses.",
        ),
        MCQItem(
            question_number=6,
            subtopic="DBMS Normalization",
            difficulty="Medium",
            question="A table is already in 2NF and has no transitive dependency of a non-prime attribute on any candidate key. Which normal form does it satisfy?",
            options=["1NF only", "3NF", "BCNF automatically", "4NF"],
            correct_index=1,
            explanation="Removing transitive dependencies of non-prime attributes from a 2NF schema achieves 3NF; BCNF further requires every determinant to be a superkey.",
        ),
        MCQItem(
            question_number=7,
            subtopic="DBMS Normalization",
            difficulty="Hard",
            question="For every non-trivial functional dependency X -> Y in a relation, which condition must hold for the relation to be in BCNF?",
            options=[
                "Y must be a prime attribute",
                "X must be a superkey",
                "X and Y must be atomic",
                "Y must not depend on a composite key",
            ],
            correct_index=1,
            explanation="BCNF forbids dependencies where a non-superkey determines a prime attribute (which 3NF permits).",
        ),
        MCQItem(
            question_number=8,
            subtopic="ACID & Transactions",
            difficulty="Easy",
            question="Which ACID property ensures that either all operations of a database transaction complete successfully or none take effect?",
            options=["Consistency", "Isolation", "Atomicity", "Durability"],
            correct_index=2,
            explanation="Atomicity guarantees the all-or-nothing execution rule, typically enforced via undo/redo write-ahead logging.",
        ),
        MCQItem(
            question_number=9,
            subtopic="Concurrency Control",
            difficulty="Medium",
            question="Which locking protocol requires a transaction to acquire all locks in a growing phase before releasing any lock in a shrinking phase?",
            options=[
                "Timestamp Ordering",
                "Two-Phase Locking (2PL)",
                "Optimistic Validation",
                "Read Uncommitted",
            ],
            correct_index=1,
            explanation="Two-Phase Locking (2PL) guarantees conflict serializability by separating lock acquisition (growing) from lock release (shrinking).",
        ),
        MCQItem(
            question_number=10,
            subtopic="Keys & Integrity",
            difficulty="Easy",
            question="How does a UNIQUE constraint differ from a PRIMARY KEY constraint in standard SQL?",
            options=[
                "UNIQUE allows duplicate non-null values",
                "PRIMARY KEY allows multiple NULLs while UNIQUE forbids NULL",
                "UNIQUE typically permits NULL values whereas PRIMARY KEY forbids NULL",
                "PRIMARY KEY cannot be referenced by a Foreign Key",
            ],
            correct_index=2,
            explanation="A table can have only one PRIMARY KEY (unique + NOT NULL), while it may have multiple UNIQUE columns that permit NULL.",
        ),
    ]
    return StudyKit(
        track=TRACK_COLLEGE,
        kit_title="Sem IV Exam Kit: Operating Systems & DBMS Core",
        overview="Unit-wise university cheat sheets, predicted 5-mark and 10-mark structured answers, active-recall flashcards, and self-check MCQs.",
        unit_cheat_sheets=[
            CheatSheetUnit(
                unit_title="Unit 1 & 2: OS Scheduling, Deadlocks & Virtual Memory",
                summary="Covers how the OS multiplexes CPU time safely, prevents circular resource lockups, and maps virtual pages into physical RAM frames.",
                high_yield_points=[
                    "Critical Section Solution must satisfy: Mutual Exclusion, Progress, and Bounded Waiting.",
                    "4 Coffman Deadlock Conditions: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait.",
                    "Banker's Algorithm checks whether granting a request leaves at least one Safe Execution Sequence.",
                    "FIFO page replacement suffers Belady's Anomaly; LRU uses recency and avoids it.",
                ],
                common_traps=[
                    "Writing 'Preemption' instead of 'No Preemption' when listing the 4 deadlock conditions.",
                    "Confusing Deadlock Prevention (structurally disabling a condition) with Avoidance (runtime safe-state check).",
                ],
            ),
            CheatSheetUnit(
                unit_title="Unit 3 & 4: DBMS Normalization, ACID & Two-Phase Locking",
                summary="Eliminates update anomalies through progressive normal forms while preserving serializable, crash-safe transactions.",
                high_yield_points=[
                    "1NF = Atomic values | 2NF = No Partial Dependency | 3NF = No Transitive Dependency | BCNF = Determinant is Superkey.",
                    "ACID: Atomicity (rollback), Consistency (constraints), Isolation (concurrency), Durability (WAL recovery).",
                    "Strict 2PL holds exclusive (X) locks until commit/abort, preventing cascading rollbacks.",
                ],
                common_traps=[
                    "Assuming every 3NF relation is automatically in BCNF (fails when overlapping candidate keys exist).",
                    "Thinking 2PL prevents deadlocks — 2PL ensures serializability, not deadlock freedom!",
                ],
            ),
        ],
        mock_test=MockTest(
            title="OS & DBMS Semester Readiness Check (10 Qs)",
            recommended_minutes=12,
            subtopics=[
                "Deadlocks",
                "CPU Scheduling",
                "Virtual Memory",
                "Process Synchronization",
                "DBMS Normalization",
                "ACID & Transactions",
                "Concurrency Control",
                "Keys & Integrity",
            ],
            questions=questions,
        ),
        flashcards=[
            Flashcard(
                subtopic="Deadlocks",
                front="List all four Coffman necessary conditions for a deadlock.",
                back="1. Mutual Exclusion  2. Hold and Wait  3. No Preemption  4. Circular Wait",
                memory_cue="M-H-N-C: Must Hold No Cycle",
            ),
            Flashcard(
                subtopic="DBMS Normalization",
                front="What exact dependency separates 2NF from 3NF, and 3NF from BCNF?",
                back="2NF->3NF removes transitive dependency of non-prime attributes. 3NF->BCNF ensures every determinant X in X->Y is a superkey.",
                memory_cue="1NF Atomic -> 2NF No Partial -> 3NF No Transitive -> BCNF Superkey LHS",
            ),
            Flashcard(
                subtopic="Virtual Memory",
                front="What is Belady's Anomaly and which algorithm suffers from it?",
                back="Increasing allocated memory frames increases page faults; happens in FIFO.",
                memory_cue="FIFO fails stack property -> Belady's bug",
            ),
            Flashcard(
                subtopic="Concurrency Control",
                front="Why is Strict 2PL preferred over Basic 2PL in commercial databases?",
                back="Strict 2PL holds all exclusive locks until commit/abort, preventing dirty reads and cascading aborts.",
                memory_cue="Strict = Hold X-locks till Commit",
            ),
            Flashcard(
                subtopic="CPU Scheduling",
                front="What is the Convoy Effect in FCFS scheduling?",
                back="Short CPU-bound or I/O-bound processes get stuck waiting behind one long CPU-heavy process, lowering throughput.",
                memory_cue="One slow truck blocking fast cars on a single-lane road",
            ),
            Flashcard(
                subtopic="ACID & Transactions",
                front="How does a DBMS enforce Durability after a power failure?",
                back="Write-Ahead Logging (WAL): log records are flushed to stable storage before data pages or commit confirmation.",
                memory_cue="WAL = Log first, commit safely",
            ),
        ],
        subjective_questions=[
            SubjectiveQuestion(
                marks=10,
                unit_name="Unit 2: Deadlocks",
                question="Explain the four necessary conditions for Deadlock. Describe Deadlock Prevention vs Deadlock Avoidance (Banker's Algorithm) with an example flow.",
                structured_answer=(
                    "1. Definition: A deadlock is a permanent blocking state where a set of processes each holds a resource and waits for another resource held by a process in the same set.\n"
                    "2. Four Necessary Coffman Conditions:\n"
                    "   - Mutual Exclusion: At least one resource must be non-shareable.\n"
                    "   - Hold and Wait: A process holds >=1 resource while waiting for additional resources.\n"
                    "   - No Preemption: Resources cannot be forcibly reclaimed; they must be voluntarily released.\n"
                    "   - Circular Wait: A closed chain P0 -> P1 -> ... -> Pn -> P0 of waiting processes exists.\n"
                    "3. Deadlock Prevention: Statically denies at least one condition (e.g., impose strict global resource ordering to break Circular Wait, or require all-at-once allocation to break Hold & Wait).\n"
                    "4. Deadlock Avoidance (Banker's Algorithm): Dynamically inspects Available, Max, Allocation, and Need = Max - Allocation matrices before granting a request, allowing allocation ONLY if a Safe Sequence exists where every process can finish."
                ),
                key_points=[
                    "Resource Allocation Graph cycle explanation",
                    "Need = Max - Allocation matrix formula",
                    "Safe State vs Unsafe State distinction (Unsafe != Deadlock, but risks deadlock)",
                    "Ordered numbering breaks Circular Wait",
                ],
                examiner_tip="Draw a simple 3-process Resource Allocation Graph (cycle) and explicitly write the Need = Max - Allocation formula for full 10/10 marks.",
            ),
            SubjectiveQuestion(
                marks=10,
                unit_name="Unit 3: DBMS Normalization",
                question="Define 1NF, 2NF, 3NF, and BCNF. Explain with an example why a 3NF relation may still fail BCNF.",
                structured_answer=(
                    "1. Purpose of Normalization: Eliminates redundant storage and prevents Insertion, Update, and Deletion anomalies.\n"
                    "2. Progressive Normal Forms:\n"
                    "   - 1NF: Every cell holds an atomic, single value (no multi-valued or nested arrays).\n"
                    "   - 2NF: In 1NF and every non-prime attribute is fully functionally dependent on the entire candidate key (no partial dependency).\n"
                    "   - 3NF: In 2NF and no non-prime attribute is transitively dependent on a candidate key (X -> Y implies X is superkey OR Y is prime).\n"
                    "   - BCNF: For every non-trivial dependency X -> Y, X MUST be a superkey.\n"
                    "3. 3NF vs BCNF Example: Consider Enroll(Student, Subject, Instructor) where (Student, Subject) -> Instructor and Instructor -> Subject. Here Instructor -> Subject satisfies 3NF because Subject is a prime attribute, yet fails BCNF because Instructor is NOT a superkey."
                ),
                key_points=[
                    "Insertion, Update, Deletion anomalies",
                    "Prime vs Non-Prime attribute definition",
                    "Overlapping composite candidate keys example",
                    "Lossless-join decomposition check",
                ],
                examiner_tip="Always show a concrete 3-attribute table example where a non-superkey determines a prime attribute to clearly separate 3NF from BCNF.",
            ),
            SubjectiveQuestion(
                marks=5,
                unit_name="Unit 1: CPU Scheduling",
                question="Compare Round Robin and Shortest Job First (SJF) scheduling across starvation, average waiting time, and time-sharing suitability.",
                structured_answer=(
                    "1. SJF (Non-Preemptive / Preemptive SRTF):\n"
                    "   - Achieves minimum average waiting time among scheduling policies.\n"
                    "   - Disadvantage: Long jobs can suffer Starvation if short jobs keep arriving; requires predicting CPU burst length.\n"
                    "2. Round Robin (RR):\n"
                    "   - Assigns fixed Time Quantum q in circular queue; zero starvation and excellent interactive response time.\n"
                    "   - Trade-off: Very small q increases context-switch overhead; very large q degrades RR into FCFS."
                ),
                key_points=[
                    "Time quantum trade-off",
                    "Starvation vs Fairness",
                    "Response time vs Waiting time",
                ],
                examiner_tip="Include a crisp 3-row comparison table (Criterion | SJF | Round Robin) for easy visual grading.",
            ),
            SubjectiveQuestion(
                marks=5,
                unit_name="Unit 4: Transactions & Concurrency",
                question="What is Two-Phase Locking (2PL)? Distinguish Basic 2PL from Strict 2PL.",
                structured_answer=(
                    "1. 2PL Protocol: Every transaction executes in two phases:\n"
                    "   - Growing Phase: Transaction may acquire shared/exclusive locks but cannot release any lock.\n"
                    "   - Shrinking Phase: Transaction may release locks but cannot acquire any new lock.\n"
                    "2. Guarantee: All schedules permitted by 2PL are conflict-serializable (ordered by lock point).\n"
                    "3. Basic vs Strict 2PL: Basic 2PL can release exclusive locks early in shrinking phase, risking Dirty Reads and Cascading Aborts if it later rolls back. Strict 2PL holds ALL exclusive locks until Commit/Abort, guaranteeing recoverability and cascadeless schedules."
                ),
                key_points=[
                    "Growing vs Shrinking phase lock point",
                    "Conflict serializability guarantee",
                    "Cascading rollback prevention in Strict 2PL",
                ],
                examiner_tip="Mention explicitly that 2PL guarantees serializability but does NOT eliminate deadlocks (deadlock detection or wait-die is still needed).",
            ),
        ],
    )


def _dev_demo_kit() -> StudyKit:
    questions = [
        MCQItem(
            question_number=1,
            subtopic="Prefix Sum & HashMap",
            difficulty="Medium",
            question="What is the optimal time and space complexity to count subarrays with sum K in an integer array containing BOTH positive and negative numbers?",
            options=[
                "O(N) time, O(1) space using Sliding Window",
                "O(N) time, O(N) space using Prefix Sum + HashMap",
                "O(N log N) time, O(1) space using Sorting",
                "O(N^2) time, O(1) space is optimal",
            ],
            correct_index=1,
            explanation="Negative numbers break monotonic window shrinking, so storing prefix-sum frequencies in a HashMap solves it in O(N) time and O(N) space.",
        ),
        MCQItem(
            question_number=2,
            subtopic="Sliding Window",
            difficulty="Medium",
            question="Why does the standard variable-size Sliding Window fail to find the longest subarray with sum K when negative numbers are present?",
            options=[
                "Hash collisions slow down pointers",
                "Shrinking the left pointer does not monotonically decrease the window sum",
                "Two pointers cannot cross array indices",
                "Sorting the array changes negative signs",
            ],
            correct_index=1,
            explanation="Removing a negative number from the left INCREASES the current sum, invalidating the greedy shrink decision.",
        ),
        MCQItem(
            question_number=3,
            subtopic="Recursion & Backtracking",
            difficulty="Easy",
            question="How many subsets (power set elements) are generated by backtracking over an array of N distinct integers?",
            options=["N^2", "N!", "2^N", "2 * N"],
            correct_index=2,
            explanation="At each of the N elements you branch between include or exclude (2 choices), producing 2^N total subsets.",
        ),
        MCQItem(
            question_number=4,
            subtopic="Two Pointers",
            difficulty="Easy",
            question="Given a sorted array of N integers, what is the auxiliary space complexity of finding whether two elements sum to target T using Two Pointers?",
            options=["O(N)", "O(log N)", "O(1)", "O(N^2)"],
            correct_index=2,
            explanation="Left and right index pointers scan inward in O(N) time using only O(1) extra variables.",
        ),
        MCQItem(
            question_number=5,
            subtopic="Array Patterns",
            difficulty="Easy",
            question="Which three-step sequence rotates an array of length N left by k positions in O(N) time and O(1) extra space?",
            options=[
                "Sort, reverse half, merge",
                "Reverse [0..k-1], reverse [k..n-1], reverse [0..n-1]",
                "Shift one element k times in a loop",
                "Copy first k items into a new array of size N",
            ],
            correct_index=1,
            explanation="Three in-place slice reversals (after k = k % n) rotate the array in linear time and constant space.",
        ),
        MCQItem(
            question_number=6,
            subtopic="Recursion & Backtracking",
            difficulty="Medium",
            question="In recursive DFS/backtracking over a graph or matrix, what is the most common cause of RecursionError / Stack Overflow despite having a base case?",
            options=[
                "Using an integer counter instead of float",
                "Forgetting to mark/unmark visited states so cycles repeat infinitely",
                "Returning None from the base case",
                "Using O(N) auxiliary list memory",
            ],
            correct_index=1,
            explanation="Without visited tracking (or progress toward the base case), cyclic transitions recurse endlessly until stack memory exhausts.",
        ),
        MCQItem(
            question_number=7,
            subtopic="Kadane's Algorithm",
            difficulty="Hard",
            question="What is the maximum non-empty subarray sum of [-5, -2, -8] when Kadane's algorithm is implemented properly?",
            options=["0", "-15", "-2", "-5"],
            correct_index=2,
            explanation="Using curr = max(x, curr + x) avoids resetting to 0 on all-negative arrays and correctly returns the largest single element -2.",
        ),
        MCQItem(
            question_number=8,
            subtopic="Binary Search",
            difficulty="Easy",
            question="Why do C++ and Java engineers write `mid = low + (high - low) / 2` instead of `(low + high) / 2`?",
            options=[
                "It runs faster on 64-bit CPUs",
                "It prevents signed 32-bit integer overflow when low + high exceeds INT_MAX",
                "It avoids floating-point division errors",
                "It handles unsorted arrays automatically",
            ],
            correct_index=1,
            explanation="If low and high are both near 2*10^9, low + high overflows signed 32-bit int and becomes negative; subtracting first avoids overflow.",
        ),
        MCQItem(
            question_number=9,
            subtopic="Complexity Analysis",
            difficulty="Medium",
            question="What are the worst-case time and auxiliary space complexities of standard recursive Merge Sort on an array of size N?",
            options=[
                "O(N^2) time, O(1) space",
                "O(N log N) time, O(N) space",
                "O(N log N) time, O(log N) space",
                "O(N) time, O(N) space",
            ],
            correct_index=1,
            explanation="Merge Sort consistently takes O(N log N) across all inputs, while temporary merge buffers require O(N) auxiliary space.",
        ),
        MCQItem(
            question_number=10,
            subtopic="Complexity Analysis",
            difficulty="Easy",
            question="What is the time complexity of naive recursive Fibonacci `return fib(n-1) + fib(n-2)` without memoization?",
            options=["O(N)", "O(N log N)", "O(2^N)", "O(log N)"],
            correct_index=2,
            explanation="Each call spawns two overlapping subcalls down to base cases, creating an exponential ~O(2^N) recursion tree.",
        ),
    ]
    return StudyKit(
        track=TRACK_DEV,
        kit_title="DSA Mastery Pack: Arrays, Sliding Window & Recursion",
        overview="Coding interview & CS core drill pack covering pointer patterns, recursion dry-runs, subtle edge-case bugs, viva Q&A, and a 7-day plan.",
        unit_cheat_sheets=[
            CheatSheetUnit(
                unit_title="Array & Pointer Pattern Cheat Sheet",
                summary="Pick the exact linear pattern based on monotonicity, sorted order, and presence of negative integers.",
                high_yield_points=[
                    "Sorted / Pair checks -> Two Pointers in O(N) time, O(1) space.",
                    "Positive-only subarray sum/count -> Sliding Window in O(N) time, O(1) space.",
                    "Subarray sum WITH negative numbers -> Prefix Sum + HashMap in O(N) time, O(N) space.",
                    "Max subarray sum -> Kadane: curr = max(num, curr + num) handles all-negative arrays.",
                ],
                common_traps=[
                    "Using Sliding Window on arrays containing negative elements.",
                    "Resetting Kadane's running sum to 0 before updating `best` on all-negative inputs.",
                ],
            ),
            CheatSheetUnit(
                unit_title="Recursion, Backtracking & Complexity Hygiene",
                summary="Keep recursion trees bounded, restore shared state on backtrack, and separate stack depth from heap buffer space.",
                high_yield_points=[
                    "Choose -> Recurse -> Un-choose keeps a single mutable path list in O(N) space.",
                    "Subset tree size = 2^N; Permutation tree size = N!.",
                    "Merge Sort = O(N log N) time guaranteed, O(N) temp buffer space.",
                ],
                common_traps=[
                    "Appending a mutable list reference `res.append(path)` instead of `res.append(path[:])`.",
                    "Forgetting `k = k % n` before array rotation when `k >= n`.",
                ],
            ),
        ],
        mock_test=MockTest(
            title="DSA Arrays & Recursion Diagnostic (10 Qs)",
            recommended_minutes=12,
            subtopics=[
                "Prefix Sum & HashMap",
                "Sliding Window",
                "Recursion & Backtracking",
                "Two Pointers",
                "Array Patterns",
                "Kadane's Algorithm",
                "Binary Search",
                "Complexity Analysis",
            ],
            questions=questions,
        ),
        flashcards=[
            Flashcard(
                subtopic="Sliding Window",
                front="When must you switch from Sliding Window to Prefix Sum + HashMap?",
                back="Whenever the array can contain negative numbers or non-monotonic conditions.",
                memory_cue="Negatives break shrink monotonicity -> Prefix HashMap",
            ),
            Flashcard(
                subtopic="Recursion & Backtracking",
                front="Why do we write `result.append(path[:])` instead of `result.append(path)` in Python backtracking?",
                back="`path` is mutated in-place across recursive calls; slicing creates an immutable snapshot copy.",
                memory_cue="Snapshot on base case, otherwise you get empty lists!",
            ),
            Flashcard(
                subtopic="Binary Search",
                front="Overflow-safe midpoint calculation?",
                back="mid = low + (high - low) // 2",
                memory_cue="Subtract before adding",
            ),
            Flashcard(
                subtopic="Kadane's Algorithm",
                front="How to handle an array of all negative numbers in Kadane's algorithm?",
                back="Initialize `best = nums[0]` and `curr = nums[0]`, then update `curr = max(x, curr + x)`.",
                memory_cue="Never start `best = 0` when negatives exist",
            ),
        ],
        dry_run_challenges=[
            DryRunChallenge(
                title="Bug Hunt: The Vanishing Subsets",
                subtopic="Recursion & Backtracking",
                challenge_type="Bug Hunt",
                code_snippet=(
                    "def subsets(nums):\n"
                    "    res, path = [], []\n"
                    "    def dfs(i):\n"
                    "        if i == len(nums):\n"
                    "            res.append(path)\n"
                    "            return\n"
                    "        path.append(nums[i])\n"
                    "        dfs(i + 1)\n"
                    "        path.pop()\n"
                    "        dfs(i + 1)\n"
                    "    dfs(0)\n"
                    "    return res"
                ),
                challenge_question="What does `subsets([1, 2])` actually return, and what single-line fix resolves the bug?",
                expected_answer="Returns [[], [], [], []] — fix: change `res.append(path)` to `res.append(path.copy())` or `res.append(path[:])`.",
                walkthrough="Every recursive frame shares the same list object `path`. By the time `dfs(0)` finishes, `path.pop()` empties `path`, so all four references inside `res` point to `[]`.",
            ),
            DryRunChallenge(
                title="Dry Run: Prefix Sum Count Trap",
                subtopic="Prefix Sum & HashMap",
                challenge_type="Dry Run Output",
                code_snippet=(
                    "def count_subarrays(nums, k):\n"
                    "    seen = {0: 1}\n"
                    "    pref = ans = 0\n"
                    "    for x in nums:\n"
                    "        pref += x\n"
                    "        ans += seen.get(pref - k, 0)\n"
                    "        seen[pref] = seen.get(pref, 0) + 1\n"
                    "    return ans\n\n"
                    "print(count_subarrays([1, -1, 1, 1], 1))"
                ),
                challenge_question="Trace `pref`, `seen`, and `ans` step-by-step. What integer is printed?",
                expected_answer="5",
                walkthrough=(
                    "x=1: pref=1, need 0 (count 1) -> ans=1, seen={0:1,1:1} | "
                    "x=-1: pref=0, need -1 (0) -> ans=1, seen={0:2,1:1} | "
                    "x=1: pref=1, need 0 (2!) -> ans=3, seen={0:2,1:2} | "
                    "x=1: pref=2, need 1 (2!) -> ans=5. Subarrays: [1], [1,-1,1], [1], [-1,1,1], [1]."
                ),
            ),
            DryRunChallenge(
                title="Complexity Trap: String Concatenation in Recursion",
                subtopic="Complexity Analysis",
                challenge_type="Complexity Trap",
                code_snippet=(
                    "def build_binary(n, cur=''):\n"
                    "    if len(cur) == n:\n"
                    "        return [cur]\n"
                    "    return build_binary(n, cur + '0') + build_binary(n, cur + '1')"
                ),
                challenge_question="How many binary strings are returned for `n`, and what is the true total time complexity?",
                expected_answer="2^n strings; total time complexity is O(n * 2^n) — NOT just O(2^n).",
                walkthrough="There are 2^n leaves, and at each leaf/concatenation step strings of length up to n are copied (`cur + '0'` and list concatenation `+`), adding an O(n) factor.",
            ),
        ],
        viva_qa=[
            VivaQA(
                subtopic="Recursion & Backtracking",
                question="What is the difference between pure recursion and backtracking?",
                model_answer="Recursion is a function calling itself on smaller subproblems; backtracking is systematic search over a decision tree that mutates state along a branch and undoes (un-chooses) that mutation when returning to explore sibling branches.",
                follow_up_trap="Examiner follow-up: When does backtracking beat Dynamic Programming? When you must enumerate ALL valid paths/subsets rather than just count or optimize a value.",
            ),
            VivaQA(
                subtopic="Complexity Analysis",
                question="Does `O(1)` auxiliary space mean zero memory is used during execution?",
                model_answer="No. Auxiliary space excludes the input storage and counts extra working memory. O(1) means extra memory stays constant regardless of input size N—unlike recursive DFS which consumes O(depth) call-stack frames.",
                follow_up_trap="Examiner follow-up: Is recursive Binary Search O(1) space? No—its call stack uses O(log N) space unless written iteratively with a while loop.",
            ),
            VivaQA(
                subtopic="Sliding Window",
                question="Why is a Two-Pointer loop containing an inner `while` loop still O(N) and not O(N^2)?",
                model_answer="Because both the right pointer and left pointer move forward monotonically from 0 to N-1 at most N times total across the entire run, making total operations <= 2N = O(N) amortized.",
                follow_up_trap="Examiner follow-up: What happens if you reset `left = 0` inside the outer loop? Then it degrades back to O(N^2).",
            ),
        ],
        seven_day_plan=[
            DayPlanItem(
                day=1,
                focus_area="Memory Model, Big-O & Prefix Sums",
                tasks=[
                    "Master 1D prefix sum build and range-sum O(1) query formula.",
                    "Solve 3 Prefix Sum + HashMap problems (Subarray Sum Equals K, Zero-Sum Subarray).",
                ],
                practice_target="3 LeetCode/GFG Medium problems + dry-run on paper",
            ),
            DayPlanItem(
                day=2,
                focus_area="Two Pointers & Array In-Place Tricks",
                tasks=[
                    "Practice opposite-end pointers (Two Sum Sorted, Container With Most Water).",
                    "Code fast/slow pointer in-place deduplication & Dutch National Flag 3-way partition.",
                ],
                practice_target="4 O(1)-space array pointer drills",
            ),
            DayPlanItem(
                day=3,
                focus_area="Sliding Window (Fixed & Variable)",
                tasks=[
                    "Implement fixed-window max sum and variable-window longest subarray without repeating chars.",
                    "Write down explicit condition checks for when negative numbers break Sliding Window.",
                ],
                practice_target="3 Sliding Window patterns from scratch without hints",
            ),
            DayPlanItem(
                day=4,
                focus_area="Kadane's Algorithm & Binary Search Boundaries",
                tasks=[
                    "Implement Kadane handling all-negative arrays and track start/end indices.",
                    "Drill lower_bound, upper_bound, and overflow-safe `low + (high - low) // 2`.",
                ],
                practice_target="4 Binary Search boundary variants",
            ),
            DayPlanItem(
                day=5,
                focus_area="Recursion Trees & Stack Frames",
                tasks=[
                    "Trace call-stack frames manually for factorial, Fibonacci, and Merge Sort.",
                    "Practice writing clean base cases before recursive calls.",
                ],
                practice_target="Draw 3 recursion trees by hand with time/space bounds",
            ),
            DayPlanItem(
                day=6,
                focus_area="Backtracking: Subsets, Permutations & Pruning",
                tasks=[
                    "Code choose -> recurse -> un-choose template for Subsets and Combination Sum.",
                    "Verify shallow-copy snapshot `path[:]` at base cases.",
                ],
                practice_target="3 Backtracking problems + Bug-Hunt review",
            ),
            DayPlanItem(
                day=7,
                focus_area="Timed Mixed Assessment & Viva Drill",
                tasks=[
                    "Take a 25-minute mixed mock under zero-IDE conditions.",
                    "Explain time/space trade-offs aloud for every solution like a live lab viva.",
                ],
                practice_target=">= 80% accuracy on mixed 10-question diagnostic",
            ),
        ],
    )


def get_demo_study_kit(
    demo_id: str | None,
    track: str,
    difficulty: str,
    num_questions: int,
) -> StudyKit | None:
    """Return a zero-cost pre-built StudyKit for default demo runs."""
    if not demo_id:
        return None
    if num_questions != FREE_QUESTION_COUNT or difficulty != DIFFICULTY_OPTIONS[0]:
        return None

    builders = {
        "govt_polity_quant": (TRACK_GOVT, _govt_demo_kit),
        "college_os_dbms": (TRACK_COLLEGE, _college_demo_kit),
        "dev_dsa_arrays": (TRACK_DEV, _dev_demo_kit),
    }
    entry = builders.get(demo_id)
    if not entry:
        return None
    expected_track, builder = entry
    if track != expected_track:
        return None
    return builder()


def build_demo_autopsy(
    wrong_items: list[dict[str, str]],
    accuracy_pct: float,
    weak_subtopics: list[str],
) -> MistakeAutopsy:
    """Deterministic fallback Mistake Autopsy used only for Demo runs when key is absent."""
    fixes: list[MistakeFix] = []
    for item in wrong_items[:6]:
        fixes.append(
            MistakeFix(
                subtopic=item["subtopic"],
                question_summary=item["question"][:110],
                why_missed=(
                    f"Picked '{item['selected_option']}' instead of '{item['correct_option']}' "
                    "— likely triggered by an exam distractor."
                ),
                correction_rule=item["explanation"],
                micro_drill=(
                    f"Write down the core rule for '{item['subtopic']}' in one line and solve "
                    "two similar examples without checking notes."
                ),
            )
        )

    weak_label = ", ".join(weak_subtopics[:3]) if weak_subtopics else "Mixed Concepts"
    return MistakeAutopsy(
        headline_diagnosis=f"Focus recovery on {weak_label} to push past 85%+ accuracy.",
        accuracy_verdict=(
            f"Current attempt accuracy is {accuracy_pct:.1f}%. Fixing the {len(wrong_items)} missed "
            "question(s) will immediately recover lost marks and curb negative-marking drag."
        ),
        priority_weak_subtopics=weak_subtopics or ["Core Revision"],
        targeted_fixes=fixes,
        one_page_revision_plan=[
            f"1. Spend 15 minutes drilling only your weakest subtopic(s): {weak_label}.",
            "2. Rewrite each correction rule from the fixes above onto a single flashcard.",
            "3. When uncertain under negative marking, eliminate 2 options before guessing; otherwise skip.",
            "4. Re-test yourself on the missed questions after 24 hours for active-recall lock-in.",
            "5. Download the Revision & Mistake PDF for quick phone review before the exam.",
        ],
    )
