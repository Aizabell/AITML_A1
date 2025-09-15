# Assignment 1



# Importing Libraries

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
import warnings
warnings.filterwarnings('ignore')
# Loading Dataset

df = pd.read_csv('./data/Predicting Car Prices.csv')
df.head()
df.shape
df.describe()
df.info()
df.columns
# Data Set Cleaning

df['owner'].unique()


#mapping the owner column
owner_map={
    'First Owner': 1,
    'Second Owner': 2,
    'Third Owner': 3,
    'Fourth & Above Owner': 4,
    'Test Drive Car': 5,
}

df['owner'] = df['owner'].map(owner_map)
df["owner"].unique()


df['fuel'].unique()
df['transmission'].unique()
#removing rows of fuel with CNG LPG
df = df[~df['fuel'].isin(['CNG', 'LPG'])]
df['fuel'].unique()

print(df['mileage'].head())
df['mileage'] = df['mileage'].str.split(' ').str[0].astype(float)
print(df['mileage'].head())

df['engine'] = df['engine'].str.replace(' CC', '').astype(float)
df['engine'].unique()

df['max_power'] = df['max_power'].str.replace(' bhp', '').astype(float)
df['max_power'].unique()

df['name']=df['name'].str.split(' ').str[0]
df['name'].unique()

df=df.drop(columns=['torque'])
df.columns
df = df[df['owner'] != 5]


df.head()
# Apply log transformation to the selling price
df['selling_price'] = np.log(df['selling_price'])
df.head()

from sklearn.preprocessing import LabelEncoder

le=LabelEncoder()
df['name']=le.fit_transform(df['name']) 
df['fuel']=le.fit_transform(df['fuel']) 
df['seller_type']=le.fit_transform(df['seller_type'])
df['transmission']=le.fit_transform(df['transmission']) 
df['name'].unique()
# Plot Testings

sns.countplot(data=df, x='selling_price')
sns.displot(data = df, x = 'selling_price')
# Feature Selections


# import seaborn as sns
# import matplotlib.pyplot as plt

# # Calculate correlation matrix
# # Select only numeric columns for correlation matrix
# numeric_df = df.select_dtypes(include=[np.number])

# # Calculate the correlation matrix
# corr = numeric_df.corr()

# Create a heatmap
# plt.figure(figsize=(10, 8))
# sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.figure(figsize = (15,8))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")

# Show plot
plt.title("Correlation Matrix")
plt.show()



#features-selection
selected_features = ['year', 'max_power', 'engine', 'owner', 'fuel','transmission']
X = df[selected_features]
y = df['selling_price']



#Model Splitting
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 42)

X_train[['year','max_power','engine','owner','fuel','transmission']].isna().sum()
X_test[['year','max_power','engine','owner','fuel','transmission']].isna().sum()
y_train.isna().sum()
y_test.isna().sum()

#For training set
X_train['max_power'].fillna(X_train['max_power'].median(), inplace=True)
X_train['engine'].fillna(X_train['engine'].median(), inplace=True)

# For testing set
X_test['max_power'].fillna(X_test['max_power'].median(), inplace=True)
X_test['engine'].fillna(X_test['engine'].median(), inplace=True)
y_train_rows_with_na = y_train.isna()
y_train = y_train[~y_train_rows_with_na]
X_train = X_train[~y_train_rows_with_na]

y_test_rows_with_na = y_test.isna()
X_test = X_test[~y_test_rows_with_na]
y_test = y_test[~y_test_rows_with_na]

X_train[['engine', 'max_power']].isna().sum()
X_test[['engine', 'max_power']].isna().sum()
y_train.isna().sum(), y_test.isna().sum()
# Scaling

from sklearn.preprocessing import StandardScaler
import pickle

# feature scaling helps improve reach convergence faster
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test  = scaler.transform(X_test)
with open('scaler.pkl', 'wb') as file:
    pickle.dump(scaler, file)

print("Scaler saved successfully as 'scaler.pkl'")
print("Shape of X_train: ", X_train.shape)
print("Shape of X_test: ", X_test.shape)
print("Shape of y_train: ", y_train.shape)
print("Shape of y_test: ", y_test.shape)
# Training Data

from sklearn.linear_model import LinearRegression  #we are using regression models
from sklearn.svm import SVR
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# Libraries for model evaluation

# models that we will be using, put them in a list
algorithms = [LinearRegression(), SVR(), KNeighborsRegressor(), DecisionTreeRegressor(random_state = 0), 
              RandomForestRegressor(n_estimators = 100, random_state = 0)]

# The names of the models
algorithm_names = ["Linear Regression", "SVR", "KNeighbors Regressor", "Decision-Tree Regressor", "Random-Forest Regressor"]
models ={
    ("LinearRegression", LinearRegression()),
    ("SVR",SVR()),
    ("KNN",KNeighborsRegressor()),
    ("DT",DecisionTreeRegressor(random_state=0)),
    ("RF",RandomForestRegressor(n_estimators=100, random_state=0))
    
}
from sklearn.model_selection import KFold, cross_val_score

#lists for keeping mse
train_mse = []
test_mse = []

kfold = KFold(n_splits=5, shuffle=True)
for name,model in models:
    scores = cross_val_score(model,X_train,y_train,cv=kfold, scoring='neg_mean_squared_error')
    print(f"{name}- Score: {scores}; Mean: {scores.mean()}")
from sklearn.model_selection import KFold, cross_val_score

#lists for keeping mse
train_mse = []
test_mse = []

#defining splits
kfold = KFold(n_splits=5, shuffle=True)

for i, model in enumerate(algorithms):
    scores = cross_val_score(model, X_train, y_train, cv=kfold, scoring='neg_mean_squared_error')
    print(f"{algorithm_names[i]} - Score: {scores}; Mean: {scores.mean()}")
# Grid Search

from sklearn.model_selection import GridSearchCV

param_grid = {'bootstrap': [True], 'max_depth': [5, 10, None],
              'n_estimators': [5, 6, 7, 8, 9, 10, 11, 12, 13, 15]}

rf = RandomForestRegressor(random_state = 1)

grid = GridSearchCV(estimator = rf, 
                    param_grid = param_grid, 
                    cv = kfold, 
                    n_jobs = -1, 
                    return_train_score=True, 
                    refit=True,
                    scoring='neg_mean_squared_error')

# Fit your grid_search
grid.fit(X_train, y_train);  #fit means start looping all the possible parameters
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# 1️⃣ Linear Regression (No Hyperparameters to Tune)
linear_reg = LinearRegression()  # Directly train it

# 2️⃣ Support Vector Regression (SVR)
svr_param_grid = {
    'C': [0.1, 1, 10],  
    'kernel': ['linear', 'rbf']
}
svr_grid = GridSearchCV(SVR(), svr_param_grid, cv=kfold, scoring='neg_mean_squared_error', n_jobs=-1)

# 3️⃣ K-Nearest Neighbors Regressor
knn_reg_param_grid = {
    'n_neighbors': [3, 5, 7, 9],
    'weights': ['uniform', 'distance']
}
knn_reg_grid = GridSearchCV(KNeighborsRegressor(), knn_reg_param_grid, cv=kfold, scoring='neg_mean_squared_error', n_jobs=-1)

# 4️⃣ Decision Tree Regressor
dt_reg_param_grid = {
    'max_depth': [3, 5, 10, None],
    'criterion': ['squared_error', 'absolute_error']
}
dt_reg_grid = GridSearchCV(DecisionTreeRegressor(random_state=42), dt_reg_param_grid, cv=kfold, scoring='neg_mean_squared_error', n_jobs=-1)

# 5️⃣ Random Forest Regressor
rf_reg_param_grid = {
    'n_estimators': [10, 50, 100],  
    'max_depth': [5, 10, None],
    'bootstrap': [True, False]
}
rf_reg_grid = GridSearchCV(RandomForestRegressor(random_state=42), rf_reg_param_grid, cv=kfold, scoring='neg_mean_squared_error', n_jobs=-1)

# List of regression models
regression_models = [
    ("Linear Regression", linear_reg),
    ("Support Vector Regression", svr_grid),
    ("KNN Regressor", knn_reg_grid),
    ("Decision Tree Regressor", dt_reg_grid),
    ("Random Forest Regressor", rf_reg_grid)
]

# Fit each regression model
for name, model in regression_models:
    if isinstance(model, GridSearchCV):
        model.fit(X_train, y_train)
        print(f"{name} Best Parameters: {model.best_params_}, Best Score: {model.best_score_:.4f}")
    else:
        model.fit(X_train, y_train)  # Linear Regression doesn't need GridSearch
        print(f"{name} Model Trained")

model.best_params_

mse= model.best_score_
print (mse)
grid.best_params_
from sklearn.metrics import mean_squared_error

# Make predictions on the test set using the best model
yhat = model.predict(X_test)

# Calculate the Mean Squared Error (MSE)
test_mse = mean_squared_error(y_test, yhat)

print(f"Test Mean Squared Error: {test_mse}")
best_mse = grid.best_score_
best_mse
from sklearn.metrics import mean_squared_error

# Make predictions on the test set using the best model
yhat = grid.predict(X_test)

# Calculate the Mean Squared Error (MSE)
test_mse = mean_squared_error(y_test, yhat)

print(f"Test Mean Squared Error: {test_mse}")

from sklearn.metrics import r2_score

# Calculate R² score on the test set
r2 = r2_score(y_test, yhat)

print(f"Test R² Score: {r2}")
rf = grid.best_estimator_

rf.feature_importances_
plt.barh(X.columns, rf.feature_importances_)
sorted_idx = rf.feature_importances_.argsort()
plt.barh(X.columns[sorted_idx], rf.feature_importances_[sorted_idx])
plt.xlabel("Random Forest Feature Importance")
from sklearn.inspection import permutation_importance

perm_importance = permutation_importance(rf, X_test, y_test)

#let's plot
sorted_idx = perm_importance.importances_mean.argsort()
plt.barh(X.columns[sorted_idx], perm_importance.importances_mean[sorted_idx])
plt.xlabel("Random Forest Feature Importance")
# import shap

# explainer = shap.TreeExplainer(rf)
# shap_values = explainer.shap_values(X_test)
# #shap provides plot
# shap.summary_plot(shap_values, X_test, plot_type="bar", feature_names = X.columns)
# Inference

import pickle

# save the model to disk
filename = 'car_prediction.model'
pickle.dump(grid, open(filename, 'wb'))
# load the model from disk
loaded_model = pickle.load(open(filename, 'rb'))
df[['year', 'max_power', 'engine','owner','fuel','transmission']].loc[2]
# Testing

sample = np.array([[2015, 80, 1000, 2,1,1]]) 
sample = scaler.transform(sample)
predicted_car_price = loaded_model.predict(sample)
predicted_car_price_original_scale = np.exp(predicted_car_price)
print(predicted_car_price_original_scale)
sample_1 = np.array([[2000, 40, 1800, 1,1,1]])
sample_1 = scaler.transform(sample_1)
predicted_car_price_1 = loaded_model.predict(sample_1)
predicted_car_price_1_original_scale = np.exp(predicted_car_price_1)  # Reverse log transformation
print(predicted_car_price_1_original_scale)

# Sample 2 (new sample)
sample_2 = np.array([[2015, 50, 1500, 2,1,0]])
sample_2 = scaler.transform(sample_2)
predicted_car_price_2 = loaded_model.predict(sample_2)
predicted_car_price_2_original_scale = np.exp(predicted_car_price_2)  # Reverse log transformation
print(predicted_car_price_2_original_scale)
sample = np.array([[2015, 55, 1250, 1,0,1]])
sample2=np.array([[2000, 38, 1550, 1,0,1]])

# Scale the new sample using the same scaler
scaled_sample = scaler.transform(sample)
scaled_sample2 = scaler.transform(sample2)

# Make predictions using the loaded model
predicted_price = loaded_model.predict(scaled_sample)
predicted_price2 = loaded_model.predict(scaled_sample2)

# Reverse the log transformation (since you applied np.log)
predicted_price_original_scale = np.exp(predicted_price)
predicted_price_original_scale2 = np.exp(predicted_price2)

print(f"Predicted car price: {predicted_price_original_scale}")
print(f"Predicted car price: {predicted_price_original_scale2}")
# Report

