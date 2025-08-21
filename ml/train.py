# ml/train.py
# ------------------------------------------------------------
# Objetivo:
# 1. Ler data/heart.csv
# 2. Inverter a label (target): agora 1 = risco, 0 = sem risco
# 3. Pré-processar os dados (escalar numéricos + one-hot em categóricos)
# 4. Treinar Logistic Regression para classificação binária
# 5. Avaliar com ROC-AUC e F1
# 6. Salvar o PIPELINE completo em models/model.pkl
# ------------------------------------------------------------

from pathlib import Path
import pandas as pd
import joblib

# Módulos de ML do scikit-learn
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, f1_score

# ---------- 1) Caminhos ----------
DATA_PATH = Path("data/heart.csv")       # coloque o CSV aqui
MODEL_PATH = Path("models/model.pkl")    # a API vai carregar este arquivo
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

# ---------- 2) Ler dados ----------
if not DATA_PATH.exists():
    raise SystemExit(f"⚠️ Coloque seu dataset em {DATA_PATH}")

df = pd.read_csv(DATA_PATH)

# Verificação básica: precisamos da coluna 'target'
if "target" not in df.columns:
    raise SystemExit("⚠️ O CSV precisa ter a coluna 'target' (0/1).")

# 🚨 Inverter a label
# Original: 0 = doença, 1 = saudável
# Agora:   0 = sem risco, 1 = risco
df["target"] = df["target"].apply(lambda x: 1 if x == 0 else 0)

# ---------- 3) Separar features (X) e alvo (y) ----------
y = df["target"]
X = df.drop(columns=["target"])

# ---------- 4) Definir colunas ----------
num_cols = ["age", "trestbps", "chol", "thalach", "oldpeak", "ca"]
cat_cols = ["sex", "cp", "fbs", "restecg", "exang", "slope", "thal"]

# ---------- 5) Pré-processamento ----------
preprocess = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ],
    remainder="drop",
)

# ---------- 6) Modelo ----------
clf = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"  # ajuda caso haja desbalanceamento entre 0 e 1
)

# ---------- 7) Pipeline ----------
pipe = Pipeline(steps=[
    ("prep", preprocess),
    ("clf", clf)
])

# ---------- 8) Split treino/teste ----------
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42
)

# ---------- 9) Treinar ----------
pipe.fit(X_tr, y_tr)

# ---------- 10) Avaliar ----------
proba = pipe.predict_proba(X_te)[:, 1]  # probabilidade da classe positiva (1 = risco)
pred = (proba >= 0.5).astype(int)       # converte em rótulo 0/1

auc = roc_auc_score(y_te, proba)
f1  = f1_score(y_te, pred)

print({
    "ROC_AUC": round(auc, 4),
    "F1": round(f1, 4)
})

# ---------- 11) Salvar ----------
joblib.dump(pipe, MODEL_PATH)
print(f"✅ Modelo salvo em: {MODEL_PATH.resolve()}")
