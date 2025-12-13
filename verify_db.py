import mysql.connector
from config.db_config import DB_CONFIG

def verify():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute("SELECT DATABASE()")
        db_name = cursor.fetchone()[0]
        print(f"Connected to database: {db_name}")
        
        cursor.execute("SELECT count(*) FROM sales_data")
        count = cursor.fetchone()[0]
        print(f"Row count in 'sales_data': {count}")
        
        cursor.execute("SELECT * FROM sales_data LIMIT 5")
        rows = cursor.fetchall()
        print("First 5 rows:")
        for row in rows:
            print(row)
            
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify()
