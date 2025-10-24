import csv
import os
from datetime import datetime
from utils import ARQUIVO

def calcular_media_gastos():
    """Calcula a média dos gastos existentes no CSV."""
    if not os.path.exists(ARQUIVO):
        return 0

    with open(ARQUIVO, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        gastos = [float(l["valor"]) for l in leitor if l["tipo"] == "Gasto"]

    return sum(gastos) / len(gastos) if gastos else 0


def adicionar_movimentacao():
    """Registra uma nova movimentação no CSV e alerta se o gasto for alto."""
    print("\n--- Nova Movimentação ---")
    categoria = input("Categoria (ex: Alimentação, Transporte, Lazer, Renda, etc): ").capitalize()
    valor = float(input("Valor: R$ "))
    tipo = "Renda" if categoria.lower() == "renda" else "Gasto"

    agora = datetime.now()
    data = agora.strftime("%Y-%m-%d")
    hora = agora.strftime("%H:%M")

    # Registrar no CSV
    with open(ARQUIVO, mode="a", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerow([data, hora, categoria, f"{valor:.2f}", tipo])

    print(f"✅ Movimentação registrada: {categoria} - R$ {valor:.2f}")

    # --- Alerta se o gasto for muito alto ---
    if tipo == "Gasto":
        media = calcular_media_gastos()
        if media > 0 and valor > media * 1.5:
            print(f"⚠️ Alerta: Este gasto (R$ {valor:.2f}) está acima da média de gastos (R$ {media:.2f}).")


def listar_movimentacoes():
    """Exibe as 10 últimas movimentações."""
    if not os.path.exists(ARQUIVO):
        print("\nNenhuma movimentação registrada ainda.")
        return

    print("\n--- Movimentações Recentes ---")
    with open(ARQUIVO, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in list(leitor)[-10:]:
            print(f"{linha['data']} {linha['hora']} | {linha['categoria']:<12} | {linha['tipo']:<6} | R$ {linha['valor']}")
