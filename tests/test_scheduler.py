"""Tests del scheduler de alertas diarias.

Cubre las partes síncronas y testables: `recopilar_alertas` (qué alertas
enviar), `ping_healthcheck` (dead-man's switch) y `crear_copia_db` (backup).
"""

import sqlite3
from unittest.mock import AsyncMock, MagicMock

import pytest
from datetime import date

from src import db, scheduler
from src.scheduler import (
    crear_copia_db,
    enviar_backup,
    ping_healthcheck,
    recopilar_alertas,
)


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

    def test_frigo_alimento_que_toca_genera_alerta(self, conn):
        """Alimento del frigo que caduca en <= 1 día genera alerta."""
        hoy = date(2024, 6, 1)
        # Caduca mañana (2024-06-02)
        id_ = db.add_alimento(
            conn, "lentejas", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 2)
        )
        alertas = recopilar_alertas(conn, hoy)
        assert len(alertas) == 1
        assert alertas[0][1] == id_
        assert "lentejas" in alertas[0][0]

    def test_frigo_alimento_a_dos_dias_no_genera_alerta(self, conn):
        """Alimento del frigo que caduca en 2 días no genera alerta (umbral <= 1)."""
        hoy = date(2024, 6, 1)
        db.add_alimento(
            conn, "yogur", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 3)
        )
        assert recopilar_alertas(conn, hoy) == []

    def test_frigo_alimento_que_no_toca_no_genera_alerta(self, conn):
        """Alimento del frigo que caduca en > 2 días no genera alerta."""
        hoy = date(2024, 6, 1)
        db.add_alimento(
            conn, "yogur2", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 4)
        )
        assert recopilar_alertas(conn, hoy) == []


    def test_frigo_alimento_caducado_genera_alerta_caducado(self, conn):
        """Alimento del frigo expirado con alerta_caducado_enviada=0 genera alerta 'ha caducado'."""
        hoy = date(2024, 6, 5)
        id_ = db.add_alimento(
            conn, "sobras", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 4)
        )
        # Simula que la alerta "caduca mañana" ya se envió el día anterior
        db.marcar_alerta_alimento(conn, id_)

        alertas = recopilar_alertas(conn, hoy)

        tipos = [a[2] for a in alertas]
        assert "alimento_caducado" in tipos
        texto = next(a[0] for a in alertas if a[2] == "alimento_caducado")
        assert "sobras" in texto
        assert "quita" in texto.lower()

    def test_frigo_alimento_caducado_no_repite(self, conn):
        """Una vez marcado alerta_caducado_enviada, no vuelve a aparecer."""
        hoy = date(2024, 6, 5)
        id_ = db.add_alimento(
            conn, "sobras", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 4)
        )
        db.marcar_alerta_alimento(conn, id_)

        recopilar_alertas(conn, hoy)
        segunda = recopilar_alertas(conn, hoy)

        assert all(a[2] != "alimento_caducado" for a in segunda)

    def test_frigo_alimento_no_caducado_no_genera_alerta_caducado(self, conn):
        """Item del frigo que aún no ha caducado no genera la alerta de caducado."""
        hoy = date(2024, 6, 1)
        id_ = db.add_alimento(
            conn, "yogur", date(2024, 6, 1), ubicacion="frigo", fecha_caducidad=date(2024, 6, 10)
        )
        db.marcar_alerta_alimento(conn, id_)

        alertas = recopilar_alertas(conn, hoy)
        assert all(a[2] != "alimento_caducado" for a in alertas)


class TestAlertasMedicamentos:
    def test_medicamento_caduca_hoy_genera_alerta(self, conn):
        """Medicamento con fecha de caducidad == hoy → alerta generada."""
        hoy = date(2024, 6, 1)
        id_ = db.add_medicamento(
            conn, "ibuprofeno", hoy, hoy, cantidad=2, dosis="600mg"
        )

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


class TestPingHealthcheck:
    def test_sin_url_no_hace_nada(self, monkeypatch):
        monkeypatch.delenv("HEALTHCHECK_URL", raising=False)
        assert ping_healthcheck() is False

    def test_con_url_pinguea(self, monkeypatch):
        llamadas = []

        class _Resp:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        def fake_urlopen(url, timeout):
            llamadas.append((url, timeout))
            return _Resp()

        monkeypatch.setenv("HEALTHCHECK_URL", "https://hc-ping.example/uuid")
        monkeypatch.setattr("src.scheduler.urllib.request.urlopen", fake_urlopen)
        assert ping_healthcheck() is True
        assert llamadas == [("https://hc-ping.example/uuid", 10)]

    def test_fallo_de_red_no_revienta(self, monkeypatch):
        def fake_urlopen(url, timeout):
            raise ConnectionError("monitor caído")

        monkeypatch.setenv("HEALTHCHECK_URL", "https://hc-ping.example/uuid")
        monkeypatch.setattr("src.scheduler.urllib.request.urlopen", fake_urlopen)
        # No lanza: el envío de alertas nunca depende del monitor.
        assert ping_healthcheck() is False


def _context_backup(conn, chat_id=42):
    """Context de JobQueue con bot stubeado (patrón de tests/test_bot.py)."""
    context = MagicMock()
    context.bot_data = {"conn": conn, "chat_id": chat_id}
    context.bot.send_document = AsyncMock()
    return context


class TestEnviarBackup:
    @pytest.mark.asyncio
    async def test_envia_documento_al_chat_autorizado_y_limpia(
        self, conn, monkeypatch, tmp_path
    ):
        monkeypatch.setattr(scheduler.tempfile, "gettempdir", lambda: str(tmp_path))
        db.add_alimento(conn, "pollo", date(2024, 2, 1), categoria="carne")
        context = _context_backup(conn, chat_id=42)

        await enviar_backup(context)

        kwargs = context.bot.send_document.await_args.kwargs
        assert kwargs["chat_id"] == 42  # SOLO el chat autorizado
        assert kwargs["filename"].startswith("casita-backup-")
        # El temporal se limpia tras enviar.
        assert list(tmp_path.glob("casita-backup-*.db")) == []

    @pytest.mark.asyncio
    async def test_fallo_de_telegram_no_propaga_y_limpia(
        self, conn, monkeypatch, tmp_path
    ):
        monkeypatch.setattr(scheduler.tempfile, "gettempdir", lambda: str(tmp_path))
        context = _context_backup(conn)
        context.bot.send_document = AsyncMock(
            side_effect=ConnectionError("telegram caído")
        )

        await enviar_backup(context)  # no debe lanzar: el scheduler sigue vivo

        assert list(tmp_path.glob("casita-backup-*.db")) == []

    @pytest.mark.asyncio
    async def test_fallo_en_copia_no_propaga_ni_envia(
        self, conn, monkeypatch, tmp_path
    ):
        monkeypatch.setattr(scheduler.tempfile, "gettempdir", lambda: str(tmp_path))

        def copia_rota(conn_, destino):
            raise RuntimeError("disco lleno")

        monkeypatch.setattr(scheduler, "crear_copia_db", copia_rota)
        context = _context_backup(conn)

        await enviar_backup(context)  # no debe lanzar

        context.bot.send_document.assert_not_awaited()


class TestCrearCopiaDb:
    def test_copia_es_bd_integra_con_datos(self, conn, tmp_path):
        db.add_alimento(conn, "pollo", date(2024, 2, 1), categoria="carne")
        destino = str(tmp_path / "backup.db")

        crear_copia_db(conn, destino)

        copia = sqlite3.connect(destino)
        try:
            copia.row_factory = sqlite3.Row
            filas = copia.execute("SELECT nombre FROM alimentos").fetchall()
            assert [f["nombre"] for f in filas] == ["pollo"]
            assert copia.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        finally:
            copia.close()

    def test_copia_posterior_refleja_cambios(self, conn, tmp_path):
        destino = str(tmp_path / "backup.db")
        crear_copia_db(conn, destino)
        db.add_alimento(conn, "merluza", date(2024, 2, 1), categoria="pescado")
        crear_copia_db(conn, destino)

        copia = sqlite3.connect(destino)
        try:
            n = copia.execute("SELECT COUNT(*) FROM alimentos").fetchone()[0]
            assert n == 1
        finally:
            copia.close()
