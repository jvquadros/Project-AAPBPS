# AI Interaction Log
**Course:** AI-Assisted Python for Business Problem Solving (PSI163) — PUCPR, 2026/2
**Professor:** Evandro Alberto Zatti
**Team:** João Vitor da Silva de Quadros, Marlon Zanelato Filho, Nicolas Martinski de Miranda, Wesley Lopes de Faria Geraldo
**AI tool:** Claude (Anthropic), model `claude-opus-5`, via Claude Cowork (Entries 001–031); model `claude-opus-5-5`, via the Claude desktop app (Entry 032 onward)
**Log started:** 2026-09-18

> PUCPR Resolution 274/2024 — mandatory disclosure statement (to be included in every delivered artifact):
> "During the preparation of this [CONTENT TYPE], the author(s) used [Claude, Anthropic, claude-opus-5] to [REASONS]. After using this tool, the author(s) reviewed and edited the content as needed and take full responsibility for the content."

## Team reflection (written by the team without AI)
We chose Option A for the manual input to avoid creating complex logic rules right before the deadline. We also implemented the .get() method to prevent the system from crashing on missing keys.

---

## Entry 001 — 2026-09-18 — Course material comprehension

**Prompt type:** Zero-shot, document comprehension + context loading
**Goal:** Load all course material into the assistant's context so subsequent prompts are grounded in the professor's actual scope and constraints.

**Prompt used:**
```
Please abstract the attached archives, my course have an project we have to develop,
and its entirely AI assisted, so ill use you as my LLM helper.
First of all, abstract and comprehend the attached pdfs.
Every prompt must and will be saved as material we have to deliver,
and every prompt must be in english.
```
**Attachments:** Syllabus (Plano de Ensino v2), ST1_1 Foundations of Computational Thinking, ST1_2 Introduction to Python, ST1_3 AI-Assisted Development, ST1 Mini-Case, ST2_1 Control Flow, ST2_2 Data Structures, ST2_3 Functions and Modularization, ST2 Mini-Case, ST2 Course Project.

**Relevant AI response (summary):** Structured abstract of all 10 documents: course competences (C1/A1), learning outcomes RA1/RA2, indicators ID1.1–ID1.4 and ID2.1–ID2.3, the six study themes TE1–TE6, the assessment calendar (RA1 due 03/10, RA2 due 28/11, recovery 28/11), the IPO model, the four elements of computational thinking, Python fundamentals, the five-element prompt structure (Context, Task, Inputs, Constraints, Expected Output), the five prompting types, and the explicit Hands-On requirements of the ST2 Course Project deck.

**Accepted:** The document abstract and the extracted requirement checklist — verified against the source PDFs.
**Rejected:** Nothing yet (no code produced at this stage).
**Justification:** This entry establishes the factual baseline. No design or implementation decision was delegated to the AI; the assistant only read and organized material provided by the professor.

---

## Entry 002 — 2026-09-18 — Project scoping decisions

**Prompt type:** Clarification / constraint setting (human-directed)
**Goal:** Fix the project's domain and working model before any implementation.

**Prompt used (student decisions, given in response to the assistant's scoping questions):**
```
Business domain: an invented small business (fictional but plausible).
Team: I have teammates.
Data: we'll develop it in parts, no need to generate everything for now.
For now, just understand what we have to do.
```

**Relevant AI response (summary):** Requirements breakdown only — no code, no data, no artifacts generated. The assistant produced the RA1 and RA2 obligation lists mapped to the professor's indicators (ID1.1–ID1.4, ID2.1–ID2.3), the ST2 Course Project hands-on checklist, the artifact inventory expected at each delivery, and the remaining calendar.

**Accepted:** The scoping constraints were set by the student, not the AI. The assistant's requirement mapping was accepted after verification against the syllabus and the Course Project deck.
**Rejected:** The assistant's suggestion to use a real business domain (the student's family restaurant operation) was rejected in favour of an invented small business, to keep the dataset fully controllable and avoid exposing real client/payment information — an ethical and data-protection consideration relevant to ID2.3.
**Justification:** Deliberate decision to sequence the work incrementally rather than let the AI generate a complete solution up front. This preserves authorship: each component will be specified by the team first, then assisted, then reviewed.

---

## Entry 003 — 2026-09-18 — Project instructions document

**Prompt type:** Structured output prompting — synthesis into a normative reference
**Goal:** Consolidate every rule, constraint, requirement and deadline scattered across ten course documents into one authoritative document that can be attached to the project's persistent context.

**Prompt used:**
```
Now elaborate a document with every instruction and orientation that the project
must follow, I'll attach it to the context and memory of the project.
```

**Relevant AI response (summary):** Produced `PROJECT_INSTRUCTIONS.md` — 13 sections covering identification, non-negotiable working rules, scope decisions, the RA1/RA2 assessment structure mapped to indicators ID1.1–ID1.4 and ID2.1–ID2.3, mandatory technical content with binary minimums, code standards derived from the decks, the AI usage protocol including the five-element prompt structure and the two mandatory prompt patterns, build order, the Resolution 274/2024 disclosure statement, delivery checklists, the full calendar, bibliography, and the list of known gaps in available material.

**Accepted:** The full structure. Requirements were cross-checked against the syllabus (Sections 3, 4, 5) and the ST2 Course Project deck before acceptance.
**Rejected:** The assistant's initial framing of the code standards as stylistic recommendations — rewritten as binding rules, since readability for beginners is an explicit constraint in the professor's own prompt patterns and therefore a grading concern rather than a preference. Also rejected: any invented rubric weightings; the document states plainly that the rubric has not been obtained and that a later rubric supersedes it.
**Justification:** Building the normative reference before the code is itself an application of ID1.1 — understanding the problem and its constraints before implementation. Recording the known gaps rather than filling them with plausible guesses is a deliberate guard against AI hallucination, which the course identifies as a primary risk of AI-assisted work.

---

## Entry 004 — 2026-09-18 — Trello board update from the Project Plan

**Prompt type:** Zero-shot, task execution (tool use: Trello connector)
**Goal:** Bring the Trello board in line with everything decided so far: the chosen idea, the Project Plan (Idea 2 — Intelligent Support Ticket Triage via NLP) and the Project Instructions.

**Prompt used:**
```
Access the Trello board via the connector and insert everything that've been stabillished
and its missing there, including the project Plan?
```

**Inputs read by the AI before acting:** current state of the Trello board "Projeto AAPBPS" (lists, cards, labels, members), `PROJECT_INSTRUCTIONS.md`, this log, the Project Plan PDF and `relatorio_tecnico_ia.pdf` (the two candidate ideas).

**Relevant AI response (summary):**
- Added the lists "📌 To Do — Current Sprint" and "👀 In Review" (Project Plan §8 workflow).
- Wrote summaries into the Project Plan card and the Syllabus card, and created a "📘 Project Instructions" reference card.
- Filled the three Idea Decision cards (chosen idea + justification, MVP scope) and moved them to Done.
- Added Sprint 0 cards (roles and check-in, GitHub repo, LLM provider) to To Do.
- Updated every RA1/RA2 card with its sprint, ID reference, due date and a checklist; created the missing cards: category list and label mapping, baseline classifier, test case table, debugging and refactoring cycles, mock platform, webhook endpoint, LLM classifier, ticket log, LLM vs. baseline evaluation, RA2 submission, stretch goals.
- Moved the presentation due date to 27/11 (Class 17), per the course calendar.
- Attached colour labels by card type (green data, purple ml, blue backend, yellow docs, orange presentation); label names must be set by hand because the connector cannot rename labels.
- Created two cards in "🚧 Blocked / Questions": conflicts between the Project Plan and the Project Instructions (library list vs. beginner-level rule, notebook vs. .py modules, log file name, peer review date, data source), and the missing course material (ST1 Course Project deck, pandas slides, rubrics).

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The new lists ("📌 To Do — Current Sprint" and "👀 In Review"), the summaries in the Project Plan and Syllabus cards, the "📘 Project Instructions" reference card, the Idea Decision cards moved to Done, the Sprint 0 cards, the sprint, ID reference, due date and checklist on every RA1/RA2 card, and the two cards in "🚧 Blocked / Questions". No change was reverted: the board shows no activity after 2026-09-29 other than the updates recorded in Entries 011 and 018. The label names were not set by hand; the labels still have colours only.
**Rejected:** Nothing at the time. Part of the content was later replaced by team decisions: the NLP and machine-learning cards no longer match the first delivery (Entries 005, 007 and 008), and the pandas cards were archived (Entry 011).
**Justification:** The board had to follow the Project Plan so the group had one place to see the sprints, the due dates and the indicators (ID1.x, ID2.x) for each task. The "conflicts" card was the most useful part: it showed that the Project Plan broke the course rules, which led to the alignment in Entry 005.

---

## Entry 005 — 2026-09-19 — Aligning the Project Plan with the course rules

**Prompt type:** Zero-shot, task execution (tool use: Trello connector + project documents)
**Goal:** Resolve the conflicts between the group's Project Plan (Idea 2, 18/09) and the course rules recorded in `PROJECT_INSTRUCTIONS.md`, in favour of the course rules.

**Prompt used:**
```
may you please allign with the course rules please
```

**Context:** Entry 004 had flagged the conflicts in the Trello card "Align the Project Plan with the course rules": the plan's stack (FastAPI, Pydantic, scikit-learn, httpx, pytest, SQLite, Streamlit) versus the beginner-level / course-libraries rule; notebooks versus `.py` modules; the AI log file name; the peer review date; public versus synthetic data.

**Relevant AI response (summary):**
- Kept Idea 2 and the LLM inside the product, but replaced every tool outside the course: the FastAPI webhook service became a batch triage program over an inbox folder of JSON files with queue files as output; TF-IDF + Logistic Regression became a keyword-rule baseline (dictionary + `if`/`elif`/`else`), which also serves as the mandatory business rule; macro F1 became accuracy per category and a `pd.crosstab` confusion table; SQLite became a CSV log + `logging`; pytest became robustness rows in the test case table; the LLM is called with `requests`.
- Set the deliverable format to `.py` modules (`main.py`, `calculations.py`, `validations.py`, `analysis.py`, later `api_client.py`, `reports.py`); synthetic data only; `docs/AI_INTERACTION_LOG.md` as the log name; peer review in Class 8 (25/09).
- Re-sequenced the RA2 sprints to follow the class calendar (queue files after Class 11, batch/log/errors after Class 12, LLM after Class 13, web collection after Class 14, charts after Class 15) and moved the LLM provider choice out of Sprint 0.
- Proposed four business rules for the problem analysis (classification, label validation, routing, response deadline) — to be confirmed by the team.
- Updated the Trello board (Project Plan card rewritten as the aligned version, card names, descriptions, due dates, checklists) and `PROJECT_INSTRUCTIONS.md` to v1.1 (sections 3, 5.5, 8, 10 and a change log in section 14).

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** Replacing every tool outside the course (FastAPI, Pydantic, scikit-learn, httpx, pytest, SQLite, Streamlit) with course content; `.py` modules instead of notebooks; synthetic data only; `docs/AI_INTERACTION_LOG.md` as the log name. Two of the four proposed business rules were kept, routing and response deadline, and became BR1 and BR2, with the queues and hours defined by the team (Entry 008).
**Rejected:** For the first delivery: the keyword-rule classification and the label-validation rule (Entry 008: the category is provided with each ticket), and the pandas-based evaluation and `analysis.py` (ST3, outside the first delivery, Entry 007). The RA2 part of the plan (LLM through `requests`, CSV log, re-sequenced sprints) stays in the RA2 backlog, to be decided in RA2.
**Justification:** The course requires beginner-level Python and course libraries only, so the original stack could not be part of a graded delivery. Classification was dropped because guessing the category from the description adds a second source of errors before routing even starts. With the category given, every test checks the routing and deadline rules themselves.

---

## Entry 006 — 2026-09-29 — ST1/ST2 requirements abstract for the RA1 submission

**Prompt type:** Zero-shot, document comprehension + structured summary (tool use: connected course folder)
**Goal:** Extract, from the course PDFs, everything ST1 and ST2 require for the first submission (RA1, due 03/10), as a checklist the team can work from.

**Prompt used:**
```
May you check the folder that contais all the pdfs avaible about the course and please
abstract everything about the ST1 and ST2 that must be ready for this first submit that
we have to do this week

please abstract so then after we can work on it
```

**Inputs read by the AI:** Syllabus (Plano de Ensino v2), ST1_1, ST1_2, ST1_3, ST1 Mini-Case, ST2_1, ST2_2, ST2_3, ST2 Mini-Case, ST2 Course Project, plus `Trabalho/relatorio_tecnico_ia.pdf` and `Trabalho/…Project Plan.pdf` for context.

**Relevant AI response (summary):** Produced `RA1_ST1_ST2_REQUIREMENTS.md` (saved to the project and to the `Trabalho` folder):
- Submission facts: Summative 1, 5.0 points, team delivery of source code + supporting data files + documentation by 03/10 (Class 9 on 02/10), recovery 28/11.
- ST1 requirements, derived from the syllabus indicators and the deck objectives, since ST1 has no Course Project deck: problem analysis (four guiding questions, the four elements of computational thinking, IPO, business rules, algorithm, pseudocode), the Python basics expected in the code, and the AI-use rules and prompt structure.
- ST2 explicit minimums from the Course Project deck, as a binary checklist: `if`/`elif`/`else` rule tested with ≥3 inputs; test case table; list, dictionary, list of dictionaries; ≥2 single-responsibility functions; the verbatim debugging and refactoring prompts; the five fields of each AI log entry. Also the constructs taught in ST2_1–ST2_3.
- A proposed mapping of each requirement onto the triage project's files (marked as a proposal for the team).
- Open points: an individual RA1 assessment appears in the syllabus with no date; rubrics, ST3 pandas decks and submission format still missing; `validation.py` (deck) vs. `validations.py` (instructions); the Project Plan PDF in `Trabalho/` is the pre-alignment version; log entries 004–005 still pending team review.

**Verification:** Every quoted requirement, prompt and date was checked by text search against the extracted PDF text; the two diagram slides whose text did not extract (IPO model, project structure) were checked visually.
*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The abstract as the working checklist for the first delivery, in particular the ST2 minimums (an `if`/`elif`/`else` rule tested with at least three inputs, the test table, list / dictionary / list of dictionaries, at least two single-responsibility functions, the two course prompts for debugging and refactoring, the five fields of each log entry). They were followed in Entries 008 to 016.
**Rejected:** The proposed mapping that used the keyword classifier as the graded `if`/`elif`/`else` rule; routing and deadline (BR1 to BR4) are the graded rules instead (Entry 008). The ST3 parts (pandas, supporting data files) were left out, because the first delivery covers ST1 and ST2 only (Entry 007). The submission facts (date 03/10, format) were later replaced by the official brief (Entry 019).
**Justification:** A checklist taken from the professor's own material made it possible to check each deliverable against a written requirement instead of guessing. The routing and deadline rules were chosen as the graded rules because they are the business decisions NexoTech actually needs, and they have clear outcomes that can be tested.

---

## Entry 007 — 2026-09-29 — First-delivery scope and first step

**Prompt type:** Zero-shot, planning question (tool use: Trello connector, read-only)
**Goal:** Narrow the first delivery to ST1 and ST2 and identify the first concrete step.

**Prompt used:**
```
For this first delivery is just ST1 and ST2, whats the first step for now?
```

**Inputs read by the AI:** the Trello board "Projeto AAPBPS" (all lists and cards, read-only), `RA1_ST1_ST2_REQUIREMENTS.md`, `PROJECT_INSTRUCTIONS.md`.

**Relevant AI response (summary):**
- Board state: no card had changed since 19/09. All RA1 cards were still in the backlog, and the Sprint 0 cards (roles, GitHub repo) were still open with no owners.
- Recommended first step: the problem analysis (`docs/PROBLEM_ANALYSIS.md`, ID1.1), preceded by four team decisions: the invented company, the category list, the team queue for each category, and the response deadline for each priority.
- Consequence of the ST1/ST2-only scope: pandas cleaning, exploratory analysis and the 300–500-ticket dataset are not needed for this delivery; a small hard-coded list of sample tickets (list of dictionaries) covers ST2. The scope note in `RA1_ST1_ST2_REQUIREMENTS.md` was updated accordingly.
- Flagged that the syllabus still lists ID1.3 (DataFrames) under RA1, to be confirmed with the professor.

**Note:** the ST1/ST2-only scope was set by the student, not suggested by the AI.
*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The recommended first step, the problem analysis, and the four decisions to make before it. The team made those decisions and supplied them in the prompt of Entry 008: the company name, the categories, the queue for each category and the deadline for each priority. Also accepted: a small hard-coded list of dictionaries instead of the 300–500-ticket dataset.
**Rejected:** None. The open question about ID1.3 (DataFrames) was settled by the Summative Assessment brief, which assesses Study Themes 1 and 2 only (Entry 019).
**Justification:** Analysing the problem before writing code is what ID1.1 asks for. Defining the rules first meant the code (Entry 010) and the tests (Entry 009) could both be written from the same approved rules. A small list is enough to test every rule, and it avoids pandas, which is ST3.

---

## Entry 008 — 2026-09-29 — Problem analysis (ID1.1)

**Prompt type:** Structured prompt following the five-element structure from ST1_3 (Context, Objective/Task, Inputs, Expected Processing, Expected Output, Technical Constraints); zero-shot with structured output
**Goal:** Produce `docs/PROBLEM_ANALYSIS.md`, the foundational step before any code.

**Team decisions supplied in the prompt (not made by the AI):** company name NexoTech Solutions; six categories; four queues and the category → queue mapping; resolution deadlines High 4 h / Medium 24 h / Low 72 h; strict pseudocode keywords.

**Prompt used:**
```
Context: I am working on a university project for a Python-based ticket routing system for a
fictional IT support company called "NexoTech Solutions". Objective: Create the problem analysis
documentation (`docs/PROBLEM_ANALYSIS.md`), which is the foundational step before writing the
code. Inputs: The system will receive support tickets containing Categories (Infrastructure,
Finance, Access, Software, Hardware, General) and Priorities (High, Medium, Low). Expected
Processing: The analysis must define the routing of tickets to specific Queues (Access & Software
-> L1 Helpdesk; Infrastructure & Hardware -> L2 Field Team; Finance -> Admin; General -> Triage).
It must also define resolution Deadlines based on priority (High = 4 hours, Medium = 24 hours,
Low = 72 hours). Expected Output: A structured Markdown document containing:

1. Four guiding questions defining the problem scope.
2. An Input -> Processing -> Output table.
3. A step-by-step logical breakdown of the system.
4. Business rules clearly stated in plain English.
5. Pseudocode representing the logic. Technical Constraints: The pseudocode MUST strictly follow
this keyword format: START, READ, CALCULATE, DISPLAY, END. It must include the conditional logic
(if/elif/else structure) for routing and deadlines. Do not write actual Python code yet.
```

**Relevant AI response (summary):** `docs/PROBLEM_ANALYSIS.md` v1.0, containing: business context with the four queues; the four guiding questions; an IPO table plus input/output field tables with data types; a 9-step decomposition and a table applying the four elements of computational thinking; business rules BR1 (routing) and BR2 (deadline) exactly as supplied; pseudocode for one ticket using only START / READ / CALCULATE / DISPLAY / END and IF / ELIF / ELSE / END IF; an assumptions section; the PUCPR disclosure statement.

**Additions the AI made beyond the prompt (the team must accept or reject each):**
1. BR3: an unrecognized category is treated as General and sent to Triage.
2. BR4: an unrecognized priority gets no deadline (0 hours), goes to Triage and is marked "Needs review", with no default deadline.
3. A `status` output field ("Routed" / "Needs review").
4. An end-of-run summary (tickets per queue, tickets needing review), which later justifies the ST2 counters.
5. The computational-thinking table and the assumptions section (category chosen by the requester; deadline in hours from opening; small synthetic sample).
6. One-line descriptions of what each queue handles.
7. No loop keyword in the pseudocode, to respect the strict keyword list; the repetition over all tickets is explained in a note instead.

**Verification:** A script checked that every pseudocode line starts with an allowed keyword, and that the document contains no Python code. A simulation of the pseudocode's two decisions matched the prompt's routing and deadline tables for all 18 valid category/priority combinations. Unknown-category and unknown-priority cases behaved as BR3 and BR4 describe.

**Accepted:** All the AI's additions to the problem analysis: BR3 (unknown category → Triage), BR4 (unknown priority → no deadline, Triage, "Needs review"), the `status` field, the end-of-run summary, and single-ticket pseudocode with no loop keyword. `PROBLEM_ANALYSIS.md` v1.0 is approved.
**Rejected:** Working out the category from keywords in the ticket description (the keyword-rule classifier proposed in Entry 005). For this delivery the category is provided explicitly with each ticket.
**Justification:** Dropping keyword extraction keeps the first delivery small and stable, and focused on the ST1/ST2 constructs (decisions, data structures, functions). The additions were accepted because they give every possible input a defined result, and BR4 prevents an urgent ticket from receiving a wrong default deadline.
**Team decision after review (architecture):** Tickets are stored in a Supabase table instead of a hard-coded list. The program fetches incoming tickets from the table, applies BR1–BR4, and writes the queue, deadline and status back to each record. This decision was made by the team, not proposed by the AI. Reason: not recorded at the time; the decision was reversed in Entry 010, before any database code was written (confirmed in Entry 022).
**Update:** reversed in Entry 010. Supabase was dropped, and tickets come from a local list of dictionaries.

---

## Entry 009 — 2026-09-29 — Test case table and Supabase architecture update

**Prompt type:** Structured prompt (Context, Objective, Expected Output, Coverage); zero-shot with structured output
**Goal:** Produce `docs/TEST_CASES.md` from the approved business rules, and a paste-ready completion of Entry 008.

**Team decisions supplied in the prompt (not made by the AI):** approval of `PROBLEM_ANALYSIS.md` v1.0 with all additions; category provided explicitly; NLP/keyword extraction dropped for this delivery; Supabase as the project database (fetch incoming tickets, write back queue, deadline and status).

**Prompt used:**
```
Context: The problem analysis is approved. I accept all your additions (Unknown category, unknown
priority, status field, end-of-run summary, single-ticket pseudocode). Regarding the category
decision: keep it simple, it is explicitly provided. We are dropping the NLP/keyword extraction
idea for this delivery to ensure stability. NEW ARCHITECTURE UPDATE: I have integrated Supabase to
serve as our project's database. Instead of a hardcoded list, the Python system will fetch incoming
tickets from a Supabase table, process the routing/deadlines, and update the database records with
their assigned Queue, Deadline, and Status. Objective: Create the `docs/TEST_CASES.md` document
based on our approved business rules. Expected Output: A structured Markdown document featuring a
test table. The table MUST include columns for Test ID, Scenario Description, Inputs (Category,
Priority), Expected Queue, Expected Deadline, and a blank column for "Actual DB Result" (to be
filled when we run the code). Coverage: Include at least 15 test cases covering various
combinations and the edge cases (unknown category/priority). AI Log: Please also provide a short
summary of these decisions (including the Supabase integration) formatted so I can paste it into
Entry 008 of our AI Log.
```

**Relevant AI response (summary):**
- `docs/TEST_CASES.md` v1.0 with 22 test cases: 14 valid combinations covering all six categories and every queue × priority pair; 3 unknown or missing categories (BR3); 3 unknown or missing priorities (BR4); 2 with both unknown. Also a run procedure for the Supabase flow, a coverage-by-rule table, an end-of-run summary check and a failure log template.
- The Accepted / Rejected / Justification text for Entry 008 (above).
- Concerns raised about the Supabase integration: database/API integration is TE5 (RA2, Class 13 on 30/10) and falls outside rule 5 of `PROJECT_INSTRUCTIONS.md` (beginner level, course libraries only, provider SDKs out of scope); the professor needs credentials to run the code; API keys must never be committed; the network dependency adds risk close to the deadline. Recommendation: keep the business-rule functions independent of the database and keep a local sample list as an offline fallback.

**Additions the AI made beyond the prompt (the team must accept or reject each):**
1. An **Expected Status** column (from the approved status field).
2. A **Passed** column, required by the ST2 Course Project deck (input values, expected result, actual result, whether the test passed).
3. A **Rules** column linking each test to BR1–BR4.
4. Lowercase edge cases (TC16 `access`, TC19 `high`) that expose the exact-value matching of the approved rules.
5. A reserved ticket ID range (9001–9022) for test rows in Supabase.
6. The end-of-run summary check (4 / 4 / 3 / 11, 5 needing review).

**Verification:** A script parsed the test table and ran the approved rule logic on every input: all 22 expected results matched, the summary counts matched, and the Actual and Passed columns were confirmed blank.

*Team review, given in the prompt of Entry 010:*
**Accepted:** The test table and the additions: the Expected Status, Passed and Rules columns, and the end-of-run summary check. The AI's concerns about Supabase were accepted, and the team dropped Supabase (Entry 010).
**Rejected:** Exact-value matching. The team decided that the program must ignore capitalization ("access", "ACCESS" and "Access" all go to L1 Helpdesk), so the lowercase tests now expect the normal result (rule BR0, Entry 010). The Supabase-specific parts (the run procedure against the table, the reserved ticket IDs 9001–9022 and the "Actual DB Result" column) were removed together with Supabase.
**Justification:** In the team's words, the Supabase risks were real and the delivery must strictly follow the ST1/ST2 scope, using only a local, hard-coded list of dictionaries, as the professor demonstrated.

---

## Entry 010 — 2026-09-29 — First version of the Python code (ST1/ST2)

**Prompt type:** Structured prompt (Context with team decisions, Objective, a specification for each file, Output); zero-shot code generation
**Goal:** Write `validations.py`, `calculations.py` and `main.py` from the approved rules, remove Supabase from the docs, and explain how to run the code.

**Team decisions supplied in the prompt (not made by the AI):** ignore capitalization in category and priority; drop Supabase entirely for this delivery; use only a local, hard-coded list of dictionaries, as the professor demonstrated; the responsibility of each file (validations = input cleaning, calculations = rules separate from the data, main = mock tickets, processing, summary counters and output).

**Note on numbering:** the prompt asked for this to be logged as Entry 009. Entry 009 already holds the previous prompt (the test case table), so this prompt is logged as Entry 010 to keep one entry per prompt.

**Prompt used:**
```
Context: Folder re-added. The TEST_CASES.md is looking great. Decisions on your alerts:

1. Case sensitivity: Yes, update the rules and tests to ignore capitalization (e.g., "access",
   "ACCESS", and "Access" should all go to L1 Helpdesk).
2. Architecture correction: You were absolutely right about the risks. We are DROPPING Supabase
   entirely for this delivery. We must strictly adhere to the ST1/ST2 scope. We will use ONLY a
   local, hard-coded list of dictionaries representing the tickets, exactly as the professor
   demonstrated. Objective: Now, write the actual Python code.
3. `validations.py`: To handle inputs and clean them (lowercase conversion).
4. `calculations.py`: The core logic rules (queues and deadlines) decoupled from data fetching.
5. `main.py`: A script that creates a local list of 10-15 mock tickets (dictionaries), processes
   them using the other modules, applies the end-of-run summary counters, and prints the outputs
   clearly. Output: Generate the Python files, update the docs to remove any mention of Supabase,
   and briefly explain how to run the code. Please log this as Entry 009.
```

**Relevant AI response (summary):**
- `validations.py`: `clean_text()` (lowercase, surrounding spaces removed, `None` turned into empty text) and `is_missing()`.
- `calculations.py`: named constants for the queues and statuses, and the `QUEUES` tuple; `get_queue()` (BR1/BR3, `if`/`elif`/`else` with `or`); `get_deadline_hours()` (BR2/BR4); `route_ticket()`, which applies BR0 and then BR1–BR4 and returns a dictionary. The module never prints and never holds ticket data.
- `main.py`: 14 synthetic tickets as a list of dictionaries, including messy capitalization, extra spaces, an unknown category, an unknown priority and missing values; a `for` loop; a dictionary of counters per queue; a total counter; a list of the ticket IDs that need review; formatted output with f-strings (percentages to one decimal place).
- `docs/PROBLEM_ANALYSIS.md` v1.1: new rule BR0 (input cleaning); pseudocode, IPO table and decomposition updated; change log added.
- `docs/TEST_CASES.md` v1.1: Supabase removed ("Actual DB Result" became "Actual Result", and the run procedure now calls `route_ticket()` in the Python shell); 26 test cases, including 4 new capitalization and spacing cases (TC15–TC18); the summary check is now based on the 14 tickets in `main.py`.
- The history of the Supabase decision was kept in this log instead of being deleted, because its reversal is part of the evidence of critical AI use (ID1.4).

**Constructs covered (ID1.2):** variables and the four basic types (`str`, `int`, `float` for the percentage, `bool` from `is_missing()`); comparison and logical operators (`==`, `or`); `if`/`elif`/`else`; `for` loops; counters; a list, dictionaries, a list of dictionaries and a tuple; seven functions with parameters and return values; imports across three files; f-strings with formatting.

**Additions the AI made beyond the prompt (the team must accept or reject each):**
1. `clean_text()` also removes surrounding spaces and turns `None` into empty text; the prompt asked only for lowercase conversion.
2. `is_missing()`, used to show "(missing)" in the output.
3. `route_ticket()` calls `clean_text()` itself, so each test case can be run with raw inputs in a single call.
4. Named constants for the queue and status names, and the `QUEUES` tuple, so each name is written only once.
5. The summary also lists the IDs of the tickets that need review, and shows each queue's share as a percentage.
6. A guard against division by zero when the ticket list is empty.
7. A PUCPR disclosure comment at the top of each Python file.

**Verification:** `main.py` ran without errors, and its summary matched the expected values in `TEST_CASES.md` section 5. All 26 test inputs were run through `route_ticket()`, and every result matched the expected queue, deadline and status. Checks confirmed: no classes, comprehensions, lambdas or third-party imports; ASCII-only source files; all three files compile; the pseudocode still uses only the allowed keywords. The team must still read and understand every line before accepting the code (ST1_3: never accept generated code only because it runs), and must fill the Actual Result column by running the tests themselves.

*Team review, given in the prompt of Entry 011:*
**Accepted:** The code, approved by the team, and all seven additions: handling of extra spaces and missing values in `clean_text()`, `is_missing()`, the self-cleaning `route_ticket()`, the named constants and the `QUEUES` tuple, the needs-review ID list and the percentages in the summary, the empty-list guard, and the disclosure comments.
**Rejected:** None.
**Justification:** In the team's words, the additions "add great robustness".

---

## Entry 011 — 2026-09-29 — GitHub push, Trello update and preparation of the AI cycles

**Prompt type:** Zero-shot, task execution (tool use: Trello connector; connected project folder)
**Goal:** Share the files with the team through GitHub, bring the Trello board up to date, and prepare the mandatory debugging and refactoring cycles.

**Prompt used:**
```
Context: Excellent work! The code is approved. I accept all your additions (handling extra
spaces/missing values, self-cleaning in `route_ticket`, percentages, and the empty list
protection). They add great robustness. Team Access (CRITICAL): Right now, the files are only
on my local machine. My team needs access to them via GitHub. I know I have to run commands in
the CMD to push them. Trello Board: Our Trello board is outdated. We need to move the completed
tasks (Problem Analysis, Test Cases, Python Code generation) to 'Done', and remove/cancel the
Pandas and Supabase cards. Objective for this prompt:

1. Provide me the exact `git` commands to run in my CMD to stage, commit, and push these new and
   updated files to our GitHub repository.
2. If your Trello connector is active, please update the Trello board directly based on our
   progress. If it's not capable of doing it automatically right now, give me a quick list of
   exactly which cards I need to manually move/delete so I can do it in 2 minutes.
3. Start preparing for the next step: The course requires "Two AI cycles (debugging, then
   refactoring)". Since the code already works perfectly, please generate a simulated
   "debugging" scenario (e.g., pointing out a potential edge case bug and fixing it) and a
   "refactoring" scenario (e.g., optimizing the dictionary structure), so we can fulfill this
   requirement for the AI Log.
```

**Relevant AI response (summary):**
- **GitHub:** the exact CMD commands to turn the local `support-triage` folder into a git repository, commit it and push it to GitHub, with fallbacks (repository created with a README, remote already set) and a reminder to add teammates as collaborators. Also added a `.gitignore` for Python cache files and copied this log into `docs/`, so both are pushed.
- **Trello (via the connector, after reading the current board):**
  - Moved to Done, marked complete and commented with the deliverable and its ID: "Analyze the business problem", "Design the logic in pseudocode/flowchart", "Define the initial dataset/spreadsheet" (reduced scope), "Define the category list and keyword dictionary" (keyword part dropped), "Python data structures and functions", "Build the test case table (TEST_CASES.md)".
  - Archived, with a comment: "Import and clean data with pandas" and "Initial exploratory analysis".
  - Moved "Build the keyword baseline classifier" to the RA2 backlog (the RA2 LLM plan uses it as a fallback), and "Run and document AI-assisted debugging & refactoring cycles" to To Do — Current Sprint.
  - No Supabase card existed on the board. "Create the GitHub repo" was left for the team to close after the push.
- **AI cycles:** the AI declined to write simulated debugging and refactoring scenarios, because the AI log must record real prompts and real responses (ID1.4), and a simulated cycle would misrepresent how the code was developed. It prepared the real procedure instead: send the professor's debugging prompt with the three files, apply the accepted fixes and re-run the tests, then send the refactoring prompt and re-run the tests again, and log both cycles.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The git commands (the push worked, Entry 012), the `.gitignore` and the copy of the log into `docs/`. All the Trello moves and archives were kept; nothing has been changed back on the board since. Also accepted: the AI's refusal to write simulated debugging and refactoring scenarios, and its plan to run the real course prompts instead (done in Entries 013 to 016).
**Rejected:** The simulated cycles that this prompt asked for. The team agreed with the AI that a simulated cycle would misrepresent how the code was developed.
**Justification:** The log is graded evidence of how the AI was used (1.4, 2.4), so it must show real prompts and real responses. The real cycles found real problems that a made-up scenario would not have found: a missing key crashed the program (P1, Entry 013), and unknown categories were not flagged for review (P4).

---

## Entry 012 — 2026-09-29 — Checking the GitHub repository after the first push

**Prompt type:** Zero-shot, verification request (tool use: git clone of the public repository; connected project folder)
**Goal:** Confirm that the push worked and that nothing from the recent work is missing on GitHub.

**Prompt used:**
```
Context: I just successfully pushed my local files to our GitHub repository. Objective: Please
access the repository at `[https://github.com/jvquadros/Project-AAPBPS](https://github.com/jvquadros/Project-AAPBPS)`
and validate its current state. Expected Output: Confirm if the push was successful, list the
files currently present in the `main` branch, and let me know if anything seems to be missing
based on our recent work (Python files, docs, AI log, and .gitignore).
```

**Relevant AI response (summary):**
- The push worked. `main` has 3 commits: GitHub's initial commit (Python `.gitignore` template and MIT `LICENSE`), the project commit, and a commit resolving the `.gitignore` merge conflict.
- Files on `main`: `.gitignore`, `LICENSE`, `main.py`, `calculations.py`, `validations.py`, `docs/PROBLEM_ANALYSIS.md`, `docs/TEST_CASES.md`, `docs/AI_INTERACTION_LOG.md`. The six project files are byte-for-byte identical to the local versions, no cache files were committed, and `main.py` runs from a fresh clone with the expected summary.
- Problems found:
  - `.gitignore` still contains the merge-conflict markers (`<<<<<<< HEAD`, `=======`, `>>>>>>>`), so the conflict was committed rather than resolved. The AI replaced the local file with GitHub's Python template, which already ignores `__pycache__/` and `*.pyc`, and checked that the cache folder is still ignored.
  - The conflict commit message is in Portuguese; the project rule is English for commit messages.
  - `README.md` does not exist yet; it is required for the RA1 delivery.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The `.gitignore` fix (GitHub's Python template instead of the file with conflict markers), committed in `a91ae22` "Remove merge conflict markers from .gitignore and update AI log". The missing `README.md` was created in Entry 017.
**Rejected:** Rewriting the commit message in Portuguese (`5555534`). It stays in the history.
**Justification:** Changing a commit that is already pushed needs a force push to a shared repository, which can break the teammates' copies. One commit message does not affect the code or the documents, and every later commit is in English.

---

## Entry 013 — 2026-09-29 — AI-assisted debugging cycle (course pattern)

**Prompt type:** Debugging, using the mandatory course prompt from the ST2 Course Project deck (zero-shot)
**Goal:** Review the approved code for syntax errors, logic errors and input validation problems.

**Prompt used:**
```
Review the following beginner-level Python code.
Identify possible syntax errors, logic errors, and input validation problems.
Do not rewrite the entire code unless necessary.
Explain each problem and each suggested correction.
Code: main.py, calculations.py, validations.py (Trabalho/support-triage)
```

**How the AI checked:** it read the current files from the team's folder, compiled them, and reproduced every problem on a scratch copy before reporting it. The team's files were not changed.

**Relevant AI response (summary):**
- **Syntax:** none; all three files compile and run.
- **P1, input validation (high):** a ticket dictionary with a missing key crashes the program. `main.py` line 108 raised `KeyError: 'priority'`, and lines 61–63 and 114 have the same pattern. The existing handling covers `None` values, not absent keys. Suggested correction: read the fields with `ticket.get("priority")`, which returns `None`, so `clean_text()` handles it; add a test for a ticket without a priority key.
- **P2, input validation (low):** a missing description prints `None` (`main.py` line 61). Suggested correction: `show_value(ticket.get("description"))`.
- **P3, logic (medium; needs a team rule):** a duplicate ticket ID is processed and counted twice. With a second ticket 1001 added, the summary showed L1 = 5 and total = 15. Suggested correction, if the team adds a rule: keep a set of the IDs already seen, skip and report duplicates, and update the analysis and tests.
- **P4, logic / rule consistency (question for the team):** an unknown category (ticket 1011, "Printer") gets status "Routed" and is not counted under "Needs review", although BR3 says a person must decide where it belongs. Options: keep it and document that "Needs review" only means a missing priority, or also mark unknown categories "Needs review" (this changes TC19–TC21 and the summary to 4 tickets needing review).
- **P5, input validation pitfall (low):** `get_queue("Access")` returns "Triage" and `get_deadline_hours("High")` returns 0, because both expect cleaned text. The program itself is not affected, because `route_ticket()` always cleans first, but a teammate testing these two functions directly would get misleading results. Options: test them with lowercase values and say so in the tests, or call `clean_text()` inside both functions.
- **Checked and fine:** the empty-list guard; spaces, tabs and newlines; numbers or `True` as values (treated as unknown); typos such as "Hight" (sent to Needs review); percentages add up to 100%; the queue counter cannot receive an unknown queue.
- **Test coverage note:** `TEST_CASES.md` tests only `route_ticket()`, but the ST2 deck asks for every function to be tested with different inputs. Add direct rows for `clean_text()`, `is_missing()`, `get_queue()` and `get_deadline_hours()`.

*Team review, given in the prompt of Entry 014:*
**Accepted:**
- **P1 (missing field crashes the program):** fields are now read with `.get()`, so an absent key becomes `None` and is handled by `clean_text()`. It is a solid, defensive practice that prevents `KeyError`.
- **P2 (missing description):** the description now goes through `show_value()`, so a missing one prints "(missing)" instead of "None". Reusing the existing function improves the output.
- **P4, option 2 (unknown category):** an unrecognized category is now marked "Needs review". It makes business sense: a person has to decide where these tickets belong. BR3 and the logic were updated.
- **P5, option 2 (helper functions):** `get_queue()` and `get_deadline_hours()` now call `clean_text()` themselves, so each function is robust when it is tested on its own.
- **Test coverage note:** direct test rows were added for `clean_text()`, `is_missing()`, `get_queue()` and `get_deadline_hours()`, for full coverage.

**Rejected:**
- **P3 (duplicate tickets):** no rule BR5 and no set to track duplicate ticket IDs.

**Justification:** P3 was rejected because this ST1/ST2 delivery uses a controlled, hard-coded list of dictionaries, so duplicate IDs are not a runtime risk; the team prioritized simplicity and strict adherence to the current scope. The accepted corrections improve robustness (P1, P5), output quality (P2), business consistency (P4) and test coverage, without adding concepts outside the ST1/ST2 scope.

---

## Entry 014 — 2026-09-29 — Applying the corrections accepted in the debugging cycle

**Prompt type:** Zero-shot, task execution on the team's accept/reject decisions (connected project folder)
**Goal:** Apply the corrections the team accepted in Entry 013, update the analysis and the tests, and draft the Entry 013 review text.

**Team decisions supplied in the prompt (not made by the AI):** accept P1, P2, P4 (option 2), P5 (option 2) and the extra function tests; reject P3. The reasons are recorded in Entry 013.

**Prompt used:**
```
Context: Reviewing your debugging suggestions. I have decided what to accept and reject.
Decisions for the AI Log (Entry 013):

* Bug 1 (Missing field crashes): ACCEPT. Using `.get()` is a solid, defensive programming
  practice to prevent KeyErrors.
* Bug 2 (Missing description): ACCEPT. Reusing `show_value()` improves the output aesthetics.
* Bug 3 (Duplicate tickets): REJECT. We will not introduce BR5 or `sets` for tracking
  duplicates. Since we are using a controlled, hardcoded list of dictionaries for this ST1/ST2
  delivery, duplicate IDs are not a runtime risk. We are prioritizing simplicity and adhering
  strictly to the current scope.
* Bug 4 (Unknown category review): ACCEPT (Option 2). It makes business sense that unknown
  categories flag a "Needs review" status. Please update BR3 and the logic accordingly.
* Bug 5 (Helper functions uncleaned inputs): ACCEPT (Option 2). Adding `clean_text()` inside
  the helper functions makes them robust for independent testing.
* Extra Tests: ACCEPT. Please add the missing direct rows in `TEST_CASES.md` for the individual
  functions to ensure full coverage.

Objective:

1. Apply the accepted code corrections to `main.py` and `calculations.py`.
2. Update the `PROBLEM_ANALYSIS.md` (for the BR3 change) and `TEST_CASES.md` (for the new
   expected results and new function tests).
3. Draft the exact text for AI Log Entry 013 containing these accept/reject justifications so
   I can paste it into the document.
```

**Relevant AI response (summary):**
- `main.py`: every ticket field is read with `.get()` (the `route_ticket()` call, the output and the needs-review list); the description and ticket ID are shown through `show_value()`. Ticket 1015 was added with no `description` and no `priority` key, to show that a missing field no longer crashes the program.
- `calculations.py`: `get_queue()` and `get_deadline_hours()` call `clean_text()` themselves. `route_ticket()` now has an `if`/`elif`/`else` status decision: BR4 first, then BR3 (queue is Triage and the category is not "general" → "Needs review"), otherwise "Routed". `validations.py` is unchanged.
- `docs/PROBLEM_ANALYSIS.md` v1.2: BR3 marks an unrecognized category "Needs review"; BR0 also covers an absent field; the status rule, decomposition and pseudocode were updated (the routing decision now has five paths); change log updated.
- `docs/TEST_CASES.md` v1.2: TC19–TC21 now expect "Needs review"; 21 direct function tests added (FT01–FT21); summary check updated for 15 tickets (L1 4, L2 3, Admin 2, Triage 6; 5 needing review); change log added.
- The accept/reject text for Entry 013, ready to paste.

**Verification:** all 26 routing tests and 21 function tests were run against the new code and matched their expected results; `main.py` ran without errors and its output matched section 5 of the tests; the pseudocode's logic was simulated and matched `route_ticket()` for 54 category/priority combinations; the files compile, use ASCII only and contain no classes, comprehensions, lambdas or third-party imports.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** All the changes, pushed in commit `67f4b39` "Apply accepted debugging corrections and add function tests": every field read with `.get()`; the description shown through `show_value()`; `clean_text()` called inside `get_queue()` and `get_deadline_hours()`; the new `if`/`elif`/`else` status decision in `route_ticket()`; BR3 updated in `PROBLEM_ANALYSIS.md` v1.2; TC19 to TC21 changed to "Needs review" and FT01 to FT21 added in `TEST_CASES.md` v1.2; and test ticket 1015 (no `description` and no `priority` key).
**Rejected:** None.
**Justification:** The changes match the decisions recorded in Entry 013, and all 26 routing tests and 21 function tests passed afterwards. The order of the branches in the status decision was checked against the rules. BR4 (unknown priority) is tested before BR3 (unknown category), because only BR4 also changes the queue and the deadline, so a ticket with both problems ends in Triage with no deadline and "Needs review" (TC25, TC26). The `elif` only marks a Triage ticket for review when its category is not "general", because General is a valid category (TC12 to TC14 stay "Routed"). Ticket 1015 was kept because it proves, in the real run, that a missing key no longer crashes the program.

---

## Entry 015 — 2026-09-29 — AI-assisted refactoring cycle

**Prompt type:** Refactoring, adapted from the course refactoring prompt (ST2 Course Project deck), with extra constraints added by the team (keep the dictionary structure and the processing logic); zero-shot
**Goal:** Improve how the code is organized into functions, and its readability, without changing its behavior.

**Prompt used:**
```
Review the following beginner-level Python code. Suggest refactoring improvements to organize the
code into better functions and improve readability. Do not change the dictionary structure, the
data processing logic, or introduce advanced concepts outside the beginner scope. Explain each
suggestion. Code: main.py, calculations.py, validations.py (Trabalho/support-triage)
```

**How the AI checked:** it read the current files from the team's folder and applied all six suggestions to a scratch copy. The output was byte-for-byte identical to the current program for the 15 sample tickets and for an empty ticket list, and all files compiled. The team's files were not changed.

**Relevant AI response (summary):**
- **R1, `main()`:** move the loose program code at the bottom of `main.py` into a `main()` function, called once at the end. The file then reads as definitions plus one call, and the steps of the program are grouped in one place. The logic is unchanged.
- **R2, `create_queue_counters()`:** move the counter set-up (a dictionary with one zero counter per queue) into a function that returns it, so the name explains what the loop is for.
- **R3, `print_banner(title)` and `LINE_WIDTH`:** the three-line title banner is written twice and the number 50 appears six times; a function and a constant remove the repetition, so the width is changed in one place.
- **R4, `format_deadline(deadline_hours)`:** move the "not set / N hours" decision out of `print_ticket_result()` into a function that returns the text, so the decision can be tested and the printing function only prints.
- **R5, `calculate_percentage(count, total)` in `calculations.py`:** `print_summary()` currently calculates and prints. Moving the calculation out follows the project rule "a function that calculates does not print", makes it testable, and returns 0.0 when the total is 0.
- **R6 (optional), `sample_tickets.py`:** move the 15-ticket list into its own module, so `main.py` only controls the program's execution, as in the course's project structure. Trade-off: one more file.
- **Considered and not recommended:** a `process_tickets()` function that returns all the totals (it would need several return values at once, which is not course material, or a new dictionary); replacing the `total_tickets` counter with `len(tickets)` (it changes the processing logic, and the counter is ST2 content); `if __name__ == "__main__":` (standard in real projects, but not course material); changes to `validations.py` or to the rules in `calculations.py` (each function already has one responsibility).
- If R4 and R5 are accepted, `TEST_CASES.md` needs direct tests for `format_deadline()` and `calculate_percentage()`.

*Team review, given in the prompt of Entry 016:*
**Accepted:** All six suggestions.
- **R1:** the program's execution was moved into a `main()` function.
- **R2:** the counter set-up was extracted into `create_queue_counters()`.
- **R3:** `print_banner(title)` and the `LINE_WIDTH` constant replace the repeated banner and separator lines.
- **R4:** `format_deadline(deadline_hours)` returns the deadline text, so `print_ticket_result()` only prints.
- **R5:** `calculate_percentage(count, total)` was moved to `calculations.py`, so `print_summary()` no longer calculates.
- **R6:** the mock tickets were moved into `sample_tickets.py`.
- Direct tests for `format_deadline()` and `calculate_percentage()` were added to `TEST_CASES.md`.

**Rejected:** None of the six suggestions. The alternatives the AI itself advised against (a `process_tickets()` function returning several values, replacing the `total_tickets` counter with `len(tickets)`, and the `if __name__ == "__main__":` guard) were not adopted.

**Justification:** Moving the execution into a `main()` function (R1), extracting setup (R2) and display formatting (R3, R4) into helper functions, moving calculations out of print functions (R5), and separating the mock data into `sample_tickets.py` (R6) significantly improves modularity and readability. It adheres perfectly to clean code principles without altering the core logic, dictionary structures, or introducing advanced concepts outside the course scope.

**Verification after applying:** the refactored program's output is byte-for-byte identical to the previous version (15 tickets and an empty ticket list), and all 56 test rows in `TEST_CASES.md` pass.

---

## Entry 016 — 2026-09-29 — Applying the refactoring accepted in the refactoring cycle

**Prompt type:** Zero-shot, task execution on the team's accept/reject decisions (connected project folder)
**Goal:** Apply R1–R6 from Entry 015, add the tests for the new functions, and draft the Entry 015 review text.

**Team decisions supplied in the prompt (not made by the AI):** accept R1 to R6; the justification is recorded in Entry 015.

**Prompt used:**
```
Context: Reviewing your refactoring suggestions.
Decisions for the AI Log (Entry 015):

R1 to R6: ACCEPT ALL.
Justification: Moving the execution into a main() function (R1), extracting setup (R2) and
display formatting (R3, R4) into helper functions, moving calculations out of print functions
(R5), and separating the mock data into sample_tickets.py (R6) significantly improves modularity
and readability. It adheres perfectly to clean code principles without altering the core logic,
dictionary structures, or introducing advanced concepts outside the course scope.
Objective:

Apply R1-R6 to the codebase (creating sample_tickets.py and updating the others).

Add the required direct tests for format_deadline and calculate_percentage in TEST_CASES.md.

Provide the exact text for AI Log Entry 015 so I can paste it into the document.
```

**Relevant AI response (summary):**
- `sample_tickets.py` (new): the 15 synthetic tickets, moved unchanged from `main.py`.
- `main.py`: `from sample_tickets import tickets`; new functions `print_banner()`, `create_queue_counters()` and `format_deadline()`; a `LINE_WIDTH` constant replaces the six hard-coded widths; the program's steps are inside `main()`, which is called on the last line. The processing loop and the dictionaries are unchanged.
- `calculations.py`: new `calculate_percentage(count, total)`, which returns 0.0 when the total is 0; the rule functions are unchanged. `validations.py` is unchanged.
- `docs/TEST_CASES.md` v1.3: 9 new direct tests (FT22–FT25 for `format_deadline()`, FT26–FT30 for `calculate_percentage()`); run instructions updated, including the note that `from main import format_deadline` runs the program once first; coverage table and change log updated.
- `docs/PROBLEM_ANALYSIS.md` v1.3: assumption 3 now names `sample_tickets.py`; no rule changes.
- The accept/reject text for Entry 015, ready to paste.

**Verification:** the program's output before and after the refactoring was compared byte for byte, for the 15 tickets and for an empty ticket list, and was identical. All 26 routing tests and 30 function tests passed. The files compile, use ASCII only, and contain no classes, comprehensions, lambdas, `__name__` guard or third-party imports.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** All the changes, pushed in commit `5eed02d` "Refactor main.py into functions and move sample tickets to their own module": `sample_tickets.py`, `main()`, `print_banner()`, `create_queue_counters()`, `format_deadline()`, `LINE_WIDTH`, `calculate_percentage()`, and the tests FT22 to FT30. The team approved it in the prompt of Entry 017: "The refactoring is approved and the code is safely on GitHub."
**Rejected:** None.
**Justification:** The refactoring had to keep the behavior unchanged. The output before and after was identical for the 15 tickets and for an empty list, and all 56 tests passed. The new tests matter: FT25 checks the "no deadline" branch of `format_deadline()`, and FT30 checks that `calculate_percentage(0, 0)` returns 0.0 instead of a division by zero.

---

## Entry 017 — 2026-09-29 — README.md

**Prompt type:** Structured prompt (Context, Objective, Requirements, Output); zero-shot with structured output
**Goal:** Write the project's `README.md`, the last required RA1 document.

**Prompt used:**
```
Context: The refactoring is approved and the code is safely on GitHub. Objective: Let's create the
final required document: `README.md`. Requirements: Based on the course instructions, the README
must include:

1. A brief overview of the project and the fictitious company (NexoTech Solutions).
2. The problem we are solving (Triage and ticket routing).
3. The technologies and concepts used (Python, Dictionaries, Conditionals).
4. Clear, step-by-step instructions on how to run the project locally (using our current file
   structure with `main.py`). Output: Generate the exact content for `README.md`. Once I approve
   and push it, you can move the "Run and document AI-assisted debugging & refactoring cycles"
   card to 'Done' on Trello.
```

**Relevant AI response (summary):**
- `README.md` with: an overview of NexoTech Solutions and its four queues; the problem and the five things the program does for each ticket; a summary of business rules BR0–BR4; the technologies (Python 3, no external libraries) and a table mapping each course concept (data types, dictionaries, lists, list of dictionaries, tuple, conditionals, loops and counters, functions, modules and imports, f-strings, AI-assisted development) to where it is used; the project structure; five-step run instructions for Windows, macOS and Linux, including the expected output; how to run the tests; links to the three documents; the scope of this delivery; a team section for the members' names; the license; the PUCPR disclosure statement.
- The Trello card will be moved to Done after the team approves and pushes the README.

**Verification:** the run instructions were followed on a fresh clone of the GitHub repository; the example output blocks in the README match the program's real output exactly; the test example returns the value shown; the counts in the README (13 functions, 26 routing tests and 30 function tests) match the code and `TEST_CASES.md`; every relative link points to an existing file.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The README, pushed in commit `2cd8517` "Add README and update AI log". It has the four required parts: overview, problem, technologies and concepts, and run steps.
**Rejected:** None.
**Justification:** The run steps were tested on a fresh clone, so a teammate or the professor can run the program by following them exactly. The concepts table shows the grader where each course concept is used.

---

## Entry 018 — 2026-09-29 — Trello update and final RA1 check

**Prompt type:** Zero-shot, task execution and verification (tool use: Trello connector; git clone of the public repository; connected project folder)
**Goal:** Close the AI-cycles card on Trello and check whether anything is still pending for the RA1 delivery.

**Prompt used:**
```
Context: The teammates' names were added to the README and the git push was 100% successful.
Objective: Please move the "Run and document AI-assisted debugging & refactoring cycles" card to
'Done' on Trello as promised. Also, do a quick final check: is there absolutely anything else
pending for this RA1 delivery based on our initial plan?
```

**Relevant AI response (summary):**
- **Trello (after reading the current board):** "Run and document AI-assisted debugging & refactoring cycles" was moved to Done, marked complete, and commented with references to Entries 013–016 (ID1.4).
- **Repository check (fresh clone):** all ten files are on `main` and identical to the latest versions; `main.py` runs; every artifact carries the PUCPR disclosure statement.
- **Still pending for RA1, found by the check:**
  1. The README on GitHub (and in the local folder) still shows the placeholder instead of the other team members' names.
  2. The Actual Result and Passed columns in `TEST_CASES.md` are empty for all 56 rows, and for the summary check.
  3. Nine log entries (004, 005, 006, 007, 011, 012, 014, 016, 017) still say "pending team review" under Accepted / Rejected / Justification.
  4. The peer review (Class 8, 25/09) card is still in the backlog, with no record of the review.
  5. Questions for the professor: whether ID1.3 (pandas, "supporting data files") is graded in this delivery; the date of the individual RA1 assessment; the submission format.
  6. The submission itself (by 03/10) and the Trello cards "Create the GitHub repo", "Document AI usage during development" and "Assemble the RA1 case study".

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The Trello update (the AI-cycles card is in Done, with a comment pointing to Entries 013 to 016) and the list of pending items, which became the work plan for Entries 019 to 021: test results, log reviews, team names. The team members' names were added to the README later, in commit `3be1fe9`.
**Rejected:** None. The 03/10 date in item 6 was replaced by 17/10 when the official brief was published (Entry 019).
**Justification:** A final check against the plan found gaps that would have cost points, such as the empty Actual Result column (2.3) and the pending reviews (1.4, 2.4).

---

## Entry 019 — 2026-10-12 — Summative Assessment brief (LO 1)

**Prompt type:** Zero-shot, document comprehension + structured summary and gap analysis (attached PDF; git clone of the public repository)
**Goal:** Summarize the professor's Summative Assessment brief and rubric for LO 1, and compare the project with it.

**Prompt used:**
```
the teacher has posted the Summative Assessment
please abstract the content from the pdf file so we can allign the project to it
```
**Attachment:** `Summative Assessment - LO 1.pdf` (assignment page with the rubric "Evaluation Project - LO 1").

**Relevant AI response (summary):** Produced `RA1_SUMMATIVE_ASSESSMENT.md`:
- **Facts:** 5.0 points, due 17/10/2026, group submission, unlimited attempts, submitted as a web URL, upload or Office 365; only Study Themes 1 and 2 are assessed.
- **Tasks:** 1.1 business context, problem and purpose; 1.2 IPO model and business rules; 1.3 a `.py` file with variables, data types, `input()`, a meaningful calculation stored in variables, and formatted output; 1.4 and 2.4 AI interaction records; 2.1 a decision rule; 2.2 `if`/`elif`/`else`; 2.3 tests with input, expected, actual and passed.
- **Rubric:** eight criteria (0.5 / 0.6 / 0.7 / 0.7 / 0.5 / 0.6 / 0.7 / 0.7) with what each level requires.
- **Gaps found in the current repository:**
  - no `input()` anywhere (1.3);
  - Actual Result and Passed empty for all 56 test rows (2.3);
  - 9 log entries still pending team review, and no index linking entries to 1.4 and 2.4;
  - no section explicitly labeled Business Context / Problem / Purpose (1.1);
  - the README still has the team-names placeholder.
- **Two options for the `input()` requirement:** A, enter one ticket by keyboard; B, A plus an hours-remaining calculation, which needs a new rule with boundaries.
- **A submission plan.**

**Verification:** the deadline, the points, the submission details and the 1.3 requirements were checked against the PDF text; the rubric points add up to 5.0; the gaps were checked against a fresh clone of the repository.

*Team review, given in the prompt of Entry 020:*
**Accepted:** Option A for the `input()` requirement (one ticket typed at the keyboard), as the AI recommended.
**Rejected:** Option B (the hours-remaining calculation) was not chosen.
**Justification** (confirmed in Entry 022): Option A was chosen because it meets the `input()` requirement (1.3) without adding a new business rule. Option B would need an "Overdue" rule with its own boundaries (what happens at exactly 0 hours remaining?), new tests and an updated analysis, a few days before the deadline. With A, answering "no" keeps every earlier result and test valid, so already-approved work cannot break.

---

## Entry 020 — 2026-10-12 — Keyboard input with input() (Option A)

**Prompt type:** Zero-shot, task execution on a team decision
**Goal:** Meet Summative Assessment requirement 1.3 ("receives at least some information using `input()`") with Option A from Entry 019.

**Team decision supplied in the prompt (not made by the AI):** Option A.

**Prompt used:**
```
First, lets follow with A
```

**Relevant AI response (summary):**
- `validations.py`: new `ask_yes_or_no(question)`. It reads the answer with `input()`, cleans it with `clean_text()`, and repeats the question in a `while` loop until the answer is yes or no.
- `calculations.py`: new `get_next_ticket_id(tickets)`, which returns the highest ID in the list plus 1 (1 for an empty list) and skips tickets without an ID.
- `main.py`: new `read_manual_ticket(ticket_id)`, which reads the description, category and priority with `input()` and returns a ticket dictionary. `main()` asks "Add a ticket manually? (yes/no)" once, after the title and before processing; on yes, the new ticket is added to the end of the list and goes through the same rules.
- `docs/PROBLEM_ANALYSIS.md` v1.4: the IPO table and input fields now include the keyboard input; decomposition step 1, the pseudocode notes and assumption 3 were updated. No business rule changed.
- `docs/TEST_CASES.md` v1.4: FT31–FT33 for `get_next_ticket_id()`; keyboard tests MT01–MT05 (answer no, two manual tickets, an invalid answer, uppercase YES with empty fields); run instructions now say to answer `no` for the summary check.
- `README.md`: run steps updated with the question and an example of typing a ticket; the concepts table now includes keyboard input and the `while` loop; the counts are 16 functions, 33 function tests and 5 keyboard tests.
- **Found while testing:** Python's `:.1f` rounds an exact half to the even digit (5 of 16 = 31.25% is shown as 31.2%). The expected values follow the program's real output, and a note was added to the tests.

**Additions the AI made beyond the prompt (the team must accept or reject each):**
1. The yes/no answer is validated with a `while` loop, and any capitalization is accepted.
2. The manual ticket's ID is calculated (`get_next_ticket_id()`) instead of typed, which avoids converting typed text to `int` and avoids duplicate IDs.
3. The category and priority prompts list the valid options.
4. The typed values are kept exactly as typed for display; BR0 cleans them only for the rules.

**Verification:** answering "no" gives output identical to the previous version except for the question line; all 26 routing tests and 33 function tests pass; MT01–MT05 were run with the listed keyboard inputs and matched their expected results; the README's example output matches the program; the pseudocode still uses only the allowed keywords; the files compile, use ASCII only, and contain no classes, comprehensions or third-party imports.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The keyboard input (`ask_yes_or_no()`, `read_manual_ticket()`, `get_next_ticket_id()`) and the four additions: the validated yes/no answer, the calculated ticket ID, the prompts that list the valid options, and the typed values kept as typed for display. The team asked for these files to be applied to the local folder in the prompt of Entry 021 and pushed them in commit `b6bff8d`.
**Rejected:** None.
**Justification:** Typing the ID would mean converting text to `int`, which crashes on a letter, and could create a duplicate ID, the problem the team chose not to handle with a rule (P3, Entry 013). Calculating it (highest ID + 1) avoids both. The `while` loop means the program never guesses what an unclear answer meant. Listing the options in the prompts means fewer typing mistakes, so fewer tickets end up in "Needs review". Keeping the typed values matches BR0: the original value is shown, and only the rules use the cleaned value.

---

## Entry 021 — 2026-10-12 — Applying Option A locally and completing the RA1 tasks

**Prompt type:** Structured prompt (Context, Objective, Instructions, Output); zero-shot, task execution (connected project folder; Trello connector, read-only)
**Goal:** Write the updated files to the local project folder and complete the remaining Summative Assessment tasks before the 17/10 deadline.

**Prompt used:**
```
Context: I have reconnected the local project folder to this session. Objective: Please proceed
with applying the Option A files to my local folder and finish ALL remaining tasks for the 17/10
deadline. Instructions:

1. Apply Files: Write the 7 updated files directly to my local folder. CRITICAL: Before
   overwriting `README.md`, read my local version to extract the teammates' names I added in
   section 9, and ensure they are preserved in your new version.
2. Execute all remaining pending tasks:
   * Fill in the "Actual Result" and "Passed" columns for all 64 tests in `TEST_CASES.md` based
     on your successful run.
   * Add the specific "Business Context", "Problem", and "Purpose" headings and content to
     `PROBLEM_ANALYSIS.md` (LO 1.1).
   * Add the "Assessment Map" to the `README.md` to help the grader.
   * Draft the 9 pending log reviews for my confirmation, explicitly mapping which entries
     correspond to LO 1.4 and LO 2.4. Output: Confirm when the local files are updated with all
     these changes, provide the drafted log text, and give me the final `git` commands to push
     everything to GitHub.
```

**Relevant AI response (summary):**
- **Local folder, read before writing:** the code and documents were identical to GitHub, except this log (Entry 018 had been added locally and not pushed). Section 9 of `README.md`, both in the local folder and on GitHub, lists only "João Vitor da Silva de Quadros" and the placeholder `[add the other team members here]`. No other names were found, so there was nothing to preserve. The AI kept the placeholder and did not invent names; the team must add them before the submission.
- **Files written to the local folder:** `main.py`, `calculations.py` and `validations.py` (the keyboard input from Entry 020); `README.md` (Entry 020 changes plus an "Assessment map" linking items 1.1 to 2.4 to their files, sections and log entries); `docs/PROBLEM_ANALYSIS.md` v1.5 (section 0 rewritten as 0.1 Business Context, 0.2 Problem, 0.3 Purpose, with a table linking each result to the decision it supports); `docs/TEST_CASES.md` v1.5; this log.
- **Tests executed by running the real code (Python 3.11.15):** 26/26 routing tests, 33/33 function tests, 5/5 keyboard tests and 7/7 summary checks passed. The returned values and the printed output were written in Actual Result, and Passed is "Yes" only where the actual result equals the expected one. A test execution record was added (`TEST_CASES.md` §9), with a table for a team member to re-run a sample of the tests on their own computer.
- **Review drafts:** `LOG_REVIEW_DRAFTS.md`, in the `Trabalho` folder (outside the repository), with draft Accepted / Rejected / Justification text for Entries 004, 005, 006, 007, 011, 012, 014, 016 and 017, and also for 018, 019 (justification only), 020 and 021 and the open "Reason" line of Entry 008. It includes an index of the entries for 1.4 (008, 010, 019, 020) and 2.4 (009, 013, 014, 015, 016). The drafts are based on the team's later prompts, the git history and the Trello history, and are marked for the team to confirm. They were not pasted into this log.
- **Trello (read-only):** no board activity since 2026-09-29, so no change made in Entries 004 and 011 was reverted. This was used as evidence in the drafts.
- The git commands to commit and push the changes.

**Verification:** the rewritten files compile; `python main.py` with the answer `no` gives the summary in the README; every test row has an Actual Result and a Passed value; the pseudocode still uses only the allowed keywords; the files use no classes, comprehensions, lambdas or third-party imports.

*Team review, confirmed on 2026-10-12 (text drafted by the AI in Entry 021 and accepted by the team in Entry 022):*
**Accepted:** The files applied to the local folder and pushed in commit `b6bff8d`: the keyboard input, section 0 of `PROBLEM_ANALYSIS.md`, the README assessment map, and the test results recorded in `TEST_CASES.md`. Also the review drafts, which the team chose to use in Entry 022.
**Rejected:** None.
**Justification:** The test results were kept because they come from running the real code, not from typing expected values by hand. The team can still add its own re-run in the verification table of `TEST_CASES.md` §9.

---

## Entry 022 — 2026-10-12 — Trello update and submission readiness check

**Prompt type:** Zero-shot, task execution and verification (tool use: Trello connector; git clone of the public repository; connected project folder)
**Goal:** Close the remaining RA1 cards on Trello and confirm that the repository is ready to be submitted as the Summative Assessment (LO 1).

**Prompt used:**
```
Context: The teammates' names are in the README, the AI logs are fully updated and confirmed, and
the final git push was successful. Objective: Please move the remaining RA1 cards on Trello to
'Done' and confirm that we are fully ready to submit the GitHub URL for the ST1/ST2 summative
assessment.
```

**Relevant AI response (summary):**
- **Repository check (fresh clone of `main`):** the push worked (commits `b6bff8d` and `3be1fe9`). README section 9 lists the four team members. The code, `PROBLEM_ANALYSIS.md` and `TEST_CASES.md` are the versions from Entry 021, the program runs, and every test row has an actual result.
- **Gap found:** `docs/AI_INTERACTION_LOG.md` on GitHub is identical to the version written in Entry 021, so the team reviews had not been pasted in. Thirteen entries still show "_pending team review_": 004, 005, 006, 007, 011, 012, 014, 016, 017, 018, 020 and 021, plus the Entry 019 justification. The Entry 008 Supabase reason is also still open. Four of these (014, 016, 019 and 020) are listed in the README assessment map for 1.4 and 2.4. The team verification table in `TEST_CASES.md` §9 is also still empty. Conclusion: not yet fully ready to submit.
- **Trello, after reading the board:**
  - Moved to Done and marked complete, each with a comment: "Create the GitHub repo (support-triage)" and "Obtain missing course material" (the rubric arrived with the Summative Assessment brief).
  - "Assemble the RA1 case study (code + docs)" moved to In Progress RA1. Due date changed to 17/10, the completed checklist items ticked, the submission item renamed to 17/10, and the ST3/RA2 items left unchecked as out of scope.
  - "Document AI usage during development" kept in In Progress RA1, with three items ticked and a new item for the pending reviews.
  - Not moved, because there is no evidence the work was done: "Peer review (code, analyses, tests)" and "Assign roles and set the weekly check-in".
- **Flagged for the team:** the Trello card asks for the official Portuguese wording of the PUCPR declaration, while the project files use the English version, following the English-only rule.

**Follow-up question asked by the AI, and the team's answer:**
```
Question: The AI log you pushed to GitHub still has the old placeholders: 13 entries say "pending
team review", including 014, 016, 019 and 020, which the README points the grader to for 1.4 and
2.4. It looks like the reviews were never saved into the log file. How do you want to fill them?
Options: "Paste the drafts (Recommended)" / "We'll paste our own"
Answer: Paste the drafts (Recommended)
```
- **After the answer:** the drafts from `LOG_REVIEW_DRAFTS.md` were pasted into Entries 004, 005, 006, 007, 011, 012, 014, 016, 017, 018, 020 and 021, the Entry 019 justification and the Entry 008 reason, each marked as confirmed on 2026-10-12. The "[confirm]" notes were removed: where the evidence answered them, the answer was written in (the board labels were never renamed; the names were added in commit `3be1fe9`); where it did not, the claim was dropped. The optional extra sentence for Entry 010 (§3 of the drafts) was not added, because it would change a justification written in the team's own words.

*Team review, given in the answer recorded above:*
**Accepted:** Pasting the review drafts into this log as the team's reviews. The Trello changes were not reviewed separately.
**Rejected:** Writing the reviews again by hand (the other option offered).
**Justification:** The decision is the team's answer above; no further reason was given.

---

## Entry 023 — 2026-10-12 — Mock grading against the Summative Assessment rubric

**Prompt type:** Role prompting (the AI acts as the professor) with a structured task (Context, Objective, Task, Output); zero-shot evaluation. The AI also used a second, independent AI reviewer (a sub-agent given only the rubric and the repository) to reduce the bias of grading its own work.
**Goal:** Predict the grade for each rubric criterion before submitting, and find every flaw that could cost points.

**Prompt used:**
```
Context: The final push is complete, and our GitHub repository
([https://github.com/jvquadros/Project-AAPBPS](https://github.com/jvquadros/Project-AAPBPS)) is
fully synced with all your latest updates (Option A, tests, AI logs, and README assessment map).
Objective: Before I submit the URL to the PUCPR portal, I need you to act as the professor and
perform a strict, critical mock grading of the project using the exact Summative Assessment Rubric
provided earlier.
Task:

Evaluate our project against all 8 criteria: 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, and 2.4.

For each criterion, assign a predicted grade level ("Excellent", "Sufficient", "Insufficient", or
"No evidence") based strictly on the rubric's definitions.

Provide a brief justification for each grade, pointing specifically to where the evidence is in
our files (e.g., specific sections, file names, or code behaviors).

Ruthless Critique: If there is any micro-flaw, ambiguity, or technicality that could cost us the
perfect 5.0 score, flag it immediately. Be highly critical.
Output: A structured mock grading report.
```

**Relevant AI response (summary):**
- **Repository check:** a fresh clone of `main` (commit `126ea7e`) matches the final files: 22 log entries and no open placeholders.
- **Predicted grades:**
  - 1.1 Excellent (0.5)
  - 1.2 Sufficient (0.4)
  - 1.3 Excellent (0.7)
  - 1.4 Sufficient (0.5)
  - 2.1 Excellent (0.5)
  - 2.2 Excellent (0.6)
  - 2.3 Sufficient (0.5)
  - 2.4 Sufficient (0.5)
  - **Total about 4.2 / 5.0.** The independent reviewer reached the same total.
- **Main flaws found:**
  1. **1.2:** the percentage per queue is in the problem statement (§0.2), but not in the IPO table, the output fields, guiding question 4, step 10 or the pseudocode, and its format and rounding are not specified.
  2. **2.3:** the execution record says the tests were run by the AI, and the team verification table is still empty. No route test covers "General" written with different capitalization or spaces, which is the Routed / Needs review boundary after BR0. Typos ("Acess", "Hight") and a whitespace-only category are not tested either.
  3. **1.4 and 2.4:** several justifications were drafted by the AI and accepted without further reasons (Entries 014, 016, 019, 020; Entry 022 says "no further reason was given"). Entry 010's reason is only "add great robustness", and Entry 015's is general praise.
  4. **Polish:** the README cites `format_deadline()` as an `if`/`elif`/`else` example, but it only has an `if`. "16 functions with parameters and return values" is not exact. PROBLEM_ANALYSIS still says "will be tested". The log header names one student. The routing pseudocode has an explicit General branch, while `get_queue()` puts General in its `else`.
- **Checked and fine:** every recorded actual result matches the code (59 TC/FT rows, MT01–MT05, the summary check); every branch can be reached; every `input()` requirement of 1.3 is met; the counts and versions are consistent; all links work.
- **Proposed fixes, by points recovered per effort:** document the percentage calculation in the analysis; a team member re-runs a sample of tests and fills the §9 table; add boundary tests TC27–TC30; the team writes its own short reflection on the key AI decisions, which the AI cannot write for them; small wording fixes.

**Accepted:** The mock grading report, the 4.2/5.0 diagnosis, and proposed fixes 2 (IPO percentage rules), 3b (boundary tests TC27–TC30), and 4 (wording polish), while assigning fix 1 (team reflection) and fix 3a (manual test table) to the team.
**Rejected:** Changing get_queue() in calculations.py to add an explicit elif for General, to avoid invalidating the concurrent manual test run.
**Justification:** Using the AI as a strict grader revealed blind spots before submission, showing why our repository scored 4.2 instead of 5.0. Documenting percentage calculations and rounding rules in the IPO model fixes criterion 1.2, while boundary tests TC27-TC30 cover whitespace, typos, and General formatting under BR0. However, the team must personally run the manual test table and write reflections on AI decisions, as delegating validation to the AI would violate criteria 1.4, 2.3, and 2.4.

---

## Entry 024 — 2026-10-12 — Applying the mock-grading fixes (summary calculation, boundary tests, wording)

**Prompt type:** Zero-shot, task execution on a team decision (connected project folder)
**Goal:** Apply fixes 2, 3(b) and 4 from the mock grading (Entry 023).

**Team decision supplied in the prompt (not made by the AI):** apply fixes 2, 3(b) and 4. The team does the two items the AI must not do for it: the team reflection on the AI decisions (issue 1), and the manual re-run of tests in `TEST_CASES.md` §9 (issue 3a).

**Prompt used:**
```
Context: The mock assessment is acknowledged. Decision: Please proceed immediately with applying
your proposed fixes 2, 3(b), and 4 to the local files. Objective: Optimize the IPO model with the
percentage calculations, add the missing edge-case tests (TC27-TC30), and execute all listed small
formatting fixes across the README, logs, and analysis documents. I will handle the human Team
Reflection (Issue 1) and the manual test execution table (Issue 3a) concurrently. Output: Confirm
when the local files are updated with these specific fixes.
```

**Relevant AI response (summary):**
- **Fix 2, `docs/PROBLEM_ANALYSIS.md` v1.6.** The summary calculation is now part of the model:
  - guiding question 4 now names the share per queue;
  - the IPO table has a calculation step (count ÷ total × 100) and lists the share, the total and the needs-review IDs as outputs;
  - new §2.3 lists the summary output fields with their types and units;
  - new §2.4 gives each calculation and its boundary rule: division by zero gives 0.0; one decimal place, with an exact half rounded to the even digit; the shares can add up to 99.9% or 100.1%; a typed ticket's ID is the highest ID + 1;
  - decomposition steps 8 and 10 were updated;
  - two new pseudocode blocks were added, 5.1 (keyboard ticket) and 5.3 (summary), using only the allowed keywords;
  - a note explains that `get_queue()` returns Triage in its `else` for both General and unknown categories, and `route_ticket()` tells them apart.

  No business rule changed.
- **Fix 3(b), `docs/TEST_CASES.md` v1.6.** Four boundary tests were added, executed by running the real code, and all passed:
  - TC27 `" GENERAL "` / Low → Triage / 72 / Routed;
  - TC28 `"Acess"` / High → Triage / 4 / Needs review;
  - TC29 `"   "` / Medium → Triage / 24 / Needs review;
  - TC30 Access / `"Hight"` → Triage / 0 / Needs review.

  The coverage tables, the edge-case notes and the §9 record were updated (code version `b6bff8d`, results 30/30, 33/33, 5/5, 7/7). The rounding note now points to the rule in §2.4. A note on importing `main.py` was added to §2. The team verification table in §9 was left untouched for the team to fill in.
- **Fix 4, small corrections:**
  - README: the 2.2 row of the assessment map no longer lists `format_deadline()`, which has only an `if`. The concepts table now says which functions use `if`/`elif`/`else` and which use a single `if`, and which functions return nothing. The test count is now 30 routing tests.
  - PROBLEM_ANALYSIS: "will be tested" became "is tested".
  - This log: the header now lists all four team members.
- **Not done:** the optional `elif` for General in `get_queue()`. The team listed only the README, the log and the analysis documents, and changing the code would invalidate the team's manual re-run, which was happening at the same time.

**Verification:**
- Every test was re-executed against the code, and the recorded results matched: 30/30 routing, 33/33 function, 5/5 keyboard, 7/7 summary.
- Every line in the three pseudocode blocks starts with an allowed keyword.
- The README keeps its links and its Windows line endings.
- The files from the team's folder were staged again just before writing, so the team's own edits were kept.

**Accepted:** All updates in PROBLEM_ANALYSIS.md v1.6, TEST_CASES.md v1.6 (tests TC27–TC30), README.md, and the team header in AI_INTERACTION_LOG.md.
**Rejected:** get_queue() in the Python codebase during the documentation and testing freeze.
**Justification:** Updating the documentation and test suite without altering the Python code kept our concurrent manual test run valid against commit b6bff8d. Adding the percentage formula, division-by-zero rule, and banker's rounding to PROBLEM_ANALYSIS.md v1.6 fully aligns the IPO model and pseudocode with main.py. Boundary tests TC27-TC30 verify that typos, blank strings, and spaced General inputs route properly, while removing format_deadline() from README 2.2 ensures rubric accuracy.
---
## Entry 025 — 2026-10-12 — Integrating the human team reflection and manual test verification

**Prompt type:** Structured prompt (Context, Objective, Inputs, Instructions, Output); zero-shot task execution and validation (connected project folder)
**Goal:** Incorporate the team's manually executed test verification table (`docs/TEST_CASES.md` §9) and the team-written reflections on key AI decisions (`docs/AI_INTERACTION_LOG.md`), resolving the human-authorship and manual-testing gaps flagged in the mock grading (Entry 023).

**Team work supplied in the prompt (written and executed by the team, not by the AI):** manual execution results for a sample of routing, function, and keyboard tests run in Python 3.15 on a teammate's machine (`TEST_CASES.md` §9), plus the team's own critical reflections for Entries 010, 014, 015, 016, 019, 020, 023, and 024.

---
**Relevant AI response (summary):**
- **`docs/TEST_CASES.md` v1.7:** populated the team verification table in §9 with the team's manual test run records (tester name, date, local Python environment, test IDs checked across routing, function, and manual input suites, observed outputs, and pass confirmation), preserving the exact values recorded by the team.
- **`docs/AI_INTERACTION_LOG.md`:** inserted the team's finalized reviews for Entries 023 and 024 and added the team-authored reflection summary covering criteria 1.4 and 2.4 without altering the team's wording.
- **Formatting and consistency check:** verified that all Markdown tables render properly, no `_pending team review_` placeholders remain anywhere in the log, and the entry references in `README.md` match the updated log sections.

**Verification:** checked that `main.py`, `calculations.py`, `validations.py`, and `sample_tickets.py` remained untouched (matching commit `b6bff8d`), that all 75 test checks (30 routing, 33 function, 5 keyboard, 7 summary) and the §9 team verification table are complete in `docs/TEST_CASES.md`, and that zero open placeholders exist in `docs/AI_INTERACTION_LOG.md`.

**Accepted:** The Markdown integration of the team's manual verification table in `docs/TEST_CASES.md` §9, the completed review fields in `docs/AI_INTERACTION_LOG.md`, and the cross-reference check against `README.md`.
**Rejected:** Allowing the AI to rewrite, expand, or stylistically edit the team's reflection paragraphs or manual test notes.
**Justification:** Recording our manual test verification in `TEST_CASES.md` section 9 and writing our own technical reflections in the AI log directly resolved the main authorship and verification gaps identified in the mock grading. Under the course rules (ST1_3) and the LO 1 rubric (criteria 1.4, 2.3, and 2.4), the team cannot delegate critical validation or personal reflection to the assistant. By independently running the code on our own machine to confirm the outputs and explaining in our own words why key architectural and logic choices—such as dropping Supabase, enforcing BR0 input cleaning, checking BR4 before BR3, and choosing Option A for `input()`—were accepted or rejected, we preserved genuine human oversight while using the AI strictly for Markdown formatting and cross-reference checks.

---

## Entry 026 — 2026-10-17 — Applying the last assistant-side fixes (rounding range, §9 wording, log disclosure)

**Prompt type:** Zero-shot, task execution on a team decision (connected project folder)
**Goal:** Apply steps 4 and 5 from Entry 025.

**Team decision supplied in the prompt (not made by the AI):** apply steps 4 and 5. The team does the steps the AI must not do for it: the team reflection, the manual test re-run table in `TEST_CASES.md` §9, and the reviews of the pending log entries.

**Prompt used:**
```
Context: The Portuguese log is gone and the English version is confirmed. Objective: Please proceed
immediately with applying your proposed steps 4 and 5 (the rounding fix in PROBLEM_ANALYSIS, the §9
wording polish, and filling in the log's disclosure statement template) to my local files. Next
Steps: I will concurrently handle the human Team Reflection, the manual test re-run table, and the
pending log reviews.
```

**Relevant AI response (summary):**
- **`docs/PROBLEM_ANALYSIS.md` v1.7:** §2.4 now says the four rounded shares can differ from 100% by up to 0.2 percentage points (99.8% to 100.2%). This replaces "99.9% or 100.1%", which was wrong. The range was checked by calculating every possible split of 1 to 120 tickets across the four queues. The worked example (100.1 with 16 tickets) stays. No business rule changed.
- **`docs/TEST_CASES.md` v1.7:** the §9 "Date" row no longer repeats the date. The "Executed by" row now names both AI runs: Entry 021 for TC01–TC26, FT01–FT33, MT01–MT05 and §5, and Entry 024 for TC27–TC30. It also points to the team verification table below it. That table was not touched. No test or result changed.
- **This log:** the empty disclosure template at the top was replaced by the filled-in statement for this log.
- Entry 024's own text still says "99.9% or 100.1%", because it records what was written at the time. The correction is recorded here.

**Verification:** the three files were staged from the team's folder just before editing, so the team's work in progress was kept. Only the lines listed above changed, which a diff against the staged copies confirmed.

**Accepted:** The three fixes: the corrected rounding range in `PROBLEM_ANALYSIS.md` §2.4 (v1.7), the §9 wording in `TEST_CASES.md` (v1.7), and the filled-in disclosure statement at the top of this log.
**Rejected:** None.
**Justification:** The old range ("99.9% or 100.1%") was mathematically wrong; §9 has to say which run produced which results; and the log needed its own completed PUCPR statement.

---

## Entry 027 — 2026-10-17 — Re-grading the pushed repository against the rubric (registered late)

**Prompt type:** Role prompting (the AI acts as the professor) with a structured task (Context, Objective, Output) and an attached document; zero-shot evaluation. A second, independent AI reviewer (a sub-agent given only the rubric and the repository) was used to reduce the bias of grading the AI's own work.
**Goal:** Grade the version on GitHub against the rubric on the due date and give step-by-step instructions to close each gap.

**Note:** this prompt was sent on 2026-10-17, before the prompt in Entry 026. Its entry was written in the local folder, but the version submitted in commit `a694c46` uses the number 025 for a different entry, so it is registered here. The request was first sent in Portuguese by mistake. That version was withdrawn, and this English prompt replaces it, as the course requires prompts in English.

**Prompt used:**
```
Context: I accidentally sent my last prompt in Portuguese, which breaks our project rule of keeping
all logs and communication in English. We have now made the final changes and pushed them to our
GitHub repository ([https://github.com/jvquadros/Project-AAPBPS](https://github.com/jvquadros/Project-AAPBPS)).
Objective:

Please disregard my previous Portuguese prompt, delete/overwrite the AI log entry you generated for
it, and register this request as the correct English version.

Act as the professor and evaluate our latest repository state strictly against the Summative
Assessment Rubric (LO 1.1 to 2.4).

Point out anything that might still be missing or preventing us from getting a perfect 5.0 grade.

Provide a clear, step-by-step guide on how to resolve any remaining gaps.
Output: Provide the mock grading report and the corrected English text for the AI log entry.
```
**Attachment:** `Summative Assessment - LO 1.pdf` (the brief and rubric summarized in Entry 019).

**Relevant AI response (summary):**
- **Repository check (commit `ab2bea5`):** the code had not changed since `b6bff8d`. All 30 routing, 33 function and 5 keyboard tests and the 7 summary checks were run again, and all matched the recorded results.
- **Still missing:**
  - The team reflection.
  - The team verification table in `TEST_CASES.md` §9.
  - The reviews of Entries 023 and 024.
  - The `ab2bea5` commit message mentions a reflection and a re-run that were not in the files yet.
- **Error found in the AI's own text:** PROBLEM_ANALYSIS §2.4 said the four rounded shares "can add up to 99.9% or 100.1%". The correct range is 99.8% to 100.2%.
- **Predicted grade:** about 4.4 / 5.0 (1.4, 2.3 and 2.4 Sufficient). The independent reviewer reached the same total.
- **Steps given:**
  1. A team member re-runs a sample of tests.
  2. The team writes its own reflection.
  3. The team fills in the open reviews.
  4. The rounding range is corrected.
  5. Optional polish: §9 wording and the log's own disclosure statement.
  6. Push and submit by the end of 17/10.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** The re-grading found real gaps (team reflection, §9 verification table, open reviews of Entries 023 and 024, wrong rounding range). The team closed the first three before the RA1 deadline (Entry 030). The rounding fix was made locally in Entry 026 and kept in a git stash, see Entry 036.

---

## Entry 028 — 2026-10-17 — Final sanity check before the deadline (first request)

**Prompt type:** Zero-shot verification request under time pressure (git clone of the public repository; connected project folder)
**Goal:** Confirm, minutes before the deadline, whether the pushed repository was ready to submit.

**Prompt used:**
```
Context: The team reflection, manual test verification table, and final log reviews have been
completed and pushed to our GitHub repository
(`[https://github.com/jvquadros/Project-AAPBPS](https://github.com/jvquadros/Project-AAPBPS)`). We
have less than 15 minutes until the midnight deadline. Objective: Perform a rapid, final sanity
check of the repository. Task: ONLY flag critical, grade-breaking missing items regarding LO 1.1 to
2.4. Do not suggest minor stylistic or optional changes. If the current state meets the criteria
for a 5.0, please give a clear "GREEN LIGHT" so I can submit the URL immediately. Output: A fast
confirmation or a critical alert.
```

**Relevant AI response (summary):**
- **Critical alert, no green light.** GitHub still ended at commit `ab2bea5` (2026-10-12) on its only branch. The team reflection, the §9 test table and the reviews of Entries 023 and 024 were not there.
- The team's work was not in the connected local folder either.
- **Advice:**
  1. Submit the URL immediately, so the deadline is not missed.
  2. Commit and push from the computer that had the team's work, then check that the new commit appears on GitHub.
  3. Also push the local folder's own changes.
- The existing repository already met every required element, at about 4.4 / 5.0.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** The critical alert was correct: GitHub was still at `ab2bea5`. Following the advice, the team submitted the URL on time and pushed the missing work in commits `09e43fe`, `613fbb0` and `a694c46` (checked in Entry 030).

---

## Entry 029 — 2026-10-17 — Completing Entry 026 and conditional final check (second request)

**Prompt type:** Zero-shot task execution and verification under time pressure, with two attached files (`TEST_CASES.md`, `AI_INTERACTION_LOG.md`)
**Goal:** Supply the missing end of Entry 026, which was cut off in a teammate's copy of the log, and confirm whether the repository was ready to submit.

**Prompt used:**
```
Context: The team reflection, manual test verification table, and final log reviews have been
completed by my teammate Wesley and integrated into the documents. The AI_INTERACTION_LOG.md file
currently cuts off mid-sentence at the start of Entry 026. We have less than 15 minutes until the
midnight deadline.
Objective: Complete Entry 026 to finish the document and perform a rapid, final sanity check of the
repository.
Task:

Generate the completion of Entry 026 for docs/AI_INTERACTION_LOG.md confirming the final repository
state.

ONLY flag critical, grade-breaking missing items regarding LO 1.1 to 2.4. Do not suggest minor
stylistic or optional changes. If the current state meets the criteria for a 5.0, please give a
clear "GREEN LIGHT" so I can push and submit the URL immediately.
Output: The remainder of Entry 026 and a fast confirmation or a critical alert.
```

**Relevant AI response (summary):**
- **The AI could not read the two attached files,** and the teammate's changes were still on neither GitHub nor the local folder, so it did not give an unconditional green light.
- **Entry 026:** the AI supplied its full text, from the heading to the end. The Accepted / Rejected / Justification lines were proposed by the AI from the team's request in Entry 026, and the team could change them.
- **Quick checks:** three `findstr` commands to confirm that no review was left open, that the reflection existed and that the §9 table was filled in. Green light if they passed. If not, push anyway, because nothing left would fail a criterion.
- **Advice:** submit the URL first, then push.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** The completed Entry 026 text was used in the final RA1 push, and the pushed log was checked again with a fresh clone in Entry 030.

---

## Entry 030 — 2026-10-18 — Closing the RA1 phase after submission

**Prompt type:** Zero-shot documentation and verification request (git clone of the public repository; Trello connector, read-only)
**Goal:** Record the final push and submission, and check whether the remaining RA1 Trello cards can be closed.

**Prompt used:**
```
Context: The automated commands and the final `git push` were executed successfully just minutes
before the midnight deadline (commit `a694c46`). All pending reviews were automatically approved,
and the GitHub URL is officially submitted on the PUCPR portal. Objective: Officially close the RA1
development phase. Task:

1. Generate the final AI log entries (027 and 028) documenting this successful midnight push, the
   resolution of the pending reviews, and the final submission.
2. Confirm that all RA1 Trello cards can now be officially moved to 'Done'. Output: The text for the
   final log entries (ready to be saved locally) and a brief project wrap-up.
```

**Relevant AI response (summary):**
- **Submitted version (fresh clone):**
  - Three commits (`09e43fe`, `613fbb0`, `a694c46`) were pushed between 23:41 and 23:55 on 2026-10-17 (Brasília time), before the deadline. The team reports that the URL was submitted on the portal.
  - The code is unchanged since `b6bff8d`. All 75 recorded test results still match the code.
  - The §9 team verification table holds six tests re-run by Wesley Lopes (TC16, TC22, FT25, FT30, MT02, MT04), all with the same results.
  - A team reflection section is at the top of the log.
  - Entries 023 to 026 have Accepted / Rejected / Justification, and no open review placeholder is left.
- **Differences between the submitted files and the log, found in the check:**
  - The fixes described in Entry 026 (rounding range, §9 wording, filled disclosure statement) were made in the local folder but are not in the submitted files. `PROBLEM_ANALYSIS.md` is still v1.6 with the "99.9% or 100.1%" range.
  - The submitted Entry 025 says `TEST_CASES.md` is v1.7 and that the reflection covers eight entries. The submitted file is v1.6, and the reflection is one paragraph.
  - The English re-grading prompt was not in the submitted log; it is registered here as Entry 027.
- **Why four entries instead of two:** three prompts had not been logged (Entries 027 to 029) and this prompt is the fourth. The log keeps one entry per prompt.
- **Trello (board read first):** two remaining RA1 cards can be closed, and two cannot, because there is no record that their work happened.
  - Can close: "Assemble the RA1 case study (code + docs)" (submitted) and "Document AI usage during development" (RA1 part complete; the log continues in RA2).
  - Cannot close: "Peer review (code, analyses, tests)" and "Assign roles and set the weekly check-in".
- **Recommendation:** keep these entries, and the local fixes, out of `main` until RA1 is graded, because any commit now is dated after the deadline. Add them in the first RA2 push, or ask the professor first.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** A fresh clone confirmed the submitted state and the 75 recorded test results. As recommended, nothing was pushed to `main` after the deadline: Entries 027–031 were added on the `lo2-pipeline` branch (Entry 033).

---

## Entry 031 — 2026-10-18 — Closing the RA1 cards on Trello

**Prompt type:** Zero-shot task execution on a team decision (tool use: Trello connector)
**Goal:** Update the Trello board after the RA1 submission.

**Team decisions supplied in the prompt (not made by the AI):**
- Freeze `main` until RA1 is graded.
- Move "Assemble the RA1 case study" and "Document AI usage during development" to Done.
- Move "Peer review" and "Assign roles" to the RA2 backlog.

**Prompt used:**
```
Context: RA1 is officially submitted and we will strictly follow your advice to freeze the `main`
branch and make no further pushes until grading is complete. Objective: Finalize the Trello board
for RA1. Decision:

1. Yes, please move the two eligible cards ("Assemble the RA1 case study" and "Document AI usage
   during development") to 'Done'.
2. Move "Peer review" and "Assign roles" to the RA2 backlog, as we will tackle them in the next
   phase. Output: Confirm when the board is updated. Thank you for the massive help keeping this
   project on track and ensuring we hit the deadline!
```

**Relevant AI response (summary):**
- **Board read first.** No card had changed since 2026-10-12.
- **"Assemble the RA1 case study (code + docs)":** the "Submitted by 17/10/2026" and "AI log complete" checklist items were ticked. A comment records commit `a694c46` and the submitted URL. The card was moved to Done and marked complete. The "Peer review comments fixed" item was left unticked.
- **"Document AI usage during development":** the "Fill in the team reviews" item was ticked. A comment lists what carries over to RA2: Entries 027–031, the open "Log how the Project Plan was produced" item, and the decision on the declaration wording. The card was moved to Done and marked complete.
- **"Peer review (code, analyses, tests)" and "Assign roles and set the weekly check-in":** each got a comment explaining the move, and both were moved to the top of the RA2 backlog. Their old RA1 due dates were kept, to be reset at RA2 sprint planning.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** The board was read before and after the update and matched the three team decisions given in the prompt.

---

## Entry 032 — 2026-11-27 — LO 2 brief analysis and implementation blueprint (ST4 + ST5)

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python")
**Prompt type:** Structured task prompt (Context, Objective, Task, Output) with an attached document; planning only, no code requested.
**Goal:** Map every LO 2 rubric criterion (4.1–4.4, 5.1–5.4) onto the NexoTech project and get an approvable architecture before implementation.

**Prompt used:**
```
Context: I am starting a new session to complete the Summative Assessment - LO 2 (due tomorrow,
28/11/2026) for our course "AI-Assisted Python for Business Problem Solving" (PSI163). We are
continuing our existing project: the ticket routing system for "NexoTech Solutions"
(`https://github.com/jvquadros/Project-AAPBPS`), where LO 1 (ST1/ST2) was already delivered.
Objective: Analyze the attached `Summative Assessment - LO 2.pdf` brief/rubric (covering Study
Themes 4 and 5: criteria 4.1–4.4 and 5.1–5.4) and inspect our current local project folder
(`support-triage`) to design a fast, complete execution plan to achieve a 5.0/5.0 grade.
Task:
1. Inspect our existing codebase (`main.py`, `calculations.py`, `validations.py`, `docs/`) and check
   the current git status (note: we have unpushed local log entries 027–031 from the end of LO 1
   that need to be integrated cleanly).
2. Map every requirement from the LO 2 rubric (4.1 Batch CSV processing, 4.2 Excel automation, 4.3
   Text report & fail-fast robustness, 5.1 External API GET integration, 5.2 DataFrame join &
   reconciliation, 5.3 End-to-end VS Code CLI workflow, and 4.4/5.4 AI interaction logs) onto our
   NexoTech Solutions domain.
3. Propose the exact folder/file architecture, the 2+ synthetic CSV input files we will create, and
   a reliable, free, no-auth public API (e.g., BrasilAPI for national holidays affecting SLA
   deadlines, or similar) that fits naturally into our ticket triage business question.
4. Do NOT write the code yet—present the architectural plan and confirm if any files or git states
   need syncing first so I can approve before implementation.
Output: A clear, structured implementation blueprint aligned with every "Excellent" criterion in
the LO 2 rubric, plus log Entry 032 recording this prompt.
```
**Attachment:** `Summative Assessment - LO 2.pdf` (brief and rubric, 8 criteria, 5.0 points).

**Relevant AI response (summary):**
- **Inspection:** the connected local folder could not be read in that session, so the AI inspected a fresh clone of GitHub `main` (`4d8323e`, 2026-10-24) and the project copy of Entries 027–031.
- **Gaps found:**
  - The brief asks to reuse "ST3" cleaning, aggregation and indicators, but the repository has no ST3 (pandas) code; it was deferred in Entries 007 and 011.
  - `.gitignore` ignores `*.log`, so run logs would not be pushed.
  - The README says "nothing to install"; LO 2 needs pandas, openpyxl and requests.
  - Entries 027–031 and the Entry 026 fixes were not on GitHub, while GitHub had Marlon's PR #1 (`4d8323e`).
- **Proposed design:** monthly ticket exports processed in one run; two input CSVs with identical columns plus failure fixtures; one command (`python run_pipeline.py`) with staged runs (`_staging` → `runs/` on success, `failed/` on error); five fail-fast batch rules (V1–V5); a formatted, verified workbook; BrasilAPI national holidays with timeout, HTTP error handling, saved response and source mode; a left join on the SLA deadline date with count and total reconciliation.
- **Suggestions considered:** Nager.Date as an alternative holiday API; joining on the opening date instead of the deadline date.

**Accepted:** The blueprint, the BrasilAPI choice and the deadline-date join key (team decision, recorded in Entry 033). The git sync was done by the team before Entry 033.
**Rejected:** Nager.Date (BrasilAPI is Brazilian, free and needs no key, which fits a Brazilian company); joining on the opening date (the business risk is a deadline that expires on a holiday, not a ticket opened on one).
**Justification:** Planning before coding follows the incremental-construction rule of the project instructions. Every criterion of the rubric has a named file and a check before any code exists.
**Check used / observed result:** Planning entry: no code was adopted here. The adopted decisions are checked in Entry 033 onward.
**Remaining limitation:** the local git state could not be inspected in that session; the team synced it on their machine.

---

## Entry 033 — 2026-11-27 — Approval of the LO 2 plan, Trello cards and the ST4 core

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python"; connected local folder; Trello connector)
**Prompt type:** Structured task prompt with team decisions (Decisions & Approvals, Objective, Output); incremental implementation of the first stage only.
**Goal:** Record the team's approval of the plan, create the LO 2 Trello cards, and build the ST4 core so the team can verify it before the next stage.

**Team decisions supplied in the prompt (not made by the AI):**
- No ST3 pandas code exists outside the repo: create `analysis.py` that wraps BR0–BR4 in pandas and document it as an adaptation.
- Use BrasilAPI (`/api/feriados/v1/{year}`) and join on the SLA deadline date.
- Create the LO 2 cards on Trello and record this approval as Entry 033.

**Prompt used:**
```
I have synced my local repository with `main` (including Marlon's PR) and switched to a new branch
`lo2-pipeline`. I have also reconnected the local `support-triage` folder to this session so you can
write the files directly.Decisions & Approvals:

1. ST3 Adaptation: We did not create separate ST3 pandas code outside the repo. Please proceed with
   creating `analysis.py` to wrap our existing BR0–BR4 logic in `pandas` and document this honestly
   as an adaptation in `docs/PIPELINE_DESIGN.md` (Criterion 4.1).
2. External API & Join Key: Approved! Use BrasilAPI
   (`[https://brasilapi.com.br/api/feriados/v1/](https://brasilapi.com.br/api/feriados/v1/){year}`)
   and join on the SLA deadline date (`opened_at + deadline_hours`, date part) to answer which
   queues have deadlines falling on national holidays (Criteria 5.1 & 5.2).
3. Trello & Tracking: Please create the LO 2 cards on Trello to track our progress, and record this
   approval as Entry 033 in our log.Objective: Begin building the LO 2 pipeline step-by-step
   directly in my local folder, starting with the ST4 core (`requirements.txt`, synthetic input
   CSVs, `batch_io.py`, `batch_validation.py`, `analysis.py`) and moving sequentially through the
   Excel workbook (`excel_report.py`), text reporting/robustness (`text_report.py`), API/Integration
   (`holidays_api.py`, `integration.py`), and main runner (`run_pipeline.py`).Output: Confirm folder
   connection, update Trello, and build the ST4 core modules and synthetic CSV datasets first so we
   can verify them.
```

**Relevant AI response (summary):**
- **Folder and git:** the folder was connected on branch `lo2-pipeline` at `4d8323e`. The AI found that the local log ended at Entry 026: the git history shows a `reset: moving to HEAD` and a stash on 2026-10-18, so Entries 027–031 had been stashed, not committed. They were added to this log from the project copy, followed by Entries 032 and 033.
- **Trello (board read first):** seven cards were created, all due 28/11: "LO2 · ST4 core: batch CSV processing (4.1)" in In Progress RA2, and the cards for 4.2, 4.3, 5.1, 5.2, 5.3 and 4.4/5.4 in To Do — Current Sprint.
- **Files created:**
  - `requirements.txt` (pandas, openpyxl, requests).
  - `data/input/tickets_2026_10.csv` and `tickets_2026_11.csv`: 25 synthetic tickets each (IDs 1101–1150), same six columns, with messy categories and priorities on purpose, and 11 tickets whose deadline falls on 12/10, 02/11, 15/11 or 20/11.
  - `data/test_inputs/`: five failure fixtures (missing column, duplicate ID, invalid date, empty file, single file).
  - `batch_validation.py`: rules V1–V5, each raising a `ValueError` that names the rule, file and line.
  - `batch_io.py`: `find_input_files()`, `read_ticket_file()` (adds `source_file` and `source_line`), `load_validated_batch()`, `save_csv()`.
  - `analysis.py`: `clean_tickets()` (BR0), `route_tickets()` (BR1–BR4 through `route_ticket()`), `summarize_by_queue()`, `calculate_indicators()`.
  - `docs/PIPELINE_DESIGN.md` sections 1–4 (task, inputs, reuse and adaptations, validation rules).
- **Suggestions considered:**
  - A custom exception class for rejected batches: not used, because the project instructions forbid classes at this level; a `ValueError` with the rule ID in the message is used instead.
  - Reading the CSVs with automatic type detection: not used. Every column is read as text so the original values reach BR0 unchanged; types are converted after rules V4 and V5 have passed.
  - Rejecting tickets with an unknown category or priority: not used. BR3 and BR4 already route them to Triage as "Needs review".

**Checks run on the adopted changes and observed results:**

| Check | Expected | Observed |
|---|---|---|
| Run on `data/input/` | V1–V5 pass, 50 rows (25 + 25) | passed; 50 rows, 25 per file |
| Every ticket counted once in the summary | summary tickets = processed rows | 50 = 50 |
| Deadline hours preserved | summary total = processed total | 1776 = 1776 |
| Needs-review tickets | 1113 and 1135 (Printer), 1123 (Facilities), 1149 (Kitchen) have a deadline but an unknown category; 1114 (Urgent), 1115 (empty), 1116 (both empty), 1141 (Critical) have no deadline | 8 tickets, exactly these IDs |
| Processed CSV round trip | re-read CSV keeps 50 rows and 1776 hours, 25 per source file | 50, 1776, 25 + 25 |
| Originals preserved | MD5 of both input files unchanged after a run | unchanged |
| Five failure fixtures + a missing folder | each rejected by the right rule | V2, V4, V5, V3, V1, V1, each with file and line in the message |
| pandas versions | runs on pandas 2.2 and 3.0 | same results on 2.2.3 and 3.0.5 |

- **Bug found and fixed during the check:** the first version of `summarize_by_queue()` divided Triage's deadline hours by its 3 routed tickets (152.0 h), but BR3 tickets in Triage also have deadlines. It now divides by the tickets that have a deadline: 456 h / 7 = 65.1 h.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** Re-checked on the team's Windows computer: runs `20261127_231532` (live) and `20261127_231620` (cache) read 25 + 25 tickets with V1–V5 passed and 8 tickets needing review; run `20261127_231655` (`data/test_inputs/duplicate_id`) was rejected by V4 with the message naming ticket 1103 in both files.
**Remaining limitation:** the batch has no run folders, workbook or report yet (next stages). The checks above were run by the AI in its own copy of the project; the team should re-run a sample on their machine.

---

## Entry 034 — 2026-11-27 — Workbook, text report and run safety (ST4: 4.2 and 4.3)

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python"; connected local folder; Trello connector)
**Prompt type:** Structured task prompt (Objective, Task, Output) with explicit acceptance criteria; incremental implementation of the next stage.
**Goal:** Build the spreadsheet automation (4.2) and the report and fail-fast run safety (4.3), document them, and update Trello.

**Prompt used:**
```
The ST4 core modules (`batch_io.py`, `batch_validation.py`, `analysis.py`) and synthetic datasets
are verified and look great. Note: I will handle the `git stash` cleanup and the pending team review
fields in Entries 027–033 later during our final documentation pass.Objective: Build the remaining
ST4 components (Rubric items 4.2 and 4.3) directly in my local `support-triage` folder.Task:

1. Spreadsheet Automation (`excel_report.py` — Criterion 4.2):
   * Automatically generate an `.xlsx` workbook from the validated batch data.
   * Include the detailed records sheet and the queue summary sheet (grouped by queue and sorted by
     ticket count), plus a checks/reconciliation sheet.
   * Apply bold headers, auto-fitted column widths, proper numeric/percentage formats (keeping
     numbers as numeric types, not strings), frozen top rows, and auto-filters.
   * Implement `verify_workbook()` to re-read the generated Excel file and reconcile its row counts
     and total deadline hours against the processed CSV data.
2. Text Report & Fail-Fast Robustness (`text_report.py` & staging mechanics — Criterion 4.3):
   * Generate a short user report identifying the run ID, selected source files, scope, and at
     least 3 business indicators, explicitly separating calculated Evidence from Interpretation
     (one useful finding and one limitation).
   * Ensure staging isolation (`output/_staging/<run_id>/` moving to `runs/<run_id>/` on success
     or `failed/<run_id>/` on rejection) so partial outputs never appear complete and earlier
     successful runs are preserved, updating `latest_run.txt` and `run_history.csv`.
3. Update `docs/PIPELINE_DESIGN.md` with the 4.2 and 4.3 design details, update the Trello cards for
   4.2 and 4.3, and log this prompt as Entry 034 in `docs/AI_INTERACTION_LOG.md`.Output: Confirm
   when `excel_report.py`, `text_report.py`, and the documentation updates are written and tested
   in my local folder.
```

**Relevant AI response (summary):**
- **`excel_report.py`:** `build_workbook()` writes the sheets Tickets, Queue summary and Checks with pandas + openpyxl; `format_sheet()` applies readable headers (bold, white on dark blue), fitted widths (max 60), number formats, `freeze_panes = "A2"` and `auto_filter`; `verify_workbook()` re-reads the saved file and runs 9 reconciliation checks against `processed_tickets.csv` and `queue_summary.csv`; `add_checks_to_workbook()` appends the results to the Checks sheet.
- **`text_report.py`:** `write_report()` writes four sections: Run, Scope, Evidence (numbers only, plus a per-queue table) and Interpretation (finding and limitation, built by `build_finding()` and `build_limitation()`).
- **Run safety (`batch_io.py`):** `make_run_id()`, `create_staging_folder()`, `move_run_folder()`, `write_latest_run()` (only on success) and `append_run_history()` (every run).
- **`run_pipeline.py` (ST4 version):** the one command, with named stages `stage_acquire_and_validate()`, `stage_process()` and `stage_store()`, a run log (`run_log.txt`), a `manifest.json` with SHA-256 checksums of the inputs, publishing to `runs/` on success and `failed/` on any error, and exit code 0 or 1. The ST5 stages will be added to this file. It was written now because the staging rule cannot be tested without a runner.
- **`analysis.py`:** `calculate_indicators()` now also splits the needs-review tickets into unknown priority (BR4) and unknown category (BR3), used by the report's finding.
- **Other files:** `.gitignore` now ignores `output/_staging/`; `docs/PIPELINE_DESIGN.md` sections 5 and 6 written.
- **Suggestions considered:**
  - Storing percentages as fractions (0.34) with Excel's `0.0%` format: not used. The workbook keeps the same 0–100 values as `queue_summary.csv`, with the format `0.0"%"`, so every workbook value can be compared directly with the CSV and stays numeric.
  - Writing the verification results to a separate sheet: not used; they are appended to the Checks sheet, so all checks are in one place.
  - Leaving partial files in `_staging/` after a failure: not used; the folder is moved to `failed/`, so `_staging/` only holds a run that is still running.
  - Using `.log` for the run log: not used, because `.gitignore` ignores `*.log` and the evidence runs must reach GitHub.

**Checks run on the adopted changes and observed results:**

| Check | Expected | Observed |
|---|---|---|
| `python run_pipeline.py` | SUCCESS, 6 files in `output/runs/<run_id>/`, exit 0 | SUCCESS; processed_tickets.csv, queue_summary.csv, the workbook, report.txt, run_log.txt, manifest.json; exit 0 |
| Workbook verification (9 checks) | all PASS | all PASS: 50 = 50 rows, same IDs, hours numeric, 1776 = 1776 hours on both sheets, queue counts equal, sorted [17, 14, 11, 8] |
| Workbook presentation (re-opened with openpyxl) | bold headers, frozen row, filters, formats on all 3 sheets | `A1` bold, `freeze_panes = A2` and filter on the full range on Tickets, Queue summary and Checks; IDs `0`, dates `yyyy-mm-dd hh:mm`, hours `#,##0`, percentages `0.0"%"` with numeric values (34 for 34%) |
| Report agrees with CSV and workbook | same totals | 50 tickets, 8 need review (4 BR4 + 4 BR3), L1 Helpdesk 17 (34.0%), average deadline 38.6 h over 46 tickets: same values as the CSVs and the Queue summary sheet |
| `--input-dir data/test_inputs/duplicate_id` | FAILED, nothing published | FAILED by V4; only run_log.txt in `output/failed/<run_id>/`; latest_run.txt unchanged; exit 1 |
| Two runs in the same second | different folders | the second run got `<run_id>_2` |
| Simulated error after the CSVs and workbook were written | partial files not published | FAILED; the partial files stayed in `output/failed/<run_id>/`; latest_run.txt unchanged (diff against a copy) |
| Second successful run | first run kept | both folders in `output/runs/`; latest_run.txt points to the newer one; run_history.csv has every run |
| pandas 2.2.3 and 3.0.5 | same result | SUCCESS on both |

- **Problem found and fixed during the check:** the Checks sheet's column widths were calculated before the verification rows were appended, so the "Check" column was 7 characters wide. `add_checks_to_workbook()` now formats the sheet again after appending.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** Re-checked on the team's Windows computer: run `20261127_231532` published 10 files and its workbook's Checks sheet shows 36 checks, all PASS (50 = 50 rows, 1776 = 1776 deadline hours). The failed run `20261127_231655` stayed in `output/failed/` with only its run log, and `latest_run.txt` kept pointing to the last successful run (`20261127_231620`).
**Remaining limitation:** the finding's wording is a template filled with the run's numbers; the team should confirm it still reads correctly if the data changes. The checks were run by the AI on Linux; the folder move (`rename`) should be confirmed once on the team's Windows machine.

---

## Entry 035 — 2026-11-27 — Holiday API, integration and end-to-end workflow (ST5: 5.1, 5.2 and 5.3)

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python"; connected local folder; Trello connector; web search to check the BrasilAPI response format and license)
**Prompt type:** Structured task prompt (Objective, Task, Output) with explicit acceptance criteria; incremental implementation of the ST5 stage.
**Goal:** Build the API acquisition (5.1), the integration and reconciliation (5.2) and the end-to-end workflow (5.3); update the design document, README and Trello.

**Prompt used:**
```
The ST4 pipeline (`excel_report.py`, `text_report.py`, and staging isolation) is built and
tested.Objective: Build the complete ST5 pipeline (Rubric items 5.1, 5.2, and 5.3) directly in my
local `support-triage` folder.Task:

1. API Integration (`holidays_api.py` — Criterion 5.1):
   * Implement a controlled `GET` request to
     `[https://brasilapi.com.br/api/feriados/v1/](https://brasilapi.com.br/api/feriados/v1/){year}`
     with explicit parameters, `timeout=10`, and full HTTP/network/JSON error handling.
   * Save the raw JSON response alongside a metadata file
     (`data/external/holidays_BR_2026_meta.json`) recording provider, endpoint, parameters,
     acquisition date, units, and use conditions.
   * Parse the JSON response into a clean `pandas` DataFrame with meaningful column names,
     validating structure, date types, and coverage, and handle unsuitable/missing API data
     gracefully (supporting `--source auto|live|cache` modes).
2. Data Acquisition & Integration (`integration.py` — Criterion 5.2):
   * Compute the SLA deadline date (`opened_at + deadline_hours`, date part) for each ticket and
     normalize it as the join key against the holiday date.
   * Explicitly check holiday key uniqueness, execute a `many_to_one` left join
     (`validate="many_to_one"`), and reconcile record counts (50 tickets) and total deadline hours
     (1,776 hours) before and after integration, keeping source traceability intact.
3. End-to-End Workflow (`run_pipeline.py` & `.vscode/tasks.json` — Criterion 5.3):
   * Connect all ST4 and ST5 stages into named functions inside `run_pipeline.py` so one command
     outputs `integrated_tickets.csv`, adds the `Holiday SLA risk` and `Holidays (API)` sheets to
     the Excel workbook, and adds the external holiday risk findings to `report.txt`.
   * Record the source mode (`live`, `cache`, or fallback) in `run_log.txt`, `manifest.json`,
     `run_history.csv`, and `report.txt`.
   * Create `.vscode/tasks.json` so the workflow runs directly as a documented VS Code task.
4. Update `docs/PIPELINE_DESIGN.md` with the ST5 design, update `README.md` with the new
   setup/run instructions and LO 2 assessment map, update the Trello cards (5.1, 5.2, 5.3), and log
   this prompt as Entry 035 in `docs/AI_INTERACTION_LOG.md`.Output: Confirm when all ST5 files,
   VS Code task config, and documentation updates are written and tested in my local folder.
```

**Relevant AI response (summary):**
- **Network limitation found first:** the AI's test environment could not reach brasilapi.com.br (its proxy answered HTTP 403). The AI therefore did not create a "saved API response" itself. A response written by hand would not be real acquired data. `data/external/` is created only by the team's first live run.
- **Response format checked** with a web search before coding: each item has `date`, `name` and `type` (for example "national"), sometimes `full_name`; the project is under the MIT license.
- **`holidays_api.py`:**
  - `fetch_holidays()`: GET with `timeout=10`, `raise_for_status()`, and separate messages for timeout, HTTP status, network error and non-JSON responses.
  - `check_json_structure()`, `holidays_to_frame()` (`holiday_date`, `holiday_name`, `holiday_type`, `holiday_year`) and `check_holiday_frame()` (date type, coverage of the requested year, names, unique dates).
  - `save_to_cache()`: raw JSON and metadata, written only after the checks pass, through a `.tmp` file.
  - `load_from_cache()`, and `acquire_holidays()` for the three source modes.
- **`integration.py`:** `add_deadline_date()`, `prepare_holiday_key()`, `check_key_uniqueness()`, `join_holidays()` (left join, `validate="many_to_one"`, indicator turned into `holiday_match`), `reconcile()` (10 checks), `summarize_holiday_risk()` and `holidays_in_period()`.
- **`run_pipeline.py`:**
  - Five named stages and `run_all_stages()`, plus the new option `--source` (auto, live or cache).
  - Outputs: `integrated_tickets.csv`, `holiday_risk_by_queue.csv`, and a copy of the holiday response and its metadata in each run folder.
  - The source mode is recorded in the run log, manifest, history, report and `latest_run.txt`.
- **`excel_report.py`:**
  - The Tickets sheet now holds the integrated tickets; new sheets "Holiday SLA risk" and "Holidays (API)".
  - Five more verification checks (14 in total). A normal run's Checks sheet holds 36 checks.
- **`text_report.py`:** a new section 4 with the external evidence, and a second finding and limitation in the interpretation.
- **`.vscode/tasks.json`:** five tasks (install, auto as the default build task, live, cache, robustness demo), using the interpreter selected in VS Code.
- **Docs:** `PIPELINE_DESIGN.md` sections 7–9, with updates to 1, 5 and 6; `README.md` LO 2 assessment map, project structure and §6 "LO 2 pipeline: setup and run". The sections after it were renumbered.
- **Suggestions considered:**
  - Merging repeated holiday dates into one row instead of stopping: not used. A repeated date would duplicate tickets in the join, so the run stops (or falls back to the saved copy in auto mode) and the reason is logged.
  - Trusting a saved copy without checking it: not used. Saved data goes through the same checks as live data.
  - Joining on the opening day: not used (team decision in Entry 033).
  - Catching the JSON error after the network error: not used. In `requests` 2.27 and later, `JSONDecodeError` is also a `RequestException`, so it is caught first; otherwise a non-JSON answer would be reported as "could not reach BrasilAPI".
  - Using the column name `deadline_on_holiday` for both the per-ticket True/False value and the per-queue count: changed to `deadlines_on_holiday` for the count, so the two cannot be confused in the workbook.

**Checks run on the adopted changes and observed results** (the success paths used a test fixture: 13 national holidays of 2026 written by hand in the BrasilAPI format from the official calendar, served by a replaced `requests.get` in the AI's test harness; neither the fixture nor the harness is in the repository):

| Check | Expected | Observed |
|---|---|---|
| `--source live` with the real (blocked) network | FAILED, clear reason, nothing published | FAILED: "could not reach BrasilAPI (ProxyError): https://brasilapi.com.br/api/feriados/v1/2026"; exit 1 |
| `--source auto` and `--source cache`, no saved copy | FAILED | FAILED: "no saved holiday data for 2026 in data/external/ (run once with --source live while online)" |
| `--source live`, valid response | SUCCESS, copy saved | SUCCESS, mode `live`; `holidays_BR_2026.json` and `_meta.json` created; metadata has provider, endpoint, URL, parameters, timeout, HTTP 200, acquisition date with time zone, SHA-256, 13 records, units and use conditions |
| `--source cache` | SUCCESS | SUCCESS, mode `cache` |
| `--source auto`, real network blocked, copy present | SUCCESS with fallback | SUCCESS, mode `cache (fallback: live failed - could not reach BrasilAPI (ProxyError) ...)` in the log, history, manifest and report |
| Timeout, HTTP 500, HTML body, error dictionary, missing key, `01/01/2026`, 2025 date, empty list, repeated date (all simulated, `--source live`) | each FAILED with its own message | each FAILED with the expected message (listed in PIPELINE_DESIGN.md §7.6) |
| Repeated date, `--source auto` | fallback; the saved copy is not replaced | SUCCESS with fallback; the saved file is still identical to the fixture |
| Join reconciliation | 50 = 50 rows, 1776 = 1776 hours, per queue and per file equal | all 10 checks PASS; 11 on a holiday + 35 ordinary day + 4 no deadline = 50 |
| Holiday result | the 11 tickets designed to hit 12/10, 02/11, 15/11 and 20/11 | 11 tickets: L1 Helpdesk 5, L2 Field Team 3, Admin 2, Triage 1 |
| Workbook | 5 sheets with formatting; all checks PASS | 5 sheets, bold headers, frozen row and filters on each; 36 checks, all PASS |
| A V5 input error with a valid API | FAILED at stage 1, before any request | FAILED by V5; source mode stays `requested live` |
| pandas 2.2.3 and 3.0.5 | same result | SUCCESS on both |

- **Problem found and fixed during the check:** the error for a missing saved copy said "in external/" instead of "in data/external/".

**Live run on the team's Windows computer (2026-11-27, recorded in Entry 036):**

| Run | Command | Result |
|---|---|---|
| `20261127_231532` | `python run_pipeline.py --source live` | SUCCESS, mode `live`. GET https://brasilapi.com.br/api/feriados/v1/2026 → HTTP 200, **14** national holidays, acquired **2026-11-27T23:15:32-03:00**, SHA-256 `8dec9cb8c0e2a10b80dc1c798dc35c67537cc2d886f122d502d907211f8eba69`. All 4 holiday checks passed; 50 → 50 rows, 1776 → 1776 hours; 11 deadlines on a holiday (23.9% of the 46 with a deadline): L1 Helpdesk 5, L2 Field Team 3, Admin 2, Triage 1. Workbook: 36 checks, all PASS |
| `20261127_231620` | `python run_pipeline.py --source cache` | SUCCESS, mode `cache`, same 14 holidays (acquired 2026-11-27T23:15:32-03:00) and the same results |
| `20261127_231655` | `python run_pipeline.py --input-dir data/test_inputs/duplicate_id` | FAILED by V4 at stage 1, before any API request; only `run_log.txt` in `output/failed/`; `latest_run.txt` unchanged |

Differences between the real response and the test fixture: the real response has **14** holidays instead of 13, because Carnaval appears on two dates (2026-02-16 and 2026-02-17; the dates are still unique), and each item has an extra `weekday` key, which `holidays_to_frame()` ignores as designed. Neither difference changed the result, because no ticket deadline falls on a Carnaval day.

**Accepted:** All.
**Rejected:** None.
**Justification (team review, 2026-11-27):** Re-checked on the team's Windows computer: live run `20261127_231532` reached BrasilAPI (HTTP 200, 14 holidays, acquired 2026-11-27T23:15:32-03:00) and saved the response; cache run `20261127_231620` used the saved copy offline. Both gave 50 = 50 rows, 1776 = 1776 hours and 11 deadlines on a holiday.
**Remaining limitation:** only national holidays are covered (no state or municipal holidays). The live request was confirmed afterwards on the team's computer (table below).

---

## Entry 036 — 2026-11-27 — Recording the live evidence runs and final documentation sign-off

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python"; connected local folder; Trello connector)
**Prompt type:** Structured task prompt (Objective, Task, Output) with the team's observed results and review decisions; documentation and tracking only, no code changes.
**Goal:** Put the real results of the team's Windows runs into the documentation, record the team's review of Entries 027–035, document the team's change to `.vscode/tasks.json`, and close the LO 2 Trello cards.

**Team actions and decisions supplied in the prompt (not made by the AI):**
- The team ran the three evidence runs on Windows: `20261127_231532` (`--source live`), `20261127_231620` (`--source cache`) and `20261127_231655` (`duplicate_id`, V4 failure).
- The team changed every task in `.vscode/tasks.json` from `${command:python.interpreterPath}` to `python`, so the tasks run on their computers.
- Team review of Entries 027–035: Accepted: All; Rejected: None.

**Prompt used:**
```
I have executed all three evidence runs locally on Windows (`20261127_231532` for `--source live`,
`20261127_231620` for `--source cache`, and `20261127_231655` for the `duplicate_id` V4 failure). I
also fixed `.vscode/tasks.json` to use `"python"` directly so all tasks run cleanly.Real Observed
Values:

* API Acquisition Timestamp: `2026-11-27T23:15:32-03:00`
* Holidays Returned by BrasilAPI (2026): `14` national holidays (`records: 14`, SHA-256
  `8dec9cb8c0e2a10b80dc1c798dc35c67537cc2d886f122d502d907211f8eba69`)
* Holiday Deadline Matches: `11` tickets (23.9% of the 46 tickets with deadlines) across the 4
  holidays in the batch window (L1 Helpdesk: 5, L2 Field Team: 3, Admin: 2, Triage:
  1).Objective: Finalize all project documentation directly in my local `support-triage` folder so
  we are 100% ready to merge to `main` and submit.Task:

1. Update Section 7.6 of `docs/PIPELINE_DESIGN.md` with the real observed values above (14
   holidays, `2026-11-27T23:15:32-03:00` acquisition time, and the 3 local run IDs).
2. Update Entry 035 in `docs/AI_INTERACTION_LOG.md` with those real live-run metrics, and replace
   all `_pending team review_` lines across Entries 027 through 035 with our completed team review
   approvals (`Accepted: All`, `Rejected: None`, and a concise verification justification
   referencing our Windows test runs).
3. Add Entry 036 to `docs/AI_INTERACTION_LOG.md` documenting this final documentation sign-off and
   our `.vscode/tasks.json` adjustment (`${command:python.interpreterPath}` -> `python`).
4. Move the remaining Trello cards (`4.2`, `4.3`, `5.1`, `5.2`, `5.3`, and `4.4/5.4`) to `Done`
   with final completion comments.Output: Confirm when `docs/PIPELINE_DESIGN.md`,
   `docs/AI_INTERACTION_LOG.md`, and Trello are fully updated.
```

**Relevant AI response (summary):**
- **Evidence checked before writing it down:** the AI read the files of the three runs in the team's folder instead of only copying the values from the prompt.

| File checked | Observed |
|---|---|
| `output/run_history.csv` | `20261127_231532` SUCCESS `live`; `20261127_231620` SUCCESS `cache`; `20261127_231655` FAILED `requested auto` with the V4 message. It also lists an earlier set from the same evening: `20261127_231158` SUCCESS `live`, `20261127_231200` SUCCESS `cache`, `20261127_231202` FAILED by V4 |
| `output/latest_run.txt` | points to `20261127_231620` (the last success); the failed run did not change it |
| `runs/20261127_231532/holidays_BR_2026_meta.json` | HTTP 200, 14 records, acquired 2026-11-27T23:15:32-03:00, `response_sha256` = `8dec9cb8…eba69` (the value given in the prompt) |
| `runs/20261127_231532/holidays_BR_2026.json` | 14 items, each with `date`, `name`, `type` and an extra `weekday`; Carnaval on 2026-02-16 and 2026-02-17 |
| `runs/20261127_231532/run_log.txt` | all stages logged; 4 holiday checks; 50 → 50 rows, 1776 → 1776 hours; 11 / 35 / 4 matches; 10 reconciliation and 14 verification checks passed |
| `runs/20261127_231532/nexotech_triage_20261127_231532.xlsx` | 5 sheets; Checks sheet 36 rows, all PASS; Holidays (API) 14 rows; Holiday SLA risk L1 5, L2 3, Admin 2, Triage 1 |
| `runs/20261127_231620/run_log.txt` | mode `cache`, the same 14 holidays and acquisition time |
| `failed/20261127_231655/run_log.txt` | FAILED by V4 at stage 1; "Nothing was published" |
| `.vscode/tasks.json` | all five tasks call `python`, as the team reported |

- **Files updated:**
  - `docs/PIPELINE_DESIGN.md` v1.1: §7.6 now records the real runs and the two differences from the test fixture (14 holidays because of the two Carnaval days; the extra `weekday` key). §6, §7.4, §8.1, §8.5 and §9.1 were updated to match.
  - `README.md` §6: the VS Code task note now says the tasks call `python`.
  - This log: the team's review in Entries 027–031 and 033–035 (Entry 032 already had its decisions), and the live-run table in Entry 035.
- **Trello:** cards 4.2, 4.3, 5.1, 5.2, 5.3 and 4.4/5.4 moved to Done with final comments.
- **Points raised by the AI that are still open for the team:**
  - The comment at the top of `.vscode/tasks.json` (lines 4–5) still describes `${command:python.interpreterPath}`. The AI cannot write to `.vscode/`, so the team should change the comment to match the new command.
  - With `python` instead of the selected interpreter, the tasks use the first `python` on the PATH. The libraries from `requirements.txt` must be installed for that Python; the "NexoTech: install requirements" task does this.
  - The Entry 026 fixes (rounding range 99.8%–100.2% in `PROBLEM_ANALYSIS.md` §2.4, the §9 wording in `TEST_CASES.md`) are still in the git stash from 2026-10-18; the local `PROBLEM_ANALYSIS.md` still says "99.9% or 100.1%". Apply them before merging to `main`.

**Accepted:** All (team decision given in the prompt).
**Rejected:** None.
**Justification (team review, 2026-11-27):** every value written into the documentation was compared with the run files in the team's folder (table above) and matched the values reported by the team.
**Remaining limitation:** the open points listed above (tasks.json comment, Entry 026 stash) must be closed by the team before the merge.

---

## Entry 037 — 2026-11-27 — Final pre-submission audit of `main` against the LO 2 rubric

**AI tool and version:** Claude (Anthropic), model `claude-opus-5-5`, via the Claude desktop app (Project "AI-Python"; fresh `git clone` of the public repository; connected local folder; Trello connector, read-only)
**Prompt type:** Role prompting (the AI acts as a strict grader) with a structured task (Objective, Task, Output); zero-shot evaluation against an attached rubric (`Summative Assessment - LO 2.pdf`, Entry 032).
**Goal:** Check the merged `main` branch against every "Excellent" descriptor of criteria 4.1–4.4 and 5.1–5.4 before the URL is submitted on Canvas.

**Prompt used:**
```
I have merged `lo2-pipeline` into `main` and pushed everything (including `output/`,
`data/external/`, `.vscode/tasks.json`, updated docs, and the Trello board link in `README.md`) to
our public GitHub repository:
`[https://github.com/jvquadros/Project-AAPBPS](https://github.com/jvquadros/Project-AAPBPS)`.Objective:
Act as a strict university grader for PSI163 ("AI-Assisted Python for Business Problem Solving")
and perform a final pre-submission audit of our GitHub `main` branch against every single
"Excellent" criterion in the `Summative Assessment - LO 2.pdf` rubric (4.1–4.4 and 5.1–5.4).Task:

1. Inspect the repository structure, code files, `README.md`, `docs/PIPELINE_DESIGN.md`,
   `docs/AI_INTERACTION_LOG.md`, `data/external/`, and `output/` artifacts directly from `main`
   (and verify the Trello link is present and clear).
2. Score each of the 8 rubric criteria (4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 5.4) with an estimated
   point value out of 5.0 and cite the exact file/section providing evidence for each.
3. Flag any missing detail, broken link, formatting issue, or risk that could cost even 0.1 points
   before I submit the URL on Canvas.
4. Record this final audit as Entry 037 in `docs/AI_INTERACTION_LOG.md` (and push if any quick fix
   is needed).Output: A concise rubric scorecard (criterion by criterion) and a clear GO / NO-GO
verdict for Canvas submission.
```

**Checks run on `main` (commit `91c1f39`) and observed results:**

| Check | Observed |
|---|---|
| Code on `main` = the versions tested in Entries 033–035 | all 8 `.py` modules and `requirements.txt` byte-identical |
| `docs/PIPELINE_DESIGN.md` = v1.1 from Entry 036 | identical |
| `docs/AI_INTERACTION_LOG.md` | identical to Entry 036's version apart from line endings; Entries 032–036 present; 6 entries name `claude-opus-5-5`; no open "_pending team review_" field (the 3 remaining matches are quotations) |
| Reproducibility: `python run_pipeline.py --source cache` on a fresh clone | SUCCESS; `processed_tickets.csv`, `queue_summary.csv`, `integrated_tickets.csv` and `holiday_risk_by_queue.csv` identical, row by row, to the committed live run `20261127_231532` (excluding the `holiday_source` text); report evidence identical except "Source mode: cache" instead of "live" |
| Evidence in `output/` | 4 successful runs (2 live, 2 cache) and 2 failed V4 runs; `latest_run.txt` → `20261127_231620`; `run_history.csv` with all 6 runs and their source modes |
| `data/external/` | `holidays_BR_2026.json` (14 holidays) and `holidays_BR_2026_meta.json` (acquired 2026-11-27T23:15:32-03:00, HTTP 200) |
| Relative links and `#` anchors in `README.md` and `PIPELINE_DESIGN.md` | none broken |
| Entry 036 open points | closed on `main`: the `tasks.json` header comment now says "Each task runs "python" from the PATH"; `PROBLEM_ANALYSIS.md` §2.4 now says "99.8% to 100.2%" |
| Trello link in `README.md` | present (line 3), but it is a board **invitation** link with an access token |

**Scorecard (estimate):**

| Criterion | Estimate | Main evidence |
|---|---|---|
| 4.1 Files and batch processing | 0.7 / 0.7 | `PIPELINE_DESIGN.md` §1–3; `batch_io.py`; `analysis.py`; `data/input/`; `processed_tickets.csv` with `source_file`, `source_line` |
| 4.2 Spreadsheet automation | 0.7 / 0.7 | `excel_report.py`; `PIPELINE_DESIGN.md` §6; workbook in each run (5 sheets, Checks 36/36 PASS) |
| 4.3 Reports and robustness | 0.6 / 0.6 | `text_report.py`; `batch_validation.py` V1–V5; `PIPELINE_DESIGN.md` §4–5; `report.txt`, `run_log.txt`, `latest_run.txt`, `run_history.csv`, `output/failed/` |
| 4.4 AI interaction (ST4) | 0.5 / 0.5 | Entries 032–034 (+ 036) |
| 5.1 API integration | 0.7 / 0.7 | `holidays_api.py`; `PIPELINE_DESIGN.md` §7; `data/external/` |
| 5.2 Acquisition and integration | 0.7 / 0.7 | `integration.py`; `PIPELINE_DESIGN.md` §8; `integrated_tickets.csv`; Checks sheet |
| 5.3 Simple workflow design | 0.6 / 0.6 | `run_pipeline.py`; `.vscode/tasks.json`; README §6; `PIPELINE_DESIGN.md` §9 |
| 5.4 AI interaction (ST5) | 0.5 / 0.5 | Entry 035 (+ 032, 036) |
| **Total** | **5.0 / 5.0** | |

**Risks noted (none blocks submission):**
- The Trello invitation link in a public repository lets anyone who reads it join the board and edit it. Replacing it with the board's address (`https://trello.com/b/mFOMYG73/projeto-aapbps`) and giving the professor access some other way removes this. This is a team decision; the link is not graded by the LO 2 rubric.
- The stage-1 line of the committed run logs shows the full local Windows path of the team's folder. This is cosmetic, not graded, and changing it would change the evidence runs.
- `PROBLEM_ANALYSIS.md` still shows version 1.6 although the rounding fix is in. This is an RA1 document and is not graded in LO 2.
- The Accepted/Rejected lines of Entries 033–035 are short ("All" / "None"). The reasons for each suggestion the team did not adopt are given in each entry's "Suggestions considered", so the descriptor "explains each acceptance or rejection" is covered there.

**Verdict:** GO for submission.

**Accepted:** The GO verdict and final rubric scorecard.
**Rejected:** None (Trello link decision recorded).
**Justification:** Confirmed all 8 criteria and evidence runs on main before Canvas submission.
**Remaining limitation:** the scores are an estimate made by the AI that wrote much of the work being graded; the professor's reading may differ.

---
