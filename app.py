import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Metabase ML Pipeline API")
pipeline = joblib.load("models/production_pipeline.pkl")

class PredictRequest(BaseModel):
    records: list[dict]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(payload: PredictRequest):
    df = pd.DataFrame(payload.records)
    preds = pipeline.predict(df).tolist()
    return {"predictions": preds}
