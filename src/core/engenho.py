from src.modules.tech_devsim import TechDevSim


class EngenhoSextaFeira:
    def __init__(self) -> None:
        self.modulo_tech = TechDevSim()

    def rotear_comando(self, opcao: str) -> bool:
        if opcao == "1":
            self.modulo_tech.iniciar_sessao_codigo()
        elif opcao == "2":
            print("\n🏢 [PRODUCTIVITY] — Módulo em construção!\n")
        elif opcao == "3":
            print("\n💰 [FINANCIAL_QA] — Módulo em construção!\n")
        elif opcao == "0":
            print("\n⚡ Desligando sistemas da Sexta-Feira. Até logo!")
            return False
        else:
            print("\n⚠️ Opção inválida. Escolha um número do painel.\n")

        return True