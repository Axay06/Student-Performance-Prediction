import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (mean_absolute_error,
    r2_score, root_mean_squared_error)
from sklearn.model_selection import cross_val_score
from preprocess import load_data, split_data

X_train, X_test, y_train, y_test = split_data(load_data())

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(random_state=42),
}
cv_scores = {}

for name, model in models.items():
    cv_scores[name] = -cross_val_score(
        model, X_train, y_train, cv=5,
        scoring="neg_mean_absolute_error").mean()
    pred = model.fit(X_train, y_train).predict(X_test)
    print(name)
    print("  CV MAE:", round(cv_scores[name], 2))
    print("  Test MAE:", round(mean_absolute_error(y_test, pred), 2))
    print("  RMSE:", round(root_mean_squared_error(y_test, pred), 2))
    print("  R2:", round(r2_score(y_test, pred), 3))

best = min(cv_scores, key=cv_scores.get)
joblib.dump(models[best], "models/model.pkl")
print("Saved:", best)