from decimal import Decimal
import pandas as pd

# ================================
# Regras de negócio
# ================================
def completed_orders(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["status"] == "concluido"].copy()

def total_revenue(df: pd.DataFrame) -> Decimal:
    validos = completed_orders(df)
    return float(validos["receita"].sum())

def total_orders(df: pd.DataFrame) -> int:
    return completed_orders(df)['pedido_id'].nunique()

def products_sold(df: pd.DataFrame) -> int:
    return int(completed_orders(df)["quantidade"].sum())

def unique_clients(df: pd.DataFrame) -> int:
    return completed_orders(df)["cliente_id"].nunique()

def average_ticket_value(df: pd.DataFrame) -> Decimal:
    pedidos = total_orders(df)
    if pedidos == 0:
        return 0.0
    return total_revenue(df) / pedidos

def cancellation_fee(df: pd.DataFrame) -> float:
    total = df["pedido_id"].nunique()
    cancelados = df.loc[
        df["status"] == "cancelado", "pedido_id"
    ].nunique()

    return (cancelados/total*100) if total else 0.0

def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    validos = completed_orders(df)
    return (
        validos.groupby("mes", as_index=False)["receita"].sum().sort_values("mes")
    )

def average_revenue_per_client(df: pd.DataFrame) -> float:
    clientes = unique_clients(df)
    return total_revenue(df) / clientes if clientes else 0.0