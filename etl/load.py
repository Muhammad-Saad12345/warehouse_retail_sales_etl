import os
import pandas as pd
import pyodbc
from datetime import datetime
import numpy as np

# ---------------- CONFIG ---------------- #
PROCESSED_DIR = "data/processed"
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# ---------------- LOGGING ---------------- #
def log(message):
    with open(f"{LOG_DIR}/load.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {message}\n")

# ---------------- DB CONNECTION ---------------- #
def get_connection():
    conn_str = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=LEARN;"
        "Trusted_Connection=yes;"
    )
    # Connection with timeout to avoid hanging
    conn = pyodbc.connect(conn_str, timeout=10)
    return conn

# ---------------- FILE HANDLING ---------------- #
def get_latest_processed_file():
    files = [
        f for f in os.listdir(PROCESSED_DIR)
        if f.startswith("warehouse_retail_processed_") and f.endswith(".csv")
    ]
    if not files:
        raise FileNotFoundError("No processed files found in data/processed")

    latest = max(
        files,
        key=lambda f: os.path.getctime(os.path.join(PROCESSED_DIR, f))
    )
    return os.path.join(PROCESSED_DIR, latest)

# ---------------- DIM LOADERS ---------------- #

def load_dim_date(df, cursor):
    dates = pd.to_datetime(df["date"]).drop_duplicates()
    for d in dates:
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM dim_date WHERE full_date = ?)
            BEGIN
                INSERT INTO dim_date (full_date, year, month)
                VALUES (?, ?, ?)
            END
        """, d.date(), d.date(), int(d.year), int(d.month))

def load_dim_supplier(df, cursor):
    suppliers = df["supplier"].dropna().unique()
    for supplier in suppliers:
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM dim_supplier WHERE supplier_name = ?)
            BEGIN
                INSERT INTO dim_supplier (supplier_name)
                VALUES (?)
            END
        """, str(supplier), str(supplier))

def load_dim_item(df, cursor):
    items = df[["item_code", "item_description", "item_type"]].drop_duplicates()
    for _, row in items.iterrows():
        # Fixed: Correct parameter mapping and string conversion
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM dim_item WHERE item_code = ? AND item_description = ?)
            BEGIN
                INSERT INTO dim_item (item_code, item_description, item_type)
                VALUES (?, ?, ?)
            END
        """, 
        str(row["item_code"]), str(row["item_description"]), # For IF NOT EXISTS
        str(row["item_code"]), str(row["item_description"]), str(row["item_type"]) # For INSERT
        )

# ---------------- FACT LOADER ---------------- #

def load_fact_sales(df, cursor):
    # Data Cleaning: Replace NaNs with 0 for numeric columns to avoid SQL float errors
    numeric_cols = ["retail_sales", "retail_transfers", "warehouse_sales", "total_sales"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0.0)

    for _, row in df.iterrows():
        try:
            # Safe Lookups with fetchone check
            cursor.execute("SELECT date_id FROM dim_date WHERE full_date = ?", pd.to_datetime(row["date"]).date())
            date_row = cursor.fetchone()
            
            cursor.execute("SELECT supplier_id FROM dim_supplier WHERE supplier_name = ?", str(row["supplier"]))
            supp_row = cursor.fetchone()
            
            cursor.execute("SELECT item_id FROM dim_item WHERE item_code = ? AND item_description = ?", 
                           str(row["item_code"]), str(row["item_description"]))
            item_row = cursor.fetchone()

            if date_row and supp_row and item_row:
                cursor.execute("""
                    INSERT INTO fact_sales (date_id, supplier_id, item_id, retail_sales, retail_transfers, warehouse_sales, total_sales)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                date_row[0], supp_row[0], item_row[0],
                float(row["retail_sales"]), float(row["retail_transfers"]), 
                float(row["warehouse_sales"]), float(row["total_sales"])
                )
            else:
                log(f"SKIPPED ROW: Missing Dim ID for Item {row['item_code']}")
        except Exception as e:
            log(f"ROW ERROR: {str(e)}")
            continue

# ---------------- MAIN LOAD ---------------- #

def load_data():
    conn = None
    try:
        processed_file = get_latest_processed_file()
        print(f"Loading data from: {processed_file}")
        
        # Read data and handle potential empty strings
        df = pd.read_csv(processed_file).replace({np.nan: None})

        conn = get_connection()
        cursor = conn.cursor()

        print("Updating Dimensions...")
        load_dim_date(df, cursor)
        load_dim_supplier(df, cursor)
        load_dim_item(df, cursor)
        
        print("Loading Fact Table...")
        load_fact_sales(df, cursor)

        conn.commit()
        print("Load completed successfully ✅")
        log("SUCCESS: Data Loaded to SQL Server")

    except Exception as e:
        if conn:
            conn.rollback()
        print(f"CRITICAL ERROR ❌: {e}")
        log(f"CRITICAL ERROR: {str(e)}")
        raise e

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    load_data()