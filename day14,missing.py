# ============================
# Day 14 — Handling Missing Data
# ============================

import pandas as pd
import numpy as np # We need numpy to create NaN (missing) values

# 1. Create the dataset with missing values
data = [
    {"Name": "Rohan", "Age": 24, "Sales": 50000},
    {"Name": "Priya", "Age": np.nan, "Sales": 65000}, # Age is missing
    {"Name": "Amit", "Age": 27, "Sales": np.nan},     # Sales is missing
    {"Name": "Neha", "Age": 25, "Sales": 80000}
]

df = pd.DataFrame(data)

print("--- Messy Data ---")
print(df)

# 2. Count missing values per column
print("\n--- Missing Values Count ---")
print(df.isnull().sum())

# 3. Total missing values in the whole dataset
print("\n--- Total Missing Values ---")
print(df.isnull().sum().sum())

# 4. FILL missing Ages with the average age
# (Because a person's age is a fact, we don't want to lose the whole row)
print("\n--- Filled Missing Ages ---")
df["Age"] = df["Age"].fillna(df["Age"].mean())
print(df)

# 5. DROP rows where Sales is missing
# (Because a missing sale means the transaction didn't happen)
print("\n--- Dropped Missing Sales ---")
df_clean = df.dropna(subset=["Sales"])
print(df_clean)