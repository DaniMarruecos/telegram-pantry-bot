"""Smoke test del harness: verifica que la estructura base existe.

Da una suite en verde desde el día 1, así el hook de verificación funciona
aunque todavía no haya código del bot.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_documentos_clave_existen():
    for f in ("CLAUDE.md", "AGENTS.md", "producto.md", "tecnico.md"):
        assert (ROOT / f).exists(), f"Falta {f}"


def test_estado_en_disco_existe():
    assert (ROOT / "progress" / "current.md").exists()
    assert (ROOT / "progress" / "history.md").exists()


def test_fake_cliente_llm_es_determinista(fake_cliente_llm):
    llm = fake_cliente_llm(intenciones={"¿hay pollo?": {"intencion": "consultar_alimento"}})
    assert llm.clasificar_intencion("¿hay pollo?") == {"intencion": "consultar_alimento"}
    assert llm.clasificar_intencion("???") == {"intencion": "no_entendido"}
    assert llm.calls == [
        ("clasificar_intencion", "¿hay pollo?"),
        ("clasificar_intencion", "???"),
    ]
