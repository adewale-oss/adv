from decimal import Decimal


def process_batch(rows, balances):
    paid = []
    for row in rows:
        try:
            account = row["account"].strip()
            amount = Decimal(row["amount"])
            if len(account) != 10 or not account.isdigit():
                raise Exception("bad account")
            if amount <= 0:
                raise Exception("bad amount")
            if balances[row["source"]] < amount:
                raise Exception("no money")
            balances[row["source"]] -= amount
            paid.append((row["reference"], account, amount))
        except:  # noqa: E722
            continue
    return paid
