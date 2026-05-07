import pandas as pd
import sqlalchemy
import os

DATABASE_URL = "postgresql://mfi_admin:mfi_secure_2026@mfi_postgres:5432/mfi_executive"
engine = sqlalchemy.create_engine(DATABASE_URL)

BASE_DIR = "/usr/app/data_imports"

files_to_load = [
    ("raw_city/DimCity.csv", "dim_city", "csv"),
    ("raw_customers/DimCustomer.csv", "dim_customer", "csv"),
    ("raw_date/DimDate.csv", "dim_date", "csv"),
    ("raw_employee/DimEmployee.xlsx", "dim_employee", "excel"),
    ("raw_inventory/DimStockItem.csv", "dim_stockitem", "csv"),
    ("raw_sales/FactSale.csv", "fact_sales", "csv")
]

for file_path, table_name, file_type in files_to_load:
    try:
        full_path = os.path.join(BASE_DIR, file_path)
        print(f"Loading {full_path} into raw.{table_name}")

        # ===============================
        # READ FILE CORRECTLY
        # ===============================
        if table_name in ["dim_city", "dim_customer", "dim_stockitem"]:
            df = pd.read_csv(full_path, skiprows=1)

        elif file_type == "csv":
            df = pd.read_csv(full_path)

        else:
            df = pd.read_excel(full_path)

        print(f"Rows loaded from source: {len(df)}")

        # ===============================
        # CLEAN COLUMN NAMES
        # ===============================
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
            .str.replace("/", "_")
            .str.replace(r"[^\w\s]", "", regex=True)
        )

        # ===============================
        # LOAD TO POSTGRES
        # ===============================
        df.to_sql(
            table_name,
            engine,
            schema="raw",
            if_exists="replace",
            index=False
        )

        print(f"SUCCESS: raw.{table_name}")

    except Exception as e:
        print(f"FAILED on {table_name}")
        print(str(e))

print("STAR SCHEMA LOAD FINISHED")