import os
import pandas as pd

#### ETL dos dados

# ================================
# Extração
# ================================
df = pd.read_csv("data/sales.csv")
print(df.head())
print(df.shape)
print(df.dtypes)

# ================================
# Transformação dos dados
# ================================
df["data"] = pd.to_datetime(df["data"], errors="coerce")
df["mes"] = df["data"].dt.to_period("M").astype(str)
df["status"] = df["status"].str.strip().str.lower()
df = df.drop_duplicates()

df["receita"] = df["quantidade"] * df["preco_unitario"]

# ================================
# Carregando
# ================================

os.makedirs("data_processed", exist_ok=True)
df.to_csv("data_processed/sales_clean.csv", index=False, decimal=",", sep=";")
print("\n[Success] Os dados foram limpos e salvos em 'data_processed/sales_clean.csv'")