from etl.extract import extract_data
from etl.transform import clean_data
from etl.load import load_to_mysql
from etl.utils import log

def run_pipeline():
    log("Starting ETL Pipeline...")

    df_raw = extract_data("data/raw/sales_raw.csv")
    log(f"Extracted {len(df_raw)} rows.")

    df_clean = clean_data(df_raw)
    log(f"Transformed data — {len(df_clean)} rows remain after cleaning.")

    load_to_mysql(df_clean)
    log("Data loaded into MySQL successfully.")

    log("ETL Pipeline Completed.")

if __name__ == "__main__":
    run_pipeline()
