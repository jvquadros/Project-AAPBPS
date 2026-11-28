# text_report.py
# Writes the short text report for the help-desk coordinator.
# The report identifies the run, the source files and the scope, then gives
# the calculated EVIDENCE (numbers only) separately from the INTERPRETATION
# (one finding and one limitation), as the LO 2 brief asks.
#
# Every number comes from the indicators dictionary and the queue summary,
# which are calculated from the same processed DataFrame that is saved to CSV
# and to the workbook, so all three outputs agree.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the
# report layout and the wording of the finding and limitation templates (AI log
# Entry 034) and the section on the external holiday data (AI log Entry 035). After using this tool, the author(s) reviewed and edited the
# content as needed and take full responsibility for the content.

LINE_WIDTH = 72


def heading(title):
    """Return a section title between two lines of "=" characters."""
    return ["", "=" * LINE_WIDTH, title, "=" * LINE_WIDTH]


def build_finding(indicators, summary):
    """Return the interpretation of the main finding, built from the evidence."""
    triage = summary[summary["queue"] == "Triage"].iloc[0]
    return (
        f"Triage is not only the queue for General requests: {int(triage['needs_review'])} "
        f"of its {int(triage['tickets'])} tickets ({triage['needs_review_pct']:.1f}%) are "
        f"there because a rule could not decide. {indicators['review_unknown_priority']} "
        f"have no valid priority (BR4), so they have no deadline at all, and "
        f"{indicators['review_unknown_category']} have a category outside the list (BR3). "
        f"The unknown-priority tickets are the more urgent problem: until a person sets "
        f"a priority, nobody is measured against a deadline for them. Adding a fixed "
        f"priority list to the export form would remove most of this manual work."
    )


def build_limitation():
    """Return the main limitation of the local (ST4) results."""
    return (
        "The tickets are synthetic and cover only two months (50 tickets), so the shares "
        "show how the rules behave, not real demand. Deadlines are counted in calendar "
        "hours from opened_at: weekends and working hours are not considered. The "
        "average deadline leaves out the tickets without a deadline."
    )


def build_holiday_finding(external):
    """Return the interpretation of the holiday evidence (ST5)."""
    risk = external["risk"]
    top = risk.iloc[0]
    counts = external["match_counts"]
    total_with_deadline = counts["matched"] + counts["ordinary_day"]
    return (
        f"{counts['matched']} of the {total_with_deadline} tickets that have a deadline "
        f"({external['matched_pct']:.1f}%) expire on a national holiday, when the help desk "
        f"works with fewer people. {top['queue']} has the most "
        f"({int(top['deadlines_on_holiday'])}, of which "
        f"{int(top['high_priority_on_holiday'])} high priority). These tickets should be "
        f"scheduled or reassigned before the holiday instead of waiting for it; a "
        f"working-day deadline rule would be a better long-term fix than calendar hours."
    )


def build_holiday_limitation():
    """Return the main limitation of the holiday analysis."""
    return (
        "Only national holidays are included: state and municipal holidays (for example "
        "in Curitiba) are not in this BrasilAPI endpoint, so the real risk may be higher. "
        "A ticket counts only when its deadline DAY is a holiday; a 72-hour deadline that "
        "spans a holiday but ends on an ordinary day is not flagged. The holiday list is "
        "only as current as its acquisition date (see the source mode above)."
    )


def write_report(path, run_info, file_summary, indicators, summary, external):
    """Write the text report and return its path.

    run_info holds run_id, started_at, input_dir and source_mode. external holds
    the holiday results: metadata, holidays in the period, risk per queue,
    match counts and the tickets whose deadline falls on a holiday.
    """
    lines = ["NEXOTECH SOLUTIONS - MONTHLY TICKET TRIAGE REPORT"]

    lines += heading("1. RUN")
    lines.append(f"Run ID:        {run_info['run_id']}")
    lines.append(f"Started at:    {run_info['started_at']}")
    lines.append(f"Input folder:  {run_info['input_dir']}")
    lines.append(f"Source mode:   local exports + holidays from {run_info['source_mode']}")
    lines.append("Source files:")
    for item in file_summary:
        lines.append(f"  - {item['source_file']}: {item['rows']} tickets")

    lines += heading("2. SCOPE")
    lines.append(f"Tickets opened from {indicators['period_start']:%Y-%m-%d %H:%M} "
                 f"to {indicators['period_end']:%Y-%m-%d %H:%M}.")
    lines.append(f"All {indicators['total_tickets']} tickets passed validation rules V1 to V5; "
                 f"none were removed.")
    lines.append("The same validated data produced processed_tickets.csv, queue_summary.csv, "
                 "integrated_tickets.csv and the workbook.")

    lines += heading("3. EVIDENCE (calculated from the validated data)")
    lines.append(f"Total tickets:                    {indicators['total_tickets']}")
    lines.append(f"Routed automatically:             {indicators['routed_tickets']}")
    lines.append(f"Needs review:                     {indicators['needs_review_tickets']} "
                 f"({indicators['needs_review_pct']:.1f}%)")
    lines.append(f"  - unknown priority (BR4):       {indicators['review_unknown_priority']}")
    lines.append(f"  - unknown category (BR3):       {indicators['review_unknown_category']}")
    lines.append(f"High-priority tickets:            {indicators['high_priority_tickets']}")
    lines.append(f"Average deadline (with deadline): {indicators['avg_deadline_hours']:.1f} hours "
                 f"over {indicators['tickets_with_deadline']} tickets")
    lines.append(f"Busiest queue:                    {indicators['busiest_queue']} "
                 f"({indicators['busiest_queue_tickets']} tickets, "
                 f"{indicators['busiest_queue_share_pct']:.1f}%)")
    lines.append("")
    lines.append(f"{'Queue':<15}{'Tickets':>8}{'Share':>9}{'Review':>8}{'Avg deadline':>14}")
    for _, row in summary.iterrows():
        lines.append(f"{row['queue']:<15}{int(row['tickets']):>8}{row['share_pct']:>8.1f}%"
                     f"{int(row['needs_review']):>8}{row['avg_deadline_hours']:>12.1f} h")

    lines += heading("4. EXTERNAL DATA: BRAZILIAN NATIONAL HOLIDAYS (calculated)")
    lines.append("Question: which queues have SLA deadlines that fall on a national holiday?")
    lines.append("The ticket exports have no calendar, so the holidays come from an API.")
    for metadata in external["metadata"]:
        lines.append(f"Provider:      {metadata['provider']}")
        lines.append(f"Request:       GET {metadata['url']} (year={metadata['parameters']['year']}, "
                     f"timeout {metadata['timeout_seconds']} s)")
        lines.append(f"Acquired at:   {metadata['acquired_at']} "
                     f"({metadata['records']} holidays received)")
    lines.append(f"Source mode:   {run_info['source_mode']}")
    lines.append("Join:          ticket deadline day (opened_at + deadline hours) = holiday date,")
    lines.append("               left join, many tickets to one holiday; all "
                 f"{indicators['total_tickets']} tickets kept.")
    lines.append("")
    lines.append("National holidays inside the batch period:")
    for _, row in external["holidays_in_period"].iterrows():
        lines.append(f"  - {row['holiday_date']:%Y-%m-%d} {row['holiday_name']}")
    counts = external["match_counts"]
    lines.append("")
    lines.append(f"Deadline on a national holiday:   {counts['matched']} "
                 f"({external['matched_pct']:.1f}% of tickets with a deadline)")
    lines.append(f"Deadline on an ordinary day:      {counts['ordinary_day']}")
    lines.append(f"No deadline (BR4, cannot match):  {counts['no_deadline']}")
    lines.append("")
    lines.append(f"{'Queue':<15}{'With deadline':>15}{'On holiday':>12}{'Share':>9}{'High':>6}")
    for _, row in external["risk"].iterrows():
        lines.append(f"{row['queue']:<15}{int(row['with_deadline']):>15}"
                     f"{int(row['deadlines_on_holiday']):>12}{row['on_holiday_pct']:>8.1f}%"
                     f"{int(row['high_priority_on_holiday']):>6}")
    lines.append("")
    lines.append("Tickets whose deadline falls on a holiday:")
    for _, row in external["at_risk"].iterrows():
        lines.append(f"  - {row['ticket_id']} {row['queue']:<14} {row['priority_clean']:<7}"
                     f"due {row['deadline_at']:%Y-%m-%d %H:%M} ({row['holiday_name']})")

    lines += heading("5. INTERPRETATION (team reading of the evidence)")
    lines.append("Finding 1 - local data:")
    lines.append(build_finding(indicators, summary))
    lines.append("")
    lines.append("Finding 2 - with the external holidays:")
    lines.append(build_holiday_finding(external))
    lines.append("")
    lines.append("Limitation 1 - local data:")
    lines.append(build_limitation())
    lines.append("")
    lines.append("Limitation 2 - external data:")
    lines.append(build_holiday_limitation())
    lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
