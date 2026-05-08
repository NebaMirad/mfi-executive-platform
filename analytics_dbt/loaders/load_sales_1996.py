import pandas as pd
from sqlalchemy import create_engine

file_path = "/usr/app/data_imports/raw_sales/Sales_1996.csv"

df = pd.read_csv(file_path, encoding="latin1")

df.columns = [
    "employee_id",
    "region_description",
    "company_name",
    "sales_year",
    "sales_month",
    "total_quantity",
    "total_sales"
]

engine = create_engine(
    "postgresql://mfi_admin:mfi_secure_2026@postgres:5432/mfi_executive"
)

with engine.begin() as conn:
    conn.exec_driver_sql("CREATE SCHEMA IF NOT EXISTS raw;")

df.to_sql(
    "raw_sales_1996",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("Sales_1996.csv loaded successfully into raw.raw_sales_1996")
