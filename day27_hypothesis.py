# ============================
# Day 27 — Hypothesis Testing (A/B Testing)
# ============================

import pandas as pd
import numpy as np
from scipy import stats

# 1. Create A/B test data
# Group A: Old website (100 users)
# Group B: New website (100 users)

np.random.seed(42)

# Group A spends around ₹500 on average
group_a = np.random.normal(loc=500, scale=100, size=100)

# Group B spends around ₹550 on average (We hope the new design makes them spend more)
group_b = np.random.normal(loc=550, scale=100, size=100)

print("--- Group A (Old Website) ---")
print("Mean Spend:", group_a.mean())

print("\n--- Group B (New Website) ---")
print("Mean Spend:", group_b.mean())

# ==========================================
# 2. HYPOTHESIS TESTING (T-Test)
# ==========================================
# Null Hypothesis (H0): There is NO difference between Group A and Group B.
# Alternative Hypothesis (H1): There IS a difference.
#
# We run an independent t-test. It gives us two things:
# 1. t-statistic (how different the groups are)
# 2. p-value (the probability that this difference happened by pure luck)

t_stat, p_value = stats.ttest_ind(group_a, group_b)

print("\n--- T-Test Results ---")
print("T-Statistic:", t_stat)
print("P-Value:", p_value)

# ==========================================
# 3. THE GOLDEN RULE OF P-VALUE
# ==========================================
# If p-value < 0.05, we reject the Null Hypothesis.
# That means the difference is "statistically significant" (real, not luck).
# If p-value >= 0.05, the difference could just be random noise.

alpha = 0.05

if p_value < alpha:
    print("\nResult: Statistically Significant! The new website design works.")
else:
    print("\nResult: Not Significant. The difference could be just random luck.")