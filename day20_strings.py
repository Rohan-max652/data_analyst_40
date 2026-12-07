# ============================
# Day 20 — String Cleaning in Pandas
# ============================

import pandas as pd

# 1. Create a messy dataset
data = [
    {"Name": "  rohan ", "City": " delhi"},
    {"Name": "PRIYA", "City": "MUMBAI "},
    {"Name": "amit kumar", "City": "bangalore "}
]

df = pd.DataFrame(data)

print("--- Messy Data ---")
print(df)

# 2. Clean the 'Name' column 
# .str tells Pandas to apply the string method to every row
# .strip() removes spaces, .title() capitalizes the first letter
df["Name"] = df["Name"].str.strip().str.title()

# 3. Clean the 'City' column and make it all UPPERCASE
df["City"] = df["City"].str.strip().str.upper()

print("\n--- Clean Data ---")
print(df)