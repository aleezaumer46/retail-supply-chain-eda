"""Local Streamlit dashboard for Retail Supply Chain Exploratory Data Analysis."""

import streamlit as st

from eda_analyzer import ASSETS_DIR, load_supply_chain_data

st.set_page_config(page_title="Retail Supply Chain EDA", page_icon="📦", layout="wide")


@st.cache_data
def get_data():
    return load_supply_chain_data()


def main() -> None:
    st.title("Retail Supply Chain Sales — EDA Dashboard")
    st.caption("Interactive exploration of 9,994 retail orders across regions, product categories, discounts, and profit.")

    df = get_data()
    regions = ["All", *sorted(df["Region"].dropna().unique().tolist())]
    categories = ["All", *sorted(df["Category"].dropna().unique().tolist())]

    f1, f2 = st.columns(2)
    selected_region = f1.selectbox("Filter by Region", regions)
    selected_cat = f2.selectbox("Filter by Category", categories)

    filtered = df.copy()
    if selected_region != "All":
        filtered = filtered[filtered["Region"] == selected_region]
    if selected_cat != "All":
        filtered = filtered[filtered["Category"] == selected_cat]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Orders", f"{len(filtered):,}")
    c2.metric("Total Sales", f"${filtered['Sales'].sum():,.2f}")
    c3.metric("Total Profit", f"${filtered['Profit'].sum():,.2f}")
    c4.metric("Avg Discount", f"{filtered['Discount'].mean():.1%}")

    st.subheader("Sub-Category Breakdown")
    sub = (
        filtered.groupby("Sub-Category")[["Sales", "Profit", "Quantity"]]
        .sum()
        .sort_values("Sales", ascending=False)
        .reset_index()
    )
    st.dataframe(sub, use_container_width=True, hide_index=True)

    p1, p2 = st.columns(2)
    if (ASSETS_DIR / "eda_category_profit.png").exists():
        p1.image(str(ASSETS_DIR / "eda_category_profit.png"), caption="Sales & Profit by Category")
    if (ASSETS_DIR / "eda_discount_profit.png").exists():
        p2.image(str(ASSETS_DIR / "eda_discount_profit.png"), caption="Discount vs Profit")
    if (ASSETS_DIR / "eda_monthly_sales.png").exists():
        st.image(str(ASSETS_DIR / "eda_monthly_sales.png"), caption="Monthly Sales Trend", width=820)


if __name__ == "__main__":
    main()
