"""Automated tests for Retail Supply Chain EDA module and Streamlit UI."""

from streamlit.testing.v1 import AppTest

from eda_analyzer import compute_eda_summary, load_supply_chain_data


def test_supply_chain_eda_metrics():
    df = load_supply_chain_data()
    assert len(df) == 9994
    assert df.shape[1] == 23

    summary = compute_eda_summary(df, save_artifacts=False)
    assert summary["total_sales"] > 2_000_000
    assert summary["total_profit"] > 200_000
    assert set(summary["by_category"].keys()) == {"Furniture", "Office Supplies", "Technology"}


def test_streamlit_eda_dashboard_renders():
    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception
    assert len(at.metric) == 4
