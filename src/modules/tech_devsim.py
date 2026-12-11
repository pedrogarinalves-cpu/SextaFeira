import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()


class TechDevSim:
    """Copiloto de desenvolvimento integrado à API Gemini."""

    def __init__(self) -> None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Chave GEMINI_API_KEY não encontrada no arquivo .env")

        self.client = genai.Client(api_key=api_key)
        self.instrucao_sistema = (
            "Você é o módulo TECH_DEVSIM da assistente Sexta-Feira. "
            "Atue como um Engenheiro de Software Sênior especialista em Python "
            "(PEP 8, Type Hints). Ajude o usuário a programar, corrigir bugs e "
            "estudar desenvolvimento de software. Seja direto, didático e "
            "entregue código limpo."
        )
        self.chat = self.client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction=self.instrucao_sistema,
                temperature=0.3,
            ),
        )

    def _ler_arquivo_local(self, caminho_str: str) -> str | None:
        caminho = Path(caminho_str.strip())

        if not caminho.exists() or not caminho.is_file():
            print(f"\n⚠️ Arquivo não encontrado: '{caminho}'")
            return None

        try:
            return caminho.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as erro:
            print(f"\n❌ Erro ao ler o arquivo: {erro}")
            return None

    def iniciar_sessao_codigo(self) -> None:
        """Inicia a conversa interativa com o copiloto de código."""
        print("\n💻 [TECH_DEVSIM ATIVADO] — Copiloto de Código.")
        print("Dicas de uso:")
        print("  • Digite 'ler src/main.py' para eu analisar um arquivo do projeto.")
        print("  • Digite 'sair' para voltar ao menu principal.\n")

        while True:
            entrada = input("Você > ").strip()

            if entrada.lower() in ["sair", "exit", "voltar"]:
                print("Encerrando sessão do TECH_DEVSIM...\n")
                break

            if not entrada:
                continue

            prompt_final = entrada

            if entrada.lower().startswith("ler "):
                caminho_arquivo = entrada[4:].strip()
                conteudo = self._ler_arquivo_local(caminho_arquivo)

                if conteudo is None:
                    continue

                pergunta = input(
                    "O que devo fazer com esse arquivo? (Enter para revisão geral) > "
                ).strip()
                instrucao = (
                    pergunta
                    if pergunta
                    else "Revise este código, aponte bugs e melhorias de PEP 8."
                )
                prompt_final = (
                    f"{instrucao}\n\nArquivo `{caminho_arquivo}`:\n"
                    f"```python\n{conteudo}\n```"
                )

            print("\n⚡ Sexta-Feira pensando...")
            try:
                resposta = self.chat.send_message(prompt_final)
                print(f"\n🤖 Sexta-Feira:\n{resposta.text}\n")
                print("-" * 60)
            except APIError as erro:
                print(f"\n❌ Erro na comunicação com a IA: {erro}\n")
