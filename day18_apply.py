# ============================
# Day 18 — Apply & Custom Functions
# ============================

import pandas as pd

# 1. Create the dataset
data = [
    {"Name": "Rohan", "Sales": 50000},
    {"Name": "Priya", "Sales": 85000},
    {"Name": "Amit", "Sales": 35000},
    {"Name": "Neha", "Sales": 95000}
]

df = pd.DataFrame(data)

# 2. Define the custom business logic
def customer_tier(amount):
    if amount > 80000:
        return "Diamond"
    elif amount > 50000:
        return "Gold"
    else:
        return "Silver"

# 3. Apply the function to create a new column
df["Tier"] = df["Sales"].apply(customer_tier)

print("--- Data with Custom Categories ---")
print(df)

# 4. Count how many people are in each tier
print("\n--- Tier Count ---")
print(df["Tier"].value_counts())