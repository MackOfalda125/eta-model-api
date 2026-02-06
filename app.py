from fastapi import FastAPI
import xgboost as xgb
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from joblib import load
from pathlib import Path

app = FastAPI()

BASEDIR = Path(__file__).resolve().parent

@app.get("/")
def health():
    return {"status": "ok"}

# Load objects saved with joblib
feature_names = load(BASEDIR / 'feature_names.pkl')
label_encoders = load(BASEDIR / 'label_encoders.pkl')

# Load XGBoost model
model = xgb.Booster()
model.load_model(str(BASEDIR / 'model.json'))

@app.post("/predict")
async def predict(data: dict):
    # Convert input data to DataFrame
    df = pd.DataFrame([data])

    # Ensure all expected feature columns exist
    for col in feature_names:
        if col not in df:
            df[col] = None

    # Apply label encoding for categorical columns
    for col, encoder in label_encoders.items():
        if col in df:
            df[col] = df[col].astype(str)
            known_classes = set(encoder.classes_)
            df[col] = df[col].apply(lambda x: x if x in known_classes else 'UNKNOWN')
            df[col] = encoder.transform(df[col])

    # Reorder columns to match feature_names
    df = df[feature_names]

    # Create DMatrix for XGBoost and predict
    dmatrix = xgb.DMatrix(df)
    prediction = model.predict(dmatrix)[0]

    return {
        "CalculatedETA": float(prediction)
    }

@app.get("/expected-input")
async def expected_input():
    return {"columns": feature_names}