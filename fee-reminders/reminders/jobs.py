import json
from datetime import date
from pathlib import Path

from reminders.templates import TEMPLATE

OUTBOX = Path("outbox")


def send_reminders():
    invoices = json.loads(Path("data/invoices.json").read_text(encoding="utf-8"))
    today = date.today()
    OUTBOX.mkdir(exist_ok=True)
    sent = 0
    for inv in invoices:
        due = date.fromisoformat(inv["due"])
        if inv["paid"] or due >= today:
            continue
        message = TEMPLATE.format(
            email=inv["email"],
            number=inv["number"],
            customer=inv["customer"],
            amount=inv["amount"],
            due=due.strftime("%d %b %Y"),
            days=(today - due).days,
        )
        (OUTBOX / f"{inv['number']}.txt").write_text(message, encoding="utf-8")
        sent += 1
    print(f"{sent} reminders written to {OUTBOX}/")
