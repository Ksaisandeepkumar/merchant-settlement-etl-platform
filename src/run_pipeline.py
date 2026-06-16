import random
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[1]
INPUT = BASE / "data" / "input"
OUTPUT = BASE / "data" / "output"
INPUT.mkdir(parents=True, exist_ok=True)
OUTPUT.mkdir(parents=True, exist_ok=True)


def main():
    transactions = pd.DataFrame([
        {
            "transaction_id": f"TXN{i:07d}",
            "merchant_id": f"MER{random.randint(100,999)}",
            "gross_amount": round(random.uniform(10, 5000), 2),
            "fee_amount": 0,
            "settlement_status": random.choice(["SETTLED", "SETTLED", "PENDING", "FAILED"]),
        }
        for i in range(1, 2501)
    ])
    transactions["fee_amount"] = (transactions["gross_amount"] * 0.029 + 0.30).round(2)
    transactions["net_settlement_amount"] = (transactions["gross_amount"] - transactions["fee_amount"]).round(2)
    transactions.to_csv(INPUT / "merchant_transactions_raw.csv", index=False)

    exceptions = transactions[transactions["settlement_status"].isin(["FAILED", "PENDING"])]
    exceptions.to_csv(OUTPUT / "settlement_exceptions.csv", index=False)

    report = transactions.groupby(["merchant_id", "settlement_status"], as_index=False).agg(
        transaction_count=("transaction_id", "count"),
        gross_amount=("gross_amount", "sum"),
        fee_amount=("fee_amount", "sum"),
        net_settlement_amount=("net_settlement_amount", "sum"),
    )
    report.to_csv(OUTPUT / "gold_merchant_settlement_report.csv", index=False)

    print("Merchant settlement ETL platform completed")
    print(f"Exceptions: {len(exceptions)}")


if __name__ == "__main__":
    main()
