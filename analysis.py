# analysis.py
# ST3 layer of the NexoTech Solutions pipeline: cleaning, routing, grouping and
# indicators with pandas.
#
# Documented adaptation (see docs/PIPELINE_DESIGN.md, section 3): the team did
# not deliver separate ST3 pandas code, so this module is the ST3 logic. It does
# not rewrite the business rules. It applies the RA1 functions to every row of
# a DataFrame:
#   - clean_text() from validations.py (BR0) cleans category and priority;
#   - route_ticket() from calculations.py (BR1 to BR4) gives queue, deadline, status;
#   - calculate_percentage() from calculations.py gives the shares.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to wrap the RA1
# rules in pandas and to write the queue summary and indicators (AI log Entry
# 033). After using this tool, the author(s) reviewed and edited the content as
# needed and take full responsibility for the content.

import pandas as pd

from validations import clean_text
from calculations import route_ticket, calculate_percentage
from calculations import QUEUES, STATUS_ROUTED, STATUS_NEEDS_REVIEW, NO_DEADLINE
from batch_validation import OPENED_AT_FORMAT

# Column order of the processed CSV and of the "Tickets" worksheet.
PROCESSED_COLUMNS = ["ticket_id", "opened_at", "description", "category", "priority",
                     "channel", "category_clean", "priority_clean", "queue",
                     "deadline_hours", "deadline_at", "status",
                     "source_file", "source_line"]


def clean_tickets(batch):
    """Return a typed, cleaned copy of the validated batch (BR0).

    The original category and priority are kept for traceability; the cleaned
    values go to new columns. ticket_id becomes a whole number and opened_at a
    date and time (both were checked by rules V4 and V5).
    """
    tickets = batch.copy()
    tickets["ticket_id"] = tickets["ticket_id"].astype(str).str.strip().astype(int)
    tickets["opened_at"] = pd.to_datetime(tickets["opened_at"].astype(str).str.strip(),
                                          format=OPENED_AT_FORMAT)
    tickets["description"] = tickets["description"].str.strip()
    tickets["channel"] = tickets["channel"].str.strip()
    tickets["category_clean"] = tickets["category"].apply(clean_text)
    tickets["priority_clean"] = tickets["priority"].apply(clean_text)
    return tickets


def route_tickets(tickets):
    """Apply route_ticket() (BR1 to BR4) to every row and add the results.

    deadline_at is opened_at plus the deadline hours. Tickets without a
    deadline (BR4, deadline 0) get an empty deadline_at.
    """
    routed = tickets.copy()
    results = [route_ticket(category, priority)
               for category, priority in zip(routed["category"], routed["priority"])]
    routed["queue"] = [result["queue"] for result in results]
    routed["deadline_hours"] = [result["deadline_hours"] for result in results]
    routed["status"] = [result["status"] for result in results]

    hours = pd.to_timedelta(routed["deadline_hours"], unit="h")
    routed["deadline_at"] = (routed["opened_at"] + hours).where(
        routed["deadline_hours"] != NO_DEADLINE)
    return routed[PROCESSED_COLUMNS]


def summarize_by_queue(processed):
    """Group the tickets by queue (ST3 aggregation) and sort by ticket count.

    Every queue appears, even with zero tickets, so the summary always has the
    same four rows. Sorted by tickets (highest first), then by queue name.
    """
    processed = processed.copy()
    processed["is_routed"] = (processed["status"] == STATUS_ROUTED).astype(int)
    processed["is_needs_review"] = (processed["status"] == STATUS_NEEDS_REVIEW).astype(int)
    processed["is_high_priority"] = (processed["priority_clean"] == "high").astype(int)
    processed["has_deadline"] = (processed["deadline_hours"] != NO_DEADLINE).astype(int)

    summary = processed.groupby("queue").agg(
        tickets=("ticket_id", "count"),
        routed=("is_routed", "sum"),
        needs_review=("is_needs_review", "sum"),
        high_priority=("is_high_priority", "sum"),
        with_deadline=("has_deadline", "sum"),
        total_deadline_hours=("deadline_hours", "sum"),
    )
    summary = summary.reindex(list(QUEUES), fill_value=0).reset_index()
    summary = summary.rename(columns={"index": "queue"})

    total = int(summary["tickets"].sum())
    summary["share_pct"] = [round(calculate_percentage(count, total), 1)
                            for count in summary["tickets"]]
    summary["needs_review_pct"] = [round(calculate_percentage(review, count), 1)
                                   for review, count in zip(summary["needs_review"],
                                                            summary["tickets"])]
    # Average deadline of the tickets that have one. Tickets without a deadline
    # (BR4) are left out, otherwise their 0 hours would lower the average.
    summary["avg_deadline_hours"] = [
        round(hours / count, 1) if count > 0 else 0.0
        for hours, count in zip(summary["total_deadline_hours"], summary["with_deadline"])]

    summary = summary.sort_values(["tickets", "queue"], ascending=[False, True])
    return summary.reset_index(drop=True)


def calculate_indicators(processed, summary):
    """Return the business indicators of the batch as a dictionary.

    All indicators are calculated from the same processed DataFrame that is
    saved to CSV, so the CSV, workbook and report always agree.
    """
    total = len(processed)
    needs_review = int((processed["status"] == STATUS_NEEDS_REVIEW).sum())
    routed = processed[processed["status"] == STATUS_ROUTED]
    with_deadline = processed[processed["deadline_hours"] != NO_DEADLINE]
    busiest = summary.iloc[0]
    review = processed[processed["status"] == STATUS_NEEDS_REVIEW]
    return {
        "total_tickets": total,
        "routed_tickets": len(routed),
        "needs_review_tickets": needs_review,
        # BR4: unknown or missing priority, so no deadline was set
        "review_unknown_priority": int((review["deadline_hours"] == NO_DEADLINE).sum()),
        # BR3: priority is known but the category is not
        "review_unknown_category": int((review["deadline_hours"] != NO_DEADLINE).sum()),
        "needs_review_pct": round(calculate_percentage(needs_review, total), 1),
        "high_priority_tickets": int((processed["priority_clean"] == "high").sum()),
        "tickets_with_deadline": len(with_deadline),
        "avg_deadline_hours": round(float(with_deadline["deadline_hours"].mean()), 1)
                              if len(with_deadline) > 0 else 0.0,
        "total_deadline_hours": int(processed["deadline_hours"].sum()),
        "busiest_queue": busiest["queue"],
        "busiest_queue_tickets": int(busiest["tickets"]),
        "busiest_queue_share_pct": float(busiest["share_pct"]),
        "period_start": processed["opened_at"].min(),
        "period_end": processed["opened_at"].max(),
    }
