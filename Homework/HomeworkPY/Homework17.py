import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier

#Problem 1
tips = sns.load_dataset('tips')
X_tips = tips['total_bill']
y_tips = tips['tip']

Xtrain, Xtest, ytrain, ytest = train_test_split(X_tips, y_tips, 
                                                random_state=1)

Xtrain = Xtrain.to_numpy().reshape(-1, 1)
Xtest = Xtest.to_numpy().reshape(-1, 1)

model = LinearRegression()
model.fit(Xtrain, ytrain)

y_model = model.predict(Xtest)

coef = model.coef_
intercept = model.intercept_

print(f'Models coeddicents and and final R^2 are: {coef}, {intercept}')

#Problem 2
penguins = sns.load_dataset('penguins')

penguins = penguins.dropna(axis=0)

X_penguins = penguins[['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']]
y_penguins = penguins['species']

X_train, X_test, y_train, y_test = train_test_split(X_penguins, y_penguins, test_size=0.25)

model2 = KNeighborsClassifier()
model2.fit(X_train, y_train)

y_model2 = model2.predict(X_test)

accuracy = accuracy_score(y_test, y_model2)
print(f'Models accuracy is: {accuracy}')