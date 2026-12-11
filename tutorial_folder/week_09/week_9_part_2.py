# Week 9 Part 2: Air Quality Linear Regression and Pickle

import pickle
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LinearRegression

# Exercise Task 2: Air Quality dataset with Linear Regression and Pickle
aq_df = pd.read_csv('data/air_quality/AirQualityUCI.csv', sep=';', decimal=',')
aq_df = aq_df.dropna(axis=1, how='all').dropna()

X_aq = aq_df[['PT08.S1(CO)', 'PT08.S2(NMHC)', 'PT08.S3(NOx)', 'PT08.S4(NO2)', 'PT08.S5(O3)']]
y_aq = aq_df['C6H6(GT)']

X_aq_train, X_aq_test, y_aq_train, y_aq_test = model_selection.train_test_split(
    X_aq, y_aq, test_size=0.2, random_state=7
)

aq_model = LinearRegression()
aq_model.fit(X_aq_train, y_aq_train)

aq_filename = 'air_quality_model.sav'
with open(aq_filename, 'wb') as f:
    pickle.dump(aq_model, f)

with open(aq_filename, 'rb') as f:
    loaded_aq_model = pickle.load(f)
print("Air Quality Linear Regression R2:", loaded_aq_model.score(X_aq_test, y_aq_test))
