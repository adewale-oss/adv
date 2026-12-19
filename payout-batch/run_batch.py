"""Pay every transfer in transfers.csv from the balances in balances.json."""
from payouts.accounts import load_balances, load_transfers
from payouts.processor import process_batch


def main():
    paid = process_batch(load_transfers("transfers.csv"), load_balances("balances.json"))
    total = sum(amount for _, _, amount in paid)
    print(f"{len(paid)} transfers processed, total NGN {total:,.2f}")


if __name__ == "__main__":
    main()
