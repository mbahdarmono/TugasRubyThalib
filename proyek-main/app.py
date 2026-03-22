from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import os
import re

app = FastAPI()
MODEL_PATH, ENCODER_PATH = "model/salary_model.pkl", "model/encoders.pkl"

def load_assets():
    if not os.path.exists(MODEL_PATH): return None, None
    return joblib.load(MODEL_PATH), joblib.load(ENCODER_PATH)

model, encoders = load_assets()

class SalaryRequest(BaseModel):
    job_title: str
    location: str
    career_level: str
    experience_level: str
    education_level: str

@app.get("/metadata")
def get_metadata():
    if not encoders: return {}
    data = {col: sorted(encoders[col].classes_.tolist()) for col in encoders}
    # Sorting Pengalaman
    def sort_exp(val):
        nums = re.findall(r'\d+', val)
        return int(nums[0]) if nums else 0
    data['experience_level'] = sorted(data['experience_level'], key=sort_exp)
    return data

@app.post("/predict")
def predict(data: SalaryRequest):
    d = data.dict()
    features = [encoders[col].transform([d[col]])[0] for col in ['job_title', 'location', 'career_level', 'experience_level', 'education_level']]
    res = model.predict([features])[0]
    return {
        "monthly": {"fmt": f"Rp {res:,.0f}".replace(",", ".")},
        "yearly": {"fmt": f"Rp {res*12:,.0f}".replace(",", ".")}
    }