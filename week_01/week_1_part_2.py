# Task 1: Setup
import pandas as pd
import seaborn as sns


# Task 2: Loading Built-in Datasets
iris = sns.load_dataset("iris")
print(iris.head())

# Diagnostic Questions:
# - What does one row represent in this dataset?
# Ans: One individual iris flower observation.
# - What does one column represent?
# Ans: A measured feature of the flower (sepal/petal length and width) or its species.
# - How many rows and columns does the dataset have?
# Ans: 150 rows and 5 columns.


# Task 3: Understanding Dataset Structure
print(iris.shape)
print(iris.columns)
print(iris.dtypes)
iris.info()

# Ans: The dataset has 150 rows and 5 columns: 4 numeric (float64) measurement
# columns and 1 categorical/object column (species), with no missing values.


# Task 4: Data Selection and Indexing
print(iris.iloc[0])
print(iris.iloc[10:20])
print(iris[["sepal_length", "petal_length"]])


# Task 5: Conditional Filtering
setosa = iris[iris["species"] == "setosa"]
print("Setosa count:", len(setosa))

sepal_gt_5 = iris[iris["sepal_length"] > 5]
print("Sepal length > 5 count:", len(sepal_gt_5))

combined = iris[(iris["species"] == "setosa") & (iris["sepal_length"] > 5)]
print("Setosa and sepal length > 5 count:", len(combined))


# Task 6: Missing Data Awareness
print(iris.isna().sum())

# Ans: Real-world datasets often have missing values from recording errors or
# incomplete surveys, which can skew statistics or break models if not handled.


# Reflection & Diagnostic Check
# - Why is it important to understand data before modelling?
# Ans: To catch data types, missing values, and distributions early so the
# model is built on valid assumptions.
#
# - What is the difference between selecting rows and filtering rows?
# Ans: Selecting rows picks them by position/index (e.g., iloc[10:20]), whereas
# filtering rows picks them based on a condition (e.g., sepal_length > 5).
#
# - What questions would you ask about a dataset before analysis?
# Ans: What does each row/column mean, what are the data types, are there
# missing values or outliers, and how was the data collected?
