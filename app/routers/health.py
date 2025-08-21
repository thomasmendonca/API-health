from fastapi import APIRouter
from app.services import model, MODEL_PATH

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/")
def health():
    return {"status": "ok", "model_loaded": MODEL_PATH.exists()}
