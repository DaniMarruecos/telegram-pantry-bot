"""Fixtures de test compartidas.

Principio del harness: el LLM se stubea, nunca se llama de verdad en tests.
Hay dos niveles de doble:

- `fake_openai`: imita el cliente OpenAI de bajo nivel (`chat.completions.create`).
  Sirve para testear `src/llm.py` (construcción de prompt, parseo, errores).
- `fake_cliente_llm`: imita la interfaz pública de `ClienteLLM`. Sirve para
  testear capas superiores (handlers) con intenciones/categorías predefinidas.
"""
import pytest


# --- Doble de bajo nivel: cliente OpenAI ------------------------------------

class _FakeMessage:
    def __init__(self, content):
        self.content = content


class _FakeChoice:
    def __init__(self, content):
        self.message = _FakeMessage(content)


class _FakeCompletion:
    def __init__(self, content):
        self.choices = [_FakeChoice(content)]


class _FakeCompletions:
    def __init__(self, content=None, error=None):
        self._content = content
        self._error = error
        self.llamadas = []

    def create(self, **kwargs):
        self.llamadas.append(kwargs)
        if self._error is not None:
            raise self._error
        return _FakeCompletion(self._content)


class _FakeChat:
    def __init__(self, completions):
        self.completions = completions


class FakeOpenAI:
    """Doble del cliente OpenAI. Devuelve `content` fijo o lanza `error`."""

    def __init__(self, content=None, error=None):
        self.chat = _FakeChat(_FakeCompletions(content=content, error=error))


@pytest.fixture
def fake_openai():
    """Devuelve la fábrica; el test la instancia con su `content` o `error`."""
    return FakeOpenAI


# --- Doble de alto nivel: ClienteLLM ----------------------------------------

class FakeClienteLLM:
    """Imita la interfaz pública de `src.llm.ClienteLLM` con respuestas fijas.

    Registra las llamadas en `self.calls` para poder hacer aserciones.
    """

    def __init__(
        self,
        analisis=None,
        intenciones=None,
        categorias=None,
        meses=None,
        descripciones=None,
        alimentos_parseados=None,
        medicamentos_parseados=None,
        quitar_parseado=None,
    ):
        # `analisis`: {mensaje: {"intencion":..., "entidad":...}}
        self.analisis = analisis or {}
        self.intenciones = intenciones or {}
        self.categorias = categorias or {}
        self.meses = meses or {}
        self.descripciones = descripciones or {}
        # `alimentos_parseados`: {mensaje: {"nombre":..., "cantidad":..., ...}}
        self.alimentos_parseados = alimentos_parseados or {}
        # `medicamentos_parseados`: {mensaje: {"nombre":..., "cantidad":..., "dosis":...}}
        self.medicamentos_parseados = medicamentos_parseados or {}
        # `quitar_parseado`: {mensaje: {"items": [...]}}
        self.quitar_parseado = quitar_parseado or {}
        self.calls = []

    def analizar_mensaje(self, mensaje):
        self.calls.append(("analizar_mensaje", mensaje))
        return self.analisis.get(
            mensaje, {"intencion": "no_entendido", "entidad": None}
        )

    def clasificar_intencion(self, mensaje):
        self.calls.append(("clasificar_intencion", mensaje))
        return self.intenciones.get(mensaje, {"intencion": "no_entendido"})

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

    def parsear_alimento(self, mensaje):
        self.calls.append(("parsear_alimento", mensaje))
        return self.alimentos_parseados.get(
            mensaje,
            {"nombre": "alimento", "cantidad": 1, "unidad": None, "fecha_caduca": None},
        )

    def parsear_medicamento(self, mensaje):
        self.calls.append(("parsear_medicamento", mensaje))
        return self.medicamentos_parseados.get(
            mensaje,
            {"nombre": "medicamento", "cantidad": 1, "dosis": None},
        )

    def parsear_quitar(self, mensaje):
        self.calls.append(("parsear_quitar", mensaje))
        return self.quitar_parseado.get(
            mensaje,
            {"items": [{"nombre": "item", "cantidad": None}]},
        )


@pytest.fixture
def fake_cliente_llm():
    return FakeClienteLLM
