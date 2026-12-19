from collections import defaultdict
from decimal import Decimal


def revenue_by_event(rows):
    totals = defaultdict(Decimal)
    for row in rows:
        if row["status"] == "paid":
            totals[row["event"]] += Decimal(row["price"]) * int(row["quantity"])
    return totals


def seats_by_tier(rows):
    seats = defaultdict(int)
    for row in rows:
        if row["status"] == "paid":
            seats[(row["event"], row["tier"])] += int(row["quantity"])
    return seats


def refunded_amount(rows):
    return sum(
        (Decimal(row["price"]) * int(row["quantity"]) for row in rows if row["status"] == "refunded"),
        Decimal("0"),
    )
