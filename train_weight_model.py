import numpy as np
import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

np.random.seed(42)

# Generate synthetic dataset
n = 5000

age = np.random.randint(18, 55, n)
height = np.random.normal(1.65, 0.1, n)   # meters
weight = np.random.normal(70, 12, n)
gender = np.random.randint(0, 2, n)

weekly_calorie_burn = np.random.randint(1000, 4000, n)
workout_freq = np.random.randint(1, 6, n)
diet_adherence = np.random.uniform(50, 100, n)
goal = np.random.randint(0, 3, n)  # 0=cut, 1=maintain, 2=bulk
risk_category = np.random.randint(0, 3, n)

# BMI
bmi = weight / (height ** 2)

# BMR
bmr = 10 * weight + 6.25 * (height*100) - 5 * age + 5
bmr[gender == 1] -= 166  # adjust for female

# TDEE
tdee = bmr * 1.5

# Calorie deficit
calorie_deficit = weekly_calorie_burn / 7

# Weight change formula (approx)
weight_change_30 = (calorie_deficit * 30) / 7700

# Add noise
weight_change_30 += np.random.normal(0, 0.5, n)

data = pd.DataFrame({
    "age": age,
    "height": height,
    "weight": weight,
    "gender": gender,
    "bmi": bmi,
    "weekly_calorie_burn": weekly_calorie_burn,
    "workout_freq": workout_freq,
    "diet_adherence": diet_adherence,
    "goal": goal,
    "risk_category": risk_category,
    "bmr": bmr,
    "tdee": tdee
})

X = data
y = weight_change_30

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = XGBRegressor(
    n_estimators=300,
    max_depth=5,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8
)

model.fit(X_train, y_train)

preds = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, preds))
print("R2:", r2_score(y_test, preds))

# Save model
joblib.dump(model, "models/weight_forecast_model.pkl")

print("Model saved successfully.")