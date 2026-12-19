from decimal import Decimal

from naira import add_vat, format_naira


def test_add_vat():
    assert add_vat(10000) == Decimal("10750.00")


def test_format_naira():
    assert format_naira(1234567.5) == "NGN 1,234,567.50"
