"""Fixtures de test compartidas.

Principio del harness: el LLM se stubea, nunca se llama de verdad en tests.
Hay dos niveles de doble:

- `fake_openai`: imita el cliente OpenAI de bajo nivel (Responses API,
  `responses.create`). Sirve para testear `src/llm.py` (tools, parseo, errores).
- `fake_cliente_llm`: imita la interfaz pública de `ClienteLLM`. Sirve para
  testear capas superiores (handlers/dispatcher) con análisis predefinidos.
"""

import json
from types import SimpleNamespace

import pytest


# --- Doble de bajo nivel: cliente OpenAI (Responses API) ---------------------


def tool_call(nombre, argumentos=None):
    """Item de salida que imita una function_call de la Responses API."""
    return SimpleNamespace(
        type="function_call",
        name=nombre,
        arguments=json.dumps(argumentos or {}),
    )


class _FakeRespuesta:
    """Imita el objeto respuesta de `responses.create`."""

    def __init__(self, output=None, output_text=None):
        self.output = output or []
        self.output_text = output_text


class _FakeResponses:
    def __init__(self, respuesta=None, error=None):
        self._respuesta = respuesta
        self._error = error
        self.llamadas = []

    def create(self, **kwargs):
        self.llamadas.append(kwargs)
        if self._error is not None:
            raise self._error
        return self._respuesta


class FakeOpenAI:
    """Doble del cliente OpenAI (Responses API).

    - `tool`: nombre del tool que "elige" el modelo (+ `argumentos`).
    - `datos`: dict que devuelve como JSON en `output_text` (formato schema).
    - `texto`: `output_text` crudo (para simular respuestas rotas).
    - `error`: excepción a lanzar (API caída).
    """

    def __init__(
        self,
        tool=None,
        argumentos=None,
        datos=None,
        texto=None,
        error=None,
        output=None,
    ):
        if output is None:
            output = [tool_call(tool, argumentos)] if tool else []
        if datos is not None:
            texto = json.dumps(datos)
        respuesta = _FakeRespuesta(output=output, output_text=texto)
        self.responses = _FakeResponses(respuesta=respuesta, error=error)


@pytest.fixture
def fake_openai():
    """Devuelve la fábrica; el test la instancia con su escenario."""
    return FakeOpenAI


# --- Doble de alto nivel: ClienteLLM ----------------------------------------


class FakeClienteLLM:
    """Imita la interfaz pública de `src.llm.ClienteLLM` con respuestas fijas.

    Registra las llamadas en `self.calls` para poder hacer aserciones.
    """

    def __init__(
        self,
        analisis=None,
        categorias=None,
        meses=None,
        descripciones=None,
    ):
        # `analisis`: {mensaje: {"intencion": ..., "datos": {...}}}
        self.analisis = analisis or {}
        self.categorias = categorias or {}
        self.meses = meses or {}
        self.descripciones = descripciones or {}
        self.calls = []

    def analizar_mensaje(self, mensaje):
        self.calls.append(("analizar_mensaje", mensaje))
        return self.analisis.get(mensaje, {"intencion": "no_entendido", "datos": {}})

    def inferir_categoria(self, nombre_alimento):
        self.calls.append(("inferir_categoria", nombre_alimento))
        return self.categorias.get(nombre_alimento, "otros")

    def estimar_meses(self, categoria):
        self.calls.append(("estimar_meses", categoria))
        return self.meses.get(categoria)

    def describir_medicamento(self, nombre, dosis=None):
        self.calls.append(("describir_medicamento", nombre, dosis))
        return self.descripciones.get(
            nombre, {"para_que_sirve": None, "categorias": ""}
        )


@pytest.fixture
def fake_cliente_llm():
    return FakeClienteLLM
