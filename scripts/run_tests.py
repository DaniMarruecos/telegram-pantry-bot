#!/usr/bin/env python3
"""Hook PostToolUse: corre los tests tras editar un .py.

Es el sensor de verificación del harness: la verificación pasa sola, sin que
el usuario tenga que pedir "ejecuta los tests". Si salen en rojo, devuelve el
fallo a Claude (exit 2) para que lo arregle antes de seguir.

Lee el JSON del evento por stdin para saber qué fichero se tocó.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    # Leer bytes y decodificar utf-8-sig descarta un BOM inicial si lo hay
    # (Windows a veces lo añade al pipe). Robusto sin literales raros.
    raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="replace").strip()
    try:
        data = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        data = {}

    fp = data.get("tool_input", {}).get("file_path", "")
    # Solo verificamos cuando se toca código/tests Python.
    if not fp.endswith(".py"):
        sys.exit(0)

    venv_py = ROOT / ".venv" / "Scripts" / "python.exe"
    interp = str(venv_py) if venv_py.exists() else sys.executable

    # 1. Lint (ruff): milisegundos, atrapa imports muertos/errores antes que
    # los tests. Si ruff no está instalado, se salta sin bloquear.
    try:
        r = subprocess.run(
            [interp, "-m", "ruff", "check", "src", "tests", "scripts"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        if r.returncode not in (0,) and "No module named" not in (r.stderr or ""):
            out = (r.stdout + "\n" + r.stderr).strip()
            print(
                "Lint en rojo tras editar " + os.path.basename(fp) + ":\n" + out[-3000:],
                file=sys.stderr,
            )
            sys.exit(2)
    except Exception:
        pass  # nunca bloquees por un fallo del propio hook

    # 2. Tests
    try:
        r = subprocess.run(
            [interp, "-m", "pytest", "-q"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
    except Exception:
        # Nunca bloquees por un fallo del propio hook.
        sys.exit(0)

    # 0 = todo verde; 5 = no hay tests todavía. Ambos OK.
    if r.returncode in (0, 5):
        sys.exit(0)

    out = (r.stdout + "\n" + r.stderr).strip()
    print(
        "Tests en rojo tras editar " + os.path.basename(fp) + ":\n" + out[-3000:],
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main()
