"""Do One Small Job — revision entry builder.

The whole shift as one text (<=1000 chars): company, job, first work,
Shift Lead critique (62/100), fixed stamp-ready work, hired (91/100).
Dates are computed, not merely asserted: every weekday and the Sunday
roll are verified with datetime before the entry is written.
"""
import os
from datetime import date, timedelta

LOANS = [(date(2026, 12, 25), 14), (date(2026, 12, 26), 7), (date(2026, 12, 27), 21)]


def due(borrowed, days):
    raw = borrowed + timedelta(days=days)
    rolled = raw + timedelta(days=1) if raw.weekday() == 6 else raw  # closed Sundays
    return raw, rolled


def fmt(d):
    return d.strftime("%a %d %b %Y")


def build_entry():
    rows = []
    for i, (borrowed, days) in enumerate(LOANS, 1):
        raw, final = due(borrowed, days)
        assert final.weekday() != 6, "due date must land on an open day"
        if raw != final:
            rows.append(
                f"{i}) Borrowed {fmt(borrowed)}, {days} days -> {fmt(raw)}, "
                f"closed -> DUE {fmt(final)}."
            )
        else:
            rows.append(f"{i}) Borrowed {fmt(borrowed)}, {days} days -> DUE {fmt(final)}.")
    # Independent recount proof (December has 31 days).
    assert 25 + 14 - 31 == 8 and 26 + 7 - 31 == 2 and 27 + 21 - 31 == 17
    text = (
        "Due Date Desk stamps return-date cards for small libraries. "
        "Job: three loans, closed Sundays, a Sunday due date rolls to Monday.\n"
        "First work: 25 Dec 2026 +14 = 8 Jan 2027; 26 Dec +7 = 2 Jan; "
        "27 Dec +21 = 17 Jan.\n"
        "Shift Lead 62/100: 17 Jan is a Sunday, we are closed, and no card "
        "names its weekday. Roll it; name every weekday.\n"
        "Fixed, ready to stamp:\n" + "\n".join(rows) + "\n"
        "Checked: Dec has 31 days; 25+14-31=8, 26+7-31=2, 27+21-31=17, "
        "rolled +1. Every due date is an open day, weekday shown, and no "
        "borrower is fined for our Sunday.\n"
        "Shift Lead 91/100: Every card lands on an open day and shows its "
        "working. Hired. First shift: the January cards.\n"
        "Note: I counted calendar days from the borrowing date; the Sunday "
        "roll adds one day, free."
    )
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    entry = build_entry()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"entry.txt written: {len(entry)} chars (limit 1000)")


if __name__ == "__main__":
    main()
