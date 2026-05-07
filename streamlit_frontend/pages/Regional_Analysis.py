import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="Regional Analysis", page_icon="🌍", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"

engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql(
        "SELECT * FROM marts_marts.mart_regional_analysis",
        engine
    )

st.title("🌍 Regional Analysis")

try:
    df = load_data()

    revenue = df["total_revenue"].sum()
    customers = df["total_customers"].sum()
    quantity = df["total_quantity"].sum()

    c1, c2 = st.columns(2)

    c1.metric("Regional Revenue", f"${revenue:,.0f}")
    c2.metric("Regional Customers", f"{customers:,.0f}")

    fig = px.bar(
        df,
        x="region",
        y="total_revenue",
        color="sales_territory",
        title="Revenue by Region"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(str(e))