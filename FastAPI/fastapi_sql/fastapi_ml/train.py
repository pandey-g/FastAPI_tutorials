from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import pandas as pd
import numpy as np
import joblib  

df = pd.read_csv('housing.csv').iloc[:,:-1].dropna()
X = df.drop(columns='median_house_value', axis=1)
y = df.median_house_value.copy()
print("Split the Dataset")

model = LinearRegression()
model.fit(X, y)
print("Trained the Model")

joblib.dump(model, 'model.joblib')
print("Saved the model")