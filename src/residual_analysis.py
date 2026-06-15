import matplotlib.pyplot as plt

from split_data import X_train, X_test, y_train, y_test
from feature_engineering import scale_features
from sklearn.linear_model import LinearRegression

X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

model = LinearRegression()
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

residuals = y_test - y_pred

plt.figure()
plt.hist(residuals, bins=30)
plt.title("Residual Distribution")
plt.xlabel("Error")
plt.ylabel("Frequency")
plt.show()