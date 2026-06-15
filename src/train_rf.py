from split_data import X_train, X_test, y_train, y_test
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

score = model.score(X_test, y_test)

print("Random Forest R2:", score)