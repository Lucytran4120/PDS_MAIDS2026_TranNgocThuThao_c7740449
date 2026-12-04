import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")
print(df.head())


# Task 1: Dataset Understanding
print(df.shape)
print(df.columns)
print(df.head())
# Target variable: survived


# Task 2: Data Quality & Missing Values
print(df.isna().sum())
# Columns with missing values: age, embarked, deck, embark_town
df["age"] = df["age"].fillna(df["age"].median())


# Task 3: Survival Rates by Category
print(df.groupby("sex")["survived"].mean())
print(df.groupby("class", observed=False)["survived"].mean())
print(df.groupby("embark_town")["survived"].mean())


# Task 4: Filtering & Queries
female_first = df[(df["sex"] == "female") & (df["class"] == "First")]
print(len(female_first))

children = df[df["age"] < 16]
print(children["survived"].mean())

male_third = df[(df["sex"] == "male") & (df["class"] == "Third")]
print(male_third["survived"].mean())


# Task 5: Derived Column: Child vs Adult
df["age_group"] = df["age"].apply(lambda age: "child" if age < 16 else "adult")
print(df.groupby("age_group")["survived"].mean())


# Task 6: Advanced Group Insight
summary = (
    df.groupby(["class", "sex"], observed=False)["survived"]
    .agg(passenger_count="count", survival_rate="mean")
    .sort_values("survival_rate", ascending=False)
)
print(summary)


# Task 7: Final Reporting Output
report = summary.reset_index()[["sex", "class", "passenger_count", "survival_rate"]]
report = report.sort_values("survival_rate", ascending=False)
print(report)
