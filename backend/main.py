from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os
import pandas as pd

# Initialize FastAPI App
# -------------------------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Paths
# -------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RISK_MODEL_PATH = os.path.join(BASE_DIR, "models", "risk_model_v1.pkl")
LABEL_ENCODER_PATH = os.path.join(BASE_DIR, "models", "label_encoder.pkl")
WEIGHT_MODEL_PATH = os.path.join(BASE_DIR, "models", "weight_forecast_model.pkl")

print("Loading models...")

risk_model = joblib.load(RISK_MODEL_PATH)
label_encoder = joblib.load(LABEL_ENCODER_PATH)
weight_model = joblib.load(WEIGHT_MODEL_PATH)

print("All models loaded successfully.")
# ===============================
# Load Dropout Model
# ===============================

DROPOUT_MODEL_PATH = os.path.join(BASE_DIR, "models", "dropout_model_v1.pkl")

dropout_model = joblib.load(DROPOUT_MODEL_PATH)

print("Dropout Model Loaded Successfully")
# -------------------------------
# Input Schema (Risk Model)
# -------------------------------
class RiskInput(BaseModel):
    Age: float
    Height: float
    Weight: float
    Gender: int
    family_history_with_overweight: int
    FAVC: int
    FCVC: float
    NCP: float
    CAEC: int
    SMOKE: int
    CH2O: float
    SCC: int
    FAF: float
    TUE: float
    CALC: int
    MTRANS: int


# -------------------------------
# Input Schema (Weight Forecast)
# -------------------------------
class WeightInput(BaseModel):
    age: float
    height: float
    weight: float
    gender: int
    weekly_calorie_burn: float
    workout_freq: float
    diet_adherence: float
    goal: int
    risk_category: int


# -------------------------------
# Home Route
# -------------------------------
@app.get("/")
def home():
    return {"message": "FitMind AI Multi-Model Engine Running"}


# -------------------------------
# Risk Prediction Route
# -------------------------------
@app.post("/predict-risk")
def predict_risk(data: RiskInput):
 input_df = pd.DataFrame([[
    data.Age,
    data.Height,
    data.Weight,
    data.Gender,
    data.family_history_with_overweight,
    data.FAVC,
    data.FCVC,
    data.NCP,
    data.CAEC,
    data.SMOKE,
    data.CH2O,
    data.SCC,
    data.FAF,
    data.TUE,
    data.CALC,
    data.MTRANS
]], columns=[
    'Age',
    'Height',
    'Weight',
    'Gender',
    'family_history_with_overweight',
    'FAVC',
    'FCVC',
    'NCP',
    'CAEC',
    'SMOKE',
    'CH2O',
    'SCC',
    'FAF',
    'TUE',
    'CALC',
    'MTRANS'
])

 prediction = risk_model.predict(input_df)
 probabilities = risk_model.predict_proba(input_df)

 confidence = float(np.max(probabilities))
 pred_class = int(prediction[0])

 label_map = {
        0: "Insufficient Weight",
        1: "Normal Weight",
        2: "Overweight Level I",
        3: "Overweight Level II",
        4: "Obesity Type I",
        5: "Obesity Type II",
        6: "Obesity Type III"
    }

 return {
        "risk_category": label_map.get(pred_class, "Unknown"),
        "risk_encoded": pred_class,
        "confidence_percent": round(confidence * 100, 2)
    }


# -------------------------------
# Weight Forecast Route
# -------------------------------
@app.post("/predict-weight")
def predict_weight(data: WeightInput):

    # Feature Engineering
    bmi = data.weight / (data.height ** 2)

    bmr = 10 * data.weight + 6.25 * (data.height * 100) - 5 * data.age + 5
    if data.gender == 1:
        bmr -= 166

    tdee = bmr * 1.5

    features = np.array([[
        data.age,
        data.height,
        data.weight,
        data.gender,
        bmi,
        data.weekly_calorie_burn,
        data.workout_freq,
        data.diet_adherence,
        data.goal,
        data.risk_category,
        bmr,
        tdee
    ]])

    weight_change = weight_model.predict(features)[0]
    predicted_weight = data.weight + weight_change

    return {
        "predicted_weight_30_days": round(float(predicted_weight), 2),
        "expected_weight_change": round(float(weight_change), 2)
    }
dropout_model = joblib.load("models/dropout_model_v1.pkl")

class DropoutInput(BaseModel):
    weekly_calories: float
    weekly_score: float
    streak_length: float
    goal_progress: float
    workout_freq: float
    predicted_weight_change: float
    confidence: float
    days_since_last_active: float


@app.post("/predict-dropout")
def predict_dropout(data: DropoutInput):

    input_df = pd.DataFrame([data.dict()])

    prediction = dropout_model.predict(input_df)[0]
    probability = dropout_model.predict_proba(input_df)[0][1]

    return {
        "dropout_risk": "High" if prediction == 1 else "Low",
        "confidence_percent": round(float(probability * 100), 2)
    }
