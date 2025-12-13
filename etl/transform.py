import pandas as pd


def clean_data(df):
    initial_count = len(df)
    
    # Validate critical columns
    if df.empty:
        raise ValueError("Extracted dataframe is empty")
        
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Handle missing values
    df = df.dropna(subset=['order_id', 'product', 'price', 'quantity']) # Only drop if critical fields are missing

    # Date conversion
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df = df[df['order_date'].notnull()]
    
    # Logic Validation
    df = df[df['quantity'] > 0]
    df = df[df['price'] >= 0]

    df['total_amount'] = df['quantity'] * df['price']
    
    # Schema alignment
    if 'region' not in df.columns:
        df['region'] = "Unknown"
        
    df = df.rename(columns={'customer_name': 'customer_id'})
    
    # Ensure column order matches SQL table
    required_columns = ['order_id', 'customer_id', 'product', 'quantity', 'price', 'order_date', 'region', 'total_amount']
    
    # basic validation that we have all columns
    for col in required_columns:
        if col not in df.columns:
             # Just fill missing columns with None/Unknown if strictly needed, or let it fail. 
             # For now, let's assume strict schema but defensive coding
             df[col] = None
             
    df = df[required_columns]
    
    return df
