from pydantic import BaseModel

# Entrada (o que o usuário manda no /predict)
class HeartInput(BaseModel):
    age: int              # idade em anos
    sex: int              # 1 = homem, 0 = mulher
    cp: int               # tipo de dor no peito (0-3)
    trestbps: float       # pressão arterial em repouso (mmHg)
    chol: float           # colesterol sérico em mg/dl
    fbs: int              # glicemia em jejum > 120 mg/dl (1 = sim, 0 = não)
    restecg: int          # resultados do eletrocardiograma em repouso (0-2)
    thalach: float        # frequência cardíaca máxima atingida
    exang: int            # angina induzida por exercício (1 = sim, 0 = não)
    oldpeak: float        # depressão do ST induzida por exercício
    slope: int            # inclinação do segmento ST (0-2)
    ca: int               # número de vasos principais coloridos (0-3)
    thal: int             # exame de talassemia (0 = normal, 1 = fixo, 2 = reversível)

# Saída (o que a API devolve)
class PredictResponse(BaseModel):
    label: int    # 0 = sem risco, 1 = com risco
    proba: float  # probabilidade estimada entre 0 e 1
