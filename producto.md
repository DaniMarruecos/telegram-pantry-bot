# Definición de Producto — Gestor de Congelador y Medicinas

## Visión

Un asistente conversacional familiar que permite saber en todo momento qué hay en el congelador y en el botiquín, mediante mensajes en lenguaje natural, sin fricción y sin interfaces adicionales que aprender.

---

## Usuarios y contexto de uso

**Usuarios:** 2 personas con los mismos permisos — ambos consultan y actualizan.

**Cuándo lo usan:**
- En el supermercado, para no comprar lo que ya tienen
- Al planificar la comida del día o la semana
- Al meter o sacar cosas del congelador o del botiquín
- Cuando alguien está enfermo y busca medicación disponible

**Contexto:** siempre casual y rápido, desde el móvil. Nadie se sienta a gestionar esto, lo hace de paso.

---

## Problema que resuelve

1. **Congelador:** no saben qué hay cuando están fuera de casa, y falta de control para planificar menús
2. **Medicinas:** no saben qué tienen ni para qué sirve cada cosa, recompran medicamentos duplicados, y las caducidades se escapan

---

## Funcionalidades

### Consultar
```
Daniel:  ¿hay pollo?
Bot:     Sí, tienes 2 bolsas:
           · Pechuga fileteada — congelada 12/04, caduca 12/07
           · Muslos — congelada 28/04, caduca 28/07
```

```
Daniel:  ¿tengo algo para el dolor de cabeza?
Bot:     Sí:
           · Ibuprofeno 600mg — caduca 08/2026
           · Paracetamol 1g — caduca 03/2027
```

### Añadir
```
Daniel:  Meto carne picada, de hoy
Bot:     ¿Cuándo caduca?
Daniel:  15/08/2026
Bot:     Carne picada guardada. Caduca 15/08.
```
*Si no sabe la fecha: caducidad estimada en 3 meses por defecto.*

```
Daniel:  Añade ibuprofeno 600
Bot:     Buscando... Ibuprofeno 600mg: analgésico y antiinflamatorio.
         ¿Cuándo caduca?
Daniel:  08/2026
Bot:     Guardado.
```
*El bot busca automáticamente para qué sirve el medicamento — el usuario no tiene que saberlo.*

### Quitar
```
Daniel:  Quita la merluza
Bot:     Tienes 2 filetes. ¿Los quito todos o solo uno?
Daniel:  Solo uno
Bot:     Hecho. Te queda 1 filete.
```

### Alertas automáticas de caducidad
- **Comida:** 7 días antes de la fecha de caducidad
- **Medicinas:** el mismo día que caducan

```
Bot:  ⚠️ Congelador: Carne picada caduca el 12/05 (en 7 días)
Bot:  💊 Botiquín: Ibuprofeno 600mg caduca hoy
```

---

## Modelo de datos

### Alimento (Congelador)

| Campo | Imprescindible | Notas |
|---|---|---|
| nombre | Sí | |
| cantidad + unidad | Sí | Permite gestionar "quita uno de dos" |
| fecha_congelacion | Sí | Referencia temporal, ordena por antigüedad |
| fecha_caducidad | Sí | Si no se sabe, se estiman 3 meses por defecto |
| caducidad_estimada | Sí | Flag que indica si la fecha es real o estimada |
| notas | No | Descripción libre opcional |

### Medicamento (Botiquín)

| Campo | Imprescindible | Notas |
|---|---|---|
| nombre | Sí | |
| dosis | Sí | Diferencia ibuprofeno 400 de ibuprofeno 600 |
| para_que_sirve | Sí | Generado automáticamente por búsqueda web |
| fecha_caducidad | Sí | Formato mes/año, se trata como fin de mes |
| cantidad de pastillas | No | Fuera del MVP |
| notas | No | Uso libre |

---

## Fuera de alcance del MVP

- Sugerencias de menús o recetas
- Lista de la compra automática
- Historial de consumo
- Control de cuántas pastillas quedan
- Imágenes o voz
- Interfaz web o app
- Múltiples unidades familiares

---

## Criterios de éxito

1. La lista se mantiene actualizada por ambos usuarios
2. Las consultas resuelven la duda en menos de 5 segundos
3. Las alertas de caducidad generan acción real
4. El bot entiende lenguaje natural cotidiano sin comandos exactos
5. Cero mantenimiento activo
6. Ambos lo siguen usando pasadas 4 semanas

---

## Pendiente (fase técnica)

- Elección de plataforma de mensajería (Telegram, WhatsApp u otra)
- Diseño de arquitectura y base de datos
- Elección de stack tecnológico
