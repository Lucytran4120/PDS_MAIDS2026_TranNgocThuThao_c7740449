import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


# Line plot with title and labels
x = np.array([80, 85, 90, 95, 100, 105])
y = np.array([240, 250, 260, 270, 280, 290])
plt.plot(x, y, marker="o")
plt.title("Sports Watch Data")
plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")
plt.show()


# Subplot
plt.subplot(1, 2, 1)
plt.plot([0, 1, 2, 3], [3, 8, 1, 10])
plt.subplot(1, 2, 2)
plt.plot([0, 1, 2, 3], [10, 20, 30, 40])
plt.show()


# Scatter plot
x = np.array([5, 7, 8, 7, 2, 17, 2, 9])
y = np.array([99, 86, 87, 88, 111, 86, 103, 87])
plt.scatter(x, y)
plt.show()


# Bar chart
plt.bar(["A", "B", "C", "D"], [3, 8, 1, 10], color="red")
plt.show()


# Histogram
plt.hist(np.random.normal(170, 10, 250))
plt.show()


# Pie chart
plt.pie([35, 25, 25, 15], labels=["Apples", "Bananas", "Cherries", "Dates"])
plt.show()


# Seaborn plots
iris = sns.load_dataset("iris")

sns.barplot(x="species", y="sepal_length", data=iris)
plt.show()

sns.boxplot(x="species", y="sepal_width", data=iris)
plt.show()

sns.pairplot(data=iris, hue="species")
plt.show()

tips = sns.load_dataset("tips")
sns.heatmap(tips.corr(numeric_only=True))
plt.show()
