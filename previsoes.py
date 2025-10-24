import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from utils import ARQUIVO
from patrimonio import calcular_patrimonio

def previcoes_financeiras():
    """Gera previsões, alertas e gráficos financeiros inteligentes com resumo mensal detalhado."""
    resumo = calcular_patrimonio()

    # Calcular métricas auxiliares
    resumo["porcentagem_gastos_renda"] = (resumo["gastos_total"] / resumo["renda_total"]) * 100
    correlacao = resumo["renda_total"].corr(resumo["gastos_total"]) if resumo["renda_total"].nunique() > 1 else 0

    print(f"\n📊 Correlação entre renda e gastos: {correlacao:.2f}")

    # --- Exibir resumo mensal detalhado ---
    print("\n📅 Renda e Gastos Mensais:")
    for mes, linha in resumo.iterrows():
        print(f"  - {mes}: 💰 Renda = R$ {linha['renda_total']:.2f} | 💸 Gastos = R$ {linha['gastos_total']:.2f}")

    # --- Modelo de regressão ---
    X = resumo[["renda_total"]].values
    y = resumo["gastos_total"].values
    modelo = LinearRegression()

    if len(resumo) > 1:
        modelo.fit(X, y)
        renda_atual = resumo["renda_total"].iloc[-1]
        previsao_atual = modelo.predict([[renda_atual]])[0]

        # Projeção simples para o próximo mês (usando tendência)
        renda_proxima = renda_atual * 1.02
        previsao_proximo = modelo.predict([[renda_proxima]])[0]

        print(f"\n🔮 Previsão de gastos (mês atual): R$ {previsao_atual:.2f}")
        print(f"🔮 Previsão de gastos (próximo mês): R$ {previsao_proximo:.2f}")
    else:
        previsao_atual = previsao_proximo = 0

    # --- Métricas e alertas ---
    mes_atual = resumo.index[-1]
    gasto_atual = resumo.loc[mes_atual, "gastos_total"]
    renda_atual = resumo.loc[mes_atual, "renda_total"]
    media_gastos = resumo["gastos_total"].mean()
    patrimonio_atual = resumo["patrimonio_acumulado"].iloc[-1]
    media_patrimonio = resumo["patrimonio_acumulado"].mean()

    print(f"\n📅 Mês atual: {mes_atual}")
    print(f"💰 Gasto atual: R$ {gasto_atual:.2f}")
    print(f"💸 Renda: R$ {renda_atual:.2f}")
    print(f"📈 Média de gastos: R$ {media_gastos:.2f}")
    print(f"🏦 Patrimônio acumulado: R$ {patrimonio_atual:.2f}")

    # --- Comparações adicionais ---
    if len(resumo) > 1:
        gasto_anterior = resumo["gastos_total"].iloc[-2]
        diferenca_mes = gasto_atual - gasto_anterior
        status_mes = "mais" if diferenca_mes > 0 else "menos"
        print(f"📊 Comparado ao mês passado, você gastou R$ {abs(diferenca_mes):.2f} {status_mes}.")
    else:
        print("ℹ️ Sem dados do mês anterior para comparação.")

    if previsao_atual > 0:
        diferenca_prev = gasto_atual - previsao_atual
        if abs(diferenca_prev) < (0.05 * previsao_atual):
            print("✅ Seu gasto ficou dentro da previsão do mês atual.")
        elif diferenca_prev > 0:
            print(f"⚠️ Você gastou R$ {abs(diferenca_prev):.2f} a mais do que o previsto.")
        else:
            print(f"🎯 Você gastou R$ {abs(diferenca_prev):.2f} a menos do que o previsto.")

    # --- Alertas financeiros ---
    if gasto_atual > renda_atual:
        print("🚨 ALERTA: Gastos superaram a renda!")
    elif gasto_atual > media_gastos * 1.2:
        print("⚠️ Gastos acima da média.")
    else:
        print("✅ Gastos dentro do esperado.")

    if patrimonio_atual < media_patrimonio * 0.8:
        print("⚠️ ALERTA: Patrimônio abaixo da média!")
    elif patrimonio_atual <= 0:
        print("🚨 ALERTA CRÍTICO: Patrimônio zerado ou negativo!")
    else:
        print("💹 Patrimônio estável ou crescente.")

    # --- Categorias com mais gastos (mês atual) ---
    df = pd.read_csv(ARQUIVO)
    df["data"] = pd.to_datetime(df["data"])
    df["mes"] = df["data"].dt.to_period("M").astype(str)

    mes_filtro = str(mes_atual)
    gastos_mes = df[(df["tipo"] == "Gasto") & (df["mes"] == mes_filtro)]

    if not gastos_mes.empty:
        top_categorias = (
            gastos_mes.groupby("categoria")["valor"]
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )
        print("\n🏷️ Top 3 Categorias de Gasto no Mês:")
        for cat, val in top_categorias.items():
            print(f"   - {cat}: R$ {val:.2f}")
    else:
        print("\nℹ️ Nenhum gasto encontrado para o mês atual.")

    # --- Gráficos ---
    plt.figure(figsize=(8, 4))
    plt.bar(resumo.index.astype(str), resumo["renda_total"], label="Renda", alpha=0.7)
    plt.bar(resumo.index.astype(str), resumo["gastos_total"], label="Gastos", alpha=0.7)
    plt.title("💸 Renda x Gastos Mensais")
    plt.xlabel("Mês")
    plt.ylabel("Valor (R$)")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show(block=False)

    plt.figure(figsize=(8, 4))
    plt.plot(resumo.index.astype(str), resumo["patrimonio_acumulado"],
             marker="o", color="green", label="Patrimônio")
    plt.title("🏦 Evolução do Patrimônio Acumulado")
    plt.axhline(media_patrimonio, color="gray", linestyle="--", label="Média")
    plt.legend()
    plt.tight_layout()
    plt.show(block=False)

    plt.figure(figsize=(6, 4))
    valores = [previsao_atual, gasto_atual]
    labels = ["Previsão de Gastos", "Gasto Real"]
    cores = ["orange", "red"]
    plt.bar(labels, valores, color=cores, alpha=0.8)
    plt.title(f"📊 Comparativo - Mês Atual ({mes_atual})")
    plt.ylabel("Valor (R$)")
    for i, v in enumerate(valores):
        plt.text(i, v + (v * 0.01), f"R$ {v:.2f}", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.show(block=False)

    input("\nPressione ENTER para fechar os gráficos...")
    plt.close('all')
