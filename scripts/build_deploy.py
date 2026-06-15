"""Construye el artefacto de despliegue para JustRunMy.App.

Genera `dist/casita-deploy.zip` con SOLO lo que el bot necesita en producción:
el paquete `src/` y un `requirements.txt` de runtime (sin dependencias de
desarrollo). No incluye tests, docs, `progress/`, `.env` ni la BD local.

Uso:
    py scripts/build_deploy.py

Comando de arranque en el panel de JustRunMy.App:
    python -m src.bot

Variables de entorno a configurar en el panel (no van en el zip):
    TELEGRAM_TOKEN, CHAT_ID, OPENAI_API_KEY
    LOG_LEVEL (opcional, default INFO), DB_PATH (opcional, default casita.db;
    apuntar al volumen persistente para sobrevivir a redeploys)
"""
from __future__ import annotations

import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "dist" / "casita-deploy.zip"
MARCADOR_DEV = "# Desarrollo"


def requirements_runtime() -> str:
    """`requirements.txt` recortado a solo las deps de runtime.

    El fichero separa runtime y desarrollo con la línea `# Desarrollo`; cortamos
    ahí para no enviar pytest a producción. Una sola fuente de verdad: si cambia
    una dependencia, se edita `requirements.txt` y este recorte la hereda.
    """
    lineas = (RAIZ / "requirements.txt").read_text(encoding="utf-8").splitlines()
    runtime: list[str] = []
    encontrado = False
    for linea in lineas:
        if linea.strip().startswith(MARCADOR_DEV):
            encontrado = True
            break
        runtime.append(linea)
    if not encontrado:
        # Sin el marcador, este recorte enviaría pytest/ruff a producción en
        # silencio. Mejor reventar el build que desplegar deps de desarrollo.
        raise ValueError(
            f"No se encontró el marcador {MARCADOR_DEV!r} en requirements.txt; "
            "no puedo separar runtime de desarrollo. Revisa el fichero."
        )
    return "\n".join(runtime).rstrip() + "\n"


def archivos_src() -> list[Path]:
    """Todos los `.py` del paquete `src/`, sin `__pycache__`."""
    return sorted(
        p for p in (RAIZ / "src").rglob("*.py")
        if "__pycache__" not in p.parts
    )


def construir() -> Path:
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    if DESTINO.exists():
        DESTINO.unlink()
    with zipfile.ZipFile(DESTINO, "w", zipfile.ZIP_DEFLATED) as z:
        for archivo in archivos_src():
            z.write(archivo, archivo.relative_to(RAIZ).as_posix())
        z.writestr("requirements.txt", requirements_runtime())
    return DESTINO


def main() -> None:
    destino = construir()
    with zipfile.ZipFile(destino) as z:
        nombres = z.namelist()
    print(f"OK: {destino.relative_to(RAIZ)} ({destino.stat().st_size} bytes)")
    print(f"Contenido ({len(nombres)} ficheros):")
    for nombre in nombres:
        print(f"  {nombre}")
    print("\nComando de arranque en el panel: python -m src.bot")


if __name__ == "__main__":
    main()
