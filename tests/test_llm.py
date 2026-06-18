"""Tests de la puerta al LLM. El cliente OpenAI se stubea (`fake_openai`):
nunca se llama a la API de verdad. El doble imita la Responses API."""

import pytest

from src import llm
from src.llm import INTENCIONES, TOOLS, ClienteLLM, LLMError


# --- analizar_mensaje (tool calling) -----------------------------------------


def test_analizar_mensaje_consulta_con_busqueda(fake_openai):
    c = ClienteLLM(
        fake_openai(
            tool="consultar_alimento",
            argumentos={"ubicacion": None, "busqueda": "pollo"},
        )
    )
    assert c.analizar_mensaje("¿hay pollo?") == {
        "intencion": "consultar_alimento",
        "datos": {"ubicacion": None, "busqueda": "pollo"},
    }


def test_analizar_mensaje_ubicacion_no_contamina_busqueda(fake_openai):
    """El caso '¿qué queda en el congelador?': la ubicación va en su campo."""
    c = ClienteLLM(
        fake_openai(
            tool="consultar_alimento",
            argumentos={"ubicacion": "congelador", "busqueda": None},
        )
    )
    res = c.analizar_mensaje("¿qué queda en el congelador?")
    assert res["datos"]["busqueda"] is None
    assert res["datos"]["ubicacion"] == "congelador"


def test_analizar_mensaje_anadir_extrae_en_una_llamada(fake_openai):
    fake = fake_openai(
        tool="anadir_alimento",
        argumentos={
            "items": [
                {
                    "nombre": "pollo",
                    "cantidad": 2,
                    "unidad": "filetes",
                    "ubicacion": None,
                    "tipo_frigo": None,
                    "fecha_caduca": None,
                }
            ]
        },
    )
    c = ClienteLLM(fake)
    res = c.analizar_mensaje("mete 2 filetes de pollo")
    assert res["intencion"] == "anadir_alimento"
    assert res["datos"]["items"][0]["nombre"] == "pollo"
    assert res["datos"]["items"][0]["cantidad"] == 2
    # Una única llamada a la API: clasificación + extracción juntas.
    assert len(fake.responses.llamadas) == 1


def test_analizar_mensaje_anadir_multi_item(fake_openai):
    """El LLM puede devolver varios items en un solo mensaje."""
    fake = fake_openai(
        tool="anadir_alimento",
        argumentos={
            "items": [
                {
                    "nombre": "pure de patata",
                    "cantidad": 1,
                    "unidad": None,
                    "ubicacion": "frigo",
                    "tipo_frigo": "sobra",
                    "fecha_caduca": None,
                },
                {
                    "nombre": "tupper de pollo al curry",
                    "cantidad": 1,
                    "unidad": None,
                    "ubicacion": "frigo",
                    "tipo_frigo": "sobra",
                    "fecha_caduca": None,
                },
            ]
        },
    )
    c = ClienteLLM(fake)
    res = c.analizar_mensaje("añade pure de patata y tupper de pollo al curry al frigo")
    assert res["intencion"] == "anadir_alimento"
    assert len(res["datos"]["items"]) == 2
    assert res["datos"]["items"][1]["nombre"] == "tupper de pollo al curry"


def test_analizar_mensaje_tool_desconocido_se_normaliza(fake_openai):
    """Defensa en profundidad: strict lo impide en la API real, pero si llega
    un tool desconocido no inventamos intención."""
    c = ClienteLLM(fake_openai(tool="bailar_salsa", argumentos={}))
    assert c.analizar_mensaje("baila") == {"intencion": "no_entendido", "datos": {}}


def test_analizar_mensaje_sin_tool_call_es_error(fake_openai):
    c = ClienteLLM(fake_openai(texto="me niego a llamar tools"))
    with pytest.raises(LLMError):
        c.analizar_mensaje("¿hay pollo?")


def test_analizar_mensaje_pasa_tools_estrictos(fake_openai):
    fake = fake_openai(tool="no_entendido")
    ClienteLLM(fake).analizar_mensaje("hola")
    kwargs = fake.responses.llamadas[0]
    assert kwargs["tools"] is TOOLS
    assert kwargs["tool_choice"] == "required"


def test_tools_cubren_todas_las_intenciones():
    assert {t["name"] for t in TOOLS} == INTENCIONES


def test_tools_son_estrictos_y_cerrados():
    for t in TOOLS:
        assert t["strict"] is True
        params = t["parameters"]
        assert params["additionalProperties"] is False
        assert set(params["required"]) == set(params["properties"])


def test_anadir_alimento_items_son_estrictos():
    """El schema de cada item de anadir_alimento debe ser estricto y cerrado."""
    anadir = next(t for t in TOOLS if t["name"] == "anadir_alimento")
    item_schema = anadir["parameters"]["properties"]["items"]["items"]
    assert item_schema["additionalProperties"] is False
    assert set(item_schema["required"]) == set(item_schema["properties"])
    assert "ubicacion" in item_schema["properties"]
    assert "tipo_frigo" in item_schema["properties"]


def test_quitar_items_tienen_ubicacion_estricta():
    """'quita el yogur del frigo' necesita poder llevar ubicación por item,
    igual que consultar_alimento y anadir_alimento, para no perder el dato."""
    quitar = next(t for t in TOOLS if t["name"] == "quitar")
    item_schema = quitar["parameters"]["properties"]["items"]["items"]
    assert item_schema["additionalProperties"] is False
    assert set(item_schema["required"]) == set(item_schema["properties"])
    assert "ubicacion" in item_schema["properties"]
    assert item_schema["properties"]["ubicacion"]["enum"] == [
        "congelador",
        "frigo",
        "despensa",
        None,
    ]


# --- inferir_categoria ------------------------------------------------------


def test_inferir_categoria_normaliza_a_minusculas(fake_openai):
    c = ClienteLLM(fake_openai(datos={"categoria": "Carne"}))
    assert c.inferir_categoria("pollo") == "carne"


def test_inferir_categoria_vacia_es_error(fake_openai):
    c = ClienteLLM(fake_openai(datos={"categoria": "   "}))
    with pytest.raises(LLMError):
        c.inferir_categoria("cosa rara")


def test_inferir_categoria_usa_schema_estricto(fake_openai):
    fake = fake_openai(datos={"categoria": "carne"})
    ClienteLLM(fake).inferir_categoria("pollo")
    formato = fake.responses.llamadas[0]["text"]["format"]
    assert formato["type"] == "json_schema"
    assert formato["strict"] is True


# --- estimar_meses ----------------------------------------------------------


def test_estimar_meses_entero(fake_openai):
    c = ClienteLLM(fake_openai(datos={"meses": 4}))
    assert c.estimar_meses("carne") == 4


def test_estimar_meses_null_es_none(fake_openai):
    c = ClienteLLM(fake_openai(datos={"meses": None}))
    assert c.estimar_meses("kimchi casero") is None


def test_estimar_meses_invalido_es_error(fake_openai):
    c = ClienteLLM(fake_openai(datos={"meses": -3}))
    with pytest.raises(LLMError):
        c.estimar_meses("carne")


def test_estimar_meses_bool_es_error(fake_openai):
    # True es int en Python; no debe colarse como "1 mes".
    c = ClienteLLM(fake_openai(datos={"meses": True}))
    with pytest.raises(LLMError):
        c.estimar_meses("carne")


# --- describir_medicamento --------------------------------------------------


def test_describir_medicamento_completo(fake_openai):
    c = ClienteLLM(
        fake_openai(
            datos={
                "para_que_sirve": "Analgésico y antiinflamatorio",
                "categorias": "dolor,fiebre,inflamacion",
            }
        )
    )
    res = c.describir_medicamento("Ibuprofeno", "600mg")
    assert res["para_que_sirve"].startswith("Analgésico")
    assert res["categorias"] == "dolor,fiebre,inflamacion"


def test_describir_medicamento_desconocido(fake_openai):
    c = ClienteLLM(fake_openai(datos={"para_que_sirve": None, "categorias": ""}))
    res = c.describir_medicamento("pócima rara")
    assert res["para_que_sirve"] is None
    assert res["categorias"] == ""


# --- LLM caído / respuestas inválidas (invariante duro) ---------------------


def test_api_caida_lanza_llmerror(fake_openai):
    c = ClienteLLM(fake_openai(error=ConnectionError("API caída")))
    with pytest.raises(LLMError):
        c.analizar_mensaje("¿hay pollo?")


def test_api_caida_en_json_lanza_llmerror(fake_openai):
    c = ClienteLLM(fake_openai(error=ConnectionError("API caída")))
    with pytest.raises(LLMError):
        c.inferir_categoria("pollo")


def test_respuesta_no_json_lanza_llmerror(fake_openai):
    c = ClienteLLM(fake_openai(texto="esto no es json"))
    with pytest.raises(LLMError):
        c.inferir_categoria("pollo")


def test_respuesta_vacia_lanza_llmerror(fake_openai):
    c = ClienteLLM(fake_openai(texto=None))
    with pytest.raises(LLMError):
        c.inferir_categoria("pollo")


def test_argumentos_corruptos_lanza_llmerror(fake_openai):
    from types import SimpleNamespace

    item = SimpleNamespace(type="function_call", name="quitar", arguments="{rotos")
    c = ClienteLLM(fake_openai(output=[item]))
    with pytest.raises(LLMError):
        c.analizar_mensaje("quita el pollo")


def test_se_usa_el_modelo_configurado(fake_openai):
    fake = fake_openai(tool="no_entendido")
    ClienteLLM(fake).analizar_mensaje("hola")
    assert fake.responses.llamadas[0]["model"] == llm.MODELO
