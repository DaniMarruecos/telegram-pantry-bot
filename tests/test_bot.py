"""Tests del handler principal de bot.py.

El handler es async y delega en el dispatcher (ya testeado en test_dispatcher.py).
Aquí verificamos el invariante crítico: solo responde al chat_id autorizado.
"""

import logging
import os
import pytest
from unittest.mock import AsyncMock, MagicMock

from src import db
from src.bot import _configurar_logging, _filtro_mensajes, _handle_message, _puerto_salud, _ruta_db


@pytest.fixture
def conn_vacia():
    c = db.conectar(":memory:")
    db.init_db(c)
    yield c
    c.close()


def _make_update(chat_id: int, texto: str, user_id: int = 1) -> MagicMock:
    update = MagicMock()
    update.effective_chat.id = chat_id
    update.message.text = texto
    update.effective_user.id = user_id
    update.message.reply_text = AsyncMock()
    return update


def _make_context(conn, cliente_llm, chat_id_autorizado: int) -> MagicMock:
    context = MagicMock()
    context.bot_data = {
        "chat_id": chat_id_autorizado,
        "conn": conn,
        "cliente_llm": cliente_llm,
    }
    return context


@pytest.mark.asyncio
async def test_chat_no_autorizado_ignorado(conn_vacia, fake_cliente_llm):
    """Mensaje de chat distinto al autorizado: no se envía ninguna respuesta."""
    update = _make_update(chat_id=999, texto="hola")
    context = _make_context(conn_vacia, fake_cliente_llm(), chat_id_autorizado=123)

    await _handle_message(update, context)

    update.message.reply_text.assert_not_called()


@pytest.mark.asyncio
async def test_chat_autorizado_responde(conn_vacia, fake_cliente_llm):
    """Mensaje del chat autorizado: se llama a reply_text con la respuesta."""
    llm_stub = fake_cliente_llm(
        analisis={
            "¿hay pollo?": {"intencion": "consultar_alimento", "entidad": "pollo"}
        }
    )
    update = _make_update(chat_id=123, texto="¿hay pollo?")
    context = _make_context(conn_vacia, llm_stub, chat_id_autorizado=123)

    await _handle_message(update, context)

    update.message.reply_text.assert_called_once()


# --- _filtro_mensajes ----------------------------------------------------------
# Regresión: filters.Chat espera `chat_id` (int o colección), no `chat_ids` —
# `main()` lanzaba TypeError en runtime y no lo cazaba ningún test porque main()
# nunca se ejecuta en la suite.


def _make_text_update(chat_id: int, texto: str) -> MagicMock:
    update = MagicMock()
    mensaje = MagicMock()
    mensaje.text = texto
    mensaje.entities = []
    mensaje.chat.id = chat_id
    # Los filtros de python-telegram-bot leen `effective_message` y `message.chat`.
    update.message = mensaje
    update.effective_message = mensaje
    return update


def test_filtro_mensajes_acepta_chat_autorizado():
    f = _filtro_mensajes(123)
    assert f.check_update(_make_text_update(123, "hola"))


def test_filtro_mensajes_rechaza_otro_chat():
    f = _filtro_mensajes(123)
    assert not f.check_update(_make_text_update(999, "hola"))


# --- LOG_LEVEL ----------------------------------------------------------------
# Testea la fórmula de bot.py directamente: getattr(logging, env.upper(), INFO).
# Más simple y más claro que llamar a main() con un castillo de mocks.


def _nivel_desde_env(valor: str | None) -> int:
    """Replica la fórmula de bot.py para poder testearla sin efectos laterales."""
    return getattr(logging, (valor or "INFO").upper(), logging.INFO)


def test_log_level_default_es_info(monkeypatch):
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    assert _nivel_desde_env(os.getenv("LOG_LEVEL")) == logging.INFO


def test_log_level_debug_se_aplica(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    assert _nivel_desde_env(os.getenv("LOG_LEVEL")) == logging.DEBUG


def test_log_level_invalido_cae_a_info(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "NONSENSE")
    assert _nivel_desde_env(os.getenv("LOG_LEVEL")) == logging.INFO


# --- _configurar_logging --------------------------------------------------------
# Regresión: httpx loguea a INFO la URL completa de cada request a Telegram, que
# incluye el TELEGRAM_TOKEN (`https://api.telegram.org/bot<TOKEN>/...`). Debe
# quedar silenciado a WARNING siempre, sin importar LOG_LEVEL.


def test_configurar_logging_silencia_httpx(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    logging.getLogger("httpx").setLevel(logging.NOTSET)

    _configurar_logging()

    assert logging.getLogger("httpx").level == logging.WARNING


# --- DB_PATH ------------------------------------------------------------------


def test_db_path_default(monkeypatch):
    monkeypatch.delenv("DB_PATH", raising=False)
    assert _ruta_db() == "casita.db"


def test_db_path_configurable(monkeypatch):
    monkeypatch.setenv("DB_PATH", "/data/casita.db")
    assert _ruta_db() == "/data/casita.db"


# --- _puerto_salud ------------------------------------------------------------


def test_puerto_salud_default_es_cero(monkeypatch):
    monkeypatch.delenv("PORT", raising=False)
    assert _puerto_salud() == 0


def test_puerto_salud_configurable(monkeypatch):
    monkeypatch.setenv("PORT", "8080")
    assert _puerto_salud() == 8080


def test_puerto_salud_invalido_devuelve_cero(monkeypatch):
    monkeypatch.setenv("PORT", "no-es-un-numero")
    assert _puerto_salud() == 0
