"""Tests de handlers. DB en memoria, LLM stubbeado donde hace falta."""

from datetime import date

import pytest

from src import db, handlers
from src.estado import GestorEstado
from src.llm import LLMError
from tests.conftest import FakeClienteLLM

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
    db.set_regla(conn, "pescado", 3)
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
        date(2025, 12, 1),
        cantidad=1,
        unidad="filetes",
        categoria="pescado",
    )
    db.add_medicamento(
        conn,
        "Ibuprofeno",
        date(2027, 8, 31),
        HOY,
        dosis="600mg",
        cantidad=2,
        categorias="dolor,fiebre,inflamacion",
    )
    db.add_medicamento(
        conn, "Loratadina", date(2026, 1, 31), HOY, cantidad=1, categorias="alergia"
    )
    return conn


# --- _es_confirmacion -------------------------------------------------------


@pytest.mark.parametrize(
    "mensaje",
    [
        "sí",
        "Sí",
        "SI",
        "dale",
        "ok",
        "confirmo",
        "¡Sí!",
        "Si!",
        "ok.",
        "¿dale?",
        "  venga,  ",
    ],
)
def test_es_confirmacion_acepta_variantes_con_signos(mensaje):
    assert handlers._es_confirmacion(mensaje)


@pytest.mark.parametrize(
    "mensaje",
    [
        "no",
        "¡No!",
        "sí pero mañana",
        "!!!",
        "",
        "   ",
        "okey no",
    ],
)
def test_es_confirmacion_rechaza_negativas_y_ruido(mensaje):
    assert not handlers._es_confirmacion(mensaje)


# --- consultar_alimento -----------------------------------------------------


def test_consultar_alimento_con_resultado(conn_con_datos):
    resp = handlers.consultar_alimento("pollo", conn_con_datos, HOY)
    assert "Pechuga de pollo" in resp
    assert "Sí" in resp


def test_consultar_alimento_sin_resultado(conn_con_datos):
    resp = handlers.consultar_alimento("helado", conn_con_datos, HOY)
    assert "helado" in resp
    assert "Sí" not in resp


def test_consultar_alimento_lista_todo(conn_con_datos):
    resp = handlers.consultar_alimento(None, conn_con_datos, HOY)
    assert "Pechuga de pollo" in resp
    assert "Merluza" in resp


def test_consultar_alimento_superado_aparece(conn_con_datos):
    # Merluza congelada en dic 2025, regla 3 meses → caducó en mar 2026.
    resp = handlers.consultar_alimento("merluza", conn_con_datos, HOY)
    assert "⚠️" in resp


def test_linea_alimento_formato_exacto(conn_con_datos):
    # Verifica que la coma entre fecha y estado no desaparezca (bug regresión).
    resp = handlers.consultar_alimento("pollo", conn_con_datos, HOY)
    # "· Pechuga de pollo (2 filetes) — congelado 12/04, N meses..."
    assert ", " in resp.split("congelado")[1]


def test_consultar_alimento_congelador_vacio(conn):
    resp = handlers.consultar_alimento(None, conn, HOY)
    assert "vacío" in resp


def test_consultar_alimento_filtra_por_ubicacion(conn_con_datos):
    """'¿qué hay en el frigo?' no debe devolver items del congelador."""
    resp = handlers.consultar_alimento(None, conn_con_datos, HOY, ubicacion="frigo")
    assert "Pechuga de pollo" not in resp
    assert "Merluza" not in resp
    assert "frigo" in resp
    assert "vacío" in resp


def test_consultar_alimento_busqueda_y_ubicacion_combinadas(conn_con_datos):
    """Pollo está en el congelador: buscarlo en el frigo no debe encontrarlo."""
    resp = handlers.consultar_alimento("pollo", conn_con_datos, HOY, ubicacion="frigo")
    assert "Pechuga de pollo" not in resp
    assert "frigo" in resp


# --- consultar_medicamento --------------------------------------------------


def test_consultar_medicamento_encontrado(conn_con_datos):
    resp = handlers.consultar_medicamento("dolor", conn_con_datos, HOY)
    assert "Ibuprofeno" in resp
    assert "Sí" in resp


def test_consultar_medicamento_no_encontrado(conn_con_datos):
    resp = handlers.consultar_medicamento("tos", conn_con_datos, HOY)
    assert "tos" in resp
    assert "Sí" not in resp


def test_consultar_medicamento_caducado_aparece_con_aviso(conn_con_datos):
    # Loratadina caduca 31/01/2026, HOY es 01/06/2026 → caducada.
    resp = handlers.consultar_medicamento("alergia", conn_con_datos, HOY)
    assert "⚠️" in resp


def test_consultar_medicamento_sin_sintoma(conn_con_datos):
    resp = handlers.consultar_medicamento(None, conn_con_datos, HOY)
    assert "entendí" in resp.lower()


# ---------------------------------------------------------------------------
# Escritura: añadir alimento
# ---------------------------------------------------------------------------


@pytest.fixture
def estado():
    return GestorEstado()


def _datos_alimento(nombre, cantidad=1, unidad=None, fecha_caduca=None, ubicacion=None, tipo_frigo=None):
    """Datos como los devuelve `analizar_mensaje` (tool calling estricto)."""
    return {
        "items": [
            {
                "nombre": nombre,
                "cantidad": cantidad,
                "unidad": unidad,
                "ubicacion": ubicacion,
                "tipo_frigo": tipo_frigo,
                "fecha_caduca": fecha_caduca,
            }
        ]
    }


def _llm_alimento(nombre, categoria, meses=None):
    return FakeClienteLLM(
        categorias={nombre: categoria},
        meses={categoria: meses} if meses is not None else {},
    )


def test_anadir_alimento_sin_fecha_regla_existente_pide_confirmacion(conn, estado):
    db.set_regla(conn, "carne", 4)
    llm = _llm_alimento("pollo", "carne")
    resp = handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo"), 1, estado, conn, llm, HOY
    )
    assert "¿Correcto?" in resp
    assert "4 mes" in resp
    assert estado.get(1) is not None


def test_anadir_alimento_sin_fecha_regla_nueva_guarda_y_pide_confirmacion(conn, estado):
    llm = _llm_alimento("pollo", "carne", meses=4)
    resp = handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo"), 1, estado, conn, llm, HOY
    )
    assert "¿Correcto?" in resp
    assert db.get_meses_regla(conn, "carne") == 4


def test_anadir_alimento_sin_fecha_llm_no_sabe_guarda_sin_fecha(conn, estado):
    llm = _llm_alimento("kimchi", "otros", meses=None)
    resp = handlers.iniciar_anadir_alimento(
        _datos_alimento("kimchi"), 1, estado, conn, llm, HOY
    )
    assert "sin fecha" in resp.lower()
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "kimchi")) == 1


def test_anadir_alimento_con_fecha_guarda_directamente(conn, estado):
    llm = FakeClienteLLM(categorias={"merluza": "pescado"})
    datos = _datos_alimento(
        "merluza", cantidad=2, unidad="filetes", fecha_caduca="2026-08-15"
    )
    resp = handlers.iniciar_anadir_alimento(datos, 1, estado, conn, llm, HOY)
    assert "Añadido" in resp
    assert "01/09/2026" in resp  # hoy(01/06) + ceil(75días/30) = 3 meses → 01/09
    assert estado.get(1) is None
    filas = db.buscar_alimentos(conn, "merluza")
    assert len(filas) == 1 and filas[0]["cantidad"] == 2


@pytest.mark.parametrize("cantidad", [0, -2, None])
def test_anadir_alimento_cantidad_invalida_se_normaliza_a_uno(conn, estado, cantidad):
    db.set_regla(conn, "carne", 4)
    llm = _llm_alimento("pollo", "carne")
    handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo", cantidad=cantidad), 1, estado, conn, llm, HOY
    )
    assert estado.get(1)["datos"]["cantidad"] == 1


def test_anadir_alimento_confirmar_guarda_en_bd(conn, estado):
    db.set_regla(conn, "carne", 4)
    llm = _llm_alimento("pollo", "carne")
    handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo"), 1, estado, conn, llm, HOY
    )
    resp = handlers.continuar_anadir_alimento(
        "sí", 1, estado, conn, "esperando_confirmacion", estado.get(1)["datos"],
        cliente_llm=FakeClienteLLM(), hoy=HOY,
    )
    assert "Añadido" in resp
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "pollo")) == 1


def test_anadir_alimento_cancelar_no_guarda(conn, estado):
    db.set_regla(conn, "carne", 4)
    llm = _llm_alimento("pollo", "carne")
    handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo"), 1, estado, conn, llm, HOY
    )
    resp = handlers.continuar_anadir_alimento(
        "no", 1, estado, conn, "esperando_confirmacion", estado.get(1)["datos"],
        cliente_llm=FakeClienteLLM(), hoy=HOY,
    )
    assert "cancelado" in resp.lower()
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "pollo")) == 0


def test_anadir_alimento_dos_items_directos_se_encadenan(conn, estado):
    """Dos sobras al frigo en un solo mensaje: ambas se añaden sin preguntas."""
    llm = FakeClienteLLM(
        categorias={"pure de patata": "verdura", "tupper de pollo al curry": "carne"}
    )
    datos = {
        "items": [
            {"nombre": "pure de patata", "cantidad": 1, "unidad": None,
             "ubicacion": "frigo", "tipo_frigo": "sobra", "fecha_caduca": None},
            {"nombre": "tupper de pollo al curry", "cantidad": 1, "unidad": None,
             "ubicacion": "frigo", "tipo_frigo": "sobra", "fecha_caduca": None},
        ]
    }
    resp = handlers.iniciar_anadir_alimento(datos, 1, estado, conn, llm, HOY)
    assert "pure de patata" in resp.lower()
    assert "tupper de pollo al curry" in resp.lower()
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "pure de patata")) == 1
    assert len(db.buscar_alimentos(conn, "tupper de pollo al curry")) == 1


def test_anadir_alimento_dos_items_primero_con_confirmacion(conn, estado):
    """Item 1 necesita confirmación (congelador sin regla): el flujo espera,
    los items_pendientes se guardan en estado para procesar al confirmar."""
    llm = FakeClienteLLM(
        categorias={"merluza": "pescado", "pure de patata": "verdura"},
        meses={"pescado": 3},
    )
    datos = {
        "items": [
            {"nombre": "merluza", "cantidad": 1, "unidad": None,
             "ubicacion": None, "tipo_frigo": None, "fecha_caduca": None},
            {"nombre": "pure de patata", "cantidad": 1, "unidad": None,
             "ubicacion": "frigo", "tipo_frigo": "sobra", "fecha_caduca": None},
        ]
    }
    resp = handlers.iniciar_anadir_alimento(datos, 1, estado, conn, llm, HOY)
    assert "¿Correcto?" in resp
    assert estado.get(1) is not None
    assert len(estado.get(1)["datos"]["items_pendientes"]) == 1

    # Al confirmar, se guarda merluza y se procesa el pure de patata
    resp2 = handlers.continuar_anadir_alimento(
        "sí", 1, estado, conn, "esperando_confirmacion", estado.get(1)["datos"],
        cliente_llm=llm, hoy=HOY,
    )
    assert "Añadido" in resp2
    assert "pure de patata" in resp2.lower()
    assert estado.get(1) is None
    assert len(db.buscar_alimentos(conn, "merluza")) == 1
    assert len(db.buscar_alimentos(conn, "pure de patata")) == 1


def test_anadir_alimento_llm_caido_devuelve_sistema_caido(conn, estado):
    class _LLMCaido:
        def inferir_categoria(self, _):
            raise LLMError()

    resp = handlers.iniciar_anadir_alimento(
        _datos_alimento("pollo"), 1, estado, conn, _LLMCaido(), HOY
    )
    assert "caído" in resp
    assert estado.get(1) is None


# ---------------------------------------------------------------------------
# Escritura: añadir medicamento
# ---------------------------------------------------------------------------

DATOS_IBUPROFEN = {"nombre": "ibuprofeno", "cantidad": 2, "dosis": "600mg"}


def _llm_medicamento(nombre, descripcion):
    return FakeClienteLLM(descripciones={nombre: descripcion})


def test_anadir_medicamento_con_descripcion_pide_confirmacion(conn, estado):
    llm = _llm_medicamento(
        "ibuprofeno",
        {"para_que_sirve": "alivia el dolor", "categorias": "dolor,fiebre"},
    )
    resp = handlers.iniciar_anadir_medicamento(
        DATOS_IBUPROFEN, 1, estado, conn, llm, HOY
    )
    assert "¿Correcto?" in resp
    assert "alivia" in resp
    assert estado.get(1)["paso"] == "esperando_confirmacion_descripcion"


def test_anadir_medicamento_sin_descripcion_pide_para_que_sirve(conn, estado):
    llm = _llm_medicamento(
        "ibuprofeno",
        {"para_que_sirve": None, "categorias": ""},
    )
    resp = handlers.iniciar_anadir_medicamento(
        DATOS_IBUPROFEN, 1, estado, conn, llm, HOY
    )
    assert "¿Para qué sirve?" in resp
    assert estado.get(1)["paso"] == "esperando_descripcion_manual"


def test_anadir_medicamento_flujo_completo(conn, estado):
    llm = _llm_medicamento(
        "ibuprofeno",
        {"para_que_sirve": "alivia el dolor", "categorias": "dolor,fiebre"},
    )
    # Paso 1: arranca
    handlers.iniciar_anadir_medicamento(DATOS_IBUPROFEN, 1, estado, conn, llm, HOY)
    datos = estado.get(1)["datos"]
    # Paso 2: confirma descripción
    resp = handlers.continuar_anadir_medicamento(
        "sí", 1, estado, conn, "esperando_confirmacion_descripcion", datos
    )
    assert "¿Cuándo caduca?" in resp
    assert estado.get(1)["paso"] == "esperando_fecha_caducidad"
    # Paso 3: proporciona fecha
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_anadir_medicamento(
        "08/2027", 1, estado, conn, "esperando_fecha_caducidad", datos
    )
    assert "Añadido" in resp
    assert "08/2027" in resp or "31/08/2027" in resp
    assert estado.get(1) is None
    filas = db.buscar_medicamentos_por_nombre(conn, "ibuprofeno")
    assert len(filas) == 1 and filas[0]["cantidad"] == 2


def test_anadir_medicamento_fecha_invalida_pide_de_nuevo(conn, estado):
    llm = _llm_medicamento(
        "ibuprofeno",
        {"para_que_sirve": "alivia el dolor", "categorias": "dolor"},
    )
    handlers.iniciar_anadir_medicamento(DATOS_IBUPROFEN, 1, estado, conn, llm, HOY)
    datos = estado.get(1)["datos"]
    handlers.continuar_anadir_medicamento(
        "sí", 1, estado, conn, "esperando_confirmacion_descripcion", datos
    )
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_anadir_medicamento(
        "no sé cuándo", 1, estado, conn, "esperando_fecha_caducidad", datos
    )
    assert "formato" in resp.lower() or "MM/AAAA" in resp
    assert estado.get(1) is not None


def test_anadir_medicamento_saltar_descripcion(conn, estado):
    llm = _llm_medicamento("x", {"para_que_sirve": None, "categorias": ""})
    datos = {"nombre": "x", "cantidad": 1, "dosis": None}
    handlers.iniciar_anadir_medicamento(datos, 1, estado, conn, llm, HOY)
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_anadir_medicamento(
        "saltar", 1, estado, conn, "esperando_descripcion_manual", datos
    )
    assert "¿Cuándo caduca?" in resp


# ---------------------------------------------------------------------------
# Escritura: quitar
# ---------------------------------------------------------------------------


def _datos_quitar(nombre, cantidad=None, ubicacion=None):
    """Datos como los devuelve `analizar_mensaje` para la intención quitar."""
    return {"items": [{"nombre": nombre, "cantidad": cantidad, "ubicacion": ubicacion}]}


@pytest.fixture
def conn_con_merluza(conn):
    db.add_alimento(
        conn,
        "Merluza",
        date(2026, 5, 1),
        cantidad=2,
        unidad="filetes",
        categoria="pescado",
    )
    return conn


@pytest.fixture
def conn_con_merluza_unica(conn):
    db.add_alimento(
        conn,
        "Merluza",
        date(2026, 5, 1),
        cantidad=1,
        unidad="filetes",
        categoria="pescado",
    )
    return conn


def test_quitar_parcial_pide_confirmacion(conn_con_merluza, estado):
    resp = handlers.iniciar_quitar(
        _datos_quitar("merluza", cantidad=1), 1, estado, conn_con_merluza, HOY
    )
    assert "Quedará" in resp
    assert "¿Confirmas?" in resp


def test_quitar_ultimo_avisa_eliminar(conn_con_merluza_unica, estado):
    resp = handlers.iniciar_quitar(
        _datos_quitar("merluza"), 1, estado, conn_con_merluza_unica, HOY
    )
    assert "eliminará" in resp.lower()
    assert "¿Confirmas?" in resp


def test_quitar_confirmar_parcial_actualiza_cantidad(conn_con_merluza, estado):
    handlers.iniciar_quitar(
        _datos_quitar("merluza", cantidad=1), 1, estado, conn_con_merluza, HOY
    )
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_quitar("sí", 1, estado, conn_con_merluza, datos)
    assert "Actualizado" in resp
    filas = db.buscar_alimentos(conn_con_merluza, "merluza")
    assert filas[0]["cantidad"] == 1


def test_quitar_confirmar_ultimo_elimina_fila(conn_con_merluza_unica, estado):
    handlers.iniciar_quitar(
        _datos_quitar("merluza"), 1, estado, conn_con_merluza_unica, HOY
    )
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_quitar("sí", 1, estado, conn_con_merluza_unica, datos)
    assert "Eliminado" in resp
    assert len(db.buscar_alimentos(conn_con_merluza_unica, "merluza")) == 0


def test_quitar_cancelar_no_modifica_bd(conn_con_merluza, estado):
    handlers.iniciar_quitar(
        _datos_quitar("merluza", cantidad=1), 1, estado, conn_con_merluza, HOY
    )
    datos = estado.get(1)["datos"]
    resp = handlers.continuar_quitar("no", 1, estado, conn_con_merluza, datos)
    assert "cancelado" in resp.lower()
    assert db.buscar_alimentos(conn_con_merluza, "merluza")[0]["cantidad"] == 2


def test_quitar_no_encontrado_devuelve_mensaje(conn, estado):
    resp = handlers.iniciar_quitar(_datos_quitar("atún"), 1, estado, conn, HOY)
    assert "atún" in resp or "encontré" in resp.lower()
    assert estado.get(1) is None


def test_quitar_cantidad_negativa_no_aumenta_stock(conn_con_merluza, estado):
    """Regresión señalada en review: cant_actual - (-2) sumaría stock. Un
    negativo se normaliza a None = quitar todo (pide confirmación igualmente)."""
    handlers.iniciar_quitar(
        _datos_quitar("merluza", cantidad=-2), 1, estado, conn_con_merluza, HOY
    )
    op = estado.get(1)["datos"]["operaciones"][0]
    assert op["nueva_cantidad"] == 0
    # Nada se escribe en BD sin confirmación.
    assert db.buscar_alimentos(conn_con_merluza, "merluza")[0]["cantidad"] == 2


def test_quitar_sin_items_es_no_entendido(conn_con_merluza, estado):
    """El LLM respondió pero no identificó items: no es 'sistema caído'."""
    resp = handlers.iniciar_quitar({"items": []}, 1, estado, conn_con_merluza, HOY)
    assert "caído" not in resp
    assert estado.get(1) is None
    assert db.buscar_alimentos(conn_con_merluza, "merluza")[0]["cantidad"] == 2


@pytest.fixture
def conn_con_pollo_dos_sitios(conn):
    """Mismo término de búsqueda ('pollo') matchea en dos ubicaciones."""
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
        "Pollo asado",
        HOY,
        cantidad=1,
        unidad="tupper",
        ubicacion="frigo",
        fecha_caducidad=date(2026, 6, 4),
    )
    return conn


def test_quitar_ambiguo_sin_ubicacion(conn_con_pollo_dos_sitios, estado):
    """Sin ubicación, 'pollo' matchea congelador y frigo: ambiguo."""
    resp = handlers.iniciar_quitar(
        _datos_quitar("pollo"), 1, estado, conn_con_pollo_dos_sitios, HOY
    )
    assert "varios" in resp.lower()
    assert estado.get(1) is None


def test_quitar_resuelve_ambiguedad_con_ubicacion(conn_con_pollo_dos_sitios, estado):
    """'quita el pollo del frigo' usa ubicacion para desambiguar."""
    resp = handlers.iniciar_quitar(
        _datos_quitar("pollo", ubicacion="frigo"),
        1,
        estado,
        conn_con_pollo_dos_sitios,
        HOY,
    )
    assert "varios" not in resp.lower()
    assert "Pollo asado" in resp
    assert estado.get(1) is not None


# --- _parsear_fecha_corta ---------------------------------------------------


def test_parsear_fecha_corta_dia_futuro_mismo_mes():
    hoy = date(2026, 6, 16)
    assert handlers._parsear_fecha_corta("25/06", hoy) == date(2026, 6, 25)


def test_parsear_fecha_corta_dia_pasado_mismo_mes_avanza_anio():
    """Bug: 'DD/MM' con día ya pasado del mismo mes debe ir al año siguiente."""
    hoy = date(2026, 6, 16)
    assert handlers._parsear_fecha_corta("10/06", hoy) == date(2027, 6, 10)


def test_parsear_fecha_corta_mes_futuro_mismo_anio():
    hoy = date(2026, 6, 16)
    assert handlers._parsear_fecha_corta("15/08", hoy) == date(2026, 8, 15)


def test_parsear_fecha_corta_mes_pasado_avanza_anio():
    hoy = date(2026, 6, 16)
    assert handlers._parsear_fecha_corta("01/03", hoy) == date(2027, 3, 1)


def test_quitar_no_encontrado_con_ubicacion_menciona_el_sitio(
    conn_con_pollo_dos_sitios, estado
):
    """'quita el pollo de la despensa': no está ahí, el mensaje lo dice."""
    resp = handlers.iniciar_quitar(
        _datos_quitar("pollo", ubicacion="despensa"),
        1,
        estado,
        conn_con_pollo_dos_sitios,
        HOY,
    )
    assert "despensa" in resp
    assert estado.get(1) is None
