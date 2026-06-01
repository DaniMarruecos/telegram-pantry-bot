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
            "Extrae también la entidad principal. "
            "Para consultar_medicamento, normaliza el síntoma a su forma más general "
            "en una sola palabra (ej. 'dolor de cabeza' → 'dolor', "
            "'fiebre alta' → 'fiebre', 'picor en los ojos' → 'alergia'). "
            "Para el resto, extrae el nombre del alimento o item. "
            "Si no hay entidad clara, usa null. "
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

    def parsear_alimento(self, mensaje: str) -> dict:
        """Extrae nombre, cantidad, unidad y fecha de caducidad (si la hay).

        Devuelve ``{"nombre": str, "cantidad": int, "unidad": str|None,
        "fecha_caduca": "YYYY-MM-DD"|None}``.
        """
        sistema = (
            "Extrae del mensaje: nombre del alimento, cantidad (entero, default 1), "
            "unidad (texto libre o null), y fecha de caducidad en formato YYYY-MM-DD "
            "(o null si no se menciona). "
            'Responde solo JSON: {"nombre": "<str>", "cantidad": <int>, '
            '"unidad": "<str o null>", "fecha_caduca": "<YYYY-MM-DD o null>"}.'
        )
        datos = self._completar_json(sistema, mensaje)
        nombre = datos.get("nombre")
        if not isinstance(nombre, str) or not nombre.strip():
            raise LLMError("El LLM no devolvió un nombre de alimento válido")
        cantidad = datos.get("cantidad", 1)
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 1:
            cantidad = 1
        unidad = datos.get("unidad")
        if not isinstance(unidad, str) or not unidad.strip():
            unidad = None
        fecha_caduca = datos.get("fecha_caduca")
        if not isinstance(fecha_caduca, str) or not fecha_caduca.strip():
            fecha_caduca = None
        return {
            "nombre": nombre.strip(),
            "cantidad": cantidad,
            "unidad": unidad,
            "fecha_caduca": fecha_caduca,
        }

    def parsear_medicamento(self, mensaje: str) -> dict:
        """Extrae nombre, cantidad y dosis de un mensaje de añadir medicamento.

        Devuelve ``{"nombre": str, "cantidad": int, "dosis": str|None}``.
        """
        sistema = (
            "Extrae del mensaje: nombre del medicamento, cantidad de cajas/unidades "
            "(entero, default 1), y dosis (ej. '600mg', '1g', o null si no se menciona). "
            'Responde solo JSON: {"nombre": "<str>", "cantidad": <int>, "dosis": "<str o null>"}.'
        )
        datos = self._completar_json(sistema, mensaje)
        nombre = datos.get("nombre")
        if not isinstance(nombre, str) or not nombre.strip():
            raise LLMError("El LLM no devolvió un nombre de medicamento válido")
        cantidad = datos.get("cantidad", 1)
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 1:
            cantidad = 1
        dosis = datos.get("dosis")
        if not isinstance(dosis, str) or not dosis.strip():
            dosis = None
        return {"nombre": nombre.strip(), "cantidad": cantidad, "dosis": dosis}

    def parsear_quitar(self, mensaje: str) -> dict:
        """Extrae los items a quitar del mensaje.

        Devuelve ``{"items": [{"nombre": str, "cantidad": int|None}]}``.
        ``cantidad: null`` significa 'quitar todo' (el último o todos los de ese nombre).
        """
        sistema = (
            "Extrae del mensaje los items a quitar. Para cada uno: nombre y cantidad "
            "(entero si se especifica, null si se quiere quitar todo). "
            'Responde solo JSON: {"items": [{"nombre": "<str>", "cantidad": <int o null>}]}.'
        )
        datos = self._completar_json(sistema, mensaje)
        items_raw = datos.get("items")
        if not isinstance(items_raw, list) or not items_raw:
            raise LLMError("El LLM no devolvió items válidos para quitar")
        items = []
        for it in items_raw:
            nombre = it.get("nombre") if isinstance(it, dict) else None
            if not isinstance(nombre, str) or not nombre.strip():
                continue
            cantidad = it.get("cantidad")
            if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 1:
                cantidad = None
            items.append({"nombre": nombre.strip(), "cantidad": cantidad})
        if not items:
            raise LLMError("El LLM no devolvió items válidos para quitar")
        return {"items": items}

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
