from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import pandas as pd
import pickle
from datetime import datetime, timezone

app = FastAPI()

with open("model/model.pkl", "rb") as f:
    xgb = pickle.load(f)

class PredictionRequest(BaseModel):
    year: int
    month: int = 7

@app.get("/health", summary="Liveness probe")
def health() -> dict[str, str]:
    """Returns service status and current UTC timestamp."""
    return {
        "status": "ok",
        "time": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/ready", summary="Readiness probe")
def ready() -> dict[str, bool]:
    """Returns 200 when the model is loaded and ready; 503 otherwise."""
    if not xgb:
        raise HTTPException(status_code=503, detail="model not loaded")
    return {"ready": True}

@app.post("/predict")
def predict(req: PredictionRequest):
    """Accepts year and month; returns predicted range."""
    lat_range = np.arange(45, 75, 1)
    lon_range = np.arange(-30, 30, 1)
    lat_grid, lon_grid = np.meshgrid(lat_range, lon_range)
    lats_flat = lat_grid.flatten()
    lons_flat = lon_grid.flatten()

    grid_df = pd.DataFrame({
        "year_centered":    req.year - 1980,
        "month_sin":        np.sin(2 * np.pi * req.month / 12),
        "month_cos":        np.cos(2 * np.pi * req.month / 12),
        "decimalLongitude": lons_flat,
    })

    preds = xgb.predict(grid_df)
    score = np.exp(-0.5 * ((preds - lats_flat) / 3) ** 2)
    score_grid = score.reshape(lon_grid.shape).T  # lat x lon

    return {
        "lat_range": lat_range.tolist(),
        "lon_range": lon_range.tolist(),
        "score_grid": score_grid.tolist(),
    }