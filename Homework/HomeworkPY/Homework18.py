import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GridSearchCV, cross_val_score


diamonds = sns.load_dataset('diamonds')

#Challenge 1
diamonds = diamonds[(diamonds['x'] != 0) & (diamonds['y'] != 0) & (diamonds['z'] != 0)]
diamonds['volume'] = diamonds['x'] * diamonds['y'] * diamonds['z']


diamonds.drop(columns=['cut', 'color', 'clarity'], inplace=True)

scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(diamonds)
scaled_df = pd.DataFrame(scaled_data, columns=diamonds.columns)


model = LinearRegression()

X = scaled_df.drop(columns=['price'])
y = scaled_df['price']

param_grid = {
    'fit_intercept': [True, False],
}

grid = GridSearchCV(model, param_grid, cv=5)
grid.fit(X, y)

best_model = grid.best_estimator_

mse = -cross_val_score(best_model, X, y, scoring='neg_mean_squared_error', cv=5)
mse_avg = mse.mean()

print('Best params:', grid.best_params_)
print('Average MSE:', mse_avg)

#Challenge 2
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB


titanic = sns.load_dataset('titanic')

titanic['age'] = titanic['age'].fillna(round(titanic['age'].mean(), 2))
titanic.drop(columns=['deck', 'embark_town'], inplace=True)

titanic['family_size'] = titanic['sibsp'] + titanic['parch']

le = LabelEncoder()
titanic['sex'] = le.fit_transform(titanic['sex'])
titanic['class'] = le.fit_transform(titanic['class'])

X1 = titanic.drop(columns=['embarked', 'who', 'adult_male', 'alive', 'alone', 'embarked','survived'])
y1 = titanic['survived']

log_model = LogisticRegression(max_iter=100000)
gauss_model = GaussianNB()

param_grid_log = {
    'C': [0.01, 0.1, 1, 10],
    'penalty': ['l2', None]
}

grid = GridSearchCV(log_model, param_grid_log, cv=5, scoring='accuracy')
grid.fit(X1, y1)

best_model_log = grid.best_estimator_
print('Best parameters:', grid.best_params_)

log_score = cross_val_score(best_model_log, X1, y1, scoring='accuracy')
gauss_score = cross_val_score(gauss_model, X1, y1, scoring='accuracy')

if log_score.mean() > gauss_score.mean():
    print('Logistic accuracy > Gaussian accuracy')
else:
    print('Logistic accuracy < Gaussian accuracy')