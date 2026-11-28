# Pipeline Design: NexoTech Solutions Monthly Ticket Batch (LO 2)

| Field | Value |
|---|---|
| Project | Ticket routing system for NexoTech Solutions |
| Delivery | RA2 / LO 2: study themes ST4 (files, spreadsheets, reports) and ST5 (API, integration, workflow) |
| Version | 1.1 (ST4 and ST5 complete; live API confirmed) — 2026-11-27 |
| Status | Complete. Evidence runs on the team's Windows computer: `20261127_231532` (live), `20261127_231620` (cache), `20261127_231655` (V4 failure), section 7.6 |

---

## 1. The recurring task (4.1)

| Item | Description |
|---|---|
| **Recurring task** | Every month, the NexoTech help desk exports that month's tickets as a CSV file. The coordinator needs all exports checked, cleaned and routed in one run, and needs ready-to-use outputs (processed data, a workbook and a short report) without manual spreadsheet work. |
| **Intended user** | The help-desk coordinator (support manager). The coordinator does not program: they run one command, then open the workbook and the report. |
| **Required inputs** | Two or more monthly exports in `data/input/`, named `tickets_YYYY_MM.csv`, with the same six columns (section 2). For ST5, the Brazilian national holiday calendar from BrasilAPI (section 7). |
| **Useful outputs** | `processed_tickets.csv` (every ticket with queue, deadline and status), `queue_summary.csv` (tickets per queue), an Excel workbook, a text report, a run log, and the history of runs. |
| **Business question (ST4)** | How many tickets went to each queue, how many need a person to review them, and how long are the deadlines? |
| **Business question (ST5)** | Which queues have SLA deadlines that fall on a Brazilian national holiday, when the help desk works with fewer people? (Section 7.) |

## 2. Input files

| File | Rows | Period | One row represents |
|---|---|---|---|
| `data/input/tickets_2026_10.csv` | 25 | 01/10/2026 – 30/10/2026 | one support ticket opened in October 2026 |
| `data/input/tickets_2026_11.csv` | 25 | 01/11/2026 – 27/11/2026 | one support ticket opened in November 2026 |

Both files are **synthetic** (no real people or companies) and have the same columns:

| Column | Type after cleaning | Unit / format | Notes |
|---|---|---|---|
| `ticket_id` | integer | — | 1101 to 1150, unique across both files |
| `opened_at` | date and time | `YYYY-MM-DD HH:MM`, local time | when the ticket was opened |
| `description` | text | — | |
| `category` | text | — | kept exactly as exported; some values are messy on purpose (`HARDWARE`, `  Finance `, `Printer`, empty) |
| `priority` | text | — | kept exactly as exported; some values are unknown on purpose (`Urgent`, `Critical`, empty) |
| `channel` | text | — | Email, Phone or Portal |

Failure fixtures used only for robustness tests (never part of a normal run): `data/test_inputs/missing_column/`, `duplicate_id/`, `bad_date/`, `empty_file/` and `single_file/`.

**Originals are preserved.** The pipeline only reads `data/input/`. Every processed row keeps `source_file` (the export it came from) and `source_line` (its line in that file), so any result can be traced back to the original row.

## 3. Reuse of earlier logic and documented adaptations

| Earlier logic | Where it is reused | Adaptation |
|---|---|---|
| BR0 `clean_text()` (`validations.py`) | `analysis.clean_tickets()` | Applied to every row with `.apply()`. The cleaned values go to the new columns `category_clean` and `priority_clean`; the original columns are kept for traceability. |
| BR1–BR4 `route_ticket()` (`calculations.py`) | `analysis.route_tickets()` | Called once per row; its dictionary result becomes the columns `queue`, `deadline_hours` and `status`. The rules themselves are unchanged. |
| `calculate_percentage()` (`calculations.py`) | `analysis.summarize_by_queue()`, `calculate_indicators()` | Unchanged; also protects the review rate against division by zero for an empty queue. |
| Queue list `QUEUES` (`calculations.py`) | `analysis.summarize_by_queue()` | The summary always shows all four queues, even with zero tickets. |
| End-of-run summary (`main.print_summary()`) | `analysis.summarize_by_queue()` | The RA1 counters become a pandas `groupby()` with more columns (routed, needs review, high priority, deadline hours). |

**ST3 adaptation (stated honestly).** The brief asks to reuse the ST3 cleaning, aggregation and indicators. The team did not deliver separate ST3 pandas code: in RA1 the pandas work was moved out of scope (AI log Entries 007 and 011). For LO 2, `analysis.py` is that ST3 layer. It does not rewrite any rule; it wraps the RA1 functions so that they run on a pandas DataFrame, then groups and summarizes the result.

**New in LO 2:**
- `deadline_at` = `opened_at` + `deadline_hours`; empty when the ticket has no deadline (BR4).
- Average deadline is calculated only over tickets that have a deadline, so the 0 hours of BR4 tickets do not lower it.

## 4. Validation rules (run before anything is published)

Batch-level rules live in `batch_validation.py`. If one fails, a `ValueError` names the rule, the file and the line, and **the whole batch is rejected**.

| Rule | Check | Why it is needed |
|---|---|---|
| **V1** | The input folder exists and holds at least 2 `tickets_*.csv` files | The task is a multi-file batch; a missing folder or a lone file means the export step failed. |
| **V2** | Every file has exactly the six required columns | Files must be compatible to be combined; a missing `priority` column would send every ticket to Triage without any warning. |
| **V3** | No file is empty | A file with only a header means a failed export, not a month without tickets. |
| **V4** | Every `ticket_id` is filled in, a whole number, and unique across all files | A duplicated ID would count the same ticket twice in every total. |
| **V5** | Every `opened_at` is a real date (`YYYY-MM-DD HH:MM`) in 2026 | Deadlines and the holiday join (ST5) depend on this date; the holiday calendar is requested per year. |

**What is not a rejection.** An unknown or missing category or priority is a normal business case, already handled by BR3 and BR4: the ticket goes to Triage and is marked "Needs review". Rejecting the whole batch for it would stop the coordinator's work for something the rules already handle.

**Robustness results (2026-11-27):**

| Input folder | Expected | Observed |
|---|---|---|
| `data/input/` | accepted, 50 tickets | accepted: V1–V5 passed, 25 + 25 rows |
| `data/test_inputs/missing_column/` | rejected by V2 | `Batch rejected by rule V2: 'tickets_2026_11.csv' has incompatible columns (missing: ['priority'], unexpected: []).` |
| `data/test_inputs/duplicate_id/` | rejected by V4 | `Batch rejected by rule V4: duplicate ticket_id across the batch: 1103 in tickets_2026_10.csv line 4; 1103 in tickets_2026_11.csv line 2.` |
| `data/test_inputs/bad_date/` | rejected by V5 | `Batch rejected by rule V5: opened_at '2026-11-31 09:30' of ticket 1126 in 'tickets_2026_11.csv' is not a valid date (expected YYYY-MM-DD HH:MM).` |
| `data/test_inputs/empty_file/` | rejected by V3 | `Batch rejected by rule V3: 'tickets_2026_11.csv' has a header but no tickets.` |
| `data/test_inputs/single_file/` | rejected by V1 | `Batch rejected by rule V1: ... has 1 ticket file(s); at least 2 are needed.` |
| a folder that does not exist | rejected by V1 | `Batch rejected by rule V1: the input folder '...' does not exist.` |

## 5. Outputs, report and run safety (4.3)

### 5.1 One command

```
pip install -r requirements.txt      (once)
python run_pipeline.py               (normal monthly run: data/input/, holidays in auto mode)
python run_pipeline.py --input-dir data/test_inputs/duplicate_id   (robustness demo)
```

`run_pipeline.py` calls one named function per stage (section 9) and returns exit code 0 on success and 1 on failure.

### 5.2 Where the outputs go

```
output/
├── _staging/<run_id>/   the run writes here, and only here, while it is running
├── runs/<run_id>/       a run is moved here only after every stage and check has passed
├── failed/<run_id>/     a run is moved here when any stage fails (partial files stay here)
├── latest_run.txt       the latest SUCCESSFUL run: id, times, source mode, files, folder
└── run_history.csv      one row per run, successful or failed, with the error message
```

| Safety rule | How it is enforced |
|---|---|
| Partial files never look complete | Outputs are written in `_staging/`. The folder is renamed to `runs/` only after the workbook has been verified and the report and manifest saved. A failure moves it to `failed/`. |
| Earlier successes are preserved | The run ID is the start time (`YYYYMMDD_HHMMSS`); `make_run_id()` adds `_2`, `_3`, … if that folder already exists, so no run can write into another run's folder. |
| The latest run and its status are easy to find | `latest_run.txt` changes only on success; `run_history.csv` lists every run with `status` SUCCESS or FAILED and the error. The terminal also prints the run ID, status and folder at the end. |
| A rejected input stops the whole batch | Rules V1–V5 raise `ValueError`; `main()` catches it (and any unexpected error), logs it, and publishes nothing. |
| The run is logged | `run_log.txt` in the run folder records the start, the source mode, each source file and its row count, each rule result, each saved file, and SUCCESS or FAILED with the reason. (It is not named `.log`, because `*.log` files are ignored by git.) |

### 5.3 Contents of a successful run folder

| File | Contents |
|---|---|
| `processed_tickets.csv` | every validated ticket, original and cleaned values, queue, deadline, status, `source_file`, `source_line` |
| `queue_summary.csv` | one row per queue (section 6) |
| `integrated_tickets.csv` | every ticket with its deadline day, holiday match and holiday source (section 8) |
| `holiday_risk_by_queue.csv` | one row per queue: deadlines on a holiday (section 8) |
| `holidays_BR_<year>.json` and `holidays_BR_<year>_meta.json` | the exact holiday response used by the run, and its metadata (section 7) |
| `nexotech_triage_<run_id>.xlsx` | the workbook (section 6) |
| `report.txt` | the user report (section 5.4) |
| `run_log.txt` | the run log |
| `manifest.json` | run ID, source mode, input folder, each source file with its row count and SHA-256 checksum, the external source metadata, list of outputs, totals |

### 5.4 The user report (`report.txt`)

1. **Run**: run ID, start time, input folder, source mode, each source file with its number of tickets.
2. **Scope**: period covered (first and last `opened_at`), number of tickets, statement that all outputs come from the same validated data.
3. **Evidence** (calculated only): total tickets, routed, needs review (with the BR3/BR4 split), high-priority tickets, average deadline, busiest queue, and a per-queue table.
4. **External data** (calculated): provider, request, acquisition date, source mode, the join, the holidays in the period, deadlines on a holiday per queue, and the list of those tickets.
5. **Interpretation** (the team's reading, kept separate): one finding and one limitation for the local data, and one of each for the external data.

Indicators reused from earlier work: tickets per queue and share per queue (RA1 end-of-run summary, `calculate_percentage()`), and the needs-review count (RA1 summary). New: the BR3/BR4 split, high-priority count and average deadline.

**Same data everywhere.** The CSVs, the workbook and the report are all built in `stage_store()` from the same `processed`, `integrated`, `summary`, `risk` and `indicators` objects; nothing is re-read from the inputs. `verify_workbook()` checks that the workbook matches the CSVs before the run is published.

### 5.5 Robustness results of the full command (2026-11-27)

| Run | Expected | Observed |
|---|---|---|
| `python run_pipeline.py` | SUCCESS, published in `runs/` | SUCCESS; all outputs in `runs/<run_id>/` (6 files in the ST4 version, 10 after ST5); `latest_run.txt` updated; exit code 0 |
| `--input-dir data/test_inputs/duplicate_id` | FAILED by V4, nothing published | FAILED; only `run_log.txt` in `failed/<run_id>/`; `latest_run.txt` unchanged; history row with the V4 message; exit code 1 |
| `--input-dir data/test_inputs/missing_column`, started in the same second as the previous run | FAILED by V2, separate folder | FAILED in `failed/<run_id>_2/` (no folder reused) |
| A simulated disk error during workbook verification (after the CSVs and workbook were written) | FAILED, partial files not published | FAILED; the two CSVs and the workbook stayed in `failed/<run_id>/`; `runs/` and `latest_run.txt` unchanged |
| A second normal run | SUCCESS, the first run kept | both run folders present in `runs/`; `latest_run.txt` points to the newer one |

## 6. Workbook (4.2)

`excel_report.py` creates `nexotech_triage_<run_id>.xlsx` with pandas (`ExcelWriter`, engine `openpyxl`) from the validated batch; no manual step is needed.

| Sheet | One row is | Contents |
|---|---|---|
| **Tickets** | one ticket | the 14 columns of `processed_tickets.csv` plus the 6 holiday columns of `integrated_tickets.csv` |
| **Queue summary** | one queue | tickets, routed, needs review, high priority, tickets with a deadline, total deadline hours, share of tickets (%), needs review (%), average deadline (hours). Built by `summarize_by_queue()` (a `groupby` on `queue`, the ST3 aggregation that replaces the RA1 counters), **sorted by number of tickets, highest first**, because the coordinator plans staff by workload. |
| **Holiday SLA risk** | one queue | tickets, tickets with a deadline, deadlines on a holiday, high priority on a holiday, deadline hours on a holiday, % on a holiday; sorted by deadlines on a holiday (section 8) |
| **Holidays (API)** | one national holiday | date, name, type and year requested, as received from BrasilAPI (section 7) |
| **Checks** | one check | input rules V1–V5, holiday data checks, key uniqueness, integration reconciliation and workbook verification, each with expected value, observed value and PASS/FAIL (36 checks in a normal run) |

**Presentation (every sheet):** readable headers (for example `deadline_hours` → "Deadline (hours)") in bold white on dark blue; column widths fitted to the longest value (maximum 60); number formats (`0` for IDs, `#,##0` for counts and hours, `0.0` for averages, `0.0"%"` for percentages, `yyyy-mm-dd hh:mm` for dates); the header row frozen (`freeze_panes = "A2"`); filter buttons on every column (`auto_filter`).

**Values stay numeric.** Counts, hours and percentages are written as numbers, not text. Percentages are stored as 0–100, the same values as in `queue_summary.csv`, and the format only adds the % sign, so a value in the workbook can be compared directly with the CSV.

**Verification (`verify_workbook()`).** After the file is saved, it is read back with `pandas.read_excel()` and compared with the two CSV files of the same run:

| Check | Result on 2026-11-27 |
|---|---|
| Tickets sheet rows = processed CSV rows | 50 = 50 |
| Same ticket IDs in the sheet and the CSV | True |
| Deadline hours are stored as numbers | True |
| Total deadline hours: Tickets sheet = processed CSV | 1776 = 1776 |
| Summary tickets total = processed CSV rows | 50 = 50 |
| Summary deadline-hour total = processed CSV total | 1776 = 1776 |
| Summary sheet = summary CSV (tickets per queue) | equal |
| Tickets per queue: summary sheet = a recount of the processed CSV | equal |
| Summary sorted by tickets, highest first | [17, 14, 11, 8] |
| Tickets sheet rows = integrated CSV rows | 50 = 50 |
| Deadlines on a holiday: Tickets sheet = integrated CSV | 11 = 11 |
| Holiday SLA risk: tickets total = processed CSV rows | 50 = 50 |
| Holiday SLA risk: deadlines on a holiday = integrated CSV | 11 = 11 |
| Holidays (API) sheet rows = holidays received | 14 = 14 (live run `20261127_231532`) |

If any check fails, `verify_workbook()` raises `ValueError` and the run is not published. The results are appended to the **Checks** sheet, so the reader can see the reconciliation inside the workbook itself.

## 7. External data: BrasilAPI national holidays (5.1)

### 7.1 Why the local data cannot answer the question

The ST5 question is: **which queues have SLA deadlines that fall on a Brazilian national holiday?** On a holiday the help desk works with fewer people, so a deadline that expires that day is more likely to be missed. The exports only have `opened_at` and the routing rules only give a number of hours. Nothing in the local data says which days are holidays, and the list changes every year (Carnival, Good Friday and Corpus Christi move), so it cannot be typed once into the code.

### 7.2 Why BrasilAPI

| Need | BrasilAPI `/api/feriados/v1/{year}` |
|---|---|
| Brazilian national calendar (NexoTech is a Brazilian company) | returns the national holidays of the requested year, including the movable ones |
| Simple to call from a beginner-level program | one GET request, no key, no registration, no login |
| Easy to parse | a JSON list of small dictionaries |
| Documented and inspectable | open-source project (MIT license) at https://github.com/BrasilAPI/BrasilAPI |

Alternative considered: Nager.Date (international). Not chosen because BrasilAPI is a Brazilian, Portuguese-language source for a Brazilian company (AI log Entry 032).

### 7.3 Request (`fetch_holidays()`)

| Item | Value |
|---|---|
| Provider | BrasilAPI (https://brasilapi.com.br) |
| Endpoint | `GET https://brasilapi.com.br/api/feriados/v1/{year}` |
| Parameter | `year`: a path parameter with 4 digits; the pipeline requests every year in which a deadline falls (2026 for this batch) |
| Headers | `Accept: application/json`, `User-Agent: NexoTech-triage-course-project` |
| Timeout | `timeout=10` seconds |
| HTTP errors | `response.raise_for_status()`: any 4xx or 5xx status stops the request |
| Errors handled | timeout, HTTP error status, connection/proxy/DNS error, response that is not JSON. Each becomes a `ValueError` with a clear message that includes the URL |
| Units | `date`: a calendar day, ISO 8601 text `YYYY-MM-DD`, no time or time zone (a holiday covers the whole local day). `name` and `type`: text in Portuguese. Scope: national holidays only |
| Conditions of use | free public API with no key; open-source under the MIT license; no published rate limit or availability guarantee, so the pipeline makes one request per year per run and keeps a saved copy |

**Saved response.** After the checks in 7.5 pass, `save_to_cache()` writes `data/external/holidays_BR_<year>.json` (the raw list exactly as received) and `holidays_BR_<year>_meta.json`. The metadata holds the provider, endpoint, URL, method, parameters, timeout, HTTP status, acquisition date and time with time zone, the SHA-256 of the response, the number of records, the JSON structure, units and conditions of use. Both files are copied into every run folder that used them. Each file is first written to a `.tmp` file and then renamed, and only after the checks pass, so an unsuitable response can never replace a good saved copy.

### 7.4 JSON structure and DataFrame (`holidays_to_frame()`)

```
[                                   <- a list (one element per holiday)
  {"date": "2026-10-12",            <- dictionary: the fields used
   "name": "Nossa Senhora Aparecida",
   "type": "national"},
  ...
]
```

| JSON key | DataFrame column | Type after conversion |
|---|---|---|
| `date` | `holiday_date` | datetime64, parsed with the exact format `%Y-%m-%d` |
| `name` | `holiday_name` | text, spaces removed |
| `type` | `holiday_type` | text |
| (the requested year) | `holiday_year` | integer |

Other keys the provider may add are ignored. The real 2026 response also has `weekday` (for example "segunda-feira"), which is not needed because pandas can derive the weekday from the date.

### 7.5 Checks on the external data and what the code does when they fail

| Check | Function | When it fails |
|---|---|---|
| The response is a list | `check_json_structure()` | `ValueError` "holiday data for 2026 is not a list" (for example when the API answers with an error dictionary) |
| The list is not empty | `check_json_structure()` | `ValueError` "holiday data for 2026 is empty" |
| Every item is a dictionary with `date`, `name` and `type` | `check_json_structure()` | `ValueError` naming the item and the missing key |
| Every date is a real `YYYY-MM-DD` date (type check) | `check_holiday_frame()` | `ValueError` "some holiday dates for 2026 are not valid" |
| Coverage: every date is inside the requested year | `check_holiday_frame()` | `ValueError` "... are outside 2026" |
| Every holiday has a name | `check_holiday_frame()` | `ValueError` |
| One row per date (needed for the join) | `check_holiday_frame()` | `ValueError` listing the repeated dates |

**How the run reacts:**

| Source mode | Live request or its checks fail | No saved copy |
|---|---|---|
| `live` | the run stops: FAILED, moved to `output/failed/`, nothing published | not used |
| `cache` | not used | the run stops: FAILED, message "run once with --source live while online" |
| `auto` (default) | a WARNING is logged and the saved copy is used; the source mode becomes `cache (fallback: live failed - <reason>)` | the run stops: FAILED |

In every case the saved copy goes through the same checks as a live response.

### 7.6 Test results (2026-11-27)

The AI's test environment could not reach brasilapi.com.br: its network proxy refused the connection (HTTP 403). The real network failure was used to test the error and fallback paths. The success paths were tested with a **test fixture**: a list written by hand in the BrasilAPI format from the official 2026 national calendar, sent through a replaced `requests.get`. The fixture is not part of the repository, and `data/external/` is created only by a real live run.

| Test | Expected | Observed |
|---|---|---|
| `--source live`, no network | FAILED, clear reason | FAILED: "could not reach BrasilAPI (ProxyError): https://brasilapi.com.br/api/feriados/v1/2026" |
| `--source auto`, no network, no saved copy | FAILED | FAILED: "no saved holiday data for 2026 in data/external/ (run once with --source live while online)" |
| `--source cache`, no saved copy | FAILED | same message |
| `--source live`, valid response (fixture) | SUCCESS, copy saved | SUCCESS, source mode `live`; both files created in `data/external/` |
| `--source cache` | SUCCESS | SUCCESS, source mode `cache` |
| `--source auto`, no network, saved copy present | SUCCESS with fallback | SUCCESS, source mode `cache (fallback: live failed - could not reach BrasilAPI (ProxyError) ...)` |
| Timeout (simulated) | FAILED | "BrasilAPI did not answer within 10 s" |
| HTTP 500 (simulated) | FAILED | "BrasilAPI returned HTTP 500" |
| HTML instead of JSON (simulated) | FAILED | "... with something that is not JSON" |
| Error dictionary instead of a list (simulated) | FAILED | "holiday data for 2026 is not a list (got dict)" |
| Item without `name` (simulated) | FAILED | "holiday item 0 for 2026 has no ['name']" |
| Date `01/01/2026` (simulated) | FAILED | "some holiday dates for 2026 are not valid YYYY-MM-DD dates" |
| A date from 2025 (simulated) | FAILED | "1 holiday(s) in the 2026 response are outside 2026" |
| Empty list (simulated) | FAILED | "holiday data for 2026 is empty" |
| Repeated date, `--source auto`, saved copy present | SUCCESS with fallback; saved copy not replaced | SUCCESS, `cache (fallback: live failed - holiday dates repeat ...)`; saved copy unchanged |

**Real runs on the team's Windows computer (2026-11-27).** These are the evidence runs in `output/` (AI log Entries 035 and 036):

| Run ID | Command | Status and source mode | Result |
|---|---|---|---|
| `20261127_231532` | `python run_pipeline.py --source live` | SUCCESS, `live` | GET https://brasilapi.com.br/api/feriados/v1/2026 → HTTP 200; **14** national holidays; acquired **2026-11-27T23:15:32-03:00**; response SHA-256 `8dec9cb8c0e2a10b80dc1c798dc35c67537cc2d886f122d502d907211f8eba69`; the 4 holiday checks passed; saved to `data/external/` and copied into the run folder |
| `20261127_231620` | `python run_pipeline.py --source cache` | SUCCESS, `cache` | used the saved copy (same 14 holidays, same acquisition time) with no request; same results as the live run |
| `20261127_231655` | `python run_pipeline.py --input-dir data/test_inputs/duplicate_id` | FAILED (`requested auto`) | rejected by V4 at stage 1, before any API request; only `run_log.txt` in `output/failed/20261127_231655/`; `latest_run.txt` still points to `20261127_231620` |

`output/run_history.csv` also lists an earlier set from the same evening with the same outcomes: `20261127_231158` (live), `20261127_231200` (cache) and `20261127_231202` (V4 failure).

**Real response compared with the test fixture:**
- 14 holidays instead of 13: BrasilAPI lists Carnaval on two dates, 2026-02-16 and 2026-02-17. The dates are still unique, so the uniqueness check passed.
- Each item has an extra key, `weekday`, which is ignored (7.4).
- Neither difference changed the integration result, because no ticket deadline falls on a Carnaval day.

## 8. Integration (5.2)

### 8.1 What one row means

| Source | One row is | Unique key | Rows in this batch |
|---|---|---|---|
| Processed tickets (local, from both exports) | one support ticket | `ticket_id` | 50 |
| Holidays (BrasilAPI) | one national holiday date | `holiday_date` | 14 (all national holidays of 2026; Carnaval on two dates) |
| Integrated tickets (result) | one support ticket, with its holiday match | `ticket_id` | 50 (must equal the processed tickets) |

### 8.2 Join key

| Side | Key | How it is normalized |
|---|---|---|
| Tickets | `deadline_date` | `deadline_at` (= `opened_at` + `deadline_hours`) with the time removed (`.dt.normalize()`): the calendar day on which the deadline expires. Empty for tickets without a deadline (BR4). |
| Holidays | `holiday_date` | parsed from `YYYY-MM-DD` and normalized to midnight (`.dt.normalize()`); 14 unique dates in the live response |

Both keys are pandas dates at midnight, so `2026-11-20 17:30` and `2026-11-20` match on the same day. The deadline day is used, not the opening day, because the risk is a deadline that expires when fewer people are working (AI log Entry 032).

### 8.3 Checks before and after the join

**Before:** `check_key_uniqueness()` confirms that `ticket_id` is unique (50) and that `holiday_date` is unique. If a holiday date repeated, one ticket could match two holidays and be counted twice, so the run stops.

**Join:** `pd.merge(tickets, holidays, how="left", left_on="deadline_date", right_on="holiday_date", validate="many_to_one", indicator=...)`.
- `how="left"` keeps every ticket, matched or not.
- `validate="many_to_one"` makes pandas raise an error if the relationship were anything other than many tickets to at most one holiday.
- The indicator gives each ticket one of three outcomes in `holiday_match`:

| `holiday_match` | Meaning | Count |
|---|---|---|
| deadline on a holiday | the deadline day is a national holiday | 11 |
| deadline on an ordinary day | the ticket has a deadline, but not on a holiday | 35 |
| no deadline (BR4) | the priority is unknown, so there is no deadline day to match (an expected non-match) | 4 |

**After:** `reconcile()` compares the tickets before and after the join. Any difference stops the run.

| Check | Before | After |
|---|---|---|
| Rows | 50 | 50 |
| `ticket_id` unique | yes | yes |
| Same ticket IDs | — | yes |
| Total deadline hours (business total) | 1776 | 1776 |
| Tickets per queue | Admin 8, L1 17, L2 14, Triage 11 | same |
| Deadline hours per queue | Admin 296, L1 500, L2 524, Triage 456 | same |
| Tickets per source file | 25 + 25 | same |
| Holiday + ordinary day + no deadline | — | 11 + 35 + 4 = 50 |
| Tickets without a deadline = BR4 tickets | 4 | 4 |
| Every row keeps `source_file` and `source_line` | yes | yes |

### 8.4 Traceability

Every row of `integrated_tickets.csv` (and of the Tickets sheet) keeps:
- the **local source**: `source_file` and `source_line`, the line of the original export;
- the **external source**: `holiday_source`, the BrasilAPI URL and its acquisition date and time, plus `holiday_name` and `holiday_type` when it matched.

The original exports in `data/input/` are only read. The exact holiday response used is copied into the run folder, with its metadata and SHA-256.

### 8.5 Result (live run `20261127_231532`; the cache run and the test data gave the same values)

`summarize_holiday_risk()` groups the integrated tickets by queue and sorts by deadlines on a holiday:

| Queue | With deadline | Deadlines on a holiday | % | High priority on a holiday |
|---|---|---|---|---|
| L1 Helpdesk | 17 | 5 | 29.4 | 1 |
| L2 Field Team | 14 | 3 | 21.4 | 2 |
| Admin | 8 | 2 | 25.0 | 0 |
| Triage | 7 | 1 | 14.3 | 0 |

11 of the 46 tickets with a deadline (23.9%) expire on 12/10, 02/11, 15/11 or 20/11.

## 9. Workflow and how to run (5.3)

### 9.1 One command

```
python run_pipeline.py [--source auto|live|cache] [--input-dir PATH]
```

In VS Code, the same command is available as a task (`.vscode/tasks.json`): **Terminal → Run Task… → NexoTech: run pipeline (auto: live API, else saved copy)**, or **Ctrl+Shift+B**. Other tasks: install requirements, live only, saved copy only, and the duplicate-ID robustness demo. Every task calls `python` from the terminal's PATH. The team changed this from `${command:python.interpreterPath}` so the tasks run on their computers (AI log Entry 036). Run the "install requirements" task once so the libraries are installed for that Python.

### 9.2 Stages (named functions in `run_pipeline.py`)

| # | Stage | Function | Modules | Theme |
|---|---|---|---|---|
| 1 | Acquire and validate the local exports | `stage_acquire_and_validate()` | `batch_io`, `batch_validation` | ST4 |
| 2 | Clean, route, summarize | `stage_process()` | `analysis` | ST4 (ST3 logic) |
| 3 | Acquire and check the holidays | `stage_acquire_holidays()` | `holidays_api` | ST5 acquisition + validation |
| 4 | Integrate and reconcile | `stage_integrate()` | `integration` | ST5 integration |
| 5 | Store: CSVs, workbook + verification, report, manifest | `stage_store()` | `batch_io`, `excel_report`, `text_report` | ST4 + ST5 storage |
| — | Publish or fail | `main()` | `batch_io` | run safety |

`run_all_stages()` calls stages 1 to 5 in order. `main()` creates the run ID and the staging folder, starts the run log, calls `run_all_stages()`, then moves the folder to `runs/` (success) or `failed/` (any error). It updates `latest_run.txt` only on success and adds a row to `run_history.csv` in both cases.

### 9.3 Source mode is recorded everywhere

| Where | What it shows |
|---|---|
| `run_log.txt` | the requested mode at the start, each year's mode and acquisition date, any fallback WARNING, and the final mode on the SUCCESS line |
| `manifest.json` | `source_mode` and the full metadata of each external source |
| `run_history.csv` | `source_mode` column: `live`, `cache`, `cache (fallback: ...)`, or `requested <mode>` when the run failed before the holidays were acquired |
| `report.txt` | section 1 (run) and section 4 (external data) |
| `latest_run.txt` | `source_mode` of the latest successful run |

### 9.4 Incomplete results and earlier runs

The ST4 rules of section 5 apply to the whole workflow: every stage writes only into `output/_staging/<run_id>/`, a failed holiday request or a failed reconciliation moves the folder to `output/failed/`, and earlier successful runs and the saved holiday copy are never changed by a failed run (tests in 5.5 and 7.6).

---

*During the preparation of this document, the author(s) used Claude (Anthropic, model claude-opus-5-5) to draft the task description, the input and reuse tables and the validation-rule justifications from the team's decisions (AI log Entries 032 and 033), the workbook, report and run-safety sections (Entry 034), the API, integration and workflow sections (Entry 035), and the record of the team's live runs (Entry 036). After using this tool, the author(s) reviewed and edited the content as needed and take full responsibility for the content.*
