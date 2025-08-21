from sqlalchemy.orm import Session
from app import models, schemas

def create_prediction(db: Session, input_data: schemas.HeartInput, label: int, proba: float):
    db_pred = models.Prediction(
        **input_data.model_dump(),
        label=label,
        proba=proba
    )
    db.add(db_pred)
    db.commit()
    db.refresh(db_pred)
    return db_pred

def get_predictions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Prediction).offset(skip).limit(limit).all()

def get_prediction_by_id(db: Session, prediction_id: int):
    return db.query(models.Prediction).filter(models.Prediction.id == prediction_id).first()
