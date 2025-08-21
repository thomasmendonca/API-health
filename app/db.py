# app/db.py
# Responsável por:
# - Ler a URL do banco do .env
# - Criar o "engine" (conexão com o Postgres)
# - Criar "SessionLocal" (sessões para usar no FastAPI)
# - Criar a "Base" (classe base para os models)
# - Fornecer a dependência get_db() que abre/fecha sessão por requisição

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Carrega variáveis do .env (na raiz do projeto)
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL não encontrado no .env")

# Engine: conexão com o Postgres
# pool_pre_ping=True ajuda a evitar conexões mortas em tempos ociosos
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# SessionLocal: fábrica de sessões (cada request usa uma sessão)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Base: classe base para seus models (tabelas)
Base = declarative_base()

# Dependência para o FastAPI (injeção no endpoint):
# abre a sessão no início da request e fecha no final
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
