"""Tests del handler principal de bot.py.

El handler es async y delega en el dispatcher (ya testeado en test_dispatcher.py).
Aquí verificamos el invariante crítico: solo responde al chat_id autorizado.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock

from src import db
from src.bot import _handle_message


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
        analisis={"¿hay pollo?": {"intencion": "consultar_alimento", "entidad": "pollo"}}
    )
    update = _make_update(chat_id=123, texto="¿hay pollo?")
    context = _make_context(conn_vacia, llm_stub, chat_id_autorizado=123)

    await _handle_message(update, context)

    update.message.reply_text.assert_called_once()
