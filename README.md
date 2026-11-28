# NexoTech Solutions: Ticket Routing System

Trello link: [https://trello.com/invite/b/6a8984aac0edace844619b4d/ATTIdbd2fcda3c1284c83b98e5184af3f04d4D7397F9/projeto-aapbps](https://trello.com/b/mFOMYG73/projeto-aapbps)

A beginner-level Python program that sends each IT support ticket to the right team and sets its resolution deadline.

| | |
|---|---|
| **Course** | AI-Assisted Python for Business Problem Solving (PSI163), PUCPR, 2026/2 |
| **Professor** | Evandro Alberto Zatti |
| **Delivery** | RA1 (first delivery): study topics ST1 and ST2 · RA2 / LO 2 (second delivery): study topics ST4 and ST5 |
| **Language** | Python 3. The RA1 program (`main.py`) uses only core Python; the LO 2 pipeline (`run_pipeline.py`) uses pandas, openpyxl and requests (`requirements.txt`) |

### Assessment map (Summative Assessment, LO 1)

Where to find the evidence for each item of the rubric "Evaluation Project - LO 1":

| Item | Criterion | Evidence |
|---|---|---|
| **1.1** | Business context, problem and purpose | [`docs/PROBLEM_ANALYSIS.md`](docs/PROBLEM_ANALYSIS.md) §0 (0.1 Business Context, 0.2 Problem, 0.3 Purpose) |
| **1.2** | IPO model and business rules | [`docs/PROBLEM_ANALYSIS.md`](docs/PROBLEM_ANALYSIS.md) §2 (IPO table, input and output fields with data types and units, calculations and rounding in §2.4) and §4 (BR0 to BR4) |
| **1.3** | Python implementation of the calculation | [`main.py`](main.py) (`read_manual_ticket()` with `input()`, formatted output with f-strings), [`validations.py`](validations.py) (`ask_yes_or_no()`), [`calculations.py`](calculations.py) (`calculate_percentage()`, `get_next_ticket_id()`, `route_ticket()`); how to run it in §5 below |
| **1.4** | Documented AI interaction (ST1) | [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) Entries **008** (problem analysis), **010** (first version of the code), **019** (assessment brief, Option A or B) and **020** (keyboard input); context in Entries 001 to 003, 006 and 007 |
| **2.1** | Decision-based business rule | [`docs/PROBLEM_ANALYSIS.md`](docs/PROBLEM_ANALYSIS.md) §4 (BR1 to BR4 and the status rule, including General vs. unknown category and missing values) and §5 (pseudocode) |
| **2.2** | Implementation with `if`, `elif`, `else` | [`calculations.py`](calculations.py): `get_queue()`, `get_deadline_hours()` and `route_ticket()`, each with `if`, `elif` and `else` |
| **2.3** | Test design, execution and reporting | [`docs/TEST_CASES.md`](docs/TEST_CASES.md) §3 (test tables with input, expected result, actual result and passed), §5 (summary check) and §9 (execution record) |
| **2.4** | Documented AI interaction (ST2) | [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) Entries **009** (test design), **013** and **014** (debugging cycle and its corrections), **015** and **016** (refactoring cycle and its application); test execution in Entries 021 and 024 |

### Assessment map (Summative Assessment, LO 2)

Where to find the evidence for each item of the rubric "Evaluation Project - LO 2". How to run it: [§6](#6-lo-2-pipeline-setup-and-run).

| Item | Criterion | Evidence |
|---|---|---|
| **4.1** | Files and batch processing | [`docs/PIPELINE_DESIGN.md`](docs/PIPELINE_DESIGN.md) §1 (task, user, inputs, outputs), §2 (input files, traceability), §3 (reuse of earlier logic and the ST3 adaptation); [`batch_io.py`](batch_io.py) (finds and reads every `tickets_*.csv` in one run, adds `source_file` and `source_line`), [`analysis.py`](analysis.py) (BR0–BR4 applied with pandas); inputs in [`data/input/`](data/input/); output `processed_tickets.csv` in each `output/runs/<run_id>/` |
| **4.2** | Spreadsheet automation | [`excel_report.py`](excel_report.py) (`build_workbook()`, `format_sheet()`, `verify_workbook()`); `PIPELINE_DESIGN.md` §6; the workbook `nexotech_triage_<run_id>.xlsx` (sheets Tickets, Queue summary, Holiday SLA risk, Holidays (API), Checks) in each run folder |
| **4.3** | Reports and robustness | [`text_report.py`](text_report.py); [`batch_validation.py`](batch_validation.py) (rules V1–V5); run folders in [`batch_io.py`](batch_io.py); `PIPELINE_DESIGN.md` §4 (rules and their test results) and §5 (one command, run safety, report, robustness results); `report.txt`, `run_log.txt`, `output/latest_run.txt`, `output/run_history.csv`, `output/failed/` |
| **4.4** | Documented AI interaction (ST4) | [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) Entries **032** (plan), **033** (batch core) and **034** (workbook, report, run safety) |
| **5.1** | API integration | [`holidays_api.py`](holidays_api.py) (`fetch_holidays()`: GET with `timeout=10` and HTTP/network/JSON errors; `check_json_structure()`, `holidays_to_frame()`, `check_holiday_frame()`); `PIPELINE_DESIGN.md` §7; saved response and metadata in [`data/external/`](data/external/) and in each run folder |
| **5.2** | Data acquisition and integration | [`integration.py`](integration.py) (`add_deadline_date()`, `check_key_uniqueness()`, `join_holidays()` with `validate="many_to_one"`, `reconcile()`); `PIPELINE_DESIGN.md` §8; `integrated_tickets.csv` and the Checks sheet |
| **5.3** | Simple workflow design | [`run_pipeline.py`](run_pipeline.py) (named stage functions, option `--source` = auto, live or cache), [`.vscode/tasks.json`](.vscode/tasks.json); `PIPELINE_DESIGN.md` §9; source mode in `run_log.txt`, `manifest.json`, `run_history.csv` and `report.txt` |
| **5.4** | Documented AI interaction (ST5) | [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) Entry **035** (API, integration and workflow); planning in Entry 032 |

---

## 1. Overview

**NexoTech Solutions** is a **fictional** IT support company created for this project. Its help desk receives support tickets and passes each one to one of four teams, called queues:

| Queue | Handles |
|---|---|
| **L1 Helpdesk** | Access problems and software issues |
| **L2 Field Team** | Infrastructure and hardware problems |
| **Admin** | Finance-related requests |
| **Triage** | General requests, and any ticket that needs a person to review it |

All the tickets in this repository are synthetic. No real people, companies or records are used.

---

## 2. The problem

Without automation, someone has to read every new ticket just to decide which team should handle it and how fast it must be solved. This first triage step is slow and inconsistent: tickets wait unassigned, some reach the wrong team, and urgent tickets are not clearly separated from routine ones.

This program automates that step. It can also read one new ticket typed at the keyboard. For each ticket, it:

1. **cleans** the category and priority, so capitalization and extra spaces do not matter;
2. **routes** the ticket to a queue based on its category;
3. **sets a resolution deadline** based on its priority;
4. marks the ticket **"Needs review"** when its category or priority is not recognized;
5. prints the result, and at the end a **summary** of how many tickets went to each queue.

### Business rules

| Rule | What it does |
|---|---|
| **BR0: Input cleaning** | Category and priority are converted to lowercase and surrounding spaces are removed. A missing value or missing field becomes empty text. "ACCESS", "access" and " Access " are the same category. |
| **BR1: Routing** | Access, Software → L1 Helpdesk · Infrastructure, Hardware → L2 Field Team · Finance → Admin · General → Triage |
| **BR2: Resolution deadline** | High → 4 hours · Medium → 24 hours · Low → 72 hours |
| **BR3: Unknown category** | Any other category → Triage, marked "Needs review". The deadline still follows BR2. |
| **BR4: Unknown priority** | Any other priority → Triage, no deadline, marked "Needs review", so a person can set the correct priority. |

The full analysis (guiding questions, input → processing → output table, step-by-step breakdown and pseudocode) is in [`docs/PROBLEM_ANALYSIS.md`](docs/PROBLEM_ANALYSIS.md).

---

## 3. Technologies and concepts

- **Python 3**, written in Visual Studio Code as `.py` files.
- **RA1 program (`main.py`)**: only core Python, so there is nothing to install.
- **LO 2 pipeline (`run_pipeline.py`)**: `pandas` (tables, grouping, join), `openpyxl` (Excel workbook) and `requests` (BrasilAPI), listed in `requirements.txt`.

| Concept | Where it is used |
|---|---|
| Variables and data types (`str`, `int`, `float`, `bool`) | Ticket fields (text), deadline hours and ticket IDs (`int`), percentages (`float`), `is_missing()` and `ask_yes_or_no()` (`bool`) |
| **Keyboard input** with `input()` | `ask_yes_or_no()` and `read_manual_ticket()`: the user can type one new ticket |
| **Dictionaries** | Each ticket; the result of `route_ticket()`; the counter for each queue |
| **List** and **list of dictionaries** | `tickets` in `sample_tickets.py`; the list of ticket IDs that need review |
| Tuple | `QUEUES`: the four queues in a fixed order |
| **Conditionals** (`if` / `elif` / `else`) with `or` and `and` | `get_queue()`, `get_deadline_hours()` and `route_ticket()` use `if` / `elif` / `else`; `format_deadline()`, `show_value()` and `calculate_percentage()` use a single `if` |
| Loops and counters | The `for` loop over the tickets in `main()`; the queue counters and the total counter; the `while` loop that asks again until the answer is yes or no |
| Functions (parameters and return values) | 16 functions, each with one responsibility. Most take parameters and return a value, for example `route_ticket(category, priority)` returns a dictionary; the three printing functions (`print_banner()`, `print_ticket_result()`, `print_summary()`) and `main()` return nothing |
| Modules and imports | Four `.py` files connected with `from ... import ...` |
| Formatted output (f-strings) | All output, with percentages to one decimal place |
| AI-assisted development | Every prompt, response and decision recorded in [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) |

---

## 4. Project structure

```
Project-AAPBPS/
├── main.py               # Runs the program: reads an optional ticket from the keyboard, routes each ticket, prints the results and the summary
├── calculations.py       # Business rules: queue, deadline, status (BR1 to BR4), percentages and the next ticket ID
├── validations.py        # Input cleaning (BR0) and the yes/no check for keyboard input
├── sample_tickets.py     # The 15 synthetic tickets, as a list of dictionaries
├── run_pipeline.py       # LO 2: the one command that runs every stage and publishes the run
├── batch_io.py           # LO 2: finds, reads and saves files; run folders, latest run and history
├── batch_validation.py   # LO 2: batch rules V1 to V5 (a failure rejects the whole batch)
├── analysis.py           # LO 2: BR0 to BR4 applied with pandas, queue summary, indicators
├── holidays_api.py       # LO 2: BrasilAPI request, checks, saved copy, holiday DataFrame
├── integration.py        # LO 2: deadline-day join with the holidays and reconciliation
├── excel_report.py       # LO 2: workbook generation, formatting and verification
├── text_report.py        # LO 2: the user report
├── requirements.txt      # LO 2 libraries
├── .vscode/tasks.json    # LO 2: the pipeline as VS Code tasks
├── data/
│   ├── input/            # The monthly exports (originals, only read)
│   ├── test_inputs/      # Broken inputs for the robustness tests
│   └── external/         # Saved BrasilAPI response + metadata (created by a live run)
├── output/
│   ├── runs/<run_id>/    # Completed runs (CSVs, workbook, report, run log, manifest)
│   ├── failed/<run_id>/  # Failed runs (never published)
│   ├── latest_run.txt    # The latest successful run
│   └── run_history.csv   # Every run with its status and source mode
├── docs/
│   ├── PROBLEM_ANALYSIS.md     # Problem analysis and pseudocode
│   ├── PIPELINE_DESIGN.md      # LO 2 design: task, rules, workbook, report, API, join, workflow
│   ├── TEST_CASES.md           # Test tables for every rule and function
│   └── AI_INTERACTION_LOG.md   # Record of every AI prompt and decision
├── .gitignore
├── LICENSE
└── README.md
```

---

## 5. How to run the RA1 program (`main.py`)

You need **Python 3.6 or newer**. No other installation is required.

**Step 1: Check that Python is installed.** Open a terminal (Command Prompt on Windows) and run:

```
python --version
```

On Windows, if that command is not found, try `py --version`. If neither works, install Python from [python.org](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"** during the installation.

**Step 2: Get the code.** Clone the repository and go into its folder:

```
git clone https://github.com/jvquadros/Project-AAPBPS.git
cd Project-AAPBPS
```

Without Git, open the repository page on GitHub, click **Code → Download ZIP**, extract it, and open a terminal inside the extracted folder.

**Step 3: Run the program.**

```
python main.py
```

On Windows you can also use `py main.py`; on macOS and Linux, use `python3 main.py`.

**Step 4: Answer the question.** The program first asks:

```
Add a ticket manually? (yes/no):
```

- Type `no` to process only the 15 sample tickets.
- Type `yes` to add your own ticket. The program then asks for its description, category and priority, gives it the next free ID (1016), and routes it together with the sample tickets:

```
New ticket 1016
Description: Password expired on laptop
Category (Access, Software, Infrastructure, Hardware, Finance, General): access
Priority (High, Medium, Low): HIGH
```

Any answer other than yes or no is asked again. Capitalization does not matter.

**Step 5: Read the output.** The program prints one block per ticket, like this:

```
--------------------------------------------------
Ticket 1001: Cannot log in to the VPN
  Category: Access  |  Priority: High
  Queue:    L1 Helpdesk
  Deadline: 4 hours
  Status:   Routed
```

and ends with this summary (the result of answering `no`):

```
==================================================
END-OF-RUN SUMMARY
==================================================
L1 Helpdesk: 4 ticket(s) (26.7%)
L2 Field Team: 3 ticket(s) (20.0%)
Admin: 2 ticket(s) (13.3%)
Triage: 6 ticket(s) (40.0%)
--------------------------------------------------
Total processed: 15
Needs review: 5 ticket(s) [1011, 1012, 1013, 1014, 1015]
```

**Step 6 (optional): Change the sample tickets.** Edit `sample_tickets.py`: add or change a dictionary, keeping the keys `ticket_id`, `description`, `category` and `priority`. Then run `python main.py` again.

---

## 6. LO 2 pipeline: setup and run

**Step 1: Install the libraries (once).** In a terminal inside the project folder:

```
pip install -r requirements.txt
```

(On Windows, `py -m pip install -r requirements.txt` if `pip` is not found.)

**Step 2: Run the pipeline.** One command runs every stage:

```
python run_pipeline.py
```

| Option | Meaning |
|---|---|
| `--source auto` (default) | Ask BrasilAPI for the holidays; if that fails, use the copy saved by an earlier live run, and record the fallback |
| `--source live` | Use only the API; the run fails if it cannot get valid data |
| `--source cache` | Use only the saved copy in `data/external/` (works offline) |
| `--input-dir PATH` | Read the exports from another folder, for example `data/test_inputs/duplicate_id` to see a rejected batch |

The first run must reach the internet once (`--source live` or `auto`), because it creates the saved copy in `data/external/`.

**In VS Code:** open the project folder, then **Terminal → Run Task…** and choose a `NexoTech:` task. The tasks call `python` from the PATH; run **NexoTech: install requirements** once first. **Ctrl+Shift+B** runs the default task, `NexoTech: run pipeline (auto…)`.

**Step 3: Find the result.** The terminal ends with the run ID, its status (SUCCESS or FAILED), the source mode and the folder:

- `output/latest_run.txt`: the latest **successful** run and where its files are.
- `output/run_history.csv`: every run, successful or failed, with its source mode and error.
- `output/runs/<run_id>/`: `processed_tickets.csv`, `queue_summary.csv`, `integrated_tickets.csv`, `holiday_risk_by_queue.csv`, the workbook `nexotech_triage_<run_id>.xlsx`, `report.txt`, `run_log.txt`, `manifest.json`, and a copy of the holiday response and its metadata.
- `output/failed/<run_id>/`: failed runs. Their files are never published and earlier runs are not changed.

Close the workbook in Excel before running again on Windows. The full design is in [`docs/PIPELINE_DESIGN.md`](docs/PIPELINE_DESIGN.md).

---

## 7. Running the tests

[`docs/TEST_CASES.md`](docs/TEST_CASES.md) contains 30 routing tests, 33 tests for the individual functions, 5 keyboard-input tests, and a check of the end-of-run summary. To run a test, start Python in the project folder and call the function with the test's input:

```
python
>>> from calculations import route_ticket
>>> route_ticket("Software", "HIGH")
{'queue': 'L1 Helpdesk', 'deadline_hours': 4, 'status': 'Routed'}
```

All the tests have already been run once and their actual results are recorded in the tables (see §9 of `TEST_CASES.md`). To check a result yourself, run the test again and compare it with the **Actual Result** column.

---

## 8. Documentation

| Document | Contents |
|---|---|
| [`docs/PROBLEM_ANALYSIS.md`](docs/PROBLEM_ANALYSIS.md) | Business context, problem and purpose, guiding questions, IPO table, calculations, decomposition, business rules and pseudocode |
| [`docs/PIPELINE_DESIGN.md`](docs/PIPELINE_DESIGN.md) | LO 2 design: recurring task, inputs, reuse and adaptations, validation rules, run safety and report, workbook, API, integration, workflow, with test results |
| [`docs/TEST_CASES.md`](docs/TEST_CASES.md) | Test tables for every business rule and function, with expected and actual results, and the test execution record |
| [`docs/AI_INTERACTION_LOG.md`](docs/AI_INTERACTION_LOG.md) | Every prompt sent to the AI, the relevant response, what the team accepted or rejected and why, including the debugging and refactoring cycles |

---

## 9. Scope of each delivery

This first delivery covers study topics **ST1** (computational thinking, Python basics, AI-assisted development) and **ST2** (data structures, control flow, functions and modularization). The tickets are a hard-coded list of dictionaries, as in the course examples. The program does not use files, databases or external services.

The second delivery (RA2 / LO 2) covers **ST4** (files and batch processing, spreadsheet automation, reports and robustness) and **ST5** (API integration, data acquisition and integration, simple workflow design). It adds the `run_pipeline.py` pipeline: monthly CSV exports in, validated and routed with the same rules, joined with the BrasilAPI national holidays, and published as CSVs, a workbook and a report. The RA1 program `main.py` is unchanged.

---

## 10. Team

- João Vitor da Silva de Quadros
- Marlon Zanelato Filho
- Nicolas Martinski de Miranda
- Wesley Lopes de Faria Geraldo

## 11. License

MIT License. See [`LICENSE`](LICENSE).

---

*During the preparation of this README, the author(s) used Claude (Anthropic, model claude-opus-5) to draft the project overview, the business rules summary, the concepts table and the step-by-step run instructions from the team's code and documents, to update them for the keyboard input, to write the assessment map, and to correct the concepts table and test counts after the mock grading; and Claude (Anthropic, model claude-opus-5-5) to add the LO 2 assessment map, project structure and pipeline instructions (AI log Entry 035). After using this tool, the author(s) reviewed and edited the content as needed and take full responsibility for the content.*
