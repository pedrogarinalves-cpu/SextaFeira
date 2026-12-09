from unittest.mock import patch

from src.core.engenho import EngenhoSextaFeira


def test_roteamento_comando_sair() -> None:
    """Verifica se a opção '0' retorna False para encerrar o sistema."""
    # O patch simula a classe TechDevSim para não exigir chave de API durante o teste
    with patch("src.core.engenho.TechDevSim"):
        engenho = EngenhoSextaFeira()
        resultado = engenho.rotear_comando("0")
        assert resultado is False


def test_roteamento_opcao_invalida() -> None:
    """Verifica se uma opção inexistente mantém o loop ativo (retorna True)."""
    with patch("src.core.engenho.TechDevSim"):
        engenho = EngenhoSextaFeira()
        resultado = engenho.rotear_comando("99")
        assert resultado is True