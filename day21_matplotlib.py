# ============================
# Day 21 — Introduction to Matplotlib
# ============================

import pandas as pd
import matplotlib.pyplot as plt

# 1. Create a simple dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [50000, 65000, 45000, 80000, 95000]
}

df = pd.DataFrame(data)

# ==========================================
# CHART 1: Line Chart (Showing a trend over time)
# ==========================================
plt.figure(figsize=(8, 5)) # Set the size of the chart
plt.plot(df["Month"], df["Sales"], marker="o", color="blue", linestyle="-")

# Add labels and a title
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")

# Show the chart
plt.show()

# ==========================================
# CHART 2: Bar Chart (Comparing categories)
# ==========================================
plt.figure(figsize=(8, 5))
# Notice we changed 'plot' to 'bar'
plt.bar(df["Month"], df["Sales"], color="green")

plt.title("Sales by Month (Bar Chart)")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")

# Show the chart
plt.show()