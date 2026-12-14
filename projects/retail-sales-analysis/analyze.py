"""Clean and analyze retail sales CSV data, then export summary tables and a chart."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

REQUIRED = {"date", "product", "category", "region", "quantity", "unit_price"}


def sample_data() -> pd.DataFrame:
    return pd.DataFrame({
        "date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-02", "2026-03-11"],
        "product": ["Laptop", "Mouse", "Laptop", "Keyboard", "Mouse", "Monitor"],
        "category": ["Electronics", "Accessories", "Electronics", "Accessories", "Accessories", "Electronics"],
        "region": ["South", "North", "South", "West", "North", "East"],
        "quantity": [2, 10, 1, 5, 8, 3],
        "unit_price": [55000, 700, 55000, 1500, 700, 12000],
    })


def load_data(csv_path: str | None) -> pd.DataFrame:
    if csv_path is None:
        print("Using built-in illustrative sample data.")
        frame = sample_data()
    else:
        path = Path(csv_path)
        if not path.is_file():
            raise FileNotFoundError(f"Input CSV not found: {path}")
        frame = pd.read_csv(path)
    frame.columns = [str(col).strip().lower() for col in frame.columns]
    missing = REQUIRED - set(frame.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    return frame


def analyze(frame: pd.DataFrame, output_dir: Path) -> dict[str, object]:
    df = frame.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ("quantity", "unit_price"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["date", "product", "category", "region", "quantity", "unit_price"])
    df = df[(df["quantity"] >= 0) & (df["unit_price"] >= 0)]
    if df.empty:
        raise ValueError("No valid sales rows remain after cleaning.")
    df["revenue"] = df["quantity"] * df["unit_price"]
    output_dir.mkdir(parents=True, exist_ok=True)

    product = df.groupby("product", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    region = df.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    category = df.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    monthly = df.set_index("date").resample("MS")["revenue"].sum().rename("revenue").reset_index()

    product.to_csv(output_dir / "revenue_by_product.csv", index=False)
    region.to_csv(output_dir / "revenue_by_region.csv", index=False)
    category.to_csv(output_dir / "revenue_by_category.csv", index=False)
    monthly.to_csv(output_dir / "monthly_revenue.csv", index=False)

    ax = monthly.plot(x="date", y="revenue", kind="line", marker="o", legend=False, title="Monthly Revenue")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue")
    ax.figure.tight_layout()
    ax.figure.savefig(output_dir / "monthly_revenue.png", dpi=150)
    plt.close(ax.figure)

    summary = {
        "rows_analyzed": len(df),
        "total_revenue": float(df["revenue"].sum()),
        "top_product": str(product.iloc[0]["product"]),
        "top_region": str(region.iloc[0]["region"]),
        "output_dir": str(output_dir.resolve()),
    }
    (output_dir / "summary.txt").write_text(
        "\n".join(f"{key}: {value}" for key, value in summary.items()) + "\n",
        encoding="utf-8",
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", help="CSV with date, product, category, region, quantity, unit_price")
    parser.add_argument("--output", default="outputs", help="Directory for reports and chart (default: outputs)")
    args = parser.parse_args()
    result = analyze(load_data(args.csv), Path(args.output))
    print(f"Rows analyzed: {result['rows_analyzed']}")
    print(f"Total revenue: {result['total_revenue']:,.2f}")
    print(f"Top product: {result['top_product']}")
    print(f"Top region: {result['top_region']}")
    print(f"Reports saved in: {result['output_dir']}")


if __name__ == "__main__":
    main()
