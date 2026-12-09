# ============================
# Day 22 — Seaborn (Beautiful Charts)
# ============================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Create a dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [50000, 65000, 45000, 80000, 95000, 110000],
    "Profit": [10000, 15000, 8000, 25000, 30000, 40000],
    "City": ["Delhi", "Mumbai", "Delhi", "Mumbai", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

# ==========================================
# CHART 1: Seaborn Bar Plot
# ==========================================
plt.figure(figsize=(8, 5))
# Seaborn uses 'sns.barplot'. Note how we use x and y.
sns.barplot(data=df, x="Month", y="Sales", palette="viridis")

plt.title("Monthly Sales (Seaborn Bar Plot)")
plt.show()

# ==========================================
# CHART 2: Seaborn Scatter Plot
# (Great for seeing the relationship between two numbers)
# ==========================================
plt.figure(figsize=(8, 5))
# Do higher sales mean higher profit? Let's find out!
sns.scatterplot(data=df, x="Sales", y="Profit", hue="City", s=100)

plt.title("Sales vs Profit (Scatter Plot)")
plt.show()

# ==========================================
# CHART 3: Seaborn Line Plot
# (Trends over time with multiple categories)
# ==========================================
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Month", y="Sales", hue="City", marker="o")

plt.title("Sales Trend by City")
plt.show()