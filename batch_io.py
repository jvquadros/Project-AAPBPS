# batch_io.py
# Reading and saving files for the NexoTech Solutions monthly ticket batch.
# The original exports in data/input/ are only read, never changed. Every row
# keeps the name of the file it came from and its line number, so any result
# can be traced back to its source.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the file
# discovery, loading and saving functions for the LO 2 batch (AI log Entry 033).
# After using this tool, the author(s) reviewed and edited the content as needed
# and take full responsibility for the content.

from pathlib import Path

import pandas as pd

from batch_validation import check_input_files, validate_file, validate_batch

# Folders are written once, relative to the project folder.
PROJECT_DIR = Path(__file__).resolve().parent
INPUT_DIR = PROJECT_DIR / "data" / "input"
OUTPUT_DIR = PROJECT_DIR / "output"

# Only files that follow the export naming rule are part of the batch.
FILE_PATTERN = "tickets_*.csv"


def find_input_files(input_dir):
    """Return the ticket files in the input folder, sorted by name (oldest month first)."""
    if not input_dir.is_dir():
        return []
    return sorted(input_dir.glob(FILE_PATTERN))


def read_ticket_file(path):
    """Read one export as text and add the source file name and line number.

    Every column is read as text (dtype=str) and empty cells stay as "", so
    the original values reach the cleaning step (BR0) unchanged.
    """
    frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")
    frame["source_file"] = path.name
    # Line 1 is the header, so the first ticket is on line 2 of the file
    frame["source_line"] = range(2, len(frame) + 2)
    return frame


def load_validated_batch(input_dir):
    """Find, read and validate every export, then return one combined batch.

    Returns (batch, file_summary, checks):
      batch        - all tickets from all files, still as raw text
      file_summary - one dictionary per file: name and number of rows
      checks       - (rule, result) pairs for the run log and the workbook
    Raises ValueError when a rule fails, which stops the whole batch.
    """
    file_paths = find_input_files(input_dir)
    checks = [("V1", check_input_files(input_dir, file_paths))]

    frames = []
    file_summary = []
    for path in file_paths:
        frame = read_ticket_file(path)
        checks.extend(validate_file(frame.drop(columns=["source_file", "source_line"]),
                                    path.name))
        frames.append(frame)
        file_summary.append({"source_file": path.name, "rows": len(frame)})

    batch = pd.concat(frames, ignore_index=True)
    checks.extend(validate_batch(batch))
    return batch, file_summary, checks


def save_csv(frame, path):
    """Save a DataFrame as UTF-8 CSV without the index column and return the path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Run folders (4.3): a run writes only into output/_staging/<run_id>/. The
# folder is moved to output/runs/<run_id>/ when every step has passed, or to
# output/failed/<run_id>/ when the run stops. A run never writes into another
# run's folder, so earlier successful outputs are always kept.
# ---------------------------------------------------------------------------

STAGING_DIR = OUTPUT_DIR / "_staging"
RUNS_DIR = OUTPUT_DIR / "runs"
FAILED_DIR = OUTPUT_DIR / "failed"
LATEST_RUN_FILE = OUTPUT_DIR / "latest_run.txt"
RUN_HISTORY_FILE = OUTPUT_DIR / "run_history.csv"

RUN_HISTORY_COLUMNS = ["run_id", "started_at", "finished_at", "status", "source_mode",
                       "input_dir", "source_files", "tickets", "output_folder", "error"]


def make_run_id(started_at):
    """Return a run ID from the start time, for example 20261127_224915.

    A suffix is added if a folder with the same ID already exists, so a run
    can never reuse (and overwrite) another run's folder.
    """
    run_id = started_at.strftime("%Y%m%d_%H%M%S")
    candidate = run_id
    number = 2
    while ((STAGING_DIR / candidate).exists() or (RUNS_DIR / candidate).exists()
           or (FAILED_DIR / candidate).exists()):
        candidate = f"{run_id}_{number}"
        number = number + 1
    return candidate


def create_staging_folder(run_id):
    """Create and return the empty staging folder of this run."""
    folder = STAGING_DIR / run_id
    folder.mkdir(parents=True)
    return folder


def move_run_folder(staging_folder, destination_dir):
    """Move the staging folder into runs/ or failed/ and return its new path."""
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / staging_folder.name
    staging_folder.rename(destination)
    return destination


def write_latest_run(run_record):
    """Point latest_run.txt to the newest SUCCESSFUL run (failed runs never change it)."""
    lines = [
        "Latest successful run of the NexoTech ticket triage pipeline",
        f"run_id:       {run_record['run_id']}",
        f"status:       {run_record['status']}",
        f"started_at:   {run_record['started_at']}",
        f"finished_at:  {run_record['finished_at']}",
        f"source_mode:  {run_record['source_mode']}",
        f"source_files: {run_record['source_files']}",
        f"tickets:      {run_record['tickets']}",
        f"folder:       {run_record['output_folder']}",
        "Every run, including failed ones, is listed in run_history.csv.",
    ]
    LATEST_RUN_FILE.parent.mkdir(parents=True, exist_ok=True)
    LATEST_RUN_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return LATEST_RUN_FILE


def append_run_history(run_record):
    """Add one row (success or failure) to run_history.csv, creating it if needed."""
    row = pd.DataFrame([run_record], columns=RUN_HISTORY_COLUMNS)
    RUN_HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not RUN_HISTORY_FILE.exists()
    row.to_csv(RUN_HISTORY_FILE, mode="a", header=is_new, index=False, encoding="utf-8")
    return RUN_HISTORY_FILE
