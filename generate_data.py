import pandas as pd
from faker import Faker
import random
import os

fake = Faker()

def generate_sales_data(num_rows=1000000, output_file="data/raw/sales_large.csv"):
    print(f"Generating {num_rows} rows of sample data...")
    
    data = []
    products = ['Widget', 'Gadget', 'Thingamajig', 'Doohickey', 'Gizmo']
    
    # Pre-generate some customers to simulate repeat business
    customers = [fake.name() for _ in range(1000)]
    
    for i in range(num_rows):
        if i % 100000 == 0:
            print(f"Generated {i} rows...")
            
        data.append({
            'order_id': i + 1,
            'customer_name': random.choice(customers),
            'product': random.choice(products),
            'quantity': random.randint(1, 10),
            'price': round(random.uniform(5.0, 100.0), 2),
            'order_date': fake.date_between(start_date='-1y', end_date='today'),
            'region': fake.state() # Adding region early to test schema evolution if needed, or just let transform handle it
        })
        
    df = pd.DataFrame(data)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    df.to_csv(output_file, index=False)
    print(f"Data generation complete. Saved to {output_file}")

if __name__ == "__main__":
    generate_sales_data()
