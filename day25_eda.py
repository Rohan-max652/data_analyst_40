# ============================
# Day 25 — Outliers & Correlation
# ============================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Create a dataset
# We are making Marketing Spend go up, and Sales go up (Positive Correlation)
# But we will add one massive outlier (a day where we spent a lot but got nothing)
data = {
    "Marketing_Spend": [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 50000],
    "Sales": [15000, 25000, 32000, 41000, 52000, 58000, 71000, 80000, 92000, 100000, 5000]
}

df = pd.DataFrame(data)

print("--- Marketing vs Sales Data ---")
print(df)

# ==========================================
# 2. CORRELATION (Finding Relationships)
# ==========================================
# Correlation tells us how strongly two numbers are linked.
# 1.0 = Perfectly linked (as one goes up, the other goes up).
# -1.0 = Perfectly opposite (as one goes up, the other goes down).
# 0.0 = No relationship at all.

print("\n--- Correlation Matrix ---")
correlation = df.corr()
print(correlation)

# Let's visualize the correlation using a Heatmap (Colors make it easy to see)
plt.figure(figsize=(6, 4))
sns.heatmap(correlation, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Heatmap (Marketing vs Sales)")
plt.show()

# ==========================================
# 3. OUTLIERS (Finding the weird data)
# ==========================================
# Let's use the IQR (Interquartile Range) method to find outliers.
# This is the exact math behind the Boxplot we did yesterday.

Q1 = df["Sales"].quantile(0.25)  # 25th percentile
Q3 = df["Sales"].quantile(0.75)  # 75th percentile
IQR = Q3 - Q1                    # The middle 50% spread

# Anything below (Q1 - 1.5 * IQR) or above (Q3 + 1.5 * IQR) is an outlier
lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

print(f"\n--- Outlier Detection ---")
print(f"Any sales below {lower_bound} or above {upper_bound} are outliers.")

# Filter the dataframe to show ONLY the outliers
outliers = df[(df["Sales"] < lower_bound) | (df["Sales"] > upper_bound)]
print("\n--- The Outliers ---")
print(outliers)

# Visualize the Outliers using a Scatterplot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Marketing_Spend", y="Sales", color="red", s=100)
plt.title("Scatterplot: Spot the Outlier!")
plt.show()