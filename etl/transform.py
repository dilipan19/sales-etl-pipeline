import pandas as pd

def clean_data(df):
    df= df.drop_duplicates()
    df = df.dropna()

    df['order_date'] = pandas.to_datetime(df['order_date'], errors='coerce')
    df = df[df['order_date'].notnull()]

    df['total_amount'] = df['quantity'] * df['price']
    return df