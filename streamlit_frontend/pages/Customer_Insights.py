import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="Customer Insights", page_icon="👥", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"

engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql(
        "SELECT * FROM marts_marts.mart_customer_insight",
        engine
    )

st.title("👥 Customer Insights")

try:
    df = load_data()

    customers = df["customer_key"].nunique()
    revenue = df["total_revenue"].sum()
    avg_value = revenue / customers if customers else 0

    c1, c2, c3 = st.columns(3)

    c1.metric("Customers", customers)
    c2.metric("Revenue", f"${revenue:,.0f}")
    c3.metric("Avg Value", f"${avg_value:,.2f}")

    top_customers = (
        df.groupby("customer", as_index=False)["total_revenue"]
        .sum()
        .sort_values("total_revenue", ascending=False)
        .head(10)
    )

    fig = px.bar(
        top_customers,
        x="total_revenue",
        y="customer",
        orientation="h",
        title="Top Customers"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(str(e))