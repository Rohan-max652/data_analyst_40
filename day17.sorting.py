# ============================
# Day 17 — Sorting and Top N
# ============================

import pandas as pd

# 1. Create the dataset
data = [
    {"Name": "Rohan", "Sales": 50000},
    {"Name": "Priya", "Sales": 85000},
    {"Name": "Amit", "Sales": 35000},
    {"Name": "Neha", "Sales": 95000},
    {"Name": "Karan", "Sales": 45000}
]

df = pd.DataFrame(data)

print("--- Original Data ---")
print(df)

# 2. Sort from highest to lowest (ascending=False)
print("\n--- Highest to Lowest Sales ---")
top_sales = df.sort_values(by="Sales", ascending=False)
print(top_sales)

# 3. Sort from lowest to highest (ascending=True is the default)
print("\n--- Lowest to Highest Sales ---")
low_sales = df.sort_values(by="Sales", ascending=True)
print(low_sales)

# 4. Get ONLY the Top 3 Performers (Chaining)
print("\n--- Top 3 Performers ---")
top_3 = df.sort_values(by="Sales", ascending=False).head(3)
print(top_3)

# 5. Sort by Text (Alphabetically)
print("\n--- Names in Alphabetical Order ---")
alpha_names = df.sort_values(by="Name", ascending=True)
print(alpha_names)