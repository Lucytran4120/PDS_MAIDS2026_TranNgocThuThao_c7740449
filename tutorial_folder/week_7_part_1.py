import numpy as np
import pandas as pd


# Creating DataFrame
product_df = pd.DataFrame({
    "product": ["e-book", "plants", "Pencil"],
    "unit_sold": [2000, 5000, 3000],
})
print(product_df)


# Info About the Data
df = pd.read_csv("data/data.csv")
print(df.head(10))
print(df.info())
print(df.isna().sum())
print(df.duplicated())


# Remove Rows with empty cells
new_df = df.dropna()
print(new_df.to_string())


# Replace Empty Values
df_filled = df.fillna(130)
print(df_filled.to_string())


# Replace Using Mean, Median, or Mode
df["Calories"] = df["Calories"].fillna(df["Calories"].mean())
df["Calories"] = df["Calories"].fillna(df["Calories"].median())
df["Calories"] = df["Calories"].fillna(df["Calories"].mode()[0])


# Data of Wrong Format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df.dropna(subset=["Date"], inplace=True)


# Replacing Wrong Data
df.loc[7, "Duration"] = 45
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120


# Removing Duplicates
print(df.duplicated())
df.drop_duplicates(inplace=True)
