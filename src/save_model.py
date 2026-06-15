import joblib
from split_data import X_train, X_test, y_train, y_test
from feature_engineering import scale_features
from sklearn.linear_model import LinearRegression

X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

model = LinearRegression()
model.fit(X_train_scaled, y_train)

joblib.dump(model, "models/linear_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("Model saved successfully!")