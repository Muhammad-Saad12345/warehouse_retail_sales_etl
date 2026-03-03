import os
import pandas as pd
from datetime import datetime

# ===================== CONFIG =====================
DEV_MODE = True
ROW_LIMIT = 5000

RAW_DATA_PATH = "data/raws"
PROCESSED_PATH = "data/processed"
LOG_PATH = "logs"

USE_COLS = [
    "YEAR", "MONTH", "SUPPLIER",
    "ITEM CODE", "ITEM DESCRIPTION", "ITEM TYPE",
    "RETAIL SALES", "RETAIL TRANSFERS", "WAREHOUSE SALES"
]
# =================================================


def get_latest_raw_file():
    """
    Returns the latest raw CSV file from raw data folder
    """
    files = [
        os.path.join(RAW_DATA_PATH, f)
        for f in os.listdir(RAW_DATA_PATH)
        if f.endswith(".csv")
    ]

    if not files:
        raise FileNotFoundError("No raw files found")

    return max(files, key=os.path.getctime)


def transform_data(raw_file_path):
    """
    Cleans, transforms raw data and saves processed output
    """
    try:
        # Ensure directories exist
        os.makedirs(PROCESSED_PATH, exist_ok=True)
        os.makedirs(LOG_PATH, exist_ok=True)

        # Read data efficiently
        read_args = {
            "usecols": USE_COLS,
            "nrows": ROW_LIMIT if DEV_MODE else None
        }
        df = pd.read_csv(raw_file_path, **{k: v for k, v in read_args.items() if v})

        # 1. Normalize column names
        df.columns = df.columns.str.lower().str.replace(" ", "_")

        # 2. Create date column
        df["date"] = pd.to_datetime(
            dict(year=df["year"], month=df["month"], day=1)
        )

        # 3. Convert numeric columns
        numeric_cols = [
            "retail_sales",
            "retail_transfers",
            "warehouse_sales"
        ]

        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # 4. Total sales
        df["total_sales"] = (
            df["retail_sales"] +
            df["retail_transfers"] +
            df["warehouse_sales"]
        )

        # 5. Final schema
        df_final = df[
            [
                "date",
                "supplier",
                "item_code",
                "item_description",
                "item_type",
                "retail_sales",
                "retail_transfers",
                "warehouse_sales",
                "total_sales"
            ]
        ]

        # 6. Save processed data
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"warehouse_retail_processed_{timestamp}.csv"
        output_path = os.path.join(PROCESSED_PATH, output_file)

        df_final.to_csv(output_path, index=False)

        # Log success
        with open(os.path.join(LOG_PATH, "transform.log"), "a") as log:
            log.write(
                f"{datetime.now()} | TRANSFORM SUCCESS | Rows: {len(df_final)} | File: {output_file}\n"
            )

        print("Transform completed successfully")
        return output_path

    except Exception as error:
        with open(os.path.join(LOG_PATH, "transform.log"), "a") as log:
            log.write(
                f"{datetime.now()} | TRANSFORM FAILED | {str(error)}\n"
            )
        raise


if __name__ == "__main__":
    raw_file = get_latest_raw_file()
    transform_data(raw_file)
