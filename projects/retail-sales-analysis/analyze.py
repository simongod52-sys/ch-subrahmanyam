import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def example_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-02"],
            "product": ["Laptop", "Mouse", "Laptop", "Keyboard", "Mouse"],
            "category": ["Electronics", "Accessories", "Electronics", "Accessories", "Accessories"],
            "region": ["South", "North", "South", "West", "North"],
            "quantity": [2, 10, 1, 5, 8],
            "unit_price": [55000, 700, 55000, 1500, 700],
        }
    )


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    df = pd.read_csv(path) if path else example_data()

    required = {"date", "product", "category", "region", "quantity", "unit_price"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df = df.dropna(subset=["date", "quantity", "unit_price"]).copy()
    df = df[df["quantity"] >= 0]
    df["revenue"] = df["quantity"] * df["unit_price"]

    print(f"Total revenue: {df['revenue'].sum():,.2f}")
    print("\nRevenue by product:")
    print(df.groupby("product")["revenue"].sum().sort_values(ascending=False))
    print("\nRevenue by region:")
    print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

    monthly = df.set_index("date").resample("ME")["revenue"].sum()
    monthly.plot(kind="bar", title="Monthly Revenue")
    plt.ylabel("Revenue")
    plt.tight_layout()
    output = Path("monthly_revenue.png")
    plt.savefig(output)
    print(f"\nSaved chart to {output.resolve()}")


if __name__ == "__main__":
    main()
