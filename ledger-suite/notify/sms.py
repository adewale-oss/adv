"""Print the SMS reminder for every customer who still owes money."""
import json
from datetime import date
from pathlib import Path

from naira import format_naira

MAX_SMS = 160


def sms_text(customer):
    due = date.fromisoformat(customer["due"]).strftime("%d %b")
    text = f"Hi {customer['name']}, your balance of {format_naira(customer['balance'])} is due on {due}. Thank you."
    if len(text) > MAX_SMS:
        raise ValueError(f"SMS for {customer['name']} is {len(text)} characters")
    return text


def main():
    customers = json.loads((Path(__file__).parent / "balances.json").read_text(encoding="utf-8"))
    for customer in customers:
        if customer["balance"] > 0:
            print(f"{customer['phone']}: {sms_text(customer)}")


if __name__ == "__main__":
    main()
