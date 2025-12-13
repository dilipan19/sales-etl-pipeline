from etl.extract import extract_data
from etl.transform import clean_data
from etl.load import load_to_mysql
from etl.utils import log


import time

def run_pipeline():
    start_time = time.time()
    log("Starting ETL Pipeline...")

    try:
        # Extract
        log("Step 1: Extracting data...")
        df_raw = extract_data("data/raw/sales_large.csv") # Changed to use the large dataset
        log(f"Extracted {len(df_raw)} rows.")

        # Transform
        log("Step 2: Transforming data...")
        df_clean = clean_data(df_raw)
        log(f"Transformed data — {len(df_clean)} rows remain after cleaning.")

        # Load
        log("Step 3: Loading data into MySQL...")
        load_to_mysql(df_clean)
        log("Data loaded into MySQL successfully.")

    except Exception as e:
        log(f"ETL Pipeline Failed: {str(e)}")
        raise e

    end_time = time.time()
    duration = end_time - start_time
    log(f"ETL Pipeline Completed in {duration:.2f} seconds.")

if __name__ == "__main__":
    run_pipeline()
