import warnings
warnings.filterwarnings("ignore", category=FutureWarning, module="sklearn")
import matplotlib.pyplot as plt
import pandas as pd
data = {
"Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
"Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}
df = pd.DataFrame(data)
print(df)

# x is Hours_studied, y is Exam_score. X is feature independence, and Y is dependended on x
#plotting visualy
plt.scatter(df["Hours_Studied"], df["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()
# not fully straight because data is variable ( can change abit)

#Prepare training data
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# dataset always be devided into 70-30 ratio or 80-20 ratio, where majority (higher side) is in trainging set

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print(predictions)

from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print("Mean Squared Error:", mse)
print("R² Score:", r2)

plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.show()

print("Predicted score for 7.5 hours:", model.predict([[7.5]]))

# Task 1 Answers:
# Feature (X): Hours_Studied (input variable used to predict).
# Target (y): Exam_Score (output variable being predicted).

# Task 2 Answer:
# Yes, the relationship is roughly linear: as Hours_Studied increases, Exam_Score increases steadily.

# Task 3 Answer:
# X is the feature (input), y is the target (output we want to predict).

# Task 4 Answer:
# We split into training and testing sets to train the model on one part and test how well it generalizes on unseen data.

# Task 7 Answer:
# MSE measures the average squared prediction error (lower is better).
# R^2 measures how well the model fits the data (closer to 1 is better).

# Challenge 1 - Multiple Linear Regression (Hours_Studied + Attendance)
data_multi = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [60, 65, 70, 72, 75, 80, 85, 88, 92, 95],
    "Exam_Score": [40, 42, 50, 55, 60, 65, 70, 75, 85, 90]
}
df_multi = pd.DataFrame(data_multi)
X_m = df_multi[["Hours_Studied", "Attendance"]]
y_m = df_multi["Exam_Score"]

X_m_train, X_m_test, y_m_train, y_m_test = train_test_split(
    X_m, y_m, test_size=0.2, random_state=42
)
model_multi = LinearRegression()
model_multi.fit(X_m_train, y_m_train)
pred_multi = model_multi.predict(X_m_test)
print("Multi-feature MSE:", mean_squared_error(y_m_test, pred_multi))
print("Multi-feature R2:", r2_score(y_m_test, pred_multi))

# Challenge 2 - Non-linear dataset
data_bad = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Exam_Score": [10, 40, 80, 95, 90, 70, 50, 30, 20, 15]
}
df_bad = pd.DataFrame(data_bad)
X_b = df_bad[["Hours_Studied"]]
y_b = df_bad["Exam_Score"]

X_b_train, X_b_test, y_b_train, y_b_test = train_test_split(
    X_b, y_b, test_size=0.2, random_state=42
)
model_bad = LinearRegression()
model_bad.fit(X_b_train, y_b_train)
pred_bad = model_bad.predict(X_b_test)
print("Non-linear MSE:", mean_squared_error(y_b_test, pred_bad))
print("Non-linear R2:", r2_score(y_b_test, pred_bad))
# Answer: No, the linear model does not perform well on non-linear data 




