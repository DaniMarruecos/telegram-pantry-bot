"""Tests del dispatcher. Verifica el enrutado de extremo a extremo:
texto de entrada → respuesta correcta. LLM stubbeado, DB en memoria."""

from datetime import date

import pytest

from src import db, dispatcher
from src.estado import GestorEstado
from src.llm import LLMError
from tests.conftest import FakeClienteLLM

HOY = date(2026, 6, 1)
MSG_ANADIR = "añade pollo"
MSG_ANADIR_MED = "añade ibuprofeno 600, 2 cajas"
MSG_QUITAR = "quita la merluza"


@pytest.fixture
def conn():
    c = db.conectar(":memory:")
    db.init_db(c)
    yield c
    c.close()


@pytest.fixture
def conn_con_datos(conn):
    db.set_regla(conn, "carne", 4)
    db.add_alimento(
        conn,
        "Pechuga de pollo",
        date(2026, 4, 12),
        cantidad=2,
        unidad="filetes",
        categoria="carne",
    )
    db.add_alimento(
        conn,
        "Merluza",
        date(2026, 5, 1),
        cantidad=2,
        unidad="filetes",
        categoria="pescado",
    )
    db.add_medicamento(
        conn,
        "Ibuprofeno",
        date(2027, 8, 31),
        HOY,
        dosis="600mg",
        categorias="dolor,fiebre",
    )
    return conn


@pytest.fixture
def estado():
    return GestorEstado()


def _llm_lectura(intencion, datos=None):
    """LLM mínimo solo para intenciones de lectura."""

    class _Fake:
        def analizar_mensaje(self, mensaje):
            return {"intencion": intencion, "datos": datos or {}}

    return _Fake()


def _llm_anadir_alimento(nombre="pollo", categoria="carne", meses=4):
    return FakeClienteLLM(
        analisis={
            MSG_ANADIR: {
                "intencion": "anadir_alimento",
                "datos": {
                    "items": [
                        {
                            "nombre": nombre,
                            "cantidad": 1,
                            "unidad": None,
                            "ubicacion": None,
                            "tipo_frigo": None,
                            "fecha_caduca": None,
                        }
                    ]
                },
            }
        },
        categorias={nombre: categoria},
        meses={categoria: meses},
    )


def _llm_quitar(nombre="merluza"):
    return FakeClienteLLM(
        analisis={
            MSG_QUITAR: {
                "intencion": "quitar",
                "datos": {"items": [{"nombre": nombre, "cantidad": None}]},
            }
        },
    )


MSG_QUITAR_FRIGO = "quita el pollo del frigo"


def _llm_quitar_con_ubicacion(nombre, ubicacion, mensaje=MSG_QUITAR_FRIGO):
    return FakeClienteLLM(
        analisis={
            mensaje: {
                "intencion": "quitar",
                "datos": {
                    "items": [
                        {"nombre": nombre, "cantidad": None, "ubicacion": ubicacion}
                    ]
                },
            }
        },
    )


# --- enrutado correcto: lectura ---------------------------------------------


def test_consultar_alimento_llega_al_handler(conn_con_datos, estado):
    resp = dispatcher.procesar_mensaje(
        "¿hay pollo?",
        1,
        conn_con_datos,
        _llm_lectura("consultar_alimento", {"busqueda": "pollo"}),
        HOY,
        estado=estado,
    )
    assert "Pechuga de pollo" in resp


def test_consultar_alimento_ubicacion_sin_busqueda_lista_todo(conn_con_datos, estado):
    """'¿qué queda en el congelador?': ubicación en su campo, búsqueda null."""
    resp = dispatcher.procesar_mensaje(
        "¿qué queda en el congelador?",
        1,
        conn_con_datos,
        _llm_lectura(
            "consultar_alimento", {"ubicacion": "congelador", "busqueda": None}
        ),
        HOY,
        estado=estado,
    )
    assert "Pechuga de pollo" in resp
    assert "Merluza" in resp


def test_consultar_alimento_frigo_no_devuelve_congelador(conn_con_datos, estado):
    """'¿qué hay en la nevera?': los items del congelador no deben aparecer."""
    resp = dispatcher.procesar_mensaje(
        "¿qué hay en la nevera?",
        1,
        conn_con_datos,
        _llm_lectura("consultar_alimento", {"ubicacion": "frigo", "busqueda": None}),
        HOY,
        estado=estado,
    )
    assert "Pechuga de pollo" not in resp
    assert "Merluza" not in resp
    assert "frigo" in resp


def test_consultar_medicamento_llega_al_handler(conn_con_datos, estado):
    resp = dispatcher.procesar_mensaje(
        "¿tengo algo para el dolor?",
        1,
        conn_con_datos,
        _llm_lectura("consultar_medicamento", {"sintoma": "dolor"}),
        HOY,
        estado=estado,
    )
    assert "Ibuprofeno" in resp


def test_no_entendido_devuelve_ayuda(conn, estado):
    resp = dispatcher.procesar_mensaje(
        "cuéntame un chiste",
        1,
        conn,
        _llm_lectura("no_entendido"),
        HOY,
        estado=estado,
    )
    assert "Añadir" in resp or "entendí" in resp.lower()


# --- enrutado correcto: escritura -------------------------------------------


def test_anadir_alimento_arranca_flujo(conn, estado):
    llm = _llm_anadir_alimento()
    resp = dispatcher.procesar_mensaje(MSG_ANADIR, 1, conn, llm, HOY, estado=estado)
    assert "¿Correcto?" in resp
    assert estado.get(1) is not None


def test_anadir_alimento_confirmar_guarda_en_bd(conn, estado):
    llm = _llm_anadir_alimento()
    dispatcher.procesar_mensaje(MSG_ANADIR, 1, conn, llm, HOY, estado=estado)
    resp = dispatcher.procesar_mensaje("sí", 1, conn, llm, HOY, estado=estado)
    assert "Añadido" in resp
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "pollo")) == 1


def test_anadir_alimento_cancelar_limpia_estado(conn, estado):
    llm = _llm_anadir_alimento()
    dispatcher.procesar_mensaje(MSG_ANADIR, 1, conn, llm, HOY, estado=estado)
    resp = dispatcher.procesar_mensaje("no", 1, conn, llm, HOY, estado=estado)
    assert "cancelado" in resp.lower()
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "pollo")) == 0


def test_quitar_arranca_flujo(conn_con_datos, estado):
    llm = _llm_quitar()
    resp = dispatcher.procesar_mensaje(
        MSG_QUITAR, 1, conn_con_datos, llm, HOY, estado=estado
    )
    assert "¿Confirmas?" in resp
    assert estado.get(1) is not None


def test_quitar_confirmar_elimina_de_bd(conn_con_datos, estado):
    llm = _llm_quitar()
    dispatcher.procesar_mensaje(MSG_QUITAR, 1, conn_con_datos, llm, HOY, estado=estado)
    resp = dispatcher.procesar_mensaje("sí", 1, conn_con_datos, llm, HOY, estado=estado)
    assert "liminado" in resp or "ctualizado" in resp
    assert estado.get(1) is None


def test_quitar_con_ubicacion_no_confunde_con_otro_sitio(conn_con_datos, estado):
    """'quita el pollo del frigo': no debe quedarse ambiguo con la pechuga
    de pollo del congelador, aunque ambas casen con 'pollo'."""
    db.add_alimento(
        conn_con_datos,
        "Pollo asado",
        HOY,
        cantidad=1,
        unidad="tupper",
        ubicacion="frigo",
        fecha_caducidad=date(2026, 6, 4),
    )
    resp = dispatcher.procesar_mensaje(
        MSG_QUITAR_FRIGO,
        1,
        conn_con_datos,
        _llm_quitar_con_ubicacion("pollo", "frigo"),
        HOY,
        estado=estado,
    )
    assert "Pollo asado" in resp
    assert "¿Confirmas?" in resp
    assert "varios" not in resp.lower()


# --- invariante: LLM caído → sistema caído (nunca inventa) ------------------


def test_llm_caido_devuelve_sistema_caido(conn, estado):
    class _LLMCaido:
        def analizar_mensaje(self, _):
            raise LLMError("API caída")

    resp = dispatcher.procesar_mensaje(
        "¿hay pollo?", 1, conn, _LLMCaido(), HOY, estado=estado
    )
    assert "caído" in resp


def test_llm_caido_en_handler_escritura(conn, estado):
    class _LLMCaidoEnCategoria:
        def analizar_mensaje(self, _):
            return {
                "intencion": "anadir_alimento",
                "datos": {
                    "items": [
                        {
                            "nombre": "pollo",
                            "cantidad": 1,
                            "unidad": None,
                            "ubicacion": None,
                            "tipo_frigo": None,
                            "fecha_caduca": None,
                        }
                    ]
                },
            }

        def inferir_categoria(self, _):
            raise LLMError("API caída")

    resp = dispatcher.procesar_mensaje(
        MSG_ANADIR, 1, conn, _LLMCaidoEnCategoria(), HOY, estado=estado
    )
    assert "caído" in resp
    assert estado.get(1) is None


# --- flujo continua ignorando al LLM (no re-clasifica) ----------------------


def test_flujo_activo_no_relama_llm(conn, estado):
    """Con flujo activo, el dispatcher no llama a analizar_mensaje."""
    llm = _llm_anadir_alimento()
    dispatcher.procesar_mensaje(MSG_ANADIR, 1, conn, llm, HOY, estado=estado)

    class _LLMQueNuncaDebeUsarse:
        def analizar_mensaje(self, _):
            raise AssertionError("No debería llamarse al LLM con flujo activo")

    dispatcher.procesar_mensaje(
        "sí", 1, conn, _LLMQueNuncaDebeUsarse(), HOY, estado=estado
    )
    # Si llegamos aquí sin AssertionError, el dispatcher leyó el estado correctamente


# --- hoy inyectable ---------------------------------------------------------


def test_hoy_inyectable_afecta_resultado(conn_con_datos, estado):
    hoy_futuro = date(2030, 1, 1)
    resp = dispatcher.procesar_mensaje(
        "¿hay pollo?",
        1,
        conn_con_datos,
        _llm_lectura("consultar_alimento", {"busqueda": "pollo"}),
        hoy_futuro,
        estado=estado,
    )
    assert "⚠️" in resp
