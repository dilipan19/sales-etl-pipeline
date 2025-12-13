import pandas as pd


def extract_data(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"Source file not found: {file_path}")
    except Exception as e:
        raise Exception(f"Error extracting data: {str(e)}")
