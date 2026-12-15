import json
from pathlib import Path
from typing import Any


class Productivity:
    def __init__(self, caminho_arquivo: str = "data/tarefas.json") -> None:
        self.arquivo = Path(caminho_arquivo)
        self.arquivo.parent.mkdir(parents=True, exist_ok=True)
        self.tarefas: list[dict[str, Any]] = self._carregar_tarefas()

    def _carregar_tarefas(self) -> list[dict[str, Any]]:
        if not self.arquivo.exists():
            return []

        try:
            with self.arquivo.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

    def _salvar_tarefas(self) -> None:
        with self.arquivo.open("w", encoding="utf-8") as f:
            json.dump(self.tarefas, f, indent=2, ensure_ascii=False)

    def adicionar_tarefa(self, titulo: str) -> None:
        titulo_limpo = titulo.strip()
        if not titulo_limpo:
            raise ValueError("O título da tarefa não pode ficar vazio.")

        self.tarefas.append({"titulo": titulo_limpo, "concluida": False})
        self._salvar_tarefas()

    def concluir_tarefa(self, numero: int) -> None:
        indice = numero - 1
        if indice < 0 or indice >= len(self.tarefas):
            raise ValueError("Número de tarefa inexistente.")

        self.tarefas[indice]["concluida"] = True
        self._salvar_tarefas()

    def iniciar_sessao(self) -> None:
        while True:
            print("\n🏢 [PRODUCTIVITY — TAREFAS]")
            print("[1] Nova tarefa | [2] Listar | [3] Concluir | [0] Voltar")
            opcao = input("Escolha > ").strip()

            if opcao == "0":
                break
            elif opcao == "1":
                titulo = input("Descrição da tarefa: ")
                try:
                    self.adicionar_tarefa(titulo)
                    print("✅ Tarefa salva!")
                except ValueError as erro:
                    print(f"⚠️ {erro}")
            elif opcao == "2":
                self._exibir_lista()
            elif opcao == "3":
                self._exibir_lista()
                try:
                    num = int(input("Número da tarefa concluída: "))
                    self.concluir_tarefa(num)
                    print("✅ Tarefa marcada como concluída!")
                except ValueError as erro:
                    print(f"⚠️ Entrada inválida: {erro}")
            else:
                print("⚠️ Opção inválida.")

    def _exibir_lista(self) -> None:
        if not self.tarefas:
            print("\nNenhuma tarefa cadastrada.")
            return

        print("\nLista de Tarefas:")
        for i, item in enumerate(self.tarefas, start=1):
            status = "✔" if item["concluida"] else " "
            print(f"{i}. [{status}] {item['titulo']}")