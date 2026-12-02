# ============================
# Day 15 — Merging Data (Joins)
# ============================

import pandas as pd

# 1. Create Table 1 (Customers)
customers = pd.DataFrame({
    "CustomerID": [1, 2, 3, 4],
    "Name": ["Rohan", "Priya", "Amit", "Neha"],
    "City": ["Delhi", "Mumbai", "Bangalore", "Mumbai"]
})

# 2. Create Table 2 (Orders)
orders = pd.DataFrame({
    "OrderID": [101, 102, 103, 104],
    "CustomerID": [1, 2, 1, 5], # Customer 5 doesn't exist in Customers table!
    "Amount": [5000, 8000, 3000, 4500]
})

print("--- Customers Table ---")
print(customers)

print("\n--- Orders Table ---")
print(orders)

# 3. Inner Merge (Only keeps matching IDs in both tables)
print("\n--- Inner Merge (Default) ---")
# Note: Customer 5 is dropped because they aren't in the Customers table
merged_inner = pd.merge(customers, orders, on="CustomerID")
print(merged_inner)

# 4. Left Merge (Keeps all customers, even if they made no orders)
print("\n--- Left Merge ---")
# Note: Customer 3 (Amit) and 4 (Neha) will have NaN for OrderID and Amount
merged_left = pd.merge(customers, orders, on="CustomerID", how="left")
print(merged_left)

# 5. Outer Merge (Keeps everything from both tables)
print("\n--- Outer Merge ---")
# Note: Customer 5 is added with NaN for Name and City
merged_outer = pd.merge(customers, orders, on="CustomerID", how="outer")
print(merged_outer)