#!/usr/bin/env python3
"""Hook Stop: guarda del cierre de sesion (AGENTS.md §4).

El bug que arregla: tras escribir codigo + tests en verde, paro y declaro
"hecho" sin correr el resto del cierre (reviewer → history → commit). El hook
de tests me da una senal verde automatica que confundo con "terminado"; nada
equivalente me obliga a cerrar. Este hook es esa senal que faltaba.

Como evita ser ruidoso: NO se dispara mientras el arbol esta sucio en pleno
desarrollo. Solo actua cuando hay codigo STAGED (`git add` de src/ o tests/),
que es un acto deliberado = "voy a commitear ya". En ese punto exige las piezas
del cierre §4 antes de dejarme parar:
  - review_*.md staged (el reviewer corrio y persisti su dictamen),
  - progress/history.md staged (resumen de la feature),
  - progress/current.md staged (foto viva actualizada).
Si falta algo, o si esta todo staged pero sin commitear, bloquea (exit 2) con
la checklist de lo que queda. Al commitear, el stage se vacia y el hook calla.

Respeta `stop_hook_active`: si ya venimos de un bloqueo de este hook, deja
pasar (un aviso duro basta; evita lockups).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _staged_files():
    r = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        return []
    return [ln.strip().replace("\\", "/") for ln in r.stdout.splitlines() if ln.strip()]


def main():
    raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="replace").strip()
    try:
        data = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        data = {}

    # Si ya venimos de un bloqueo de este mismo hook, no reincidir (anti-lockup).
    if data.get("stop_hook_active"):
        sys.exit(0)

    try:
        staged = _staged_files()
    except Exception:
        sys.exit(0)  # nunca bloquees por un fallo del propio hook

    codigo_staged = [f for f in staged if f.endswith(".py") and (
        f.startswith("src/") or f.startswith("tests/")
    )]
    if not codigo_staged:
        sys.exit(0)  # no hay codigo en el umbral de commit: nada que exigir

    falta = []
    if not any(f.startswith("progress/reviews/review_") for f in staged):
        falta.append(
            "lanza el subagente `reviewer` y persiste su dictamen en "
            "progress/reviews/review_<feature>.md (y stagealo)"
        )
    if "progress/history.md" not in staged:
        falta.append("anade el resumen de la feature a progress/history.md (y stagealo)")
    if "progress/current.md" not in staged:
        falta.append("actualiza progress/current.md (y stagealo)")

    if falta:
        msg = (
            "Cierre de sesion incompleto (AGENTS.md seccion 4). Hay codigo staged "
            "pero faltan pasos antes de commitear:\n  - " + "\n  - ".join(falta)
        )
    else:
        msg = (
            "Cierre listo pero SIN COMMIT: todo esta staged (codigo, review, "
            "history, current). Haz el commit para cerrar (AGENTS.md seccion 4)."
        )
    print(msg, file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
