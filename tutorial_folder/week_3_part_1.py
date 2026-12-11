import pandas as pd
import seaborn as sns

df = sns.load_dataset("tips")
print(df.head())


# Task 1: First Look at the Dataset
print(df.shape)
print(df.columns)
print(df.dtypes)
df.info()

# Diagnostic Questions:
# 1) How many rows and columns are in the dataset?
# Ans: 244 rows and 7 columns.
# 2) Which columns are numeric?
# Ans: total_bill, tip, and size.
# 3) Which columns are categorical?
# Ans: sex, smoker, day, and time.


# Task 2: Selection & Indexing
print(df[["total_bill", "tip", "day", "time"]].head())
print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ["total_bill", "tip"]])

# Mini-task
print(df.tail())
print(df.loc[20:30, ["total_bill", "size"]])


# Task 4: Filtering & Querying
print(df[df["day"] == "Sun"])
print(df[(df["day"] == "Sun") & (df["total_bill"] > 20)])
print(df.query("day == 'Sun' and total_bill > 20"))

# Mini-task
dinner_gt_25 = df[(df["time"] == "Dinner") & (df["total_bill"] > 25)]
print(dinner_gt_25)
print(len(dinner_gt_25))


# Part 5: Summary & Group Insights
print(df.describe())
print(df.groupby("day", observed=False)["tip"].mean())
print(df.groupby("sex", observed=False)[["total_bill", "tip"]].mean())

# Mini-Challenge
print(df.groupby("day", observed=False)["tip"].mean().idxmax())
print(df.groupby("time", observed=False)["total_bill"].mean().idxmax())


# Reflection and Discussion
# Question 1: What is the difference between selection and filtering?
# Ans: Selection picks specific rows or columns by label/index, whereas
# filtering extracts rows that satisfy a boolean condition.
#
# Question 2: Why might query() be useful?
# Ans: query() lets you write readable string conditions without repeating the
# DataFrame name and brackets.
#
# Question 3: What is one insight you discovered from groupby()?
# Ans: Dinner has a higher average total bill than Lunch, and Sunday has the
# highest average tip.
