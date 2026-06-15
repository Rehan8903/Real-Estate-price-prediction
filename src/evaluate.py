import numpy as np
import pandas as pd
import os

from split_data import X_train, X_test, y_train, y_test
from feature_engineering import scale_features
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# scale data (needed for linear regression)
X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

# train model
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# predictions
y_pred = model.predict(X_test_scaled)

# =========================
# METRICS
# =========================

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n===== MODEL EVALUATION =====")
print("MAE  :", mae)
print("MSE  :", mse)
print("RMSE :", rmse)
print("R2   :", r2)

train_pred = model.predict(X_train_scaled)

train_r2 = r2_score(y_train, train_pred)
test_r2 = r2_score(y_test, y_pred)

print("\n===== OVERFITTING CHECK =====")
print("Train R2:", train_r2)
print("Test R2 :", test_r2)
print("Gap     :", train_r2 - test_r2)

error_percent = (mae / y_test.mean()) * 100

print("\n===== BUSINESS IMPACT =====")
print("Average Error (% of price):", error_percent)