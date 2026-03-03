import os
import pandas as pd
from datetime import datetime

# ===================== CONFIG =====================
CSV_URL = "https://data.montgomerycountymd.gov/api/views/v76h-r7br/rows.csv?accessType=DOWNLOAD"
RAW_DATA_PATH = "data/raws"
LOG_PATH = "logs"
# =================================================


def extract_data():
    """
    Extracts data from public CSV API
    Saves raw data with timestamp
    Returns saved file path
    """
    try:
        # Ensure directories exist
        os.makedirs(RAW_DATA_PATH, exist_ok=True)
        os.makedirs(LOG_PATH, exist_ok=True)

        # Read data
        df = pd.read_csv(CSV_URL)

        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"warehouse_retail_raw_{timestamp}.csv"
        file_path = os.path.join(RAW_DATA_PATH, file_name)

        # Save raw file
        df.to_csv(file_path, index=False)

        # Log success
        with open(os.path.join(LOG_PATH, "extract.log"), "a") as log:
            log.write(
                f"{datetime.now()} | EXTRACT SUCCESS | Rows: {len(df)} | File: {file_name}\n"
            )

        print("Extract completed successfully")
        return file_path

    except Exception as error:
        with open(os.path.join(LOG_PATH, "extract.log"), "a") as log:
            log.write(
                f"{datetime.now()} | EXTRACT FAILED | {str(error)}\n"
            )
        raise


if __name__ == "__main__":
    extract_data()
