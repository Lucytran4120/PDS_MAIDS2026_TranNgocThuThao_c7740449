import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


# Warm-up challenge: Fix the code
d = {
    "Name": ["Tom", "James", "Ricky", "Vin", "Steve"],
    "Age": [25, 26, 25, 23, 30],
    "Rating": [4.23, 3.24, 3.98, 2.56, 3.20],
}
df = pd.DataFrame(d)
print(df[["Age", "Rating"]].mean())


# Calculating Mean, Median, Mode, Standard Deviation, and Skewness
d = {
    "Name": pd.Series([
        "Tom", "James", "Ricky", "Vin", "Steve", "Smith",
        "Jack", "Lee", "Chanchal", "Gasper", "Naviya", "Andres",
    ]),
    "Age": pd.Series([25, 26, 25, 23, 30, 25, 23, 34, 40, 30, 25, 46]),
    "Rating": pd.Series([
        4.23, 3.24, 3.98, 2.56, 3.20, 4.6,
        3.8, 3.78, 2.98, 4.80, 4.10, 3.65,
    ]),
}
df = pd.DataFrame(d)

print(df.mean(numeric_only=True))
print(df.median(numeric_only=True))
print(df.mode())
print(df.std(numeric_only=True))
print(df.skew(numeric_only=True))

# Q1: Mean, median or Mode, which measure is best for "typical" age and why?
# Ans: Median is best because Age is right-skewed (skewness > 1), so the mean
# is pulled up by older ages while the median reflects the middle value.


# Impact of Outliers on Mean, Median, and Skewness
np.random.seed(42)
symmetric_data = np.random.normal(loc=30, scale=5, size=20).round(1)
symmetric_data = symmetric_data[symmetric_data > 0]
df_symmetric = pd.DataFrame({"Value": symmetric_data})

print(df_symmetric["Value"].mean())
print(df_symmetric["Value"].median())
print(df_symmetric["Value"].skew())

# High outlier
df_high_outlier = df_symmetric.copy()
df_high_outlier.loc[len(df_high_outlier)] = 100
print(df_high_outlier["Value"].mean())
print(df_high_outlier["Value"].median())
print(df_high_outlier["Value"].skew())

# Low outlier
df_low_outlier = df_symmetric.copy()
df_low_outlier.loc[len(df_low_outlier)] = 5
print(df_low_outlier["Value"].mean())
print(df_low_outlier["Value"].median())
print(df_low_outlier["Value"].skew())

# Q2: Describe how each measure changed and explain why skewness is
# particularly sensitive to outliers?
# Ans: The mean shifted toward the outlier, the median barely changed, and
# skewness jumped strongly positive/negative. Skewness is sensitive because it
# uses cubed deviations from the mean, which magnify extreme values.


# Python - Normal Distribution
def plot_normal_distribution(mu, sigma, num_samples=1000, bins=30, color="skyblue"):
    """Plot histogram and theoretical PDF for a normal distribution."""
    s = np.random.normal(mu, sigma, num_samples)
    count, bin_edges, _ = plt.hist(s, bins=bins, density=True, color=color, alpha=0.6)
    x = np.linspace(min(bin_edges), max(bin_edges), 100)
    pdf = 1 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-((x - mu) ** 2) / (2 * sigma ** 2))
    plt.plot(x, pdf, linewidth=2, color="red")
    plt.title(f"Normal Distribution: mu={mu}, sigma={sigma}")
    plt.xlabel("Value")
    plt.ylabel("Density")


plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plot_normal_distribution(mu=0, sigma=1, color="lightgreen")
plt.subplot(1, 3, 2)
plot_normal_distribution(mu=5, sigma=0.5, color="salmon")
plt.subplot(1, 3, 3)
plot_normal_distribution(mu=-2, sigma=2, color="lightblue")
plt.tight_layout()
plt.show()

# Analysis and Discussion:
# - Changing mu shifts the center of the distribution left or right on the x-axis.
# - Changing sigma controls the spread: larger sigma makes it wider and flatter.


# Python - Correlation
iris = sns.load_dataset("iris")
sns.pairplot(iris, kind="scatter")
plt.show()

# Question: Which two features have the strongest positive correlation overall?
# Which have the weakest?
# Ans: Strongest positive: petal_length and petal_width (0.96).
# Weakest: sepal_length and sepal_width (-0.12).

correlation_matrix = iris.corr(numeric_only=True)
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Overall Feature Correlation in Iris Dataset")
plt.show()
