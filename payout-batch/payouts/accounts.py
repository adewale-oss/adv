import csv
import json
from decimal import Decimal


def load_balances(path):
    with open(path, encoding="utf-8") as f:
        return {name: Decimal(str(amount)) for name, amount in json.load(f).items()}


def load_transfers(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
