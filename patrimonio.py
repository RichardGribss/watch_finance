import pandas as pd
from utils import ARQUIVO, PATRIMONIO_ARQUIVO

def calcular_patrimonio():
    """Calcula e salva o patrimônio acumulado mês a mês."""
    df = pd.read_csv(ARQUIVO, parse_dates=["data"])
    df["mes"] = df["data"].dt.to_period("M")

    resumo = df.groupby(["mes", "categoria"])["valor"].sum().unstack(fill_value=0)
    if "Renda" not in resumo.columns:
        resumo["Renda"] = 0

    resumo["gastos_total"] = resumo.drop(columns=["Renda"], errors="ignore").sum(axis=1)
    resumo["renda_total"] = resumo["Renda"]
    resumo["patrimonio_mes"] = resumo["renda_total"] - resumo["gastos_total"]
    resumo["patrimonio_acumulado"] = resumo["patrimonio_mes"].cumsum()

    resumo_patrimonio = resumo.reset_index()[["mes", "patrimonio_acumulado"]]
    resumo_patrimonio.columns = ["mes", "patrimonio"]
    resumo_patrimonio.to_csv(PATRIMONIO_ARQUIVO, index=False)

    return resumo

def relatorio_patrimonio():
    """Mostra a evolução do patrimônio em formato tabular com variação percentual."""
    resumo = calcular_patrimonio()
    resumo["variacao_%"] = resumo["patrimonio_acumulado"].pct_change() * 100

    print("\n🏦 --- Relatório de Patrimônio ---")
    print(resumo[["patrimonio_acumulado", "variacao_%"]].round(2))
