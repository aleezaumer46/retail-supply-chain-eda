# Retail Supply Chain Sales — Exploratory Data Analysis

An interactive EDA pipeline and Streamlit dashboard analyzing **9,994 retail orders** across regions, product categories, sub-categories, discounts, returns, and profit (`Retail-Supply-Chain-Sales-Dataset.csv`).

## EDA Visualizations

![Sales and Profit by Category](assets/eda_category_profit.png)
![Discount vs Profit](assets/eda_discount_profit.png)
![Monthly Sales Trend](assets/eda_monthly_sales.png)

## Dataset Key Findings

- **Total Sales:** `$2,297,201.07` | **Total Profit:** `$286,397.79`
- **Average Discount:** `15.62%` | **Returned Rows:** `800`
- **Top Category by Profit:** Technology (`$145,455.66` on `$836,154.10` sales)

## Running Locally

```bash
pip install -r requirements.txt
python eda_analyzer.py
streamlit run app.py
pytest -v
```
