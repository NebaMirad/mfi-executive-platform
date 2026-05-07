import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(
    page_title="MFI Executive Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"
engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_executive_data():
    return pd.read_sql(
        "SELECT * FROM marts_marts.mart_executive_performance",
        engine
    )

st.title("📊 MFI Executive Intelligence Platform")
st.caption("AI-powered executive revenue, profit, customer and performance intelligence.")

try:
    df = load_executive_data()

    # --- SAFE METRICS (no crash even if column missing) ---
    total_revenue = df["total_revenue"].sum() if "total_revenue" in df.columns else 0
    total_profit = df["total_profit"].sum() if "total_profit" in df.columns else 0

    quantity_sold = (
        df["total_quantity_sold"].sum()
        if "total_quantity_sold" in df.columns
        else 0
    )

    active_customers = (
        df["customer_key"].nunique()
        if "customer_key" in df.columns
        else 0
    )

    # --- KPI CARDS ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
    c2.metric("📈 Total Profit", f"${total_profit:,.0f}")
    c3.metric("👥 Active Customers", f"{active_customers:,.0f}")
    c4.metric("📦 Quantity Sold", f"{quantity_sold:,.0f}")

    st.divider()

    # --- CHART ---
    st.subheader("📈 Revenue Trend")

    if (
        "calendar_year" in df.columns
        and "calendar_month_number" in df.columns
        and "calendar_month_label" in df.columns
        and "total_revenue" in df.columns
    ):
        chart_df = df.sort_values(
            ["calendar_year", "calendar_month_number"]
        )

        fig = px.line(
            chart_df,
            x="calendar_month_label",
            y="total_revenue",
            markers=True,
            title="Monthly Revenue Trend"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("Chart columns missing from dataset.")

    # --- TABLE ---
    st.subheader("📋 Executive Performance Data")
    st.dataframe(df, use_container_width=True)

    st.success("Dashboard connected to DBT marts successfully.")

except Exception as e:
    st.error("Unable to load dashboard data.")
    st.code(str(e))