import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Define parameters
start_date = datetime(2024, 1, 1)
regions = ['North', 'South', 'East', 'West', 'Central']
products = ['ProductA', 'ProductB', 'ProductC', 'ProductD', 'ProductE']
num_rows = 100

# Generate data
dates = [start_date + timedelta(days=int(x)) for x in np.random.randint(0, 365, num_rows)]
regions_list = np.random.choice(regions, num_rows)
products_list = np.random.choice(products, num_rows)
units_sold = np.random.randint(10, 500, num_rows)
revenue = units_sold * np.random.uniform(50, 200, num_rows)

# Create DataFrame
df = pd.DataFrame({
    'date': dates,
    'region': regions_list,
    'product': products_list,
    'revenue': revenue.round(2),
    'units_sold': units_sold
})

# Sort by date
df = df.sort_values('date').reset_index(drop=True)

# Save to CSV
df.to_csv('sample_sales.csv', index=False)

print(f"Sample sales dataset created successfully!")
print(f"Total rows: {len(df)}")
print(f"\nFirst 5 rows:")
print(df.head())
print(f"\nDataset summary:")
print(df.describe())
