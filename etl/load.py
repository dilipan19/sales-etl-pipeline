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

    for _, row in df.iterrows():
        cursor.execute(f"""
            INSERT INTO {table_name}
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()
