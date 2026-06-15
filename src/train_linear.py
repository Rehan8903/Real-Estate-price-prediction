from split_data import X_train, X_test, y_train, y_test
from feature_engineering import scale_features
from sklearn.linear_model import LinearRegression

# scale data
X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

# train model
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# evaluation
score = model.score(X_test_scaled, y_test)

print("Linear Regression R2:", score)