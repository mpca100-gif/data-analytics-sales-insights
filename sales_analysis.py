"""Retail sales analysis by Siddharth Singh Sengar.

Cleans the sample sales data with pandas, answers business questions
(revenue, top products, regions, categories, monthly trend) and saves
summary tables plus a monthly revenue chart to the output folder.
"""
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_and_clean(path: Path = DATA_FILE) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.drop_duplicates().dropna(subset=["product", "quantity", "unit_price"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df = df.dropna(subset=["quantity", "unit_price"])
    df["region"] = df["region"].fillna("Unknown").str.strip().str.title()
    df["category"] = df["category"].fillna("Unknown").str.strip().str.title()
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df.sort_values("date")


def summarise(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "revenue_by_product": df.groupby("product", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "revenue_by_region": df.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "revenue_by_category": df.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "revenue_by_month": df.groupby("month", as_index=False)["revenue"].sum(),
    }


def main() -> None:
    df = load_and_clean()
    OUTPUT_DIR.mkdir(exist_ok=True)
    print("=== Retail Sales Insights ===")
    print(f"Orders analysed : {len(df)}")
    print(f"Units sold      : {int(df['quantity'].sum())}")
    print(f"Total revenue   : Rs {df['revenue'].sum():,.0f}")
    print(f"Average order   : Rs {df['revenue'].mean():,.0f}")
    for name, table in summarise(df).items():
        print(f"\n--- {name.replace('_', ' ').title()} ---")
        print(table.to_string(index=False))
        table.to_csv(OUTPUT_DIR / f"{name}.csv", index=False)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        monthly = summarise(df)["revenue_by_month"]
        plt.figure(figsize=(9, 5))
        plt.plot(monthly["month"], monthly["revenue"], marker="o")
        plt.title("Monthly Revenue")
        plt.xlabel("Month")
        plt.ylabel("Revenue (Rs)")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "monthly_revenue.png", dpi=150)
        print(f"\nSaved tables and chart to {OUTPUT_DIR}")
    except ImportError:
        print("\nmatplotlib not installed; saved tables only.")


if __name__ == "__main__":
    main()
