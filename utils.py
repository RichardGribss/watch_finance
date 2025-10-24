import os
import csv

ARQUIVO = "movimentacoes.csv"
PATRIMONIO_ARQUIVO = "patrimonio.csv"

def inicializar_arquivos():
    """Garante que os arquivos CSV existam com cabeçalhos."""
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, mode="w", newline="", encoding="utf-8") as arquivo:
            csv.writer(arquivo).writerow(["data", "hora", "categoria", "valor", "tipo"])
    if not os.path.exists(PATRIMONIO_ARQUIVO):
        with open(PATRIMONIO_ARQUIVO, mode="w", newline="", encoding="utf-8") as arquivo:
            csv.writer(arquivo).writerow(["mes", "patrimonio"])
