"""Tests del dispatcher. Verifica el enrutado de extremo a extremo:
texto de entrada → respuesta correcta. LLM stubbeado, DB en memoria."""
from datetime import date

import pytest

from src import db, dispatcher
from src.llm import LLMError

HOY = date(2026, 6, 1)


@pytest.fixture
def conn():
    c = db.conectar(":memory:")
    db.init_db(c)
    yield c
    c.close()


@pytest.fixture
def conn_con_datos(conn):
    db.set_regla(conn, "carne", 4)
    db.add_alimento(conn, "Pechuga de pollo", date(2026, 4, 12),
                    cantidad=2, unidad="filetes", categoria="carne")
    db.add_medicamento(conn, "Ibuprofeno", date(2027, 8, 31), HOY,
                       dosis="600mg", categorias="dolor,fiebre")
    return conn


def _llm(intencion, entidad=None):
    """Crea un FakeClienteLLM que responde al primer mensaje con la intención dada."""
    class _Fake:
        def analizar_mensaje(self, mensaje):
            return {"intencion": intencion, "entidad": entidad}
    return _Fake()


# --- enrutado correcto ------------------------------------------------------

def test_consultar_alimento_llega_al_handler(conn_con_datos):
    resp = dispatcher.procesar_mensaje(
        "¿hay pollo?", 1, conn_con_datos, _llm("consultar_alimento", "pollo"), HOY
    )
    assert "Pechuga de pollo" in resp


def test_consultar_medicamento_llega_al_handler(conn_con_datos):
    resp = dispatcher.procesar_mensaje(
        "¿tengo algo para el dolor?", 1, conn_con_datos,
        _llm("consultar_medicamento", "dolor"), HOY,
    )
    assert "Ibuprofeno" in resp


def test_no_entendido_devuelve_ayuda(conn):
    resp = dispatcher.procesar_mensaje(
        "cuéntame un chiste", 1, conn, _llm("no_entendido"), HOY
    )
    assert "Añadir" in resp or "entendí" in resp.lower()


def test_funcion_pendiente_avisa(conn):
    resp = dispatcher.procesar_mensaje(
        "añade pollo", 1, conn, _llm("anadir_alimento", "pollo"), HOY
    )
    assert "pronto" in resp or "Añadir" in resp or "añad" in resp.lower()


# --- invariante: LLM caído → sistema caído (nunca inventa) ------------------

def test_llm_caido_devuelve_sistema_caido(conn):
    class _LLMCaido:
        def analizar_mensaje(self, _):
            raise LLMError("API caída")

    resp = dispatcher.procesar_mensaje("¿hay pollo?", 1, conn, _LLMCaido(), HOY)
    assert "caído" in resp


# --- hoy inyectable ---------------------------------------------------------

def test_hoy_inyectable_afecta_resultado(conn_con_datos):
    # Con HOY el pollo tiene tiempo restante; con un HOY futuro habrá caducado.
    hoy_futuro = date(2030, 1, 1)
    resp = dispatcher.procesar_mensaje(
        "¿hay pollo?", 1, conn_con_datos,
        _llm("consultar_alimento", "pollo"), hoy_futuro,
    )
    assert "⚠️" in resp
