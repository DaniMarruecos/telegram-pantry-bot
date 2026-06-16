# Rationale: Integración de OpenAI Whisper (Audio)
**Fecha:** 2026-06-15

## Problema
Integrar notas de voz de Telegram en una arquitectura donde `python-telegram-bot` (v20+) es asíncrono, pero el *core* interno de la aplicación (`llm.py`, `dispatcher.py`, `db.py`) es puramente síncrono.

## Contexto (2026)
* La API de OpenAI Whisper acepta formato nativo OGG Opus (`.ogg`). No es necesario instalar ni invocar `ffmpeg`.
* `python-telegram-bot` proporciona `await message.voice.get_file()` y `await file.download_to_memory(...)`.

## Decisión de Arquitectura
Para mantener la máxima simplicidad (mantenimiento cero) y evitar una refactorización masiva del *core* a `AsyncOpenAI` + `aiosqlite`:

1. **I/O Asíncrono Híbrido:** Se envuelve la llamada a la red (OpenAI) en `asyncio.to_thread()` desde el handler de Telegram (`bot.py`). Esto aísla el bloqueo del hilo, liberando el *event loop* de Telegram sin refactorizar la base del código.
2. **Buffer en Memoria:** Se descarga el audio directamente a RAM usando `io.BytesIO()`. Evitamos la escritura a disco (`tempfile`) para prevenir la acumulación de archivos huérfanos en el contenedor de JustRunMy.App ante posibles *crashes*.

## Implementación Acordada
* **`src/llm.py`:** Añadir `transcribir_audio(self, buffer)` que invoca a `self._client.audio.transcriptions.create(model="whisper-1", file=buffer)`.
* **`src/bot.py`:** 
  - Filtro `filters.TEXT | filters.VOICE`.
  - Descarga a `io.BytesIO()`.
  - Invocación con `await asyncio.to_thread(cliente_llm.transcribir_audio, buffer)`.
  - Pase del texto resultante a `dispatcher.procesar_mensaje`.
