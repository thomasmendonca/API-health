from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import crud

router = APIRouter(prefix="/predictions", tags=["history"])

@router.get("/")
def list_predictions(skip: int = 0, limit: int = 1000, db: Session = Depends(get_db)):
    return crud.get_predictions(db, skip=skip, limit=limit)

@router.get("/{prediction_id}")
def get_prediction(prediction_id: int, db: Session = Depends(get_db)):
    pred = crud.get_prediction_by_id(db, prediction_id)
    if not pred:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return pred
