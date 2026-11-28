# integration.py
# Joins the processed tickets (local data) with the national holidays
# (BrasilAPI) and proves that the join did not lose or duplicate anything.
#
#   One row of the tickets   = one support ticket (50 rows, ticket_id unique).
#   One row of the holidays  = one national holiday date (holiday_date unique).
#   Join key                 = the calendar day on which the SLA deadline expires:
#                              deadline_date = (opened_at + deadline_hours), date part
#                              <-> holiday_date.
#   Relationship             = many tickets to at most one holiday (many_to_one),
#                              left join: every ticket is kept.
#   Expected non-matches     = tickets without a deadline (BR4) have no deadline_date,
#                              and tickets whose deadline is on an ordinary day.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the key
# preparation, uniqueness check, join, reconciliation and holiday-risk summary
# (AI log Entry 035). After using this tool, the author(s) reviewed and edited
# the content as needed and take full responsibility for the content.

import pandas as pd

from calculations import QUEUES, NO_DEADLINE
from calculations import calculate_percentage

MATCH_HOLIDAY = "deadline on a holiday"
MATCH_ORDINARY_DAY = "deadline on an ordinary day"
MATCH_NO_DEADLINE = "no deadline (BR4)"


def add_deadline_date(processed):
    """Add the join key: the calendar day of deadline_at, with the time removed.

    Tickets without a deadline (BR4) get an empty deadline_date.
    """
    tickets = processed.copy()
    tickets["deadline_date"] = tickets["deadline_at"].dt.normalize()
    return tickets


def prepare_holiday_key(holidays):
    """Normalize the holiday dates to midnight so both keys have the same form."""
    keyed = holidays.copy()
    keyed["holiday_date"] = pd.to_datetime(keyed["holiday_date"]).dt.normalize()
    return keyed


def check_key_uniqueness(tickets, holidays):
    """Check both sides of the join before joining. Raise ValueError if a key repeats."""
    if tickets["ticket_id"].duplicated().any():
        raise ValueError("ticket_id is not unique before the join")
    repeated = holidays[holidays["holiday_date"].duplicated(keep=False)]
    if len(repeated) > 0:
        raise ValueError("holiday_date is not unique, the join would duplicate tickets: "
                         f"{sorted(repeated['holiday_date'].dt.strftime('%Y-%m-%d').unique())}")
    return [("Key uniqueness", f"ticket_id unique ({len(tickets)} tickets); "
                               f"holiday_date unique ({len(holidays)} holidays)")]


def join_holidays(tickets, holidays, holiday_source):
    """Left-join every ticket to the holiday on its deadline day (many_to_one).

    validate="many_to_one" makes pandas raise an error if one deadline day
    could match more than one holiday. indicator=True shows how each row matched.
    """
    holiday_columns = holidays[["holiday_date", "holiday_name", "holiday_type"]]
    joined = pd.merge(tickets, holiday_columns, how="left",
                      left_on="deadline_date", right_on="holiday_date",
                      validate="many_to_one", indicator="merge_result")

    joined["deadline_on_holiday"] = joined["merge_result"] == "both"
    joined["holiday_match"] = MATCH_ORDINARY_DAY
    joined.loc[joined["deadline_on_holiday"], "holiday_match"] = MATCH_HOLIDAY
    joined.loc[joined["deadline_hours"] == NO_DEADLINE, "holiday_match"] = MATCH_NO_DEADLINE
    joined["holiday_source"] = holiday_source
    return joined.drop(columns=["merge_result", "holiday_date"])


def check_row(check, expected, observed):
    """Return one reconciliation result (PASS when expected equals observed)."""
    return {"stage": "Integration reconciliation", "check": check,
            "expected": str(expected), "observed": str(observed),
            "result": "PASS" if expected == observed else "FAIL"}


def reconcile(before, after):
    """Compare the tickets before and after the join. Raise ValueError on any difference."""
    matched = int(after["deadline_on_holiday"].sum())
    no_deadline = int((after["holiday_match"] == MATCH_NO_DEADLINE).sum())
    ordinary = int((after["holiday_match"] == MATCH_ORDINARY_DAY).sum())
    results = [
        check_row("Rows before = rows after", len(before), len(after)),
        check_row("ticket_id still unique after the join", True,
                  not after["ticket_id"].duplicated().any()),
        check_row("Same ticket IDs before and after", True,
                  set(before["ticket_id"]) == set(after["ticket_id"])),
        check_row("Total deadline hours before = after",
                  int(before["deadline_hours"].sum()), int(after["deadline_hours"].sum())),
        check_row("Tickets per queue before = after",
                  before.groupby("queue").size().to_dict(),
                  after.groupby("queue").size().to_dict()),
        check_row("Deadline hours per queue before = after",
                  before.groupby("queue")["deadline_hours"].sum().to_dict(),
                  after.groupby("queue")["deadline_hours"].sum().to_dict()),
        check_row("Tickets per source file before = after",
                  before.groupby("source_file").size().to_dict(),
                  after.groupby("source_file").size().to_dict()),
        check_row("Matched + ordinary day + no deadline = all tickets",
                  len(before), matched + ordinary + no_deadline),
        check_row("Tickets without a deadline are the BR4 tickets",
                  int((before["deadline_hours"] == NO_DEADLINE).sum()), no_deadline),
        check_row("Every ticket keeps its source file and line", True,
                  bool(after["source_file"].notna().all() and after["source_line"].notna().all())),
    ]
    failed = [result["check"] for result in results if result["result"] == "FAIL"]
    if failed:
        raise ValueError("Integration reconciliation failed: " + "; ".join(failed))
    return results, {"matched": matched, "ordinary_day": ordinary, "no_deadline": no_deadline}


def summarize_holiday_risk(integrated):
    """Per queue: how many deadlines fall on a national holiday. Sorted by that count."""
    frame = integrated.copy()
    frame["has_deadline"] = (frame["deadline_hours"] != NO_DEADLINE).astype(int)
    frame["on_holiday"] = frame["deadline_on_holiday"].astype(int)
    frame["high_on_holiday"] = ((frame["priority_clean"] == "high")
                                & frame["deadline_on_holiday"]).astype(int)
    frame["hours_on_holiday"] = frame["deadline_hours"].where(frame["deadline_on_holiday"], 0)

    risk = frame.groupby("queue").agg(
        tickets=("ticket_id", "count"),
        with_deadline=("has_deadline", "sum"),
        deadlines_on_holiday=("on_holiday", "sum"),
        high_priority_on_holiday=("high_on_holiday", "sum"),
        deadline_hours_on_holiday=("hours_on_holiday", "sum"),
    )
    risk = risk.reindex(list(QUEUES), fill_value=0).reset_index()
    risk = risk.rename(columns={"index": "queue"})
    risk["on_holiday_pct"] = [round(calculate_percentage(hits, count), 1)
                              for hits, count in zip(risk["deadlines_on_holiday"],
                                                     risk["with_deadline"])]
    risk = risk.sort_values(["deadlines_on_holiday", "queue"], ascending=[False, True])
    return risk.reset_index(drop=True)


def holidays_in_period(holidays, start, end):
    """Return the holidays between two dates (inclusive), for the report."""
    inside = holidays[(holidays["holiday_date"] >= start.normalize())
                      & (holidays["holiday_date"] <= end.normalize())]
    return inside.sort_values("holiday_date")
