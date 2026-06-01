import pandas as pd
import random
from datetime import datetime, timedelta

def generate_ecommerce_data(num_records=5000):
    # Setup data categories
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Toys']
    regions = ['North', 'South', 'East', 'West', 'Central']
    
    # Generate realistic price ranges per category
    price_ranges = {
        'Electronics': (50, 1500),
        'Clothing': (15, 120),
        'Home & Garden': (20, 500),
        'Sports': (10, 300),
        'Books': (5, 50),
        'Toys': (10, 100)
    }

    print(f"Generating {num_records} mock E-Commerce transactions...")
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        # Generate random date over the last year
        random_days = random.randint(0, 365)
        order_date = start_date + timedelta(days=random_days)
        
        category = random.choice(categories)
        min_price, max_price = price_ranges[category]
        
        # Add a slight seasonal trend (more sales in Q4)
        if order_date.month in [10, 11, 12]:
            if random.random() < 0.3: # 30% chance to duplicate an order date to simulate volume spike
                data.append({
                    'OrderID': f"ORD-{random.randint(100000, 999999)}",
                    'OrderDate': order_date.strftime('%Y-%m-%d'),
                    'Category': category,
                    'Region': random.choice(regions),
                    'Quantity': random.randint(1, 5),
                    'UnitPrice': round(random.uniform(min_price, max_price), 2)
                })
        
        data.append({
            'OrderID': f"ORD-{random.randint(100000, 999999)}",
            'OrderDate': order_date.strftime('%Y-%m-%d'),
            'Category': category,
            'Region': random.choice(regions),
            'Quantity': random.randint(1, 5),
            'UnitPrice': round(random.uniform(min_price, max_price), 2)
        })
    
    # Convert to DataFrame
    df = pd.DataFrame(data)
    
    # Calculate total price
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    
    # Introduce some "dirty" data to show data cleaning skills (5% missing values in Region)
    mask = random.sample(range(len(df)), int(len(df) * 0.05))
    df.loc[mask, 'Region'] = None
    
    # Save to CSV
    filename = 'sample_sales.csv'
    df.to_csv(filename, index=False)
    print(f"Successfully generated data and saved to {filename}")

if __name__ == "__main__":
    generate_ecommerce_data(5000)
