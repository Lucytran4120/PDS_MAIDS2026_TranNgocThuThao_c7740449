import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# Section A - Conceptual + Code
# Q1. Correlation Syntax
# df.corr(numeric_only=True)
#
# - What numeric_only=True does: Only uses number columns and skips text columns.
# - Why is it necessary: Correlation only works on numbers; text columns cause an error.

# Q2. Correlation Strength (Applied)
# - Which pair has the strongest relationship?
#   Ans: X1 and X2 (0.92 is bigger than 0.91 and 0.15).
# - Does negative correlation mean weak relationship?
#   Ans: No, minus only shows direction; -0.91 is still very strong.
# - In a predictive model, would you keep both X1 and X2? Why?
#   Ans: No, because they are too similar (r = 0.92) and give the same information.


# Section B - Outlier Investigation
salary = pd.DataFrame({
    "Salary": [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})

print(salary["Salary"].mean())
print(salary["Salary"].median())
print(salary["Salary"].std())
print(salary["Salary"].skew())

salary.loc[len(salary)] = 250000

print(salary["Salary"].mean())
print(salary["Salary"].median())
print(salary["Salary"].std())
print(salary["Salary"].skew())

# Explanation:
# 1. Which measure changed most? Standard deviation and mean changed the most.
# 2. Which is most robust? Median barely changed (30000 to 30250).
# 3. Why is skewness sensitive? One very big number pulls the tail far to the right.


# Section C - Normal Distribution Application
np.random.seed(42)
scores = np.random.normal(loc=65, scale=8, size=1000)

plt.hist(scores, bins=30, edgecolor="black")
plt.title("Simulated Exam Scores (mean=65, std=8)")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

pct_above_80 = (scores > 80).mean() * 100
pct_below_50 = (scores < 50).mean() * 100
print(pct_above_80)
print(pct_below_50)

# Explain:
# - Changing sigma to 15: Makes the scores more spread out, with more very high and very low scores.
# - Changing mean to 75: Moves all scores higher, so more students score above 80 and fewer below 50.


# Section D - Mini Analyst Report
# - Central tendency: Median is better than mean when salaries have extreme values.
# - Dispersion: Standard deviation shows how spread out the numbers are.
# - Skewness: Positive skew means a few very high numbers pull the tail right.
# - Correlation: Size shows strength; if two inputs are too similar, drop one.
# - Normal distribution: Mean sets the center and std sets how wide the curve is.
# - Outlier: One extreme value can change mean, std, and skew, so check it first.
