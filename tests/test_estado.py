"""Tests de GestorEstado."""

import time

import pytest

from src.estado import GestorEstado


@pytest.fixture
def g():
    return GestorEstado(timeout=600)


def test_get_sin_estado_devuelve_none(g):
    assert g.get(1) is None


def test_set_y_get_devuelve_estado(g):
    g.set(1, "anadir_alimento", "esperando_confirmacion", {"nombre": "pollo"})
    e = g.get(1)
    assert e is not None
    assert e["flujo"] == "anadir_alimento"
    assert e["paso"] == "esperando_confirmacion"
    assert e["datos"]["nombre"] == "pollo"


def test_set_sin_datos_usa_dict_vacio(g):
    g.set(1, "quitar", "esperando_confirmacion")
    assert g.get(1)["datos"] == {}


def test_limpiar_elimina_estado(g):
    g.set(1, "quitar", "esperando_confirmacion")
    g.limpiar(1)
    assert g.get(1) is None


def test_limpiar_usuario_inexistente_no_falla(g):
    g.limpiar(99)  # No debe lanzar excepción


def test_usuarios_aislados(g):
    g.set(1, "quitar", "esperando_confirmacion", {"x": 1})
    g.set(2, "anadir_alimento", "esperando_confirmacion", {"x": 2})
    assert g.get(1)["flujo"] == "quitar"
    assert g.get(2)["flujo"] == "anadir_alimento"
    g.limpiar(1)
    assert g.get(1) is None
    assert g.get(2) is not None


def test_estado_expirado_devuelve_none():
    g = GestorEstado(timeout=0)
    g.set(1, "quitar", "esperando_confirmacion")
    time.sleep(0.01)
    assert g.get(1) is None


def test_set_actualiza_timestamp(g):
    g.set(1, "quitar", "esperando_confirmacion")
    ts1 = g._estados[1]["timestamp"]
    time.sleep(0.01)
    g.set(1, "quitar", "esperando_confirmacion")
    ts2 = g._estados[1]["timestamp"]
    assert ts2 > ts1
