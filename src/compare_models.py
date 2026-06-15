from train_linear import model as lr_model
from train_rf import model as rf_model
from split_data import X_test, y_test
from feature_engineering import scale_features
from split_data import X_train

X_train_scaled, X_test_scaled, _ = scale_features(X_train, X_test)

lr_score = lr_model.score(X_test_scaled, y_test)
rf_score = rf_model.score(X_test, y_test)

print("Linear Regression R2:", lr_score)
print("Random Forest R2:", rf_score)

best_model = "Random Forest" if rf_score > lr_score else "Linear Regression"

print("Best Model:", best_model)