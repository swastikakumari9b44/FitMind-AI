import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# ----------------------------------
# 1️⃣ Create Synthetic Dataset
# ----------------------------------

np.random.seed(42)

data_size = 2000

data = pd.DataFrame({
    "weekly_calories": np.random.randint(0, 4000, data_size),
    "weekly_score": np.random.randint(0, 100, data_size),
    "streak_length": np.random.randint(0, 30, data_size),
    "goal_progress": np.random.randint(0, 100, data_size),
    "workout_freq": np.random.randint(0, 7, data_size),
    "predicted_weight_change": np.random.uniform(-3, 3, data_size),
    "confidence": np.random.uniform(50, 100, data_size),
    "days_since_last_active": np.random.randint(0, 20, data_size)
})

# ----------------------------------
# 2️⃣ Define Dropout Logic
# ----------------------------------

data["dropout_next_14_days"] = (
    (data["weekly_calories"] < 800) &
    (data["streak_length"] < 3) &
    (data["days_since_last_active"] > 7)
).astype(int)

# ----------------------------------
# 3️⃣ Split Data
# ----------------------------------

X = data.drop("dropout_next_14_days", axis=1)
y = data["dropout_next_14_days"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------------
# 4️⃣ Train Model
# ----------------------------------

model = XGBClassifier(
    n_estimators=150,
    max_depth=4,
    learning_rate=0.1,
    use_label_encoder=False,
    eval_metric="logloss"
)

model.fit(X_train, y_train)

# ----------------------------------
# 5️⃣ Evaluate
# ----------------------------------

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# ----------------------------------
# 6️⃣ Save Model
# ----------------------------------

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

joblib.dump(model, os.path.join(MODEL_DIR, "dropout_model_v1.pkl"))
joblib.dump(X.columns.tolist(), os.path.join(MODEL_DIR, "dropout_feature_columns.pkl"))

print("✅ Dropout Model Saved Successfully")