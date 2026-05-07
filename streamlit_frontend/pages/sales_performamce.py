import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="Sales Performance", page_icon="📈", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"

engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql(
        "SELECT * FROM marts_marts.mart_inventory",
        engine
    )

st.title("📈 Sales Performance")

try:
    df = load_data()

    revenue = df["inventory_revenue"].sum()
    quantity = df["quantity_sold"].sum()
    orders = df["total_sales"].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Revenue", f"${revenue:,.0f}")
    c2.metric("Orders", f"{orders:,.0f}")
    c3.metric("Quantity Sold", f"{quantity:,.0f}")

    top_products = (
        df.sort_values("inventory_revenue", ascending=False)
        .head(10)
    )

    fig = px.bar(
        top_products,
        x="stock_item",
        y="inventory_revenue",
        title="Top Products"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(str(e))