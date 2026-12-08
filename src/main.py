from src.core.engenho import EngenhoSextaFeira


def exibir_banner() -> None:
    print("=" * 60)
    print("⚡ MOTOR DE SEXTA-FEIRA — V1 CLI")
    print("=" * 60)


def main() -> None:
    try:
        engenho = EngenhoSextaFeira()
    except ValueError as erro:
        print(f"\n❌ Falha na inicialização: {erro}")
        return

    exibir_banner()

    executando = True
    while executando:
        print("Painel de Controle:")
        print("[1] 💻 TECH_DEVSIM (Copiloto de Código & Arquitetura)")
        print("[2] 🏢 PRODUCTIVITY (Tarefas e Atas)")
        print("[3] 💰 FINANCIAL_QA (Controle Financeiro)")
        print("[0] ❌ Sair")

        escolha = input("\nSelecione um módulo > ").strip()
        executando = engenho.rotear_comando(escolha)


if __name__ == "__main__":
    main()