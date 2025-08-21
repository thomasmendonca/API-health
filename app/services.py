from pathlib import Path
import pandas as pd
import joblib

MODEL_PATH = Path("ml/model.pkl")
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

def predict_risk(input_data: dict):
    if model is None:
        raise RuntimeError("Modelo não carregado. Treine e salve em ml/model.pkl.")
    
    X = pd.DataFrame([input_data])
    proba = float(model.predict_proba(X)[:, 1][0])  # 0..1
    label = int(proba >= 0.5)                       # 0 ou 1
    return label, proba
