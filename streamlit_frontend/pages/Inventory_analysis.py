import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="Inventory Analytics", page_icon="📦", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"

engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql(
        "SELECT * FROM marts_marts.mart_inventory",
        engine
    )

st.title("📦 Inventory Analytics")

try:
    df = load_data()

    total_products = df["stock_item_key"].nunique()
    quantity = df["quantity_sold"].sum()
    revenue = df["inventory_revenue"].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Products", total_products)
    c2.metric("Quantity Sold", f"{quantity:,.0f}")
    c3.metric("Revenue", f"${revenue:,.0f}")

    lowest_stock = (
        df.sort_values("quantity_sold", ascending=False)
        .head(10)
    )

    fig = px.bar(
        lowest_stock,
        x="stock_item",
        y="quantity_sold",
        title="Top Selling Inventory"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(str(e))