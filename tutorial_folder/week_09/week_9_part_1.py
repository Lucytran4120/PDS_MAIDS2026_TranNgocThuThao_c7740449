# Week 9 Part 1: Model Serialization and Deserialization (Pickle)

import pickle
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression

# Save Model Using Pickle (Diabetes dataset)
dataframe = pd.read_csv('data/diabetes(1).csv')
array = dataframe.values
X = array[:, 0:8]
Y = array[:, 8]

test_size = 0.33
seed = 7
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(
    X, Y, test_size=test_size, random_state=seed
)

# Fit the model on training set
model = LogisticRegression(solver='lbfgs', max_iter=1000)
model.fit(X_train, Y_train)

# Save the model to disk
filename = 'finalized_model.sav'
with open(filename, 'wb') as f:
    pickle.dump(model, f)

# Load the model from disk and evaluate
with open(filename, 'rb') as f:
    loaded_model = pickle.load(f)
result = loaded_model.score(X_test, Y_test)
print("Diabetes Logistic Regression Accuracy:", result)

# Exercise Task 1:
# Use case: A hospital web app receives patient measurements (glucose, BMI, age, etc.),
# loads the saved `finalized_model.sav` with pickle.load(), and returns a diabetes
# risk prediction to the doctor's dashboard without retraining the model.
