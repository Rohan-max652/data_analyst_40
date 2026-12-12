# ============================
# Day 24 — Mini Project: Visualizing Real Data
# ============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create a realistic dataset (Simulating 100 rows of company sales)
data = {
    "Region": ["North", "South", "East", "West"] * 25,
    "Product": ["Laptop", "Phone", "Tablet", "Monitor"] * 25,
    "Sales": [55000, 25000, 15000, 12000, 65000, 30000, 18000, 14000, 
              45000, 22000, 11000, 10000, 80000, 40000, 25000, 20000] * 6 + [50000, 30000, 10000, 10000]
}

df = pd.DataFrame(data)

# 2. Group the data by Region to find total sales
print("--- Total Sales by Region ---")
region_sales = df.groupby("Region")["Sales"].sum().reset_index()
print(region_sales)

# 3. Create a Bar Chart for Region Sales
plt.figure(figsize=(8, 5))
sns.barplot(data=region_sales, x="Region", y="Sales", palette="magma")
plt.title("Total Sales by Region")
plt.ylabel("Total Sales (₹)")
plt.show()

# 4. Group by Product AND Region to see the breakdown
print("\n--- Sales by Region and Product ---")
region_product_sales = df.groupby(["Region", "Product"])["Sales"].sum().reset_index()
print(region_product_sales.head())

# 5. Create a Grouped Bar Chart
plt.figure(figsize=(10, 6))
# Notice hue="Product" - this creates a separate bar for each product inside each region!
sns.barplot(data=region_product_sales, x="Region", y="Sales", hue="Product", palette="Set2")
plt.title("Product Sales Breakdown by Region")
plt.show()