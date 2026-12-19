"""Retail Supply Chain Sales Exploratory Data Analysis (EDA) module."""

import json
from pathlib import Path
from typing import Any

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent
DATASET_PATH = PROJECT_ROOT / "Retail-Supply-Chain-Sales-Dataset.csv"
SUMMARY_PATH = PROJECT_ROOT / "eda_summary.json"
ASSETS_DIR = PROJECT_ROOT / "assets"


def load_supply_chain_data(csv_path: Path | str = DATASET_PATH) -> pd.DataFrame:
    """Load the retail supply chain CSV with latin-1 fallback and parse dates cleanly."""
    try:
        df = pd.read_csv(csv_path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(csv_path, encoding="latin-1")

    df = df.drop_duplicates().reset_index(drop=True)
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")
    return df


def compute_eda_summary(df: pd.DataFrame, save_artifacts: bool = True) -> dict[str, Any]:
    """Compute core sales/profit/return KPIs and render EDA charts."""
    by_category = (
        df.groupby("Category", as_index=True)[["Sales", "Profit", "Quantity"]]
        .sum()
        .round(2)
        .to_dict(orient="index")
    )
    by_region = (
        df.groupby("Region", as_index=True)[["Sales", "Profit"]]
        .sum()
        .round(2)
        .to_dict(orient="index")
    )
    returned_orders = int((df["Returned"].astype(str).str.strip().str.lower() == "yes").sum())

    summary = {
        "rows_total": int(len(df)),
        "columns_total": int(df.shape[1]),
        "missing_values_total": int(df.isna().sum().sum()),
        "total_sales": round(float(df["Sales"].sum()), 2),
        "total_profit": round(float(df["Profit"].sum()), 2),
        "avg_discount": round(float(df["Discount"].mean()), 4),
        "returned_rows": returned_orders,
        "by_category": by_category,
        "by_region": by_region,
    }

    if save_artifacts:
        ASSETS_DIR.mkdir(parents=True, exist_ok=True)
        SUMMARY_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")

        # 1. Sales vs Profit by Category
        cat_df = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
        fig, ax = plt.subplots(figsize=(8.0, 4.4), dpi=150)
        cat_df.plot(kind="bar", ax=ax, color=["#2563eb", "#059669"])
        ax.set_title("Total Sales & Profit by Product Category")
        ax.set_ylabel("Amount ($)")
        ax.tick_params(axis="x", rotation=0)
        ax.grid(True, axis="y", alpha=0.3)
        fig.tight_layout()
        fig.savefig(ASSETS_DIR / "eda_category_profit.png")
        plt.close(fig)

        # 2. Monthly Sales Trend
        monthly = df.dropna(subset=["Order Date"]).set_index("Order Date")["Sales"].resample("ME").sum()
        fig, ax = plt.subplots(figsize=(8.8, 4.2), dpi=150)
        ax.plot(monthly.index, monthly.values, color="#2563eb", lw=2.0)
        ax.set_title("Monthly Retail Supply Chain Sales Trend")
        ax.set_xlabel("Order Month")
        ax.set_ylabel("Sales ($)")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(ASSETS_DIR / "eda_monthly_sales.png")
        plt.close(fig)

        # 3. Discount vs Profit scatter
        fig, ax = plt.subplots(figsize=(7.8, 4.3), dpi=150)
        colors = df["Profit"].apply(lambda p: "#059669" if p >= 0 else "#dc2626")
        ax.scatter(df["Discount"], df["Profit"], c=colors, alpha=0.45, s=18)
        ax.axhline(0, color="black", lw=1, linestyle="--")
        ax.set_title("Impact of Discount on Order Profit")
        ax.set_xlabel("Discount Rate")
        ax.set_ylabel("Profit ($)")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(ASSETS_DIR / "eda_discount_profit.png")
        plt.close(fig)

    return summary


if __name__ == "__main__":
    data = load_supply_chain_data()
    print(json.dumps(compute_eda_summary(data, save_artifacts=True), indent=2))
