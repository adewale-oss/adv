"""Money helpers shared by the billing and notify apps."""
from decimal import ROUND_HALF_UP, Decimal

VAT_RATE = Decimal("0.075")
KOBO = Decimal("0.01")


def to_kobo(amount):
    return Decimal(str(amount)).quantize(KOBO, rounding=ROUND_HALF_UP)


def add_vat(amount):
    return to_kobo(Decimal(str(amount)) * (1 + VAT_RATE))


def format_naira(amount):
    return f"NGN {to_kobo(amount):,.2f}"
