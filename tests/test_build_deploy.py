"""Tests del recorte de dependencias del artefacto de deploy.

El build separa runtime de desarrollo por el marcador `# Desarrollo` en
`requirements.txt`. Si ese marcador desaparece (reordenación, edición), el
recorte debe REVENTAR en vez de colar pytest/ruff en producción en silencio.
"""

from scripts import build_deploy


def _con_requirements(monkeypatch, tmp_path, contenido: str):
    """Apunta el build a un requirements.txt de prueba en tmp_path."""
    (tmp_path / "requirements.txt").write_text(contenido, encoding="utf-8")
    monkeypatch.setattr(build_deploy, "RAIZ", tmp_path)


def test_recorta_en_el_marcador(monkeypatch, tmp_path):
    _con_requirements(
        monkeypatch,
        tmp_path,
        ("openai>=1.66\npython-dotenv>=1.0\n\n# Desarrollo\npytest>=8\nruff>=0.4\n"),
    )
    runtime = build_deploy.requirements_runtime()
    assert "openai>=1.66" in runtime
    assert "python-dotenv>=1.0" in runtime
    # Las deps de desarrollo NO viajan a producción.
    assert "pytest" not in runtime
    assert "ruff" not in runtime


def test_sin_marcador_revienta(monkeypatch, tmp_path):
    """Sin `# Desarrollo` no se puede distinguir runtime de dev → error explícito."""
    import pytest

    _con_requirements(
        monkeypatch,
        tmp_path,
        (
            "openai>=1.66\n"
            "pytest>=8\n"  # sin marcador: colaría a producción si no reventara
        ),
    )
    with pytest.raises(ValueError, match="marcador"):
        build_deploy.requirements_runtime()
