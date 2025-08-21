from fastapi import FastAPI
from app.db import Base, engine
from app.routers import health, predict, history
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Heart Risk API")

# cria tabelas no banco, se não existirem
Base.metadata.create_all(bind=engine)

# inclui as rotas
app.include_router(health.router)
app.include_router(predict.router)
app.include_router(history.router)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # libera tudo no dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)