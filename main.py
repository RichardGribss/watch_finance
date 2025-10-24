from utils import inicializar_arquivos
from movimentacoes import adicionar_movimentacao, listar_movimentacoes
from previsoes import previcoes_financeiras
from patrimonio import relatorio_patrimonio

def menu():
    inicializar_arquivos()

    while True:
        print("\n=== Sistema Financeiro Inteligente ===")
        print("1 - Adicionar movimentação")
        print("2 - Previsões financeiras e alertas")
        print("3 - Listar últimas movimentações")
        print("4 - Relatório de patrimônio")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_movimentacao()
        elif opcao == "2":
            previcoes_financeiras()
        elif opcao == "3":
            listar_movimentacoes()
        elif opcao == "4":
            relatorio_patrimonio()
        elif opcao == "5":
            print("👋 Saindo do sistema. Até mais!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
