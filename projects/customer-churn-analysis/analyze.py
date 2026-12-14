import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def example_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "customer_id": ["C001", "C002", "C003", "C004", "C005", "C006"],
            "tenure_months": [2, 8, 24, 3, 36, 14],
            "contract_type": ["Monthly", "Monthly", "Annual", "Monthly", "Annual", "Annual"],
            "monthly_charges": [900, 700, 1200, 650, 1100, 850],
            "churn": ["Yes", "Yes", "No", "Yes", "No", "No"],
        }
    )


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    df = pd.read_csv(path) if path else example_data()

    required = {"customer_id", "tenure_months", "contract_type", "monthly_charges", "churn"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

    df["tenure_months"] = pd.to_numeric(df["tenure_months"], errors="coerce")
    df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
    df["churn"] = df["churn"].astype(str).str.strip().str.lower()
    df = df.dropna(subset=["tenure_months", "monthly_charges"])
    df = df[df["churn"].isin(["yes", "no"])]

    if df.empty:
        raise ValueError("No valid rows found after cleaning.")

    churn_rate = (df["churn"] == "yes").mean() * 100
    print(f"Customers analyzed: {len(df)}")
    print(f"Churn rate: {churn_rate:.1f}%")
    print("\nChurn rate by contract type (%):")
    print(df.assign(churned=df["churn"].eq("yes")).groupby("contract_type")["churned"].mean().mul(100))

    df.assign(churned=df["churn"].eq("yes")).groupby("contract_type")["churned"].mean().mul(100).plot(
        kind="bar", title="Churn Rate by Contract Type"
    )
    plt.ylabel("Churn rate (%)")
    plt.tight_layout()
    output = Path("churn_by_contract.png")
    plt.savefig(output)
    print(f"\nSaved chart to {output.resolve()}")


if __name__ == "__main__":
    main()
