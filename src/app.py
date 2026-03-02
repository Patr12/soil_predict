from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List, Dict
import pandas as pd
import joblib
from .config import TARGET_COLS

app = FastAPI(
    title="Rhea Soil Nutrient Prediction API",
    description="Simple prediction service that powers the static HTML frontend",
)

# because we often start uvicorn from inside `src` we compute an absolute
# path for the static folder and several data files.  BASE_DIR is the
# repository root (one level above this file).
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

# mount static directory so that index.html, app.js, style.css are served
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# load models and helper objects once at startup
try:
    model = joblib.load(str(BASE_DIR / "models" / "model.pkl"))
    scaler = joblib.load(str(BASE_DIR / "models" / "scaler.pkl"))
    train_features = joblib.load(str(BASE_DIR / "models" / "train_features.pkl"))
except Exception:
    # allow server to start even if models aren't built yet
    model = None
    scaler = None
    train_features = None


@app.get("/", response_class=FileResponse)
def root():
    """Return the HTML page that contains the frontend form."""
    return FileResponse(str(BASE_DIR / "static" / "index.html"))


@app.get("/api/status")
def status() -> Dict:
    """Check whether the prediction assets are available.

    The frontend polls this endpoint on page load to know if the
    `models/` directory contains a trained model and scaler.
    """
    ready = model is not None and scaler is not None and train_features is not None
    return {"models_ready": ready, "targets": TARGET_COLS}


class PredictRequest(BaseModel):
    latitude: float
    longitude: float
    depth: Optional[float] = None
    date: Optional[str] = None  # ISO-format string (YYYY-MM-DD)


@app.post("/api/predict")
def predict(req: PredictRequest) -> Dict[str, float]:
    """Run a single prediction using the trained baseline model.

    The incoming JSON should contain at least latitude and longitude.
    Depth and date are optional; if a date is provided we extract year,
    month and day the same way the training pipeline does.

    The returned dictionary maps each target column name to the
    predicted float value.
    """
    global model, scaler, train_features
    if model is None or scaler is None or train_features is None:
        raise HTTPException(status_code=503, detail="Models not available")

    # build a one‑row dataframe from the request
    row = pd.DataFrame([req.dict()])

    # replicate the minimal preprocessing from preprocess.py
    if "date" in row.columns and pd.notna(row.at[0, "date"]):
        row["date"] = pd.to_datetime(row["date"], errors="coerce")
        row["year"] = row["date"].dt.year
        row["month"] = row["date"].dt.month
        row["day"] = row["date"].dt.day
    row.drop(columns=[c for c in ["date"] if c in row.columns], inplace=True)

    # ensure all training features exist in the dataframe
    for col in train_features:
        if col not in row.columns:
            row[col] = 0
    # reorder to match training columns
    row = row[train_features]

    # scale and predict
    arr = scaler.transform(row.values)
    preds = model.predict(arr)
    # preds is shape (1, n_targets)
    preds = preds[0]

    return {TARGET_COLS[i]: float(preds[i]) for i in range(len(TARGET_COLS))}


@app.post("/api/submit")
def create_submission() -> Dict:
    """Run the bulk prediction on the `data/TestSet.csv` and return a
    submission file.

    This replicates the behavior of `src/predict.py` but is exposed over
    the API so that the same server powering the web UI can also build
    a full submission and save it under the project root as
    `submission.csv`.
    """
    if model is None or scaler is None or train_features is None:
        raise HTTPException(status_code=503, detail="Models not available")

    # load required files from disk
    test = pd.read_csv(str(BASE_DIR / "data" / "TestSet.csv"))
    sub = pd.read_csv(str(BASE_DIR / "data" / "SampleSubmission.csv"))
    mask = pd.read_csv(str(BASE_DIR / "data" / "TargetPred_To_Keep.csv"))

    # align test features with training features
    for col in train_features:
        if col not in test.columns:
            test[col] = 0
    X_test = test[train_features]
    X_test_scaled = scaler.transform(X_test)

    preds = model.predict(X_test_scaled)
    n_targets = sub.shape[1] - 1
    if preds.shape[1] != n_targets:
        preds = preds[:, :n_targets]

    sub.iloc[:, 1:] = preds
    sub.iloc[:, 1:] = sub.iloc[:, 1:] * mask.iloc[:, 1:].values
    outpath = "submission.csv"
    sub.to_csv(outpath, index=False)

    return {"status": "ok", "file": outpath}
