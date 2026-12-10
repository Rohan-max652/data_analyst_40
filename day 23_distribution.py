# ============================
# Day 23 — Distribution Plots (Histograms & Boxplots)
# ============================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Create a dataset with 100 random sales numbers
np.random.seed(42) # Just so you get the same random numbers every time
sales_data = np.random.normal(loc=50000, scale=15000, size=100) 
# (Mean is 50,000, standard deviation is 15,000)

df = pd.DataFrame({"Sales": sales_data})

# We will also add one obvious outlier (a massive sale) to see how the charts handle it
df.loc[100] = [250000] 

# ==========================================
# CHART 1: Histogram (How many sales in each range?)
# ==========================================
plt.figure(figsize=(8, 5))
# 'kde=True' adds the smooth curve line over the bars
sns.histplot(data=df, x="Sales", bins=20, kde=True, color="purple")

plt.title("Distribution of Sales (Histogram)")
plt.show()

# ==========================================
# CHART 2: Boxplot (Finding Outliers)
# ==========================================
plt.figure(figsize=(8, 5))
# Boxplots are the best way to spot outliers. 
# The box shows the middle 50% of data. The dots show the outliers.
sns.boxplot(data=df, x="Sales", color="skyblue")

plt.title("Boxplot of Sales (Spotting Outliers)")
plt.show()