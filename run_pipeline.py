# run_pipeline.py
# The single command that runs the NexoTech Solutions monthly ticket batch,
# from the local exports and the external holiday calendar to the published
# outputs.
#
#   python run_pipeline.py                         (default: --source auto)
#   python run_pipeline.py --source live           (API only; fails if offline)
#   python run_pipeline.py --source cache          (saved API response; works offline)
#   python run_pipeline.py --input-dir PATH        (another folder, e.g. a test fixture)
#
# Stages (each one a named function):
#   1. acquire and validate the local exports  (batch_io, batch_validation)   - ST4
#   2. clean, route and summarize              (analysis)                     - ST4
#   3. acquire and check the holidays          (holidays_api)                 - ST5
#   4. integrate and reconcile                 (integration)                  - ST5
#   5. store: CSVs, workbook (+ verification), report, manifest               - ST4 + ST5
#   then publish: move the run folder from output/_staging/ to output/runs/.
# If any stage fails, the run folder goes to output/failed/ instead, the
# failure is written to the run log and run_history.csv, and latest_run.txt
# keeps pointing to the last successful run.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the run
# orchestration, run log and staging/publishing logic (AI log Entry 034) and to
# connect the holiday acquisition and integration stages (AI log Entry 035).
# After using this tool, the author(s) reviewed and edited the content as needed
# and take full responsibility for the content.

import argparse
import hashlib
import json
import logging
import shutil
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

from batch_io import (INPUT_DIR, PROJECT_DIR, RUNS_DIR, FAILED_DIR, load_validated_batch,
                      save_csv, make_run_id, create_staging_folder, move_run_folder,
                      write_latest_run, append_run_history)
from analysis import clean_tickets, route_tickets, summarize_by_queue, calculate_indicators
from holidays_api import SOURCE_AUTO, SOURCE_CHOICES, acquire_holidays, cache_paths
from integration import (add_deadline_date, prepare_holiday_key, check_key_uniqueness,
                         join_holidays, reconcile, summarize_holiday_risk, holidays_in_period)
from calculations import calculate_percentage
from excel_report import build_workbook, verify_workbook, add_checks_to_workbook
from text_report import write_report

RUN_LOG_NAME = "run_log.txt"   # not .log, because *.log is ignored by git
CHECK_COLUMNS = ["stage", "check", "expected", "observed", "result"]


def parse_arguments():
    """Read the optional command-line arguments."""
    parser = argparse.ArgumentParser(description="NexoTech monthly ticket triage pipeline")
    parser.add_argument("--input-dir", default=str(INPUT_DIR),
                        help="folder with the tickets_*.csv exports (default: data/input)")
    parser.add_argument("--source", choices=SOURCE_CHOICES, default=SOURCE_AUTO,
                        help="holiday data: auto (live, else saved copy), live, or cache")
    return parser.parse_args()


def start_run_log(log_path):
    """Return a logger that writes to the run log file and to the terminal."""
    logger = logging.getLogger("nexotech_pipeline")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    style = logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s", "%Y-%m-%d %H:%M:%S")
    for handler in (logging.FileHandler(log_path, encoding="utf-8"),
                    logging.StreamHandler(sys.stdout)):
        handler.setFormatter(style)
        logger.addHandler(handler)
    return logger


def close_run_log(logger):
    """Close the log file, so the run folder can be moved (needed on Windows)."""
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)


def file_checksum(path):
    """Return the SHA-256 of a file, to prove later that an input was not changed."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stage_acquire_and_validate(input_dir, logger):
    """Stage 1: read every export and apply rules V1 to V5 (fail-fast)."""
    logger.info(f"STAGE 1 - acquire and validate local exports: {input_dir}")
    batch, file_summary, checks = load_validated_batch(input_dir)
    for item in file_summary:
        item["sha256"] = file_checksum(input_dir / item["source_file"])
        logger.info(f"  source file {item['source_file']}: {item['rows']} rows")
    for rule, result in checks:
        logger.info(f"  {rule} passed: {result}")
    return batch, file_summary, checks


def stage_process(batch, logger):
    """Stage 2: clean (BR0), route (BR1-BR4), summarize and calculate indicators."""
    logger.info("STAGE 2 - clean, route and summarize")
    processed = route_tickets(clean_tickets(batch))
    summary = summarize_by_queue(processed)
    indicators = calculate_indicators(processed, summary)
    if int(summary["tickets"].sum()) != len(processed):
        raise ValueError("summary does not count every processed ticket exactly once")
    logger.info(f"  {indicators['total_tickets']} tickets, "
                f"{indicators['needs_review_tickets']} need review, "
                f"{indicators['total_deadline_hours']} deadline hours")
    return processed, summary, indicators


def stage_acquire_holidays(processed, source, logger):
    """Stage 3: get the national holidays for every year the deadlines reach."""
    years = sorted(int(year) for year in processed["deadline_at"].dropna().dt.year.unique())
    logger.info(f"STAGE 3 - acquire holidays (source {source}) for {years}")
    holidays, source_mode, metadata_list, checks = acquire_holidays(years, source, logger)
    for check, result in checks:
        logger.info(f"  holiday check {check}: {result}")
    logger.info(f"  holiday source mode: {source_mode}")
    return holidays, source_mode, metadata_list, checks


def stage_integrate(processed, holidays, metadata_list, logger):
    """Stage 4: join tickets to holidays on the deadline day and reconcile."""
    logger.info("STAGE 4 - integrate tickets with holidays")
    tickets = add_deadline_date(processed)
    keyed_holidays = prepare_holiday_key(holidays)
    key_checks = check_key_uniqueness(tickets, keyed_holidays)
    for check, result in key_checks:
        logger.info(f"  {check}: {result}")

    holiday_source = "; ".join(f"BrasilAPI {meta['url']} acquired {meta['acquired_at']}"
                               for meta in metadata_list)
    integrated = join_holidays(tickets, keyed_holidays, holiday_source)
    results, match_counts = reconcile(tickets, integrated)
    logger.info(f"  rows {len(tickets)} -> {len(integrated)}; deadline hours "
                f"{int(tickets['deadline_hours'].sum())} -> {int(integrated['deadline_hours'].sum())}")
    logger.info(f"  matches: {match_counts['matched']} on a holiday, "
                f"{match_counts['ordinary_day']} on an ordinary day, "
                f"{match_counts['no_deadline']} without a deadline")
    logger.info(f"  {len(results)} reconciliation checks passed")
    risk = summarize_holiday_risk(integrated)
    return integrated, keyed_holidays, risk, match_counts, key_checks, results


def build_checks_table(input_checks, holiday_checks, key_checks, reconciliation):
    """Collect every check of the run into one table for the workbook's Checks sheet."""
    rows = [{"stage": "Input validation", "check": rule, "expected": "pass",
             "observed": result, "result": "PASS"} for rule, result in input_checks]
    rows += [{"stage": "Holiday data checks", "check": check, "expected": "pass",
              "observed": result, "result": "PASS"} for check, result in holiday_checks]
    rows += [{"stage": "Integration keys", "check": check, "expected": "pass",
              "observed": result, "result": "PASS"} for check, result in key_checks]
    rows += reconciliation
    return pd.DataFrame(rows, columns=CHECK_COLUMNS)


def stage_store(run_folder, run_info, results, logger):
    """Stage 5: save the CSVs, the verified workbook, the report and the manifest."""
    logger.info("STAGE 5 - store outputs")
    processed = results["processed"]
    integrated = results["integrated"]

    processed_csv = save_csv(processed, run_folder / "processed_tickets.csv")
    summary_csv = save_csv(results["summary"], run_folder / "queue_summary.csv")
    integrated_csv = save_csv(integrated, run_folder / "integrated_tickets.csv")
    save_csv(results["risk"], run_folder / "holiday_risk_by_queue.csv")
    logger.info(f"  saved processed_tickets.csv ({len(processed)} rows), queue_summary.csv, "
                f"integrated_tickets.csv ({len(integrated)} rows), holiday_risk_by_queue.csv")

    # Copy the exact holiday files used, so the run can be traced to its external source
    for metadata in results["metadata"]:
        for path in cache_paths(metadata["parameters"]["year"]):
            shutil.copy2(path, run_folder / path.name)
    logger.info("  copied the holiday response and its metadata into the run folder")

    workbook = run_folder / f"nexotech_triage_{run_info['run_id']}.xlsx"
    build_workbook(workbook, integrated, results["summary"], results["risk"],
                   results["holidays"], results["checks"])
    verification = verify_workbook(workbook, processed_csv, summary_csv, integrated_csv,
                                   len(results["holidays"]))
    add_checks_to_workbook(workbook, verification)
    logger.info(f"  saved {workbook.name}; {len(verification)} verification checks passed")

    period = results["indicators"]
    matched = results["match_counts"]["matched"]
    with_deadline = matched + results["match_counts"]["ordinary_day"]
    external = {
        "metadata": results["metadata"],
        "holidays_in_period": holidays_in_period(results["holidays"], period["period_start"],
                                                 integrated["deadline_at"].max()),
        "risk": results["risk"],
        "match_counts": results["match_counts"],
        "matched_pct": calculate_percentage(matched, with_deadline),
        "at_risk": integrated[integrated["deadline_on_holiday"]].sort_values("deadline_at"),
    }
    report = write_report(run_folder / "report.txt", run_info, results["file_summary"],
                          results["indicators"], results["summary"], external)
    logger.info(f"  saved {report.name}")

    manifest = {
        "run_id": run_info["run_id"],
        "started_at": run_info["started_at"],
        "input_dir": run_info["input_dir"],
        "source_mode": run_info["source_mode"],
        "source_files": results["file_summary"],
        "external_sources": results["metadata"],
        "outputs": sorted(path.name for path in run_folder.iterdir()) + ["manifest.json"],
        "tickets": len(integrated),
        "total_deadline_hours": int(integrated["deadline_hours"].sum()),
        "deadlines_on_holiday": matched,
    }
    (run_folder / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False),
                                              encoding="utf-8")
    logger.info("  saved manifest.json")


def run_all_stages(input_dir, source, run_folder, run_info, record, logger):
    """Run stages 1 to 5 in order. Any error stops here and nothing is published."""
    batch, file_summary, input_checks = stage_acquire_and_validate(input_dir, logger)
    record["source_files"] = "; ".join(item["source_file"] for item in file_summary)

    processed, summary, indicators = stage_process(batch, logger)

    holidays, source_mode, metadata_list, holiday_checks = stage_acquire_holidays(
        processed, source, logger)
    run_info["source_mode"] = source_mode
    record["source_mode"] = source_mode

    integrated, keyed_holidays, risk, match_counts, key_checks, reconciliation = stage_integrate(
        processed, holidays, metadata_list, logger)

    results = {
        "file_summary": file_summary, "processed": processed, "summary": summary,
        "indicators": indicators, "holidays": keyed_holidays, "metadata": metadata_list,
        "integrated": integrated, "risk": risk, "match_counts": match_counts,
        "checks": build_checks_table(input_checks, holiday_checks, key_checks, reconciliation),
    }
    stage_store(run_folder, run_info, results, logger)
    record["tickets"] = len(integrated)


def short_path(path):
    """Show a path relative to the project folder when possible."""
    try:
        return str(path.resolve().relative_to(PROJECT_DIR))
    except ValueError:
        return str(path)


def main():
    """Run every stage; publish the run only if all of them pass. Return the exit code."""
    arguments = parse_arguments()
    input_dir = Path(arguments.input_dir)
    started = datetime.now()
    run_id = make_run_id(started)
    run_folder = create_staging_folder(run_id)
    logger = start_run_log(run_folder / RUN_LOG_NAME)

    requested = f"requested {arguments.source}"
    run_info = {"run_id": run_id, "started_at": started.strftime("%Y-%m-%d %H:%M:%S"),
                "input_dir": short_path(input_dir), "source_mode": requested}
    record = {"run_id": run_id, "started_at": run_info["started_at"], "finished_at": "",
              "status": "", "source_mode": requested, "input_dir": run_info["input_dir"],
              "source_files": "", "tickets": 0, "output_folder": "", "error": ""}
    logger.info(f"RUN {run_id} started (holiday source {requested})")

    try:
        run_all_stages(input_dir, arguments.source, run_folder, run_info, record, logger)
        record["status"] = "SUCCESS"
        logger.info(f"RUN {run_id} SUCCESS (source mode: {record['source_mode']}) "
                    f"- publishing to output/runs/{run_id}")
    except Exception as error:
        # ValueError = a rule or check rejected the data; anything else is unexpected.
        # Either way the run is not published.
        kind = "rejected" if isinstance(error, ValueError) else "unexpected error"
        record["status"] = "FAILED"
        record["error"] = f"{type(error).__name__}: {error}"
        logger.error(f"RUN {run_id} FAILED ({kind}): {error}")
        logger.error("Nothing was published; earlier successful runs are unchanged.")

    record["finished_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    close_run_log(logger)

    destination = RUNS_DIR if record["status"] == "SUCCESS" else FAILED_DIR
    final_folder = move_run_folder(run_folder, destination)
    record["output_folder"] = short_path(final_folder)
    if record["status"] == "SUCCESS":
        write_latest_run(record)
    append_run_history(record)

    print(f"\nRun {run_id}: {record['status']}")
    print(f"Source mode: {record['source_mode']}")
    print(f"Folder:      {record['output_folder']}")
    if record["error"]:
        print(f"Reason:      {record['error']}")
    print("Latest successful run: output/latest_run.txt | all runs: output/run_history.csv")
    return 0 if record["status"] == "SUCCESS" else 1


if __name__ == "__main__":
    sys.exit(main())
