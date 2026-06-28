from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.features import future_feature_frame
from src.model import load_model, predict_sales

app = FastAPI(title="Demand Forecasting API", version="1.0.0")

MODEL_PATH = "models/forecast_model.joblib"
_model_artifact = None


class ForecastRequest(BaseModel):
    item: int = Field(..., ge=1, description="Item ID to forecast")
    start_month: int = Field(..., ge=1, le=12, description="Start month (1-12)")
    periods: int = Field(3, ge=1, le=12, description="Forecast horizon in months")


@app.on_event("startup")
def startup() -> None:
    global _model_artifact
    try:
        _model_artifact = load_model(MODEL_PATH)
    except FileNotFoundError:
        _model_artifact = None


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model_loaded": _model_artifact is not None}


@app.post("/forecast")
def forecast(payload: ForecastRequest) -> dict:
    if _model_artifact is None:
        raise HTTPException(status_code=400, detail="Model not found. Run train.py first.")

    features = future_feature_frame(
        item=payload.item,
        start_month=payload.start_month,
        periods=payload.periods,
    )
    predictions = predict_sales(_model_artifact, features)

    output = []
    for idx, prediction in enumerate(predictions):
        month = int(features.iloc[idx]["month"])
        output.append({"month": month, "predicted_sales": round(prediction, 2)})

    return {
        "item": payload.item,
        "periods": payload.periods,
        "forecast": output,
        "model_metrics": _model_artifact.get("metrics", {}),
    }
