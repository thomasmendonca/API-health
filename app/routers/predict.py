from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import HeartInput, PredictResponse
from app.db import get_db
from app import crud
from app.services import predict_risk

router = APIRouter(prefix="/predict", tags=["predict"])

@router.post("/", response_model=PredictResponse)
def predict(payload: HeartInput, db: Session = Depends(get_db)):
    try:
        label, proba = predict_risk(payload.model_dump())
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))

    # salvar no banco
    crud.create_prediction(db, payload, label, proba)

    return PredictResponse(label=label, proba=proba)
