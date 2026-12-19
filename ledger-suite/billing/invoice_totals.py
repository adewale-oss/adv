"""Print each customer's invoice total, with VAT."""
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from naira import add_vat, format_naira


def customer_subtotals(orders):
    totals = defaultdict(Decimal)
    for order in orders:
        totals[order["customer"]] += Decimal(str(order["unit_price"])) * order["qty"]
    return totals


def main():
    orders = json.loads((Path(__file__).parent / "orders.json").read_text(encoding="utf-8"))
    for customer, subtotal in sorted(customer_subtotals(orders).items()):
        print(f"{customer:<16} subtotal={format_naira(subtotal):>16}  with VAT={format_naira(add_vat(subtotal)):>16}")


if __name__ == "__main__":
    main()
