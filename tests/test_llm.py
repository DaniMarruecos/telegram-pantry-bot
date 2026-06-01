"""Tests de la puerta al LLM. El cliente OpenAI se stubea (`fake_openai`):
nunca se llama a la API de verdad."""
import json

import pytest

from src import llm
from src.llm import ClienteLLM, LLMError


def cliente(fake_openai, datos=None, content=None, error=None):
    """Atajo: construye un ClienteLLM con un doble que devuelve `datos` (como
    JSON), `content` crudo, o lanza `error`."""
    if datos is not None:
        content = json.dumps(datos)
    return ClienteLLM(fake_openai(content=content, error=error))


# --- clasificar_intencion ---------------------------------------------------

def test_clasificar_intencion_valida(fake_openai):
    c = cliente(fake_openai, {"intencion": "consultar_alimento"})
    assert c.clasificar_intencion("¿hay pollo?") == {"intencion": "consultar_alimento"}


def test_clasificar_intencion_desconocida_se_normaliza(fake_openai):
    c = cliente(fake_openai, {"intencion": "bailar_salsa"})
    assert c.clasificar_intencion("baila") == {"intencion": "no_entendido"}


def test_clasificar_intencion_sin_campo(fake_openai):
    c = cliente(fake_openai, {"otra_cosa": 1})
    assert c.clasificar_intencion("hmm") == {"intencion": "no_entendido"}


# --- analizar_mensaje -------------------------------------------------------

def test_analizar_mensaje_intencion_y_entidad(fake_openai):
    c = cliente(fake_openai, {"intencion": "consultar_medicamento", "entidad": "dolor"})
    assert c.analizar_mensaje("¿tengo algo para el dolor de cabeza?") == {
        "intencion": "consultar_medicamento",
        "entidad": "dolor",
    }


def test_analizar_mensaje_intencion_desconocida_se_normaliza(fake_openai):
    c = cliente(fake_openai, {"intencion": "bailar_salsa", "entidad": "x"})
    assert c.analizar_mensaje("baila")["intencion"] == "no_entendido"


def test_analizar_mensaje_entidad_vacia_es_none(fake_openai):
    c = cliente(fake_openai, {"intencion": "consultar_alimento", "entidad": "   "})
    assert c.analizar_mensaje("¿qué hay?")["entidad"] is None


def test_analizar_mensaje_entidad_null_es_none(fake_openai):
    c = cliente(fake_openai, {"intencion": "consultar_alimento", "entidad": None})
    assert c.analizar_mensaje("¿qué hay?")["entidad"] is None


# --- inferir_categoria ------------------------------------------------------

def test_inferir_categoria_normaliza_a_minusculas(fake_openai):
    c = cliente(fake_openai, {"categoria": "Carne"})
    assert c.inferir_categoria("pollo") == "carne"


def test_inferir_categoria_vacia_es_error(fake_openai):
    c = cliente(fake_openai, {"categoria": "   "})
    with pytest.raises(LLMError):
        c.inferir_categoria("cosa rara")


# --- estimar_meses ----------------------------------------------------------

def test_estimar_meses_entero(fake_openai):
    c = cliente(fake_openai, {"meses": 4})
    assert c.estimar_meses("carne") == 4


def test_estimar_meses_null_es_none(fake_openai):
    c = cliente(fake_openai, {"meses": None})
    assert c.estimar_meses("kimchi casero") is None


def test_estimar_meses_invalido_es_error(fake_openai):
    c = cliente(fake_openai, {"meses": -3})
    with pytest.raises(LLMError):
        c.estimar_meses("carne")


def test_estimar_meses_bool_es_error(fake_openai):
    # True es int en Python; no debe colarse como "1 mes".
    c = cliente(fake_openai, {"meses": True})
    with pytest.raises(LLMError):
        c.estimar_meses("carne")


# --- describir_medicamento --------------------------------------------------

def test_describir_medicamento_completo(fake_openai):
    c = cliente(fake_openai, {
        "para_que_sirve": "Analgésico y antiinflamatorio",
        "categorias": "dolor,fiebre,inflamacion",
    })
    res = c.describir_medicamento("Ibuprofeno", "600mg")
    assert res["para_que_sirve"].startswith("Analgésico")
    assert res["categorias"] == "dolor,fiebre,inflamacion"


def test_describir_medicamento_desconocido(fake_openai):
    c = cliente(fake_openai, {"para_que_sirve": None, "categorias": ""})
    res = c.describir_medicamento("pócima rara")
    assert res["para_que_sirve"] is None
    assert res["categorias"] == ""


# --- LLM caído / respuestas inválidas (invariante duro) ---------------------

def test_api_caida_lanza_llmerror(fake_openai):
    c = cliente(fake_openai, error=ConnectionError("API caída"))
    with pytest.raises(LLMError):
        c.clasificar_intencion("¿hay pollo?")


def test_respuesta_no_json_lanza_llmerror(fake_openai):
    c = cliente(fake_openai, content="esto no es json")
    with pytest.raises(LLMError):
        c.clasificar_intencion("¿hay pollo?")


def test_respuesta_vacia_lanza_llmerror(fake_openai):
    c = cliente(fake_openai, content=None)
    with pytest.raises(LLMError):
        c.clasificar_intencion("¿hay pollo?")


def test_se_usa_el_modelo_configurado(fake_openai):
    fake = fake_openai(content=json.dumps({"intencion": "quitar"}))
    ClienteLLM(fake).clasificar_intencion("quita la merluza")
    assert fake.chat.completions.llamadas[0]["model"] == llm.MODELO
