# ============================
# Day 16 — Pivot Tables
# ============================

import pandas as pd

# 1. Create the dataset
data = [
    {"Name": "Rohan", "City": "Delhi", "Product": "Laptop", "Sales": 50000},
    {"Name": "Rohan", "City": "Delhi", "Product": "Phone", "Sales": 20000},
    {"Name": "Priya", "City": "Mumbai", "Product": "Laptop", "Sales": 65000},
    {"Name": "Amit", "City": "Delhi", "Product": "Laptop", "Sales": 45000},
    {"Name": "Amit", "City": "Delhi", "Product": "Phone", "Sales": 15000}
]

df = pd.DataFrame(data)

print("--- Raw Data ---")
print(df)

# 2. Create a Pivot Table
# Rows (index) = City, Columns = Product, Values = Sales (Sum)
print("\n--- Pivot Table: City vs Product (Total Sales) ---")
pivot = df.pivot_table(values="Sales", index="City", columns="Product", aggfunc="sum")
print(pivot)

# 3. Swap the Index and Columns (Different perspective)
print("\n--- Pivot Table: Product vs City (Total Sales) ---")
pivot_swapped = df.pivot_table(values="Sales", index="Product", columns="City", aggfunc="sum")
print(pivot_swapped)

# 4. Pivot Table using a different aggregation (Mean instead of Sum)
print("\n--- Pivot Table: Average Sales by City and Product ---")
pivot_mean = df.pivot_table(values="Sales", index="City", columns="Product", aggfunc="mean")
print(pivot_mean)day