from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("model/churn_model.pkl")
scaler = joblib.load("model/scaler.pkl")

class Customer(BaseModel):
    tenure: int
    monthly_charges: float
    total_charges: float

@app.get("/health")
def health():
    return {"status": "API is running"}

@app.post("/predict")
def predict(data: Customer):
    X = np.array([[data.tenure, data.monthly_charges, data.total_charges]])
    X_scaled = scaler.transform(X)
    prediction = model.predict(X_scaled)
    return {"churn": int(prediction[0])}
