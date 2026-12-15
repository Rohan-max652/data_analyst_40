# ============================
# Day 26 — Descriptive Statistics & Sampling
# ============================

import pandas as pd
import numpy as np

# 1. Create a realistic dataset of employee salaries
# np.random generates random numbers for practice
np.random.seed(42) # Ensures we get the same random numbers every time

data = {
    "Salary": np.random.normal(loc=50000, scale=15000, size=200), # 200 employees
    "Age": np.random.randint(22, 60, size=200)
}

df = pd.DataFrame(data)

print("--- First 5 Rows ---")
print(df.head())

# ==========================================
# 2. DESCRIPTIVE STATISTICS (Summarize the data)
# ==========================================
# .describe() gives you all the key stats in ONE command:
# count, mean, std (standard deviation), min, 25%, 50% (median), 75%, max

print("\n--- Descriptive Statistics (.describe) ---")
print(df.describe())

# ==========================================
# 3. KEY METRICS EXPLAINED
# ==========================================
print("\n--- Specific Metrics ---")

# Mean (Average)
print("Mean Salary:", df["Salary"].mean())

# Median (Middle value - better than mean if there are outliers)
print("Median Salary:", df["Salary"].median())

# Standard Deviation (How spread out the data is)
# High std = salaries vary a lot. Low std = everyone earns similar.
print("Std Dev Salary:", df["Salary"].std())

# Percentiles (25th, 50th, 75th)
print("25th Percentile:", df["Salary"].quantile(0.25))
print("75th Percentile:", df["Salary"].quantile(0.75))

# ==========================================
# 4. SAMPLING (Working with a subset when data is huge)
# ==========================================
print("\n--- Random Sample of 5 Employees ---")
# .sample(5) grabs 5 random rows. 
# Use this when you have 10 million rows and want to test your code quickly.
sample = df.sample(5, random_state=42)
print(sample)