import streamlit as st
import pandas as pd
import sqlalchemy
import plotly.express as px

st.set_page_config(page_title="AI Forecast", page_icon="🤖", layout="wide")

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"
engine = sqlalchemy.create_engine(DATABASE_URL)

@st.cache_data(ttl=600)
def load_data():
    return pd.read_sql("SELECT * FROM marts_marts.mart_sales_summary", engine)

st.title("🤖 AI Business Forecast Dashboard")
st.caption("Simple executive forecasting and business recommendations.")

try:
    df = load_data()

    if "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(df["order_date"])

        monthly = (
            df.groupby(df["order_date"].dt.to_period("M").astype(str), as_index=False)["total_revenue"]
            .sum()
        )
        monthly.columns = ["month", "total_revenue"]

        monthly["forecast_revenue"] = monthly["total_revenue"].rolling(window=3, min_periods=1).mean()

        latest = monthly["total_revenue"].iloc[-1]
        forecast = monthly["forecast_revenue"].iloc[-1]

        c1, c2 = st.columns(2)
        c1.metric("Latest Revenue", f"${latest:,.0f}")
        c2.metric("Forecast Revenue", f"${forecast:,.0f}")

        st.divider()

        fig = px.line(monthly, x="month", y=["total_revenue", "forecast_revenue"], markers=True, title="Revenue Forecast Trend")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("🧠 Executive Recommendation Engine")

        if forecast > latest:
            st.success("Forecast trend is positive. Increase inventory support and strengthen top-performing regions.")
        elif forecast < latest:
            st.warning("Forecast trend is weakening. Review customer retention strategy and underperforming regions.")
        else:
            st.info("Revenue is stable. Maintain current operational strategy.")

        if "region" in df.columns:
            regional = df.groupby("region", as_index=False)["total_revenue"].sum().sort_values("total_revenue")
            weakest = regional.iloc[0]["region"]
            strongest = regional.iloc[-1]["region"]

            st.write(f"Strongest Region: **{strongest}**")
            st.write(f"Weakest Region: **{weakest}**")
            st.write(f"Recommendation: replicate the commercial strategy of **{strongest}** inside **{weakest}**.")

except Exception as e:
    st.error("Could not load AI Forecast page.")
    st.code(str(e))