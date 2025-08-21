from fastapi import FastAPI, HTTPException, Depends
from app.schemas import HeartInput, PredictResponse
from pathlib import Path
import joblib, pandas as pd
from app.db import Base, engine, get_db
from app.models import Prediction
from sqlalchemy.orm import Session

app = FastAPI(title="Heart Risk API")

# cria a tabela 'predictions' automaticamente se não existir
Base.metadata.create_all(bind=engine)

MODEL_PATH = Path("models/model.pkl")
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": MODEL_PATH.exists()}

@app.post("/predict", response_model=PredictResponse)
def predict(payload: HeartInput, db: Session = Depends(get_db)):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Modelo não carregado. Treine e salve em models/model.pkl."
        )

    # transforma entrada em DataFrame
    X = pd.DataFrame([payload.model_dump()])

    # calcula probabilidade e rótulo
    proba = float(model.predict_proba(X)[:, 1][0])  # entre 0 e 1
    label = int(proba >= 0.5)                       # 0 ou 1

    # cria registro no banco
    rec = Prediction(
        **payload.model_dump(),  # expande os campos do input
        label=label,
        proba=proba
    )
    db.add(rec)
    db.commit()

    return PredictResponse(label=label, proba=proba)


from typing import List

@app.get("/predictions")
def list_predictions(limit: int = 10, db: Session = Depends(get_db)):
    """
    Retorna as últimas predições salvas no banco.
    - `limit`: número de registros a retornar (padrão = 10)
    """
    rows = (
        db.query(Prediction)
        .order_by(Prediction.id.desc())
        .limit(limit)
        .all()
    )

    # transforma em dicionários pra JSON
    results = [
        {
            "id": r.id,
            "created_at": r.created_at,
            "age": r.age,
            "sex": r.sex,
            "cp": r.cp,
            "trestbps": r.trestbps,
            "chol": r.chol,
            "fbs": r.fbs,
            "restecg": r.restecg,
            "thalach": r.thalach,
            "exang": r.exang,
            "oldpeak": r.oldpeak,
            "slope": r.slope,
            "ca": r.ca,
            "thal": r.thal,
            "label": r.label,
            "proba": r.proba,
        }
        for r in rows
    ]
    return results
