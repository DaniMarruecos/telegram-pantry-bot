"""Tests de la capa de presentación. Solo formatea — no consulta BD."""

from datetime import date


from src.fechas import EstadoAlimento
from src import presentacion


def _fila(
    nombre, cantidad=1, unidad="filetes", fecha_cong="2026-04-12", categoria="carne"
):
    return {
        "nombre": nombre,
        "cantidad": cantidad,
        "unidad": unidad,
        "fecha_entrada": fecha_cong,
        "categoria": categoria,
    }


def _estado(meses_cong=1, tiene_regla=True, dias_restantes=30, superado=False):
    return EstadoAlimento(meses_cong, tiene_regla, dias_restantes, superado)


HOY = date(2026, 6, 1)

# --- linea_alimento ---------------------------------------------------------


def test_linea_alimento_con_tiempo_restante():
    linea = presentacion.linea_alimento(_fila("Pollo", 2), _estado(dias_restantes=31))
    assert "Pollo" in linea
    assert "2 filetes" in linea
    assert "1 mes restante" in linea


def test_linea_alimento_superado():
    linea = presentacion.linea_alimento(
        _fila("Merluza", 1), _estado(superado=True, dias_restantes=-5)
    )
    assert "⚠️" in linea
    assert "tiempo estimado superado" in linea


def test_linea_alimento_sin_regla():
    linea = presentacion.linea_alimento(
        _fila("Kimchi"), _estado(tiene_regla=False, dias_restantes=None)
    )
    assert "sin estimación" in linea
    assert "⚠️" not in linea


def test_linea_alimento_caduca_esta_semana():
    linea = presentacion.linea_alimento(
        _fila("Carne picada"), _estado(dias_restantes=3)
    )
    assert "semana" in linea


# --- respuesta_consultar_alimento -------------------------------------------


def test_respuesta_con_resultados():
    items = [(_fila("Pollo", 2), _estado())]
    resp = presentacion.respuesta_consultar_alimento(items, "pollo")
    assert resp.startswith("Sí:")
    assert "Pollo" in resp


def test_respuesta_sin_resultados_con_termino():
    resp = presentacion.respuesta_consultar_alimento([], "helado")
    assert "helado" in resp
    assert "Sí" not in resp


def test_respuesta_sin_resultados_sin_termino():
    resp = presentacion.respuesta_consultar_alimento([], None)
    assert "vacío" in resp


def test_respuesta_sin_resultados_con_ubicacion_frigo():
    resp = presentacion.respuesta_consultar_alimento([], None, ubicacion="frigo")
    assert "frigo" in resp
    assert "vacío" in resp


def test_respuesta_sin_resultados_termino_y_ubicacion():
    resp = presentacion.respuesta_consultar_alimento([], "leche", ubicacion="frigo")
    assert "leche" in resp
    assert "frigo" in resp


# --- respuesta_listar_alimentos ---------------------------------------------


def test_lista_agrupa_por_categoria():
    items = {
        "carne": [(_fila("Pollo"), _estado())],
        "pescado": [
            (
                _fila("Merluza", categoria="pescado"),
                _estado(superado=True, dias_restantes=-1),
            )
        ],
    }
    resp = presentacion.respuesta_listar_alimentos(items)
    assert "Carne" in resp
    assert "Pescado" in resp
    assert "Pollo" in resp
    assert "Merluza" in resp


def test_lista_vacia():
    assert "vacío" in presentacion.respuesta_listar_alimentos({})


def test_lista_vacia_con_ubicacion_frigo():
    resp = presentacion.respuesta_listar_alimentos({}, ubicacion="frigo")
    assert "frigo" in resp
    assert "vacío" in resp


# --- linea_medicamento ------------------------------------------------------


def _fila_med(nombre, dosis="600mg", cantidad=2, fecha_cad="2027-08-31"):
    return {
        "nombre": nombre,
        "dosis": dosis,
        "cantidad": cantidad,
        "fecha_caducidad": fecha_cad,
    }


def test_linea_medicamento_valido():
    linea = presentacion.linea_medicamento(_fila_med("Ibuprofeno"), HOY)
    assert "Ibuprofeno" in linea
    assert "600mg" in linea
    assert "31/08/2027" in linea
    assert "⚠️" not in linea


def test_linea_medicamento_caducado():
    linea = presentacion.linea_medicamento(
        _fila_med("Paracetamol", fecha_cad="2025-03-31"), HOY
    )
    assert "⚠️" in linea
    assert "caducado" in linea


# --- respuesta_consultar_medicamento ----------------------------------------


def test_respuesta_medicamento_con_resultados():
    filas = [_fila_med("Ibuprofeno")]
    resp = presentacion.respuesta_consultar_medicamento(filas, "dolor", HOY)
    assert resp.startswith("Sí:")
    assert "Ibuprofeno" in resp


def test_respuesta_medicamento_sin_resultados():
    resp = presentacion.respuesta_consultar_medicamento([], "tos", HOY)
    assert "tos" in resp
    assert "Sí" not in resp


# --- genéricas --------------------------------------------------------------


def test_respuesta_no_entendido():
    resp = presentacion.respuesta_no_entendido()
    assert "Añadir" in resp
    assert "Consultar" in resp
    assert "Quitar" in resp


def test_respuesta_sistema_caido():
    assert "caído" in presentacion.respuesta_sistema_caido()


# --- respuesta_no_encontrado_para_quitar -------------------------------------


def test_respuesta_no_encontrado_para_quitar_sin_ubicacion():
    resp = presentacion.respuesta_no_encontrado_para_quitar("atún")
    assert "atún" in resp
    assert "congelador" in resp
    assert "botiquín" in resp


def test_respuesta_no_encontrado_para_quitar_con_ubicacion():
    resp = presentacion.respuesta_no_encontrado_para_quitar("pollo", ubicacion="despensa")
    assert "pollo" in resp
    assert "despensa" in resp
    assert "botiquín" not in resp


# --- linea_alimento despensa ------------------------------------------------


def _fila_despensa(nombre, cantidad=1, unidad="botes", fecha_cong="2026-06-01"):
    return {
        "nombre": nombre,
        "cantidad": cantidad,
        "unidad": unidad,
        "fecha_entrada": fecha_cong,
        "categoria": "conservas",
        "ubicacion": "despensa",
    }


def test_linea_alimento_despensa_muestra_despensa():
    linea = presentacion.linea_alimento(
        _fila_despensa("Lentejas"), _estado(tiene_regla=False, dias_restantes=None)
    )
    assert "despensa" in linea
    assert "Lentejas" in linea
    assert "congelado" not in linea


def test_linea_alimento_despensa_sin_regla():
    linea = presentacion.linea_alimento(
        _fila_despensa("Garbanzos"), _estado(tiene_regla=False, dias_restantes=None)
    )
    assert "sin estimación" in linea


# --- alerta_alimento_caducado -----------------------------------------------


def _fila_frigo(nombre, cantidad=1, unidad="tupper"):
    return {
        "nombre": nombre,
        "cantidad": cantidad,
        "unidad": unidad,
        "fecha_entrada": "2026-06-01",
        "ubicacion": "frigo",
        "fecha_caducidad": "2026-06-03",
    }


def test_alerta_alimento_caducado_contiene_nombre_y_quita():
    resp = presentacion.alerta_alimento_caducado(_fila_frigo("Caldo"))
    assert "Caldo" in resp
    assert "quita" in resp.lower()
    assert "frigo" in resp
    assert "⚠️" in resp
