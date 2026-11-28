# excel_report.py
# Builds the NexoTech Solutions triage workbook from the validated batch and
# checks the saved file against the processed CSV.
#
# Sheets: "Tickets" (one row per ticket, with its holiday match), "Queue summary"
# (one row per queue, sorted by ticket count), "Holiday SLA risk" (one row per
# queue, sorted by deadlines on a holiday), "Holidays (API)" (one row per
# national holiday from BrasilAPI) and "Checks" (validation and reconciliation).
# Every sheet gets readable headers, fitted column widths, number formats, a
# frozen header row and filter buttons. Quantities are written as numbers.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the
# workbook generation, formatting and verification functions (AI log Entry 034)
# and to add the ST5 sheets and checks (AI log Entry 035).
# After using this tool, the author(s) reviewed and edited the content as needed
# and take full responsibility for the content.

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

TICKETS_SHEET = "Tickets"
SUMMARY_SHEET = "Queue summary"
RISK_SHEET = "Holiday SLA risk"
HOLIDAYS_SHEET = "Holidays (API)"
CHECKS_SHEET = "Checks"

# Readable header for every column name used in the CSVs.
HEADER_LABELS = {
    "ticket_id": "Ticket ID",
    "opened_at": "Opened at",
    "description": "Description",
    "category": "Category (as exported)",
    "priority": "Priority (as exported)",
    "channel": "Channel",
    "category_clean": "Category (clean)",
    "priority_clean": "Priority (clean)",
    "queue": "Queue",
    "deadline_hours": "Deadline (hours)",
    "deadline_at": "Deadline at",
    "status": "Status",
    "source_file": "Source file",
    "source_line": "Source line",
    "tickets": "Tickets",
    "routed": "Routed",
    "needs_review": "Needs review",
    "high_priority": "High priority",
    "with_deadline": "With deadline",
    "total_deadline_hours": "Total deadline (hours)",
    "share_pct": "Share of tickets (%)",
    "needs_review_pct": "Needs review (%)",
    "avg_deadline_hours": "Average deadline (hours)",
    "deadline_date": "Deadline day (join key)",
    "holiday_name": "Holiday name",
    "holiday_type": "Holiday type",
    "deadline_on_holiday": "Deadline on a holiday",
    "holiday_match": "Holiday match",
    "holiday_source": "Holiday data source",
    "deadlines_on_holiday": "Deadlines on a holiday",
    "high_priority_on_holiday": "High priority on a holiday",
    "deadline_hours_on_holiday": "Deadline hours on a holiday",
    "on_holiday_pct": "On a holiday (% of tickets with deadline)",
    "holiday_date": "Holiday date",
    "holiday_year": "Year requested",
    "stage": "Stage",
    "check": "Check",
    "expected": "Expected",
    "observed": "Observed",
    "result": "Result",
}

# Number format per column. Percentages are stored as numbers from 0 to 100
# (the same values as in the CSV), so the format only adds the % sign.
NUMBER_FORMATS = {
    "ticket_id": "0",
    "opened_at": "yyyy-mm-dd hh:mm",
    "deadline_at": "yyyy-mm-dd hh:mm",
    "deadline_hours": "#,##0",
    "source_line": "0",
    "tickets": "#,##0",
    "routed": "#,##0",
    "needs_review": "#,##0",
    "high_priority": "#,##0",
    "with_deadline": "#,##0",
    "total_deadline_hours": "#,##0",
    "share_pct": '0.0"%"',
    "needs_review_pct": '0.0"%"',
    "avg_deadline_hours": "0.0",
    "deadline_date": "yyyy-mm-dd",
    "holiday_date": "yyyy-mm-dd",
    "holiday_year": "0",
    "deadlines_on_holiday": "#,##0",
    "high_priority_on_holiday": "#,##0",
    "deadline_hours_on_holiday": "#,##0",
    "on_holiday_pct": '0.0"%"',
}

DATE_COLUMNS = ("opened_at", "deadline_at", "deadline_date", "holiday_date")

HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
MAX_COLUMN_WIDTH = 60


def format_sheet(sheet, column_names):
    """Apply header style, column widths, number formats, frozen header and filters."""
    for index, name in enumerate(column_names, start=1):
        header = sheet.cell(row=1, column=index)
        header.font = HEADER_FONT
        header.fill = HEADER_FILL
        header.alignment = Alignment(vertical="center", wrap_text=False)

        letter = header.column_letter
        number_format = NUMBER_FORMATS.get(name)
        longest = len(str(header.value))
        for cell in sheet[letter][1:]:
            if number_format is not None:
                cell.number_format = number_format
            if cell.value is not None:
                # Dates are shown as 16 characters (yyyy-mm-dd hh:mm)
                shown = 16 if name in DATE_COLUMNS else len(str(cell.value))
                longest = max(longest, shown)
        sheet.column_dimensions[letter].width = min(longest + 2, MAX_COLUMN_WIDTH)

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions


def write_sheet(writer, frame, sheet_name):
    """Write one DataFrame with readable headers and format the sheet."""
    labelled = frame.rename(columns=HEADER_LABELS)
    labelled.to_excel(writer, sheet_name=sheet_name, index=False)
    format_sheet(writer.sheets[sheet_name], list(frame.columns))


def build_workbook(path, tickets, summary, holiday_risk, holidays, checks):
    """Create the workbook with the detail, summary, holiday and checks sheets.

    tickets is the integrated ticket table (processed tickets + holiday match);
    checks is a DataFrame with the columns stage, check, expected, observed
    and result. Returns the path of the saved workbook.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        write_sheet(writer, tickets, TICKETS_SHEET)
        write_sheet(writer, summary, SUMMARY_SHEET)
        write_sheet(writer, holiday_risk, RISK_SHEET)
        write_sheet(writer, holidays, HOLIDAYS_SHEET)
        write_sheet(writer, checks, CHECKS_SHEET)
    return path


def check_row(check, expected, observed):
    """Return one reconciliation result as a dictionary (PASS when equal)."""
    return {"stage": "Workbook verification", "check": check,
            "expected": str(expected), "observed": str(observed),
            "result": "PASS" if expected == observed else "FAIL"}


def verify_workbook(workbook_path, processed_csv_path, summary_csv_path,
                    integrated_csv_path, holiday_count):
    """Re-read the saved workbook and compare it with the CSV files of the run.

    Returns a list of check dictionaries. Raises ValueError if any check fails,
    so a workbook that disagrees with the CSVs is never published.
    """
    labels_back = {label: name for name, label in HEADER_LABELS.items()}
    tickets = pd.read_excel(workbook_path, sheet_name=TICKETS_SHEET).rename(columns=labels_back)
    summary = pd.read_excel(workbook_path, sheet_name=SUMMARY_SHEET).rename(columns=labels_back)
    risk = pd.read_excel(workbook_path, sheet_name=RISK_SHEET).rename(columns=labels_back)
    holidays = pd.read_excel(workbook_path, sheet_name=HOLIDAYS_SHEET)
    csv_tickets = pd.read_csv(processed_csv_path)
    csv_summary = pd.read_csv(summary_csv_path)
    csv_integrated = pd.read_csv(integrated_csv_path)

    results = [
        check_row("Tickets sheet rows = processed CSV rows",
                  len(csv_tickets), len(tickets)),
        check_row("Same ticket IDs in sheet and CSV",
                  True, set(csv_tickets["ticket_id"]) == set(tickets["ticket_id"])),
        check_row("Deadline hours are stored as numbers",
                  True, bool(pd.api.types.is_numeric_dtype(tickets["deadline_hours"]))),
        check_row("Total deadline hours: Tickets sheet = processed CSV",
                  int(csv_tickets["deadline_hours"].sum()), int(tickets["deadline_hours"].sum())),
        check_row("Summary tickets total = processed CSV rows",
                  len(csv_tickets), int(summary["tickets"].sum())),
        check_row("Summary deadline hours total = processed CSV total",
                  int(csv_tickets["deadline_hours"].sum()),
                  int(summary["total_deadline_hours"].sum())),
        check_row("Summary sheet = summary CSV (tickets per queue)",
                  dict(zip(csv_summary["queue"], csv_summary["tickets"])),
                  dict(zip(summary["queue"], summary["tickets"]))),
        check_row("Tickets per queue: summary sheet = recount of processed CSV",
                  csv_tickets.groupby("queue").size().to_dict(),
                  {queue: count for queue, count in zip(summary["queue"], summary["tickets"])
                   if count > 0}),
        check_row("Summary sorted by tickets (highest first)",
                  sorted(summary["tickets"].tolist(), reverse=True),
                  summary["tickets"].tolist()),
        check_row("Tickets sheet rows = integrated CSV rows",
                  len(csv_integrated), len(tickets)),
        check_row("Deadlines on a holiday: Tickets sheet = integrated CSV",
                  int(csv_integrated["deadline_on_holiday"].sum()),
                  int(tickets["deadline_on_holiday"].sum())),
        check_row("Holiday SLA risk: tickets total = processed CSV rows",
                  len(csv_tickets), int(risk["tickets"].sum())),
        check_row("Holiday SLA risk: deadlines on a holiday = integrated CSV",
                  int(csv_integrated["deadline_on_holiday"].sum()),
                  int(risk["deadlines_on_holiday"].sum())),
        check_row("Holidays (API) sheet rows = holidays received",
                  holiday_count, len(holidays)),
    ]

    failed = [result["check"] for result in results if result["result"] == "FAIL"]
    if failed:
        raise ValueError("Workbook verification failed: " + "; ".join(failed))
    return results


def add_checks_to_workbook(workbook_path, results):
    """Append the verification results to the Checks sheet and save the file."""
    workbook = load_workbook(workbook_path)
    sheet = workbook[CHECKS_SHEET]
    for result in results:
        sheet.append([result["stage"], result["check"], result["expected"],
                      result["observed"], result["result"]])
    # Fit the widths again now that the sheet has more rows (filter covers them too)
    format_sheet(sheet, ["stage", "check", "expected", "observed", "result"])
    workbook.save(workbook_path)
    return workbook_path
