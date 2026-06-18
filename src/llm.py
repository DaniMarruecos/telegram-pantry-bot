"""Puerta única al LLM (OpenAI, Responses API).

TODO lo que llama a la API vive aquí. El resto del código usa `ClienteLLM`, que
recibe el cliente inyectado; en tests se le pasa un doble y nunca se llama a la
API de verdad.

Diseño (ver progress/current.md, plan maestro fase 2):
- `analizar_mensaje` usa *tool calling* con `strict: true`: el modelo elige una
  intención (tool) Y extrae sus parámetros en UNA llamada, con la forma del JSON
  garantizada por la API. Las ubicaciones ("congelador") tienen su propio campo
  enum para que no contaminen la búsqueda — hace imposible la clase de bug
  "¿qué queda en el congelador?" → buscar el alimento 'congelador'.
- El control NUNCA está en el modelo: aquí solo se interpreta el mensaje; quién
  ejecuta, confirma o borra lo decide `dispatcher.py`/`handlers.py`.

Invariante duro (`tecnico.md` §5): si el LLM falla o devuelve algo inválido, se
lanza `LLMError`. El bot responde "sistema caído, vuelve a intentarlo" y NUNCA
inventa ni intenta funcionar sin LLM.
"""

from __future__ import annotations

import json

MODELO = "gpt-5.4-mini"

# Intenciones = nombres de los tools. Cualquier otra cosa se normaliza a
# "no_entendido" (defensa en profundidad; strict ya lo impide en la API real).
INTENCIONES = {
    "consultar_alimento",
    "consultar_medicamento",
    "anadir_alimento",
    "anadir_medicamento",
    "quitar",
    "no_entendido",
}

SISTEMA_CLASIFICADOR = (
    "Eres el intérprete de un bot doméstico que gestiona el congelador y el "
    "botiquín de una familia. Lee el mensaje y llama al tool que corresponda "
    "con sus parámetros. Si el mensaje no encaja en ninguna acción, llama a "
    "no_entendido. Ejemplos: '¿qué queda en el congelador?' → "
    "consultar_alimento(ubicacion='congelador', busqueda=null). "
    "'¿hay pollo?' → consultar_alimento(ubicacion=null, busqueda='pollo'). "
    "'me duele la cabeza' → consultar_medicamento(sintoma='dolor'). "
    "'quita el yogur del frigo' → quitar(items=[{nombre='yogur', cantidad=null, "
    "ubicacion='frigo'}]). "
    "'añade pollo y merluza al congelador' → anadir_alimento(items=["
    "{nombre='pollo', cantidad=1, unidad=null, ubicacion='congelador', "
    "tipo_frigo=null, fecha_caduca=null}, {nombre='merluza', cantidad=1, "
    "unidad=null, ubicacion='congelador', tipo_frigo=null, fecha_caduca=null}])."
)


def _tool(nombre: str, descripcion: str, propiedades: dict) -> dict:
    """Construye un tool con schema estricto (todo requerido, sin extras)."""
    return {
        "type": "function",
        "name": nombre,
        "description": descripcion,
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": propiedades,
            "required": list(propiedades),
            "additionalProperties": False,
        },
    }


TOOLS = [
    _tool(
        "consultar_alimento",
        "El usuario pregunta qué comida hay, si queda algo, o por un alimento concreto.",
        {
            "ubicacion": {
                "type": ["string", "null"],
                "enum": ["congelador", "frigo", "despensa", None],
                "description": "Dónde quiere mirar, si lo menciona. null si no lo dice.",
            },
            "busqueda": {
                "type": ["string", "null"],
                "description": (
                    "Alimento concreto a buscar, ej. 'pollo'. null si pregunta en "
                    "general qué hay. Las ubicaciones (congelador, frigo, despensa) "
                    "NUNCA van aquí: van en 'ubicacion'."
                ),
            },
        },
    ),
    _tool(
        "consultar_medicamento",
        "El usuario pregunta por medicamentos o describe un síntoma buscando remedio.",
        {
            "sintoma": {
                "type": ["string", "null"],
                "description": (
                    "Síntoma normalizado a su forma más general en UNA palabra: "
                    "'dolor de cabeza' → 'dolor', 'fiebre alta' → 'fiebre', "
                    "'picor en los ojos' → 'alergia'. null si pregunta en general "
                    "qué medicamentos hay."
                ),
            },
        },
    ),
    _tool(
        "anadir_alimento",
        "El usuario quiere guardar/congelar/apuntar uno o varios alimentos.",
        {
            "items": {
                "type": "array",
                "description": "Lista de alimentos a añadir (uno o varios).",
                "items": {
                    "type": "object",
                    "properties": {
                        "nombre": {
                            "type": "string",
                            "description": "Nombre del alimento.",
                        },
                        "cantidad": {
                            "type": "integer",
                            "description": "Cantidad. 1 si no se especifica.",
                        },
                        "unidad": {
                            "type": ["string", "null"],
                            "description": "Unidad en texto libre ('filetes', 'bolsas'). null si no se dice.",
                        },
                        "ubicacion": {
                            "type": ["string", "null"],
                            "enum": ["congelador", "frigo", "despensa", None],
                            "description": "Dónde se guarda. Si no se dice, es null (defecto congelador).",
                        },
                        "tipo_frigo": {
                            "type": ["string", "null"],
                            "enum": ["sobra", "envasado", None],
                            "description": "Solo si va al frigo: 'sobra' si es cocinado (tupper, lentejas), 'envasado' si es fresco/envasado (yogur, leche).",
                        },
                        "fecha_caduca": {
                            "type": ["string", "null"],
                            "description": "Fecha de caducidad explícita YYYY-MM-DD si se menciona; null si no.",
                        },
                    },
                    "required": [
                        "nombre",
                        "cantidad",
                        "unidad",
                        "ubicacion",
                        "tipo_frigo",
                        "fecha_caduca",
                    ],
                    "additionalProperties": False,
                },
            },
        },
    ),
    _tool(
        "anadir_medicamento",
        "El usuario quiere apuntar un medicamento en el botiquín.",
        {
            "nombre": {"type": "string", "description": "Nombre del medicamento."},
            "cantidad": {
                "type": "integer",
                "description": "Cajas/unidades. 1 si no se especifica.",
            },
            "dosis": {
                "type": ["string", "null"],
                "description": "Dosis ('600mg', '1g'). null si no se menciona.",
            },
        },
    ),
    _tool(
        "quitar",
        "El usuario quiere quitar/sacar/dar de baja items (se han acabado, los ha sacado).",
        {
            "items": {
                "type": "array",
                "description": "Items a quitar.",
                "items": {
                    "type": "object",
                    "properties": {
                        "nombre": {"type": "string"},
                        "cantidad": {
                            "type": ["integer", "null"],
                            "description": "Cuántos quitar. null = quitar todo.",
                        },
                        "ubicacion": {
                            "type": ["string", "null"],
                            "enum": ["congelador", "frigo", "despensa", None],
                            "description": "Dónde está, si el usuario lo dice (ej. 'del frigo'). null si no lo especifica.",
                        },
                    },
                    "required": ["nombre", "cantidad", "ubicacion"],
                    "additionalProperties": False,
                },
            },
        },
    ),
    _tool(
        "no_entendido",
        "El mensaje no encaja en ninguna acción del bot (saludos, otros temas).",
        {},
    ),
]


class LLMError(Exception):
    """El LLM no está disponible o devolvió algo no utilizable.

    Quien la capture debe responder "sistema caído, vuelve a intentarlo".
    """


class ClienteLLM:
    """Envoltorio fino sobre el cliente OpenAI (Responses API). Construir con
    `crear_cliente()` en producción, o con un doble en tests."""

    def __init__(self, client, modelo: str = MODELO):
        self._client = client
        self._modelo = modelo

    # --- acceso de bajo nivel (único punto que toca la API) -----------------

    def _responder(self, instrucciones: str, entrada: str, **extra):
        """Llama a `responses.create`. Lanza `LLMError` ante cualquier fallo."""
        try:
            return self._client.responses.create(
                model=self._modelo,
                instructions=instrucciones,
                input=entrada,
                **extra,
            )
        except Exception as exc:  # red caída, API caída, rate limit, etc.
            raise LLMError("Fallo al llamar al LLM") from exc

    def _completar_json(
        self, instrucciones: str, entrada: str, nombre: str, schema: dict
    ) -> dict:
        """Pide JSON con schema estricto y lo parsea. Lanza `LLMError` si falla."""
        resp = self._responder(
            instrucciones,
            entrada,
            text={
                "format": {
                    "type": "json_schema",
                    "name": nombre,
                    "strict": True,
                    "schema": {
                        "type": "object",
                        "properties": schema,
                        "required": list(schema),
                        "additionalProperties": False,
                    },
                }
            },
        )
        contenido = getattr(resp, "output_text", None)
        if not contenido:
            raise LLMError("El LLM devolvió una respuesta vacía")
        try:
            datos = json.loads(contenido)
        except (json.JSONDecodeError, TypeError) as exc:
            raise LLMError("El LLM devolvió algo que no es JSON") from exc
        if not isinstance(datos, dict):
            raise LLMError("El LLM devolvió un JSON que no es un objeto")
        return datos

    # --- métodos semánticos -------------------------------------------------

    def analizar_mensaje(self, mensaje: str) -> dict:
        """Clasifica el mensaje Y extrae sus datos en una sola llamada (tools).

        Devuelve ``{"intencion": <una de INTENCIONES>, "datos": <dict>}``.
        La forma de `datos` la garantiza `strict: true` por tool (ver TOOLS).
        """
        resp = self._responder(
            SISTEMA_CLASIFICADOR,
            mensaje,
            tools=TOOLS,
            tool_choice="required",
        )
        llamada = None
        for item in getattr(resp, "output", None) or []:
            if getattr(item, "type", None) == "function_call":
                llamada = item
                break
        if llamada is None:
            raise LLMError("El LLM no llamó a ningún tool")

        intencion = getattr(llamada, "name", None)
        if intencion not in INTENCIONES:
            return {"intencion": "no_entendido", "datos": {}}
        try:
            datos = json.loads(getattr(llamada, "arguments", None) or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            raise LLMError("El LLM devolvió argumentos que no son JSON") from exc
        if not isinstance(datos, dict):
            raise LLMError("El LLM devolvió argumentos inválidos")
        return {"intencion": intencion, "datos": datos}

    def inferir_categoria(self, nombre_alimento: str) -> str:
        """Infiere la categoría de un alimento ('pollo' -> 'carne')."""
        datos = self._completar_json(
            "Clasifica el alimento en una categoría general en una palabra "
            "(carne, pescado, verdura, fruta, pan, precocinado, etc.).",
            nombre_alimento,
            "categoria_alimento",
            {"categoria": {"type": "string"}},
        )
        categoria = datos.get("categoria")
        if not isinstance(categoria, str) or not categoria.strip():
            raise LLMError("El LLM no devolvió una categoría válida")
        return categoria.strip().lower()

    def estimar_meses(self, categoria: str) -> int | None:
        """Estima cuántos meses dura congelada una categoría. Devuelve None si el
        LLM no lo sabe (entonces el alimento se guarda sin fecha)."""
        datos = self._completar_json(
            "¿Cuántos meses dura congelado este tipo de alimento de forma "
            "segura? Si no lo sabes, meses = null.",
            categoria,
            "meses_congelacion",
            {"meses": {"type": ["integer", "null"]}},
        )
        meses = datos.get("meses")
        if meses is None:
            return None
        if isinstance(meses, bool) or not isinstance(meses, int) or meses <= 0:
            raise LLMError("El LLM devolvió unos meses inválidos")
        return meses

    def describir_medicamento(self, nombre: str, dosis: str | None = None) -> dict:
        """Describe un medicamento. Devuelve `{"para_que_sirve": str|None,
        "categorias": str}`. `para_que_sirve` es None si el LLM no lo conoce."""
        datos = self._completar_json(
            "Describe el medicamento de forma breve y para qué síntomas sirve. "
            'Si no lo conoces, para_que_sirve = null y categorias = "".',
            nombre if not dosis else f"{nombre} {dosis}",
            "descripcion_medicamento",
            {
                "para_que_sirve": {"type": ["string", "null"]},
                "categorias": {
                    "type": "string",
                    "description": "Síntomas separados por comas.",
                },
            },
        )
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
