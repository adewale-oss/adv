"""Ticket sales summary per event.

Usage: python sales.py tickets.csv
"""
import sys

from ticketing.loader import load
from ticketing.report import refunded_amount, revenue_by_event, seats_by_tier


def main():
    rows = load(sys.argv[1])
    revenue = revenue_by_event(rows)
    seats = seats_by_tier(rows)
    for event in sorted(revenue):
        tiers = ", ".join(
            f"{tier}={seats[(event, tier)]}" for tier in ("regular", "vip", "table") if (event, tier) in seats
        )
        print(f"{event:<24} revenue={revenue[event]:>12}  seats: {tiers}")
    print(f"{'Refunded':<24} amount={refunded_amount(rows):>13}")


if __name__ == "__main__":
    main()
