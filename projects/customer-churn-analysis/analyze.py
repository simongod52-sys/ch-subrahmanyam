"""Explore customer churn patterns from a CSV and export summary reports."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

REQUIRED = {"customer_id", "tenure_months", "contract_type", "monthly_charges", "churn"}


def sample_data() -> pd.DataFrame:
    return pd.DataFrame({
        "customer_id": [f"C{i:03d}" for i in range(1, 13)],
        "tenure_months": [2, 8, 24, 3, 36, 14, 5, 19, 42, 7, 30, 11],
        "contract_type": ["Monthly", "Monthly", "Annual", "Monthly", "Annual", "Annual",
                          "Monthly", "Annual", "Annual", "Monthly", "Annual", "Monthly"],
        "monthly_charges": [900, 700, 1200, 650, 1100, 850, 720, 980, 1150, 690, 1050, 800],
        "churn": ["Yes", "Yes", "No", "Yes", "No", "No", "Yes", "No", "No", "Yes", "No", "Yes"],
    })


def load_data(csv_path: str | None) -> pd.DataFrame:
    if csv_path is None:
        print("Using built-in illustrative sample data.")
        df = sample_data()
    else:
        path = Path(csv_path)
        if not path.is_file():
            raise FileNotFoundError(f"Input CSV not found: {path}")
        df = pd.read_csv(path)
    df.columns = [str(col).strip().lower() for col in df.columns]
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    return df


def normalize_churn(values: pd.Series) -> pd.Series:
    mapping = {"yes": "yes", "y": "yes", "1": "yes", "true": "yes",
               "no": "no", "n": "no", "0": "no", "false": "no"}
    return values.astype(str).str.strip().str.lower().map(mapping)


def analyze(frame: pd.DataFrame, output_dir: Path) -> dict[str, object]:
    df = frame.copy()
    df["tenure_months"] = pd.to_numeric(df["tenure_months"], errors="coerce")
    df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
    df["churn"] = normalize_churn(df["churn"])
    df = df.dropna(subset=["customer_id", "tenure_months", "monthly_charges", "contract_type", "churn"])
    df = df[(df["tenure_months"] >= 0) & (df["monthly_charges"] >= 0)]
    if df.empty:
        raise ValueError("No valid customer rows remain after cleaning.")
    df["churned"] = df["churn"].eq("yes")

    overall_rate = float(df["churned"].mean() * 100)
    by_contract = (df.groupby("contract_type")["churned"].mean().mul(100)
                   .rename("churn_rate_percent").reset_index())
    by_contract["customer_count"] = df.groupby("contract_type")["customer_id"].count().values
    by_tenure = df.assign(tenure_group=pd.cut(
        df["tenure_months"], bins=[-0.001, 6, 12, 24, float("inf")],
        labels=["0-6", "7-12", "13-24", "25+"]
    )).groupby("tenure_group", observed=False)["churned"].mean().mul(100).rename("churn_rate_percent").reset_index()

    output_dir.mkdir(parents=True, exist_ok=True)
    by_contract.to_csv(output_dir / "churn_by_contract.csv", index=False)
    by_tenure.to_csv(output_dir / "churn_by_tenure.csv", index=False)

    ax = by_contract.plot(x="contract_type", y="churn_rate_percent", kind="bar",
                          legend=False, title="Churn Rate by Contract Type")
    ax.set_xlabel("Contract type")
    ax.set_ylabel("Churn rate (%)")
    ax.set_ylim(0, 100)
    ax.figure.tight_layout()
    ax.figure.savefig(output_dir / "churn_by_contract.png", dpi=150)
    plt.close(ax.figure)

    result = {
        "customers_analyzed": len(df),
        "churned_customers": int(df["churned"].sum()),
        "churn_rate_percent": overall_rate,
        "output_dir": str(output_dir.resolve()),
    }
    (output_dir / "summary.txt").write_text(
        "\n".join(f"{key}: {value}" for key, value in result.items()) + "\n",
        encoding="utf-8",
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", help="CSV with customer_id, tenure_months, contract_type, monthly_charges, churn")
    parser.add_argument("--output", default="outputs", help="Directory for reports and chart (default: outputs)")
    args = parser.parse_args()
    result = analyze(load_data(args.csv), Path(args.output))
    print(f"Customers analyzed: {result['customers_analyzed']}")
    print(f"Churned customers: {result['churned_customers']}")
    print(f"Churn rate: {result['churn_rate_percent']:.1f}%")
    print(f"Reports saved in: {result['output_dir']}")


if __name__ == "__main__":
    main()
