import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="Employee Performance", page_icon="🧑‍💼", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"
engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql("SELECT * FROM marts_marts.mart_employee_performance", engine)

st.title("🧑‍💼 Employee Performance Dashboard")
st.caption("Sales productivity and contribution by employee.")

try:
    df = load_data()

    revenue_col = "total_sales" if "total_sales" in df.columns else "total_revenue"
    name_col = "employee_name" if "employee_name" in df.columns else "employee_id"

    total_employee_revenue = df[revenue_col].sum() if revenue_col in df.columns else 0
    employees = df["employee_id"].nunique() if "employee_id" in df.columns else len(df)
    avg_sales = total_employee_revenue / employees if employees else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Employee Revenue", f"${total_employee_revenue:,.0f}")
    c2.metric("Employees", f"{employees:,.0f}")
    c3.metric("Avg Sales / Employee", f"${avg_sales:,.2f}")

    st.divider()

    leaderboard = (
        df.groupby(name_col, as_index=False)[revenue_col]
        .sum()
        .sort_values(revenue_col, ascending=False)
        .head(10)
    )

    fig = px.bar(leaderboard, x=revenue_col, y=name_col, orientation="h", title="Top Performing Employees")
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(leaderboard, use_container_width=True)

except Exception as e:
    st.error("Could not load Employee Performance page.")
    st.code(str(e))