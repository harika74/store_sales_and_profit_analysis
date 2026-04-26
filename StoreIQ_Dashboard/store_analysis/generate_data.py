import pandas as pd
import numpy as np
import os

np.random.seed(42)

categories = {
    'Technology': ['Phones', 'Computers', 'Accessories', 'Copiers'],
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
    'Office Supplies': ['Binders', 'Paper', 'Storage', 'Art', 'Labels', 'Fasteners', 'Envelopes', 'Supplies']
}

regions = ['West', 'East', 'Central', 'South']
states = {
    'West': ['California', 'Washington', 'Oregon', 'Nevada', 'Arizona'],
    'East': ['New York', 'Pennsylvania', 'New Jersey', 'Virginia', 'North Carolina'],
    'Central': ['Texas', 'Illinois', 'Ohio', 'Michigan', 'Wisconsin'],
    'South': ['Florida', 'Georgia', 'Alabama', 'Tennessee', 'Louisiana']
}
segments = ['Consumer', 'Corporate', 'Home Office']
ship_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']

products = []
for cat, subs in categories.items():
    for sub in subs:
        for i in range(5):
            products.append({
                'Category': cat,
                'Sub-Category': sub,
                'Product Name': f'{sub} Product {i+1}'
            })

n = 9994
records = []
start_date = pd.Timestamp('2020-01-01')
end_date = pd.Timestamp('2023-12-31')

for i in range(n):
    region = np.random.choice(regions)
    state = np.random.choice(states[region])
    segment = np.random.choice(segments)
    product = products[np.random.randint(len(products))]
    cat = product['Category']
    
    order_date = start_date + pd.Timedelta(days=np.random.randint((end_date - start_date).days))
    ship_date = order_date + pd.Timedelta(days=np.random.randint(1, 8))
    
    base_prices = {'Technology': 300, 'Furniture': 200, 'Office Supplies': 50}
    base_price = base_prices[cat]
    sales = round(np.random.lognormal(np.log(base_price), 0.7), 2)
    quantity = np.random.randint(1, 10)
    discount = np.random.choice([0, 0.1, 0.2, 0.3, 0.4, 0.5], p=[0.5, 0.2, 0.15, 0.08, 0.05, 0.02])
    
    profit_margins = {'Technology': 0.18, 'Furniture': 0.08, 'Office Supplies': 0.25}
    margin = profit_margins[cat]
    profit = round(sales * quantity * margin * (1 - discount * 1.5), 2)
    
    records.append({
        'Row ID': i + 1,
        'Order ID': f'CA-{order_date.year}-{np.random.randint(100000, 999999)}',
        'Order Date': order_date.strftime('%Y-%m-%d'),
        'Ship Date': ship_date.strftime('%Y-%m-%d'),
        'Ship Mode': np.random.choice(ship_modes),
        'Customer ID': f'CG-{np.random.randint(10000, 99999)}',
        'Customer Name': f'Customer {np.random.randint(1, 800)}',
        'Segment': segment,
        'Country': 'United States',
        'City': state + ' City',
        'State': state,
        'Postal Code': np.random.randint(10000, 99999),
        'Region': region,
        'Product ID': f'{cat[:3].upper()}-{np.random.randint(100, 999)}',
        'Category': cat,
        'Sub-Category': product['Sub-Category'],
        'Product Name': product['Product Name'],
        'Sales': sales,
        'Quantity': quantity,
        'Discount': discount,
        'Profit': profit
    })

df = pd.DataFrame(records)
os.makedirs('data', exist_ok=True)
df.to_csv('data/superstore.csv', index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head())
