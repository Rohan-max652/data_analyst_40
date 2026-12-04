# ============================
# Day 13 — GroupBy (Aggregations)
# ============================

import pandas as pd

# 1. Create the dataset
data = [
    {"Name": "Rohan", "City": "Delhi", "Sales": 50000},
    {"Name": "Priya", "City": "Mumbai", "Sales": 65000},
    {"Name": "Amit", "City": "Delhi", "Sales": 45000},
    {"Name": "Neha", "City": "Mumbai", "Sales": 80000},
    {"Name": "Karan", "City": "Delhi", "Sales": 60000}
]

df = pd.DataFrame(data)

print("--- Full Table ---")
print(df)

# 2. Total Sales by City
print("\n--- Total Sales by City (Sum) ---")
total_sales = df.groupby("City")["Sales"].sum()
print(total_sales)

# 3. Average Sales by City
print("\n--- Average Sales by City (Mean) ---")
avg_sales = df.groupby("City")["Sales"].mean()
print(avg_sales)

# 4. Number of sales by City (Count)
print("\n--- Number of Sales by City (Count) ---")
count_sales = df.groupby("City")["Sales"].count()
print(count_sales)
