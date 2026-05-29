"""Fixtures de test compartidas.

Principio del harness: el LLM se stubea, nunca se llama de verdad en tests.
Cuando exista `src/llm.py`, esta fixture sustituirá a ese cliente.
"""
import pytest


class FakeLLM:
    """Doble de prueba del cliente LLM.

    Devuelve respuestas predefinidas en vez de llamar a la API. Registra las
    llamadas en `self.calls` para poder hacer aserciones sobre ellas.

    Uso::

        def test_algo(fake_llm):
            llm = fake_llm({"¿hay pollo?": {"intencion": "consultar_alimento"}})
            assert llm.clasificar("¿hay pollo?")["intencion"] == "consultar_alimento"
    """

    def __init__(self, respuestas=None):
        self.respuestas = respuestas or {}
        self.calls = []

    def clasificar(self, mensaje):
        self.calls.append(mensaje)
        return self.respuestas.get(mensaje, {"intencion": "no_entendido"})


@pytest.fixture
def fake_llm():
    """Devuelve la fábrica; el test la instancia con sus respuestas."""
    return FakeLLM
