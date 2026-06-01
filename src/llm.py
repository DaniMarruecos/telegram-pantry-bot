"""Puerta única al LLM (OpenAI GPT-4o-mini).

TODO lo que llama a la API vive aquí. El resto del código usa `ClienteLLM`, que
recibe el cliente inyectado; en tests se le pasa un doble y nunca se llama a la
API de verdad.

Invariante duro (`tecnico.md` §5): si el LLM falla o devuelve algo inválido, se
lanza `LLMError`. El bot responde "sistema caído, vuelve a intentarlo" y NUNCA
inventa ni intenta funcionar sin LLM.
"""
from __future__ import annotations

import json

MODELO = "gpt-4o-mini"

# Intenciones que el clasificador puede devolver. Cualquier otra cosa se
# normaliza a "no_entendido" (no inventamos intenciones).
INTENCIONES = {
    "consultar_alimento",
    "consultar_medicamento",
    "anadir_alimento",
    "anadir_medicamento",
    "quitar",
    "no_entendido",
}


class LLMError(Exception):
    """El LLM no está disponible o devolvió algo no utilizable.

    Quien la capture debe responder "sistema caído, vuelve a intentarlo".
    """


class ClienteLLM:
    """Envoltorio fino sobre el cliente OpenAI. Construir con `crear_cliente()`
    en producción, o con un doble en tests."""

    def __init__(self, client, modelo: str = MODELO):
        self._client = client
        self._modelo = modelo

    # --- acceso de bajo nivel (único punto que toca la API) -----------------

    def _completar_json(self, sistema: str, usuario: str) -> dict:
        """Pide una respuesta JSON al modelo y la parsea. Lanza `LLMError` ante
        cualquier fallo de red, de API o de formato."""
        try:
            resp = self._client.chat.completions.create(
                model=self._modelo,
                messages=[
                    {"role": "system", "content": sistema},
                    {"role": "user", "content": usuario},
                ],
                temperature=0,
                response_format={"type": "json_object"},
            )
            contenido = resp.choices[0].message.content
        except LLMError:
            raise
        except Exception as exc:  # red caída, API caída, rate limit, etc.
            raise LLMError("Fallo al llamar al LLM") from exc

        if not contenido:
            raise LLMError("El LLM devolvió una respuesta vacía")
        try:
            return json.loads(contenido)
        except (json.JSONDecodeError, TypeError) as exc:
            raise LLMError("El LLM devolvió algo que no es JSON") from exc

    # --- métodos semánticos -------------------------------------------------

    def clasificar_intencion(self, mensaje: str) -> dict:
        """Clasifica qué quiere el usuario. Devuelve `{"intencion": <una de
        INTENCIONES>}`. Intenciones desconocidas se normalizan a 'no_entendido'."""
        sistema = (
            "Eres el clasificador de un bot que gestiona un congelador y un "
            "botiquín. Clasifica el mensaje del usuario en una de estas "
            "intenciones: consultar_alimento, consultar_medicamento, "
            "anadir_alimento, anadir_medicamento, quitar, no_entendido. "
            'Responde solo JSON: {"intencion": "<valor>"}.'
        )
        datos = self._completar_json(sistema, mensaje)
        intencion = datos.get("intencion")
        if intencion not in INTENCIONES:
            intencion = "no_entendido"
        return {"intencion": intencion}

    def inferir_categoria(self, nombre_alimento: str) -> str:
        """Infiere la categoría de un alimento ('pollo' -> 'carne')."""
        sistema = (
            "Clasifica el alimento en una categoría general en una palabra "
            "(carne, pescado, verdura, fruta, pan, precocinado, etc.). "
            'Responde solo JSON: {"categoria": "<valor>"}.'
        )
        datos = self._completar_json(sistema, nombre_alimento)
        categoria = datos.get("categoria")
        if not isinstance(categoria, str) or not categoria.strip():
            raise LLMError("El LLM no devolvió una categoría válida")
        return categoria.strip().lower()

    def estimar_meses(self, categoria: str) -> int | None:
        """Estima cuántos meses dura congelada una categoría. Devuelve None si el
        LLM no lo sabe (entonces el alimento se guarda sin fecha)."""
        sistema = (
            "¿Cuántos meses dura congelado este tipo de alimento de forma "
            "segura? Si no lo sabes, responde null. "
            'Responde solo JSON: {"meses": <entero o null>}.'
        )
        datos = self._completar_json(sistema, categoria)
        meses = datos.get("meses")
        if meses is None:
            return None
        if isinstance(meses, bool) or not isinstance(meses, int) or meses <= 0:
            raise LLMError("El LLM devolvió unos meses inválidos")
        return meses

    def analizar_mensaje(self, mensaje: str) -> dict:
        """Clasifica el mensaje Y extrae la entidad relevante en un solo call.

        Devuelve ``{"intencion": <str>, "entidad": <str|None>}``.
        - *intencion*: una de INTENCIONES (desconocida → 'no_entendido').
        - *entidad*: el término de búsqueda/acción (ej. "pollo", "dolor",
          "merluza"). None si la intención no lo requiere.
        """
        sistema = (
            "Eres el clasificador de un bot que gestiona congelador y botiquín. "
            "Clasifica el mensaje en una de estas intenciones: "
            "consultar_alimento, consultar_medicamento, anadir_alimento, "
            "anadir_medicamento, quitar, no_entendido. "
            "Extrae también la entidad principal: nombre del alimento, síntoma, "
            "o nombre del item. Si no hay entidad clara, usa null. "
            'Responde solo JSON: {"intencion": "<valor>", "entidad": "<valor o null>"}.'
        )
        datos = self._completar_json(sistema, mensaje)
        intencion = datos.get("intencion")
        if intencion not in INTENCIONES:
            intencion = "no_entendido"
        entidad = datos.get("entidad")
        if not isinstance(entidad, str) or not entidad.strip():
            entidad = None
        return {"intencion": intencion, "entidad": entidad}

    def describir_medicamento(self, nombre: str, dosis: str | None = None) -> dict:
        """Describe un medicamento. Devuelve `{"para_que_sirve": str|None,
        "categorias": str}`. `para_que_sirve` es None si el LLM no lo conoce."""
        sistema = (
            "Describe el medicamento de forma breve y para qué síntomas sirve. "
            "Si no lo conoces, para_que_sirve = null y categorias = \"\". "
            'Responde solo JSON: {"para_que_sirve": "<texto o null>", '
            '"categorias": "<síntomas separados por comas>"}.'
        )
        usuario = nombre if not dosis else f"{nombre} {dosis}"
        datos = self._completar_json(sistema, usuario)
        para_que_sirve = datos.get("para_que_sirve")
        categorias = datos.get("categorias") or ""
        if para_que_sirve is not None and not isinstance(para_que_sirve, str):
            raise LLMError("El LLM devolvió un para_que_sirve inválido")
        if not isinstance(categorias, str):
            raise LLMError("El LLM devolvió unas categorias inválidas")
        return {"para_que_sirve": para_que_sirve, "categorias": categorias}


def crear_cliente(api_key: str | None = None) -> ClienteLLM:
    """Construye el `ClienteLLM` real con el SDK de OpenAI.

    `import openai` se hace aquí dentro a propósito: los tests inyectan un doble
    y no necesitan el paquete instalado.
    """
    from openai import OpenAI

    return ClienteLLM(OpenAI(api_key=api_key))
