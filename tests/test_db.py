"""Tests de la capa de BD. Usan SQLite en memoria (sin tocar disco)."""

from datetime import date

import pytest

from src import db


@pytest.fixture
def conn():
    c = db.conectar(":memory:")
    db.init_db(c)
    yield c
    c.close()


# --- esquema y config -------------------------------------------------------


def test_init_crea_tablas(conn):
    tablas = {
        fila["name"]
        for fila in conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()
    }
    assert {"alimentos", "medicamentos", "reglas_caducidad", "config"} <= tablas


def test_init_siembra_hora_alertas(conn):
    assert db.get_config(conn, "hora_alertas") == "11:00"


def test_init_es_idempotente(conn):
    # Volver a inicializar no duplica ni pisa la config.
    db.set_config(conn, "hora_alertas", "09:30")
    db.init_db(conn)
    assert db.get_config(conn, "hora_alertas") == "09:30"


def test_config_set_get_y_ausente(conn):
    assert db.get_config(conn, "chat_id") is None
    db.set_config(conn, "chat_id", "12345")
    assert db.get_config(conn, "chat_id") == "12345"
    db.set_config(conn, "chat_id", "67890")
    assert db.get_config(conn, "chat_id") == "67890"


# --- alimentos --------------------------------------------------------------


def test_add_y_get_alimento(conn):
    id_ = db.add_alimento(
        conn,
        "Pechuga de pollo",
        date(2026, 4, 12),
        cantidad=2,
        unidad="filetes",
        categoria="carne",
    )
    fila = db.get_alimento(conn, id_)
    assert fila["nombre"] == "Pechuga de pollo"
    assert fila["cantidad"] == 2
    assert fila["unidad"] == "filetes"
    assert fila["categoria"] == "carne"
    assert fila["fecha_entrada"] == "2026-04-12"
    assert fila["alerta_7dias_enviada"] == 0


def test_alimento_ubicacion_por_defecto_congelador(conn):
    id_ = db.add_alimento(conn, "Guisantes", date(2026, 1, 1))
    assert db.get_alimento(conn, id_)["ubicacion"] == "congelador"


def test_alimento_ubicacion_explicita(conn):
    id_ = db.add_alimento(conn, "Leche", date(2026, 6, 1), ubicacion="frigo")
    assert db.get_alimento(conn, id_)["ubicacion"] == "frigo"


def test_buscar_alimentos_difuso_por_nombre(conn):
    db.add_alimento(conn, "Pechuga de pollo", date(2026, 4, 12), categoria="carne")
    db.add_alimento(conn, "Muslos de pollo", date(2026, 4, 28), categoria="carne")
    db.add_alimento(conn, "Merluza", date(2026, 5, 1), categoria="pescado")
    nombres = {f["nombre"] for f in db.buscar_alimentos(conn, "pollo")}
    assert nombres == {"Pechuga de pollo", "Muslos de pollo"}


def test_buscar_alimentos_por_categoria(conn):
    db.add_alimento(conn, "Merluza", date(2026, 5, 1), categoria="pescado")
    assert len(db.buscar_alimentos(conn, "pescado")) == 1


def test_buscar_alimentos_sin_coincidencias(conn):
    db.add_alimento(conn, "Merluza", date(2026, 5, 1), categoria="pescado")
    assert db.buscar_alimentos(conn, "helado") == []


def test_buscar_alimentos_filtra_por_ubicacion(conn):
    db.add_alimento(conn, "Yogur", date(2026, 6, 1), categoria="lacteo", ubicacion="frigo")
    db.add_alimento(
        conn, "Yogures congelados", date(2026, 6, 1), categoria="lacteo", ubicacion="congelador"
    )
    filas = db.buscar_alimentos(conn, "yogur", ubicacion="frigo")
    assert {f["nombre"] for f in filas} == {"Yogur"}


def test_listar_alimentos_filtra_por_ubicacion(conn):
    db.add_alimento(conn, "Pechuga de pollo", date(2026, 4, 12), categoria="carne")
    db.add_alimento(conn, "Yogur", date(2026, 6, 1), categoria="lacteo", ubicacion="frigo")
    assert {f["nombre"] for f in db.listar_alimentos(conn, ubicacion="frigo")} == {"Yogur"}
    assert len(db.listar_alimentos(conn)) == 2


def test_cambiar_cantidad_alimento(conn):
    id_ = db.add_alimento(conn, "Merluza", date(2026, 5, 1), cantidad=2)
    db.cambiar_cantidad_alimento(conn, id_, 1)
    assert db.get_alimento(conn, id_)["cantidad"] == 1


def test_eliminar_alimento(conn):
    id_ = db.add_alimento(conn, "Merluza", date(2026, 5, 1))
    db.eliminar_alimento(conn, id_)
    assert db.get_alimento(conn, id_) is None


def test_flags_alerta_alimento(conn):
    id_ = db.add_alimento(conn, "Carne picada", date(2026, 2, 1))
    assert [f["id"] for f in db.alimentos_pendientes_alerta(conn)] == [id_]
    db.marcar_alerta_alimento(conn, id_)
    assert db.alimentos_pendientes_alerta(conn) == []


# --- medicamentos -----------------------------------------------------------


def test_add_y_get_medicamento(conn):
    id_ = db.add_medicamento(
        conn,
        "Ibuprofeno",
        date(2027, 8, 31),
        date(2026, 6, 1),
        cantidad=2,
        dosis="600mg",
        categorias="dolor,fiebre,inflamacion",
        para_que_sirve="Analgésico y antiinflamatorio",
    )
    fila = db.get_medicamento(conn, id_)
    assert fila["nombre"] == "Ibuprofeno"
    assert fila["dosis"] == "600mg"
    assert fila["fecha_caducidad"] == "2027-08-31"
    assert fila["fecha_entrada"] == "2026-06-01"
    assert fila["alerta_caducidad_enviada"] == 0


def test_buscar_medicamento_por_sintoma(conn):
    db.add_medicamento(
        conn,
        "Ibuprofeno",
        date(2027, 8, 31),
        date(2026, 6, 1),
        categorias="dolor,fiebre,inflamacion",
    )
    db.add_medicamento(
        conn,
        "Loratadina",
        date(2027, 1, 31),
        date(2026, 6, 1),
        categorias="alergia",
    )
    nombres = {f["nombre"] for f in db.buscar_medicamentos_por_sintoma(conn, "dolor")}
    assert nombres == {"Ibuprofeno"}
    assert db.buscar_medicamentos_por_sintoma(conn, "tos") == []


def test_cambiar_cantidad_y_eliminar_medicamento(conn):
    id_ = db.add_medicamento(
        conn, "Paracetamol", date(2026, 3, 31), date(2026, 1, 1), cantidad=3
    )
    db.cambiar_cantidad_medicamento(conn, id_, 1)
    assert db.get_medicamento(conn, id_)["cantidad"] == 1
    db.eliminar_medicamento(conn, id_)
    assert db.get_medicamento(conn, id_) is None


def test_flags_alerta_medicamento(conn):
    id_ = db.add_medicamento(conn, "Ibuprofeno", date(2026, 6, 1), date(2026, 1, 1))
    assert [f["id"] for f in db.medicamentos_pendientes_alerta(conn)] == [id_]
    db.marcar_alerta_medicamento(conn, id_)
    assert db.medicamentos_pendientes_alerta(conn) == []


# --- reglas_caducidad -------------------------------------------------------


def test_regla_ausente_es_none(conn):
    assert db.get_meses_regla(conn, "carne") is None


def test_set_y_get_regla(conn):
    db.set_regla(conn, "carne", 6)
    assert db.get_meses_regla(conn, "carne") == 6


def test_set_regla_actualiza(conn):
    db.set_regla(conn, "pescado", 3)
    db.set_regla(conn, "pescado", 4)
    assert db.get_meses_regla(conn, "pescado") == 4
