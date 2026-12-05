# ============================
# Day 19 — Datetime
# ============================

import pandas as pd

# 1. Create the dataset (Dates are currently just strings)
data = [
    {"OrderID": 101, "Date": "2023-10-15", "Sales": 5000},
    {"OrderID": 102, "Date": "2023-10-20", "Sales": 8000},
    {"OrderID": 103, "Date": "2023-11-05", "Sales": 3000},
    {"OrderID": 104, "Date": "2023-11-12", "Sales": 6000}
]

df = pd.DataFrame(data)

print("--- Raw Data ---")
print(df)

# 2. Convert the 'Date' column to actual Datetime format
df["Date"] = pd.to_datetime(df["Date"])

# 3. Extract Year, Month, and Day into new columns
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day

print("\n--- Data with Extracted Dates ---")
print(df)

# 4. Group by Month (Business logic: How much did we sell each month?)
print("\n--- Total Sales by Month ---")
monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)