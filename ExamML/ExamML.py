#Task 1

import kagglehub
import pandas as pd
import os

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier

from xgboost import XGBClassifier
from xgboost import plot_importance

import matplotlib.pyplot as plt

# Download latest version
path = kagglehub.dataset_download("johnsmith88/heart-disease-dataset")

print("Path to dataset files:", path)
df = pd.read_csv(os.path.join(path, "heart.csv"))
df.head()

X = df.drop(columns=['target'])
y = df['target']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, train_size=0.8, random_state=42)

def model_scores (name, model, params):
    

    grid = GridSearchCV(model, params, cv=5, scoring='f1', n_jobs=-1, verbose=1)

    grid.fit(X_train, y_train)
    best_model = grid.best_estimator_

    y_pred_train = best_model.predict(X_train)
    y_pred_test = best_model.predict(X_test)

    print(f'-------------Scorring results for {name}, model-------------')
    print(f'Best Params:    {grid.best_params_}')
    print(f"ROC-AUC Score for Train data: {roc_auc_score(y_train, y_pred_train)}")
    print(f"ROC-AUC Score for Test data: {roc_auc_score(y_test, y_pred_test)}")

    return best_model

#Random forest
rf = RandomForestClassifier(random_state=42)

rf_params = {
    'n_estimators':      [100, 200, 300],
    'max_depth':         [3, 5, 10, None],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf':  [1, 2, 4]
}

rf_best = model_scores('RandomForest', rf, rf_params)



importances = rf_best.feature_importances_
feature_names = X.columns
forest_importances = pd.Series(importances, index=feature_names).sort_values(ascending=False)

fig, ax = plt.subplots()
forest_importances.plot.bar(ax=ax)
plt.xticks(rotation=45, ha='right')
plt.show()

#xgboost
xgb_params = {
    'n_estimators': [100, 200, 300],
    'max_depth':    [3, 5, 7],
    'learning_rate':[0.01, 0.1, 0.2],
    'subsample':    [0.8, 1.0]
}

xgb = XGBClassifier(random_state=42, eval_metric='logloss')

xgb_best = model_scores('XGBboost', xgb, xgb_params)
plot_importance(xgb_best)
plt.show()


#===============================================================================
#Task 2

import kagglehub
import pandas as pd
import os

from sklearn.impute import KNNImputer
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA


import matplotlib.pyplot as plt
import seaborn as sns


# Download latest version
path = kagglehub.dataset_download("arjunbhasin2013/ccdata")

print("Path to dataset files:", path)

df = pd.read_csv(os.path.join(path, "CC GENERAL.csv"))
df.head()
df.drop(columns=['CUST_ID'], inplace=True)

missing = ['CREDIT_LIMIT', 'MINIMUM_PAYMENTS']

imputer = KNNImputer(n_neighbors=5)
for column in missing:
    df[[column]] = imputer.fit_transform(df[[column]])

columns_to_remove = ['BALANCE_FREQUENCY', 'CASH_ADVANCE', 'PURCHASES_FREQUENCY', 
                     'ONEOFF_PURCHASES_FREQUENCY', 'PURCHASES_INSTALLMENTS_FREQUENCY', 
                     'CASH_ADVANCE_FREQUENCY', 'CASH_ADVANCE_TRX', 'PRC_FULL_PAYMENT', 
                     'TENURE', 'PURCHASES_TRX']

df.drop(columns=columns_to_remove, inplace=True)

scaler = StandardScaler()
df_scaled = scaler.fit_transform(df)
wcss = []

for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(df_scaled)
    wcss.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss)
plt.xlabel('Number of clusters K')
plt.ylabel('WCSS')
plt.title('Elbow Method')
plt.show()
kmeans_opt = KMeans(n_clusters=3, random_state=42)
kmeans_opt.fit(df_scaled)

df['Clusters'] = kmeans_opt.predict(df_scaled)

#Mean balance for each cluster
mean_balance = round(df.groupby('Clusters')['BALANCE'].mean(), 2)
print(mean_balance)

#Plot to see what features were important than removed less important ones at the beggining
cols_to_melt = [col for col in df.columns if col != 'Clusters']
df_melted = df.melt(id_vars='Clusters', value_vars=cols_to_melt, 
                    var_name='Feature', value_name='Amount')

plt.figure(figsize=(12, 6))
sns.boxenplot(data=df_melted, x='Feature', y='Amount', hue='Clusters')

plt.xticks(rotation=45)
plt.title("Distribution of All Features by Clusters")
plt.tight_layout()
plt.show()

# #After ploting features to remove
# ['BALANCE_FREQUENCY', 'CASH_ADVANCE', 'PURCHASES_FREQUENCY', 'ONEOFF_PURCHASES_FREQUENCY', 
#  'PURCHASES_INSTALLMENTS_FREQUENCY', 'CASH_ADVANCE_FREQUENCY', 'CASH_ADVANCE_TRX', 'PRC_FULL_PAYMENT', 'TENURE', 'PURCHASES_TRX']

# Pca to plot clusters
pca = PCA(n_components=2)
df_pca = pca.fit_transform(df.drop(columns=['Clusters']))


kmeans_pca = KMeans(n_clusters=3, random_state=42)
kmeans_pca.fit(df_pca)

df['Clusters_PCA'] = kmeans_pca.predict(df_pca)
plt.scatter(df_pca[:, 0], df_pca[:, 1], c=df['Clusters_PCA'])
plt.xlabel('PCA 1')
plt.ylabel('PCA 2')
plt.title('Clusters PCA')
plt.show()

# Cluster centers for PCA1 and PCA2
centers = pd.DataFrame(
    kmeans_pca.cluster_centers_,
    columns=['PCA_1', 'PCA_2']  
)
centers.index.name = 'Clusters_PCA'
print(centers)