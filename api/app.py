from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np
import os

# =========================
# Load Model + Scaler
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "../models/linear_model.pkl")
scaler_path = os.path.join(BASE_DIR, "../models/scaler.pkl")

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# =========================
# Create App
# =========================

app = FastAPI(title="House Price Prediction API")

# =========================
# CORS Configuration
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Input Schema (Validation)
# =========================

class HouseFeatures(BaseModel):
    avg_area_income: float
    avg_area_house_age: float
    avg_area_number_of_rooms: float
    avg_area_number_of_bedrooms: float
    area_population: float


# =========================
# Root Endpoint
# =========================

@app.get("/")
def home():
    return {"message": "House Price Prediction API is running"}


# =========================
# Prediction Endpoint
# =========================

@app.post("/predict")
def predict(data: HouseFeatures):

    # Convert input to array
    input_data = np.array([[
        data.avg_area_income,
        data.avg_area_house_age,
        data.avg_area_number_of_rooms,
        data.avg_area_number_of_bedrooms,
        data.area_population
    ]])

    # Scale input
    input_scaled = scaler.transform(input_data)

    # Predict
    prediction = model.predict(input_scaled)[0]

    return {
        "predicted_price": float(prediction)
    }