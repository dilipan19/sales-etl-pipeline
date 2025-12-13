import mysql.connector
from config.db_config import DB_CONFIG

def load_to_mysql(df, table_name="sales_data"):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            order_id VARCHAR(50),
            customer_id VARCHAR(50),
            product VARCHAR(100),
            quantity INT,
            price DECIMAL(10,2),
            order_date DATE,
            region VARCHAR(50),
            total_amount DECIMAL(10,2)
        )
    """)



    data_to_insert = [tuple(row) for _, row in df.iterrows()]
    
    batch_size = 5000
    try:
        for i in range(0, len(data_to_insert), batch_size):
            batch = data_to_insert[i:i + batch_size]
            cursor.executemany(f"""
                INSERT INTO {table_name}
                (order_id, customer_id, product, quantity, price, order_date, region, total_amount)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, batch)
            print(f"Inserted batch {i//batch_size + 1}: {len(batch)} rows.")
            conn.commit() # Commit each batch
            
        print(f"Successfully inserted {len(data_to_insert)} rows.")
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        conn.rollback()
        raise

    conn.commit()
    cursor.close()
    conn.close()
