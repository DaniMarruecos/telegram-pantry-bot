"""Tests de handlers de lectura. DB en memoria, sin LLM."""
from datetime import date

import pytest

from src import db, handlers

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
    db.add_alimento(conn, "Pechuga de pollo", date(2026, 4, 12),
                    cantidad=2, unidad="filetes", categoria="carne")
    db.add_alimento(conn, "Merluza", date(2025, 12, 1),
                    cantidad=1, unidad="filetes", categoria="pescado")
    db.add_medicamento(conn, "Ibuprofeno", date(2027, 8, 31), HOY,
                       dosis="600mg", cantidad=2, categorias="dolor,fiebre,inflamacion")
    db.add_medicamento(conn, "Loratadina", date(2026, 1, 31), HOY,
                       cantidad=1, categorias="alergia")
    return conn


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


def test_consultar_alimento_congelador_vacio(conn):
    resp = handlers.consultar_alimento(None, conn, HOY)
    assert "vacío" in resp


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
