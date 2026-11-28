# batch_validation.py
# Batch-level validation rules (V1 to V5) for the NexoTech Solutions monthly
# ticket exports. These rules decide whether a whole batch may be processed.
# If any rule fails, the function raises a ValueError that names the rule and
# the file, and the whole batch is rejected: nothing is published.
#
# Record-level problems that the business rules already handle (an unknown
# category or priority, BR3 and BR4) are NOT rejections here: those tickets
# are routed to Triage and marked "Needs review", as in RA1.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the
# validation functions from the rules approved by the team (AI log Entries 032
# and 033). After using this tool, the author(s) reviewed and edited the content
# as needed and take full responsibility for the content.

import pandas as pd

# The columns every monthly export must have, in this order.
REQUIRED_COLUMNS = ["ticket_id", "opened_at", "description", "category",
                    "priority", "channel"]

# Minimum number of files in one batch (the task is a multi-file batch).
MIN_FILES = 2

# Format of the opening date and time in the exports, for example 2026-11-20 13:30.
OPENED_AT_FORMAT = "%Y-%m-%d %H:%M"

# The batch must belong to this year (the holiday calendar is requested per year).
REPORTING_YEAR = 2026


def reject(rule_id, message):
    """Stop the batch with a clear error that names the rule that failed."""
    raise ValueError(f"Batch rejected by rule {rule_id}: {message}")


def check_input_files(input_dir, file_paths):
    """V1: the input folder exists and holds at least MIN_FILES ticket files."""
    if not input_dir.is_dir():
        reject("V1", f"the input folder '{input_dir}' does not exist.")
    if len(file_paths) < MIN_FILES:
        reject("V1", f"the input folder '{input_dir}' has {len(file_paths)} "
                     f"ticket file(s); at least {MIN_FILES} are needed.")
    return f"{len(file_paths)} input files found"


def check_columns(frame, file_name):
    """V2: the file has exactly the required columns, so all files are compatible."""
    columns = list(frame.columns)
    missing = [name for name in REQUIRED_COLUMNS if name not in columns]
    extra = [name for name in columns if name not in REQUIRED_COLUMNS]
    if missing or extra:
        reject("V2", f"'{file_name}' has incompatible columns "
                     f"(missing: {missing}, unexpected: {extra}).")
    return f"{file_name}: columns match"


def check_not_empty(frame, file_name):
    """V3: the file holds at least one ticket (an empty export means a failed export)."""
    if len(frame) == 0:
        reject("V3", f"'{file_name}' has a header but no tickets.")
    return f"{file_name}: {len(frame)} rows"


def check_ticket_ids(batch):
    """V4: every ticket_id is filled in, is a whole number and is unique in the batch."""
    ids = batch["ticket_id"].astype(str).str.strip()

    blank_rows = batch[ids == ""]
    if len(blank_rows) > 0:
        first = blank_rows.iloc[0]
        reject("V4", f"ticket_id is empty in '{first['source_file']}' "
                     f"(line {first['source_line']}).")

    not_number = batch[~ids.str.fullmatch(r"\d+")]
    if len(not_number) > 0:
        first = not_number.iloc[0]
        reject("V4", f"ticket_id '{first['ticket_id']}' in '{first['source_file']}' "
                     f"(line {first['source_line']}) is not a whole number.")

    duplicated = batch[ids.duplicated(keep=False)]
    if len(duplicated) > 0:
        details = [f"{row['ticket_id']} in {row['source_file']} line {row['source_line']}"
                   for _, row in duplicated.iterrows()]
        reject("V4", "duplicate ticket_id across the batch: " + "; ".join(details) + ".")
    return f"{len(batch)} unique ticket IDs"


def check_opened_at(batch):
    """V5: every opened_at is a real date and time inside REPORTING_YEAR."""
    opened = pd.to_datetime(batch["opened_at"].astype(str).str.strip(),
                            format=OPENED_AT_FORMAT, errors="coerce")

    invalid = batch[opened.isna()]
    if len(invalid) > 0:
        first = invalid.iloc[0]
        reject("V5", f"opened_at '{first['opened_at']}' of ticket {first['ticket_id']} "
                     f"in '{first['source_file']}' is not a valid date "
                     f"(expected YYYY-MM-DD HH:MM).")

    outside = batch[opened.dt.year != REPORTING_YEAR]
    if len(outside) > 0:
        first = outside.iloc[0]
        reject("V5", f"ticket {first['ticket_id']} in '{first['source_file']}' "
                     f"was opened outside {REPORTING_YEAR} ({first['opened_at']}).")
    return f"all dates valid, {opened.min():%Y-%m-%d} to {opened.max():%Y-%m-%d}"


def validate_file(frame, file_name):
    """Run the per-file rules (V2, V3) and return one result line per rule."""
    return [("V2", check_columns(frame, file_name)),
            ("V3", check_not_empty(frame, file_name))]


def validate_batch(batch):
    """Run the whole-batch rules (V4, V5) and return one result line per rule."""
    return [("V4", check_ticket_ids(batch)),
            ("V5", check_opened_at(batch))]
