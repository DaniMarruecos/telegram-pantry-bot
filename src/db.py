"""Capa de acceso a SQLite. Toda operación de BD pasa por aquí; nada de SQL
suelto por el resto del código.

Convenciones:
- Las fechas se guardan como ISO 8601 (YYYY-MM-DD). Las funciones aceptan
  objetos `datetime.date` y los serializan; la lectura devuelve filas crudas
  (`sqlite3.Row`) con las fechas en texto. La conversión de vuelta a `date` es
  responsabilidad del caller (normalmente con `fechas.py`).
- La caducidad de los alimentos del congelador NO se almacena por defecto (es NULL):
  se calcula en runtime como `fecha_entrada + meses` de `reglas_caducidad`
  (ver `tecnico.md` §4). Para el frigo u otros usos con caducidad conocida, se usa
  la columna `fecha_caducidad`.
- Extensión sobre `tecnico.md`: `alimentos` tiene `ubicacion` (DEFAULT
  'congelador') para poder crecer a frigo/despensa sin reescribir el esquema.
"""

from __future__ import annotations

import sqlite3
from datetime import date

CONFIG_POR_DEFECTO = {
    "hora_alertas": "11:00",
}


def conectar(path: str = ":memory:") -> sqlite3.Connection:
    """Abre una conexión con `row_factory` de filas tipo dict."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    """Crea las tablas si no existen y siembra la config por defecto."""
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS alimentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL DEFAULT 1,
            unidad TEXT,
            categoria TEXT,
            ubicacion TEXT NOT NULL DEFAULT 'congelador',
            fecha_entrada TEXT NOT NULL,
            fecha_caducidad TEXT,
            alerta_enviada INTEGER NOT NULL DEFAULT 0,
            alerta_caducado_enviada INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS medicamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL DEFAULT 1,
            dosis TEXT,
            categorias TEXT,
            para_que_sirve TEXT,
            fecha_caducidad TEXT NOT NULL,
            fecha_entrada TEXT NOT NULL,
            alerta_caducidad_enviada INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS reglas_caducidad (
            categoria TEXT PRIMARY KEY,
            meses INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS config (
            clave TEXT PRIMARY KEY,
            valor TEXT NOT NULL
        );
        """
    )
    for clave, valor in CONFIG_POR_DEFECTO.items():
        conn.execute(
            "INSERT OR IGNORE INTO config (clave, valor) VALUES (?, ?)",
            (clave, valor),
        )

    # Migraciones
    columnas_alimentos = [
        fila["name"] for fila in conn.execute("PRAGMA table_info(alimentos)").fetchall()
    ]
    if "fecha_congelacion" in columnas_alimentos:
        conn.execute(
            "ALTER TABLE alimentos RENAME COLUMN fecha_congelacion TO fecha_entrada"
        )
    if "fecha_caducidad" not in columnas_alimentos:
        conn.execute("ALTER TABLE alimentos ADD COLUMN fecha_caducidad TEXT")
    if "alerta_7dias_enviada" in columnas_alimentos:
        conn.execute(
            "ALTER TABLE alimentos RENAME COLUMN alerta_7dias_enviada TO alerta_enviada"
        )
    if "alerta_caducado_enviada" not in columnas_alimentos:
        conn.execute(
            "ALTER TABLE alimentos ADD COLUMN alerta_caducado_enviada INTEGER NOT NULL DEFAULT 0"
        )

    conn.commit()


# --- Alimentos --------------------------------------------------------------


def add_alimento(
    conn: sqlite3.Connection,
    nombre: str,
    fecha_entrada: date,
    cantidad: int = 1,
    unidad: str | None = None,
    categoria: str | None = None,
    ubicacion: str = "congelador",
    fecha_caducidad: date | None = None,
) -> int:
    """Inserta un alimento y devuelve su id."""
    cur = conn.execute(
        """
        INSERT INTO alimentos
            (nombre, cantidad, unidad, categoria, ubicacion, fecha_entrada, fecha_caducidad)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            nombre,
            cantidad,
            unidad,
            categoria,
            ubicacion,
            fecha_entrada.isoformat(),
            fecha_caducidad.isoformat() if fecha_caducidad else None,
        ),
    )
    conn.commit()
    return int(cur.lastrowid)


def get_alimento(conn: sqlite3.Connection, id_: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM alimentos WHERE id = ?", (id_,)).fetchone()


def buscar_alimentos(
    conn: sqlite3.Connection, texto: str, ubicacion: str | None = None
) -> list[sqlite3.Row]:
    """Búsqueda difusa: LIKE sobre nombre y categoría. 'pollo' encuentra
    'pechuga de pollo'. `ubicacion` filtra (congelador/frigo/despensa) si se da."""
    patron = f"%{texto}%"
    if ubicacion:
        return conn.execute(
            """
            SELECT * FROM alimentos
            WHERE (nombre LIKE ? OR categoria LIKE ?) AND ubicacion = ?
            ORDER BY categoria, nombre
            """,
            (patron, patron, ubicacion),
        ).fetchall()
    return conn.execute(
        """
        SELECT * FROM alimentos
        WHERE nombre LIKE ? OR categoria LIKE ?
        ORDER BY categoria, nombre
        """,
        (patron, patron),
    ).fetchall()


def listar_alimentos(
    conn: sqlite3.Connection, ubicacion: str | None = None
) -> list[sqlite3.Row]:
    """Lista todos los alimentos, opcionalmente filtrados por `ubicacion`."""
    if ubicacion:
        return conn.execute(
            "SELECT * FROM alimentos WHERE ubicacion = ? ORDER BY categoria, nombre",
            (ubicacion,),
        ).fetchall()
    return conn.execute("SELECT * FROM alimentos ORDER BY categoria, nombre").fetchall()


def cambiar_cantidad_alimento(
    conn: sqlite3.Connection, id_: int, cantidad: int
) -> None:
    """Actualiza la cantidad (para 'quita uno de dos'). No elimina la fila."""
    conn.execute("UPDATE alimentos SET cantidad = ? WHERE id = ?", (cantidad, id_))
    conn.commit()


def eliminar_alimento(conn: sqlite3.Connection, id_: int) -> None:
    conn.execute("DELETE FROM alimentos WHERE id = ?", (id_,))
    conn.commit()


def alimentos_pendientes_alerta(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    """Alimentos cuya alerta de caducidad próxima aún no se ha enviado."""
    return conn.execute(
        "SELECT * FROM alimentos WHERE alerta_enviada = 0"
    ).fetchall()


def marcar_alerta_alimento(conn: sqlite3.Connection, id_: int) -> None:
    conn.execute("UPDATE alimentos SET alerta_enviada = 1 WHERE id = ?", (id_,))
    conn.commit()


def alimentos_pendientes_alerta_caducado(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    """Alimentos del frigo ya caducados cuya alerta 'ha caducado' no se ha enviado."""
    return conn.execute(
        """
        SELECT * FROM alimentos
        WHERE ubicacion = 'frigo' AND fecha_caducidad IS NOT NULL
          AND alerta_caducado_enviada = 0
        """
    ).fetchall()


def marcar_alerta_caducado(conn: sqlite3.Connection, id_: int) -> None:
    conn.execute("UPDATE alimentos SET alerta_caducado_enviada = 1 WHERE id = ?", (id_,))
    conn.commit()


# --- Medicamentos -----------------------------------------------------------


def add_medicamento(
    conn: sqlite3.Connection,
    nombre: str,
    fecha_caducidad: date,
    fecha_entrada: date,
    cantidad: int = 1,
    dosis: str | None = None,
    categorias: str | None = None,
    para_que_sirve: str | None = None,
) -> int:
    cur = conn.execute(
        """
        INSERT INTO medicamentos
            (nombre, cantidad, dosis, categorias, para_que_sirve,
             fecha_caducidad, fecha_entrada)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            nombre,
            cantidad,
            dosis,
            categorias,
            para_que_sirve,
            fecha_caducidad.isoformat(),
            fecha_entrada.isoformat(),
        ),
    )
    conn.commit()
    return int(cur.lastrowid)


def get_medicamento(conn: sqlite3.Connection, id_: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM medicamentos WHERE id = ?", (id_,)).fetchone()


def buscar_medicamentos_por_sintoma(
    conn: sqlite3.Connection, sintoma: str
) -> list[sqlite3.Row]:
    """Las medicinas se consultan por síntoma: LIKE sobre `categorias`. No llama
    al LLM (las categorías se infirieron al añadir)."""
    return conn.execute(
        "SELECT * FROM medicamentos WHERE categorias LIKE ? ORDER BY nombre",
        (f"%{sintoma}%",),
    ).fetchall()


def buscar_medicamentos_por_nombre(
    conn: sqlite3.Connection, texto: str
) -> list[sqlite3.Row]:
    """Búsqueda difusa de medicamentos por nombre. Para el flujo de 'quitar'."""
    return conn.execute(
        "SELECT * FROM medicamentos WHERE nombre LIKE ? ORDER BY nombre",
        (f"%{texto}%",),
    ).fetchall()


def cambiar_cantidad_medicamento(
    conn: sqlite3.Connection, id_: int, cantidad: int
) -> None:
    conn.execute("UPDATE medicamentos SET cantidad = ? WHERE id = ?", (cantidad, id_))
    conn.commit()


def eliminar_medicamento(conn: sqlite3.Connection, id_: int) -> None:
    conn.execute("DELETE FROM medicamentos WHERE id = ?", (id_,))
    conn.commit()


def medicamentos_pendientes_alerta(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return conn.execute(
        "SELECT * FROM medicamentos WHERE alerta_caducidad_enviada = 0"
    ).fetchall()


def marcar_alerta_medicamento(conn: sqlite3.Connection, id_: int) -> None:
    conn.execute(
        "UPDATE medicamentos SET alerta_caducidad_enviada = 1 WHERE id = ?", (id_,)
    )
    conn.commit()


# --- reglas_caducidad (caché de estimaciones) -------------------------------


def get_meses_regla(conn: sqlite3.Connection, categoria: str) -> int | None:
    """Meses estimados para una categoría, o None si no hay regla cacheada."""
    fila = conn.execute(
        "SELECT meses FROM reglas_caducidad WHERE categoria = ?", (categoria,)
    ).fetchone()
    return int(fila["meses"]) if fila is not None else None


def set_regla(conn: sqlite3.Connection, categoria: str, meses: int) -> None:
    """Guarda/actualiza la regla de una categoría (caché tras consultar al LLM)."""
    conn.execute(
        """
        INSERT INTO reglas_caducidad (categoria, meses) VALUES (?, ?)
        ON CONFLICT(categoria) DO UPDATE SET meses = excluded.meses
        """,
        (categoria, meses),
    )
    conn.commit()


# --- config -----------------------------------------------------------------


def get_config(conn: sqlite3.Connection, clave: str) -> str | None:
    fila = conn.execute("SELECT valor FROM config WHERE clave = ?", (clave,)).fetchone()
    return fila["valor"] if fila is not None else None


def set_config(conn: sqlite3.Connection, clave: str, valor: str) -> None:
    conn.execute(
        """
        INSERT INTO config (clave, valor) VALUES (?, ?)
        ON CONFLICT(clave) DO UPDATE SET valor = excluded.valor
        """,
        (clave, valor),
    )
    conn.commit()
