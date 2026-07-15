import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load dataset
df = pd.read_csv("dataobesity.csv")

from sklearn.preprocessing import LabelEncoder

encoders = {}

for col in df.select_dtypes(include="object").columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
# Split features and target
from sklearn.preprocessing import LabelEncoder

# Separate features and target
X = df.drop("NObeyesdad", axis=1)
X = X[[
    "Age",
    "Height",
    "Weight",
    "Gender",
    "family_history_with_overweight",
    "FAVC",
    "FCVC",
    "NCP",
    "CAEC",
    "SMOKE",
    "CH2O",
    "SCC",
    "FAF",
    "TUE",
    "CALC",
    "MTRANS"
]]
joblib.dump(X.columns.tolist(), "models/feature_columns.pkl")

label_encoder = LabelEncoder()
y = label_encoder.fit_transform(df["NObeyesdad"])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = XGBClassifier(
    n_estimators=100,
    max_depth=4,
    learning_rate=0.1,
    n_jobs=4,
    use_label_encoder=False,
    eval_metric='mlogloss'
)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
train_accuracy = accuracy_score(y_train, model.predict(X_train))
test_accuracy = accuracy_score(y_test, y_pred)

print("Training Accuracy:", train_accuracy)
print("Testing Accuracy:", test_accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "models/risk_model_v1.pkl")
print("Model Saved Successfully")
joblib.dump(label_encoder, "models/label_encoder.pkl")
print("Label Encoder Saved Successfully")