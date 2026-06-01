"""Tests del scheduler de alertas diarias.

Cubre `recopilar_alertas`, la parte síncrona y testable: decide qué alertas
enviar, las marca como enviadas y devuelve la lista de textos.
"""
import pytest
from datetime import date

from src import db
from src.scheduler import recopilar_alertas


@pytest.fixture
def conn():
    c = db.conectar(":memory:")
    db.init_db(c)
    yield c
    c.close()


class TestAlertasAlimentos:
    def test_sin_alimentos_devuelve_lista_vacia(self, conn):
        assert recopilar_alertas(conn, date(2024, 6, 1)) == []

    def test_alimento_que_toca_genera_alerta(self, conn):
        """Alimento cuya caducidad estimada ya llegó → alerta generada."""
        db.set_regla(conn, "carne", 4)
        # congelado hace exactamente 4 meses → caduca hoy
        hoy = date(2024, 6, 1)
        id_ = db.add_alimento(conn, "pollo", date(2024, 2, 1), categoria="carne")

        alertas = recopilar_alertas(conn, hoy)

        assert len(alertas) == 1
        texto, item_id, tipo = alertas[0]
        assert tipo == "alimento"
        assert item_id == id_
        assert "pollo" in texto

    def test_alimento_que_toca_queda_marcado(self, conn):
        """Tras recopilar, el alimento no vuelve a aparecer en la siguiente llamada."""
        db.set_regla(conn, "carne", 4)
        hoy = date(2024, 6, 1)
        db.add_alimento(conn, "pollo", date(2024, 2, 1), categoria="carne")

        recopilar_alertas(conn, hoy)
        segunda = recopilar_alertas(conn, hoy)

        assert segunda == []

    def test_alimento_que_no_toca_no_genera_alerta(self, conn):
        """Alimento que caduca en más de 7 días → sin alerta."""
        db.set_regla(conn, "carne", 4)
        hoy = date(2024, 1, 1)
        # caduca 2024-05-01, faltan ~120 días
        db.add_alimento(conn, "pollo", date(2024, 1, 1), categoria="carne")

        assert recopilar_alertas(conn, hoy) == []

    def test_alimento_sin_categoria_se_omite(self, conn):
        """Sin categoría no hay regla posible → no hay alerta."""
        db.add_alimento(conn, "kimchi", date(2020, 1, 1), categoria=None)
        assert recopilar_alertas(conn, date(2024, 6, 1)) == []

    def test_alimento_sin_regla_para_su_categoria_se_omite(self, conn):
        """Categoría sin regla de caducidad → no hay estimación → no hay alerta."""
        db.add_alimento(conn, "kimchi", date(2020, 1, 1), categoria="fermentados")
        assert recopilar_alertas(conn, date(2024, 6, 1)) == []


class TestAlertasMedicamentos:
    def test_medicamento_caduca_hoy_genera_alerta(self, conn):
        """Medicamento con fecha de caducidad == hoy → alerta generada."""
        hoy = date(2024, 6, 1)
        id_ = db.add_medicamento(conn, "ibuprofeno", hoy, hoy, cantidad=2, dosis="600mg")

        alertas = recopilar_alertas(conn, hoy)

        assert len(alertas) == 1
        texto, item_id, tipo = alertas[0]
        assert tipo == "medicamento"
        assert item_id == id_
        assert "ibuprofeno" in texto

    def test_medicamento_caduca_hoy_queda_marcado(self, conn):
        hoy = date(2024, 6, 1)
        db.add_medicamento(conn, "ibuprofeno", hoy, hoy)

        recopilar_alertas(conn, hoy)
        segunda = recopilar_alertas(conn, hoy)

        assert segunda == []

    def test_medicamento_no_caduca_hoy_no_genera_alerta(self, conn):
        """Medicamento que caduca en el futuro → sin alerta."""
        hoy = date(2024, 6, 1)
        db.add_medicamento(conn, "paracetamol", date(2025, 1, 1), hoy)

        assert recopilar_alertas(conn, hoy) == []


class TestAlertasMixtas:
    def test_alimento_y_medicamento_en_el_mismo_dia(self, conn):
        """Alerta de alimento y de medicamento el mismo día → ambas aparecen."""
        db.set_regla(conn, "carne", 4)
        hoy = date(2024, 6, 1)
        db.add_alimento(conn, "pollo", date(2024, 2, 1), categoria="carne")
        db.add_medicamento(conn, "ibuprofeno", hoy, hoy)

        alertas = recopilar_alertas(conn, hoy)

        assert len(alertas) == 2
        tipos = {a[2] for a in alertas}
        assert tipos == {"alimento", "medicamento"}
