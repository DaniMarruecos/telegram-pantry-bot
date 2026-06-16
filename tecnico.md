# Diseño Técnico — APP-Casita

Este documento define el stack, la arquitectura, los flujos conversacionales y el esquema de base de datos para implementar el bot descrito en `producto.md`. Donde haya conflicto entre ambos, manda este documento.

---

## 1. Stack

### Hosting
- **Inicial:** JustRunMy.App (gratuito, 24/7 sin sleep)
- **Plan B:** Hetzner Cloud (3.49€/mes) si JustRunMy.App falla

### Plataforma de mensajería
- **Telegram** — API gratuita, sin restricciones, soporte nativo para bots
- El bot vive en un grupo privado de Telegram con los 2 usuarios. Solo responde a ese grupo: cualquier mensaje de otro chat se ignora.

### Lenguaje
- **Python** — estándar para bots de Telegram, librería madura, fácil de mantener

### Librería de Telegram
- **python-telegram-bot v21** — API limpia, documentación excelente
- **Modo polling** (no webhook) — funciona en cualquier entorno sin configurar HTTPS

### LLM
- **gpt-5.4-mini (OpenAI), Responses API + tool calling `strict`** — `analizar_mensaje`
  clasifica la intención (un tool por intención) y extrae sus parámetros en UNA llamada, con
  la forma del JSON garantizada por la API. También infiere categorías y describe medicamentos.
- API key disponible. Coste estimado: <0,50€/mes
- Si la API cae, el bot responde "sistema caído, vuelve a intentarlo"

### Scheduler de alertas
- **APScheduler v3** — corre en hilo de fondo dentro del mismo proceso Python
- Zona horaria: `Europe/Madrid`. Hora por defecto: 11:00 (configurable en BD)

### Base de datos
- **SQLite** — fichero local en el mismo servidor, sin configuración adicional, suficiente para 2 usuarios

---

## 2. Arquitectura

### Flujo de un mensaje

```
Telegram → Polling → Handler principal
                          │
              ¿Mensaje del chat_id autorizado?
                     Sí ──┤── No → ignorar
                          │
              ¿Hay flujo conversacional activo?
                     Sí ──┤── No
                     │         │
             Continuar    Clasificar intención
             flujo        con LLM
                              │
                          Ejecutar handler
                              │
                          Responder al grupo
```

### Estado conversacional

Vive en memoria (diccionario Python), indexado por `user_id` para no mezclar flujos si los dos usuarios escriben a la vez.

```
{
  user_id: {
    "flujo": "anadir_alimento",
    "paso": "esperando_caducidad",
    "datos": { "nombre": "pollo", "cantidad": 2, "unidad": "filetes" },
    "timestamp": ...
  }
}
```

- **Timeout:** 10 minutos sin respuesta → el estado se limpia
- **Si el bot reinicia:** los flujos a medias se pierden. El usuario reintenta. Aceptable para 2 usuarios.

### Caducidad automática al añadir alimento

Cuando el usuario no indica fecha:
1. El LLM infiere la categoría del alimento (pollo → "carne")
2. Se busca esa categoría en la tabla `reglas_caducidad`
3. **Si existe:** se aplica esa estimación, se confirma al usuario
4. **Si no existe:** se pregunta al LLM cuántos meses dura ese tipo de alimento congelado, se guarda en `reglas_caducidad` para reutilizar, y se aplica
5. **Si el LLM tampoco lo sabe:** el alimento se guarda sin fecha. El bot avisa: "añadido sin fecha de caducidad — ya te encargas tú"

### Alertas (job diario a las 11:00)

Corre con APScheduler en el mismo proceso. Cada día:

1. Alimentos donde `fecha_congelacion + meses (reglas_caducidad)` cae en ≤7 días y `alerta_7dias_enviada = 0` → avisa y marca a 1. Si no hay regla para la categoría, no hay alerta.
2. Medicamentos con `fecha_caducidad` hoy y `alerta_caducidad_enviada = 0` → avisa y marca a 1

Si un item fue borrado antes de la alerta, no aparece en la consulta y no se avisa. El bot **nunca borra automáticamente**.

### Items caducados

Los medicamentos con `fecha_caducidad` anterior a hoy aparecen en consultas con aviso explícito:
```
Ibuprofeno 600mg (2 cajas) ⚠️ caducado desde 31/08/2025
```
Los alimentos muestran cuánto tiempo llevan congelados, y si su categoría tiene regla, también cuánto les queda:
```
Pollo (2 filetes) — congelado hace 3 meses (estimado: 1 mes restante)
Merluza (1 filete) — congelada hace 7 meses ⚠️ tiempo estimado superado
```

---

## 3. Flujos conversacionales

### Añadir alimento

**Con fecha (un solo intercambio):**
```
Tú:  añade 2 filetes de merluza, 
Bot: Añadido: 2 filetes de merluza, caduca 15/08/2026. ✓
```

**Sin fecha, con regla cacheada:**
```
Tú:  he metido pollo
Bot: Para pollo estimo 4 meses — caduca 05/09/2026. ¿Correcto?
Tú:  sí
Bot: Añadido. ✓
```

**Sin fecha, regla nueva:** el LLM la calcula y la guarda en `reglas_caducidad` para futuras veces. Mismo flujo de confirmación.

**Sin fecha que el LLM no sabe estimar:**
```
Tú:  he metido kimchi casero
Bot: Añadido sin fecha de caducidad. Ya te encargas tú. ✓
```

### Añadir medicamento

```
Tú:  añade ibuprofeno 600, 2 cajas
Bot: Ibuprofeno 600mg: alivia el dolor, reduce fiebre e inflamación. ¿Correcto?
Tú:  sí
Bot: ¿Cuándo caduca? (ej: 08/2027)
Tú:  08/2027
Bot: Añadido: 2 cajas de Ibuprofeno 600mg, caduca 31/08/2027. ✓
```

Si el LLM no encuentra info:
```
Bot: No encontré información sobre este medicamento. ¿Para qué sirve? (o escribe "saltar")
```

### Consultar alimentos

**Por nombre:**
```
Tú:  ¿hay pollo?
Bot: Sí:
     · Pollo (2 filetes) — congelado 12/04, 1 mes restante estimado
```

El matching es difuso: "pollo" encuentra "pechuga de pollo", "muslos de pollo", etc. (LIKE en `nombre` y `categoria`).

**Todo el congelador** (agrupado por categoría):
```
Tú:  ¿qué tengo en el congelador?
Bot: Carne: Pollo (2 filetes, 1 mes restante), Carne picada (1 bote, 3 meses restantes)
     Pescado: Merluza (1 filete) ⚠️ tiempo estimado superado
```

### Consultar medicamentos

Siempre por síntoma. No existe "lista todos los medicamentos":
```
Tú:  ¿tengo algo para el dolor?
Bot: Sí:
     · Ibuprofeno 600mg (2 cajas) — caduca 31/08/2027
     · Paracetamol 1g (1 caja) — caduca 31/03/2026 ⚠️ caducado
```

El bot busca en el campo `categorias` del medicamento con `LIKE %dolor%`. No llama al LLM en cada consulta.

### Quitar

**Uno de varios:**
```
Tú:  quita un filete de merluza
Bot: Quedará 1 filete de merluza. ¿Confirmas?
Tú:  sí
Bot: Actualizado. ✓
```

**El último:**
```
Tú:  quita la merluza
Bot: Es el último filete. Se eliminará del registro. ¿Confirmas?
Tú:  sí
Bot: Eliminado. ✓
```

**Varios a la vez:**
```
Tú:  quita la merluza y el pollo
Bot: Voy a eliminar:
     · Merluza (1 filete)
     · Pollo (2 filetes)
     ¿Confirmas?
Tú:  sí
Bot: Eliminados. ✓
```

**Ambigüedad** (varias filas con el mismo nombre): el bot lista las opciones y pide cuál.

El bot **nunca borra sin confirmación explícita**. "Sí", "dale", "ok", "confirmo" se aceptan como confirmación.

### Editar

No hay flujo de edición. Si te equivocas, borras y vuelves a añadir.

### Bot no entiende

```
Bot: No entendí eso. Puedo ayudarte con:
     · Añadir alimentos o medicamentos
     · Consultar qué hay ("¿hay pollo?", "¿tengo algo para el dolor?")
     · Quitar cosas ("quita la merluza")
```

---

## 4. Esquema de base de datos

### `alimentos`
| Campo | Tipo | Notas |
|---|---|---|
| id | INTEGER PK | Autoincremental |
| nombre | TEXT NOT NULL | |
| cantidad | INTEGER NOT NULL DEFAULT 1 | |
| unidad | TEXT | "filetes", "kg", "botes" — opcional |
| categoria | TEXT | Inferida por LLM ("carne", "pescado", "verdura"...) |
| ubicacion | TEXT NOT NULL DEFAULT 'congelador' | Dónde está: `congelador`, `frigo`, `despensa`. Permite crecer sin reescribir el esquema |
| fecha_entrada | TEXT NOT NULL | ISO 8601 (YYYY-MM-DD), fecha en que se metió en el sistema |
| fecha_caducidad | TEXT | ISO 8601. NULL en congelador (se calcula en runtime); en frigo se guarda la caducidad conocida |
| alerta_7dias_enviada | INTEGER NOT NULL DEFAULT 0 | Boolean. Gobierna el aviso de caducidad (congelador y frigo) |

En **congelador** la caducidad no se almacena (`fecha_caducidad` NULL): se calcula en runtime como `fecha_entrada + meses` de `reglas_caducidad`. Si no hay regla para la categoría, no hay alerta. En **frigo** sí se guarda `fecha_caducidad` (introducida por el usuario o, para sobras, `fecha_entrada + 3 días`).

### `medicamentos`
| Campo | Tipo | Notas |
|---|---|---|
| id | INTEGER PK | Autoincremental |
| nombre | TEXT NOT NULL | |
| cantidad | INTEGER NOT NULL DEFAULT 1 | Número de cajas |
| dosis | TEXT | "600mg", "1g" — texto libre |
| categorias | TEXT | Lista separada por comas inferida por LLM al añadir ("dolor,fiebre,inflamacion") |
| para_que_sirve | TEXT | Descripción libre generada por LLM. NULL si falla |
| fecha_caducidad | TEXT NOT NULL | ISO 8601: último día del mes indicado (YYYY-MM-DD) |
| fecha_entrada | TEXT NOT NULL | ISO 8601 |
| alerta_caducidad_enviada | INTEGER NOT NULL DEFAULT 0 | Boolean |

### `reglas_caducidad`
| Campo | Tipo | Notas |
|---|---|---|
| categoria | TEXT PK | "carne", "pescado", "verdura"... |
| meses | INTEGER NOT NULL | Meses estimados de duración congelado |

Funciona como caché: cuando el LLM calcula la duración de una categoría nueva, se guarda aquí para reutilizar sin volver a llamar al LLM.

### `config`
DDL: `config(clave TEXT PRIMARY KEY, valor TEXT NOT NULL)`

| Clave | Valor inicial | Notas |
|---|---|---|
| hora_alertas | "11:00" | Hora de envío de alertas diarias |
| chat_id | — | ID del grupo Telegram autorizado. Hardcodeado en .env o capturado con comando `/start` desde el grupo |

---

## 5. Comportamiento ante errores

- **API del LLM caída:** el bot responde "sistema caído, vuelve a intentarlo". No intenta funcionar sin LLM.
- **Mensaje de un chat no autorizado:** se ignora silenciosamente.
- **Mensaje vacío o sin sentido:** ver flujo "Bot no entiende".
- **El bot reinicia con un flujo conversacional a medias:** se pierde. El usuario reintenta.
- **Edición de fecha de un item ya alertado:** no aplica — no hay edición. Si se borra y se vuelve a añadir, los flags arrancan a 0.
