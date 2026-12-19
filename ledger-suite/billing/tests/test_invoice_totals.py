from decimal import Decimal

from invoice_totals import customer_subtotals


def test_subtotals_add_every_line_for_a_customer():
    orders = [
        {"customer": "A", "qty": 2, "unit_price": 100},
        {"customer": "A", "qty": 1, "unit_price": 50.5},
        {"customer": "B", "qty": 3, "unit_price": 10},
    ]
    assert customer_subtotals(orders) == {"A": Decimal("250.5"), "B": Decimal("30")}
