# Mapa de la web — megasl.com

Arquitecto de la web · 28-11-2026.
Lee primero: `.agents/product-marketing.md`, `investigacion/clientes.md`, `investigacion/busquedas.md`,
`investigacion/competencia.md`, `investigacion/referencias-diseno.md` §3.
Autocompletado real de Google (28-11-2026, 409 consultas, `hl=es&gl=es`): `investigacion/busquedas.md` §0.
Las búsquedas entre comillas de este documento salen de ahí, literales.
Skills aplicadas: `site-architecture` (árbol, URLs, menú, enlaces), `cro` (una acción por página, fricción),
`schema` (datos estructurados), `seo-audit` (local, redirecciones, canónicas).
El recorrido de cada producto hasta pedir precio está en `estrategia/recorridos.md`.

**Leyenda:** `[confirmar]` = dato que tiene que dar el negocio; la página funciona sin él (se dice qué hace en su
lugar). `[I]` = decisión o inferencia mía. `[V]` = lo dice la fuente citada.

---

## 0. Resumen en 6 líneas

1. **megasl.com es el almacén y el taller de Mendívil 24**: tablero, corte, canteado, mecanizado y lo que sale
   del taller con tarifa (encimeras, puertas lacadas, cubrerradiadores). **Los armarios instalados viven en
   armariosmadrid.online.** `[confirmar]`
2. Web plana: todas las páginas de producto cuelgan de la portada (un clic). Nada a más de dos clics.
3. Cada página de producto responde a una búsqueda, dice qué necesitamos para darte precio y termina en su
   propio formulario, que ya sabe de qué producto vienes.
4. El menú tiene 6 entradas y un botón: Corte de tablero, Encimeras, Puertas lacadas, Cubrerradiadores,
   Armarios (sale a armariosmadrid.online) y Contacto, con el botón «Pide precio».
5. La demo: portada + encimeras + corte de tablero + contacto, con el formulario común `/presupuesto/`.
   Añado cubrerradiadores como quinta página si da tiempo (§7).
6. Las 41 URL de hoy se redirigen una a una (§6) para no perder lo que ya sale en Google (corte de tableros,
   puertas lacadas, cubrerradiadores, compacto).

---

## 1. megasl.com y armariosmadrid.online: qué hace cada una `[confirmar]`

### Lo que sabemos
- Las dos son de Maderas Eugenio García SL, CIF B79302261 (aviso legal de armariosmadrid.online, leído el
  28-11-2026) [V `negocio.md`].
- armariosmadrid.online es moderna, para particulares, con 12 páginas de barrio, 8 proyectos, precio de armarios
  (desde 900 €) y WhatsApp en todas las páginas [V `clientes.md` §1.2]. La ficha de Google de Mendívil 24 se
  llama «Armarios Madrid Online» (4,3★, 54 reseñas) [V].
- megasl.com sale arriba para «corte de tableros a medida madrid» y para puertas lacadas en blanco; su página de
  compacto sale para «compacto hpl a medida» [V lo devuelto en `busquedas.md` §2, §4, §5].
- En cubrerradiadores salen las dos webs según la consulta [V `busquedas.md` §6 y `competencia.md` §4.2]: se
  quitan la búsqueda la una a la otra.

### Propuesta por defecto: reparto por lo que el cliente quiere hacer

| | megasl.com | armariosmadrid.online |
|---|---|---|
| **Qué es** | El almacén y el taller: «te cortamos el tablero» y «te lo hacemos en el taller» | La carpintería instalada en casa: «te medimos, fabricamos y montamos el armario» |
| **Para quién** | Profesional (carpintero, montador) y particular que monta él; particular que compra un producto con tarifa | Particular que quiere el trabajo hecho y no va a montar nada |
| **Productos** | Corte y canteado, mecanizado, catálogo de tableros, compacto HPL, **encimeras**, **puertas lacadas** (en block o instaladas), **cubrerradiadores** (para recoger o instalados), frentes e interiores **en kit para montar tú** `[confirmar]` | Armarios empotrados y a medida, vestidores, interiores instalados, cajoneras, correderas, filomuro, separadores, tarimas, proyectos y barrios |
| **Cómo se pide** | Formulario por producto + WhatsApp + venir al mostrador | Su formulario de armarios + WhatsApp (como hoy) |

**Por qué este reparto** [I, sobre lo verificado]:
1. **Cada web conserva lo que ya le funciona.** megasl.com ya sale en corte, puertas lacadas y compacto;
   armariosmadrid.online ya tiene barrios, proyectos y la ficha de Google con su nombre. Juntarlo todo en una web
   obliga a mover dos dominios y arriesga lo ganado.
2. **El cliente llega con dos preguntas distintas.** «¿Me cortáis este despiece?» y «¿Cuánto me cuesta un armario
   empotrado montado?» piden páginas, pruebas y formularios distintos (`clientes.md` §2, segmentos A/B frente a C).
3. **Puertas lacadas y cubrerradiadores se quedan en megasl.com** porque son productos del taller con tarifa o regla
   de medida propia que también se venden sin montar («en block», «para recoger») [V megasl.com], y porque sus
   páginas en megasl.com ya salen [V `busquedas.md` §5 y §6].
4. **Una sola página por búsqueda.** Si las dos webs tienen «cubrerradiadores a medida Madrid», Google elige una
   y la otra pierde. La propuesta es que la página de armariosmadrid.online sobre cubrerradiadores enlace a la de
   megasl.com (o al revés, pero una sola manda) `[confirmar quién lleva armariosmadrid.online, pregunta 7 de
   negocio.md]`.

**Cómo se ve en megasl.com:** «Armarios» sale en el menú y en la portada como una entrada más, con la línea «en
nuestra web de armarios» y enlace a `armariosmadrid.online/presupuesto-armarios-a-medida-madrid/`. Las URL
antiguas de armarios de megasl.com se redirigen a sus equivalentes de armariosmadrid.online (§6).

**Alternativa B (una web única en megasl.com):** más simple de mantener para Daniel y una sola marca, pero hay que
migrar 46 URL de armariosmadrid.online, rehacer barrios y proyectos, y la ficha de Google lleva el otro nombre.
La dejo como opción si el negocio prefiere una sola marca (pregunta 2 de `negocio.md`).

**Lo que hay que unificar en las dos webs antes de publicar** (si no, se contradicen) [V `clientes.md` §7]:
horario, zona de instalación (Madrid capital o Comunidad), precio de puertas lacadas (con o sin IVA), y si se mide
en casa antes de cerrar el precio.

**Ficha de Google** `[confirmar, pregunta 21]`: hoy se llama «Armarios Madrid Online». Para que el almacén salga
en «corte de tableros cerca de mí» y en «maderas vallecas» conviene que el nombre del negocio (Maderas Eugenio
García / MEGA) esté en la ficha y que su web sea megasl.com, o que la categoría principal sea la de almacén de
madera. Lo decide el negocio; no toco la ficha.

---

## 2. Árbol de páginas

Barra final en todas las URL (como la web actual y como sirve Astro estático). Minúsculas, guiones, sin fechas.
Las de la demo van marcadas **[demo]**; las de lanzamiento **[F2]**; las de después **[F3]**.

```
Portada (/)                                          [demo]
├── Corte y canteado de tablero (/corte-de-tableros/) [demo]   ← hub del almacén
│   └── Catálogo de tableros (/tableros/)              [F2]
│       ├── Compacto HPL Abet (/tableros/compacto-hpl/) [F2]  ← hoy ya sale en Google
│       └── Melamina (/tableros/melamina/)            [F3 si Search Console lo pide; antes, sección de /tableros/]
├── Encimeras a medida (/encimeras/)                  [demo]   ← la página nueva que más falta hace
├── Cubrerradiadores (/cubrerradiadores/)             [demo opcional, ver §7]
├── Puertas lacadas (/puertas-lacadas/)               [F2]
│   └── Otras puertas (/puertas/)                     [F3, solo si el negocio quiere vender acorazadas y de madera]
├── Frentes e interiores en kit (/armarios-en-kit/)   [F3, si venden kits a particulares: confirmar]
├── Armarios a medida instalados → armariosmadrid.online (enlace externo, sin página propia)
├── Pide precio (/presupuesto/)                       [demo]   ← formulario común, se abre con ?producto=
│   └── Enviado (/presupuesto/enviado/)               [F2, solo para envíos sin JavaScript]
├── Contacto y cómo llegar (/contacto/)               [demo]
├── Quiénes somos (/quienes-somos/)                   [F2]
├── Trabajos hechos (/trabajos/)                      [F2, cuando haya fotos reales]
├── Consejos (/consejos/)                             [F2: se migran los 3 textos propios de hoy]
│   └── /consejos/{slug}/
├── Aviso legal (/aviso-legal/)                       [F2; en la demo, enlace al actual]
├── Privacidad (/privacidad/)                         [F2]
├── Cookies (/cookies/)                               [F2, solo si se usa alguna cookie]
└── 404
```

```mermaid
graph TD
    subgraph Menu[Menú]
        HOME[Portada /]
        COR[Corte de tablero /corte-de-tableros/]
        ENC[Encimeras /encimeras/]
        PUE[Puertas lacadas /puertas-lacadas/]
        CUB[Cubrerradiadores /cubrerradiadores/]
        ARM[Armarios: armariosmadrid.online]
        CON[Contacto /contacto/]
        CTA[Botón: Pide precio /presupuesto/]
    end
    subgraph Pie[Pie]
        TAB[Tableros /tableros/]
        HPL[Compacto HPL /tableros/compacto-hpl/]
        QS[Quiénes somos]
        TRA[Trabajos]
        CONS[Consejos]
        LEG[Legal]
    end
    HOME --> COR & ENC & PUE & CUB & ARM & CON
    COR --> TAB --> HPL
    COR <--> ENC
    ENC <--> HPL
    CUB <--> PUE
    COR & ENC & PUE & CUB -- "formulario con ?producto=" --> CTA
```

---

## 3. Tabla de URL

| Página | URL | Cuelga de | Dónde se enlaza | Prioridad | Fase |
|---|---|---|---|---|---|
| Portada | `/` | — | Logo | Alta | demo |
| Corte y canteado de tablero | `/corte-de-tableros/` | Portada | Menú | Alta | demo |
| Encimeras a medida | `/encimeras/` | Portada | Menú | Alta | demo |
| Pide precio (formulario común) | `/presupuesto/` | Portada | Botón del menú y de cada página | Alta | demo |
| Contacto y cómo llegar | `/contacto/` | Portada | Menú y pie | Alta | demo |
| Cubrerradiadores | `/cubrerradiadores/` | Portada | Menú | Media | demo opcional |
| Puertas lacadas | `/puertas-lacadas/` | Portada | Menú | Media | F2 |
| Catálogo de tableros | `/tableros/` | Corte | Pie y página de corte | Media | F2 |
| Compacto HPL Abet | `/tableros/compacto-hpl/` | Tableros | Corte, encimeras, pie | Media | F2 |
| Quiénes somos | `/quienes-somos/` | Portada | Pie y portada | Media | F2 |
| Trabajos hechos | `/trabajos/` | Portada | Pie y cada producto | Media | F2 |
| Consejos | `/consejos/` y `/consejos/{slug}/` | Portada | Pie y productos relacionados | Baja | F2 |
| Legal (3) | `/aviso-legal/`, `/privacidad/`, `/cookies/` | — | Pie y formularios | Obligatoria | F2 |
| Frentes e interiores en kit | `/armarios-en-kit/` | Portada | Menú (si existe) y armarios | Baja | F3 |
| Otras puertas | `/puertas/` | Portada | Puertas lacadas | Baja | F3 |

**Sin páginas de barrio ni de municipio en megasl.com** [I]: el autocompletado da «corte de tableros en
fuenlabrada / móstoles / getafe / rivas…» [V §0.3], pero el almacén tiene una sola dirección y la gente viene a
él; diez páginas casi iguales para un negocio de 2 personas serían páginas puerta que Google castiga y que nadie
mantiene. La parte local la ganan la ficha de Google, la página de contacto y «Vallecas» en los títulos de corte
(«corte de tableros en vallecas» sí existe). Las páginas por barrio ya
las tiene armariosmadrid.online para armarios, donde sí tiene sentido (se instala en casa del cliente).

---

## 4. Qué resuelve cada página

Búsquedas: entre comillas, las que da el autocompletado de Google el 28-11-2026 (crudo citado arriba); el resto,
de `busquedas.md`. Sin volúmenes: el orden es por intención, no por tráfico medido.

Regla común para todas las páginas de producto (sale de `busquedas.md` §12 y de `referencias-diseno.md` §3) [I]:
1. Arriba: qué es, de qué material, dónde (Vallecas) y la acción «Pide precio».
2. Precio «desde» o tarifa con el IVA dicho al lado, **si el negocio lo da**. Si no: «Te damos el precio en el
   presupuesto» y el plazo de respuesta `[confirmar]`.
3. «Qué necesitamos para darte precio», en una línea, en el mismo orden que el formulario.
4. Formulario de la propia página, al final y enlazado desde arriba (ancla `#pide-precio`).
5. 3–5 preguntas frecuentes con las dudas reales (`busquedas.md` §10).
6. Dirección, horario y cómo llegar en una línea, con enlace a `/contacto/`.

### 4.1 Portada `/` [demo]

| | |
|---|---|
| **Búsquedas** | Marca: «maderas eugenio garcía madrid» (existe; «megasl», «mega maderas» y «maderas mendivil» no llevan a MEGA [V §0.1]). Almacén: «almacen de maderas madrid», «almacen tableros madera madrid», «almacén de madera cerca de mí», «maderas vallecas», «tienda maderas vallecas», «corte maderas vallecas» (ahí el autocompletado sugiere al vecino Muñoz Cuenca, no a MEGA [V]). **Consecuencia:** el nombre que se trabaja es «Maderas Eugenio García», con MEGA como apoyo: título de la portada, nombre del sitio y `name` del JSON-LD empiezan por él |
| **Pregunta del cliente** | ¿Qué es este sitio, me sirve para lo mío y cómo pido? |
| **Contenido mínimo** | 1) Quiénes sois en una frase: almacén de tablero y taller de carpintería en Puente de Vallecas desde 1989. 2) Dos caminos claros: **«Lo montas tú»** (corte, canteado, mecanizado, tablero) y **«Te lo hacemos»** (encimeras, puertas lacadas, cubrerradiadores; armarios en armariosmadrid.online). 3) Una entrada por producto con su dato más fuerte: tarifa publicada o regla (corte a escuadra gratis `[confirmar nº de piezas]`, puertas desde 182 € en block sin IVA `[confirmar vigencia]`, regla de medida del cubrerradiador). 4) «Cómo pedir precio»: una foto o un boceto vale; te contestamos por WhatsApp o teléfono. 5) Lo que dicen los clientes: plazos cumplidos, montaje limpio, buen precio, con las reseñas de Google literales `[confirmar permiso]`. 6) Las personas: Santiago y Eugenio con foto y una frase suya `[confirmar quiénes son y si quieren salir]`; si no hay permiso, el bloque es el almacén (fachada, máquina, exposición). 7) Para profesionales: despiece por archivo, canteado de formas y macizo hasta 15 mm, mecanizado. 8) Dirección, horario `[confirmar]`, metro Puente de Vallecas y bus 141 |
| **Acción** | Principal: «Pide precio» (abre `/presupuesto/`, que pregunta qué producto). Secundarias: WhatsApp y llamar |
| **Fuera** | Tiras de cifras grandes, «1.500+ proyectos», «98 %», «35 años» de armariosmadrid.online (sin verificar) |

### 4.2 Corte y canteado de tablero `/corte-de-tableros/` [demo]

| | |
|---|---|
| **Búsquedas** | Servicio: «corte de tableros a medida madrid», «corte y canteado de tableros madrid», «venta y corte de tableros», «servicio de corte de madera madrid», «donde cortar madera a medida en madrid». Barrio: «corte de tableros en vallecas» (existe [V §0.1]). Material: «tablero melamina a medida madrid», «tablero melamina a medida canteado», «tablero mdf / contrachapado / aglomerado corte a medida», «tablero alistonado a medida», «cortar tablero fenolico / hpl». Para qué: «tablero a medida para escritorio / para mesa / exterior / en l», «tablero a medida con esquinas redondeadas / con pasacables». Cerca: «corte de tableros a medida cerca de mi» (la decide la ficha de Google). **Dudas a las cadenas**: «obramat tiene corte de tableros», «corte de tableros a medida bricomart», «corte minimo tableros leroy merlin», «se puede cortar tablero ikea», «cortar tablero escritorio ikea» [V §0.3] |
| **Pregunta del cliente** | ¿Me cortáis y canteáis mi despiece (o el tablero que ya tengo), cuánto cuesta, cuánto tardáis y cómo os lo paso? |
| **Contenido mínimo** | 1) **Precio:** tablero entero de melamina (blanca 29,99 / 34,99 / 39,99 € en 10 / 16 / 19 mm; textil cactus 34,99 / 40,99 / 45,99 €), canteado PVC hasta 19 mm a 1,95 €/m, IVA incluido `[confirmar vigencia]`; corte a escuadra gratis para un número limitado de piezas `[confirmar cuántas y qué se cobra después]`. Canteado de formas, macizo y mecanizado: «precio en el presupuesto». 2) **Plazo** de un despiece cortado y canteado `[confirmar]`; sin dato: «te decimos el plazo con el precio». 3) **Reglas del taller** (antes de medir): medidas en milímetros; si la medida es final con canto o sin canto `[confirmar]`; veta `[confirmar]`; pieza mínima `[confirmar]`; si se paga el tablero entero y te llevas el sobrante `[confirmar]`. Cada regla sale solo cuando el negocio la confirma; mientras, una línea: «Si tienes dudas con las medidas, mándalas como las tengas y las repasamos contigo». 4) **Tres formas de pasar el despiece**: subir archivo (Excel, CSV, PDF o foto de la hoja a mano), apuntarlo pieza a pieza en la web, o traerlo al mostrador. Plantilla Excel descargable (`competencia.md` §5.2). 5) **Lo que no hace una gran superficie**: canteado de formas, macizo hasta 15 mm, taladros de bisagra, canales, ingletes, falseados [V megasl.com/servicios]; piezas pequeñas `[confirmar pieza mínima]`; esquinas redondeadas y pasacables `[confirmar]`. Tabla honesta, sin nombrar marcas en negativo: responde a quien llega preguntando si Obramat, Leroy o IKEA cortan. 6) **«¿Ya tienes el tablero? Te lo cortamos aunque no lo compraras aquí»**, también el de una mesa o escritorio de IKEA `[confirmar si lo hacen y con qué tarifa]`. Es el hueco que más repiten las búsquedas a las cadenas; si el negocio dice que no, el bloque se quita y la página no pierde nada más. 7) Usos frecuentes como ejemplos de despiece: escritorio, mesa, baldas, armario de melamina. 8) Decorados de melamina con muestras en la exposición [V]. 9) Enlaces: encimeras, catálogo de tableros, compacto |
| **Acción** | «Mándanos tu despiece» (formulario de corte en la propia página) |
| **Fuera** | «Maquinaria de última generación», «canteadora de última generación» (no demostrable) |

### 4.3 Encimeras a medida `/encimeras/` [demo]

| | |
|---|---|
| **Búsquedas** | **Se busca por material, no por barrio** («encimera vallecas», «encimera madera madrid» y «encimera compacta madrid» no sugieren nada; sí «encimera a medida madrid») [V §0.1]. Material: «encimera a medida madera», «encimera madera maciza a medida», «encimera madera alistonada», «encimera roble a medida», «encimera nogal a medida», «encimera madera haya», «encimera laminada a medida», «encimera laminada compacta», «encimera laminada hidrófuga», «encimera hpl a medida», «encimera fenolica a medida», «encimera formica a medida», «encimera melamina a medida», «encimera aglomerado a medida», «compacto hpl para encimera». Taller: «encimera madera corte a medida», «encimera madera al corte», «encimera cortada a medida», «encargar encimera a medida», «tablero encimera a medida». Uso: «encimera madera lavadora (y secadora)», «encimera escritorio a medida», «encimera lavabo a medida», «encimera a medida baño», «encimera exterior a medida», «encimera a medida en l», «encimera isla cocina a medida». Ya la tiene: «cortar encimera ikea», «cortar encimera laminada», «cortar encimera para fregadero». Precio: «encimera a medida precio», «cuanto cuesta una encimera a medida», «encimera cocina precio metro», «cambiar encimera de cocina precio». Dudas: «encimera madera maciza o laminada», «encimera madera resistente al agua», «encimera madera tratamiento», «junta encimera madera», «unir encimeras». **No** competimos en piedra, cuarzo, porcelánico, Silestone ni Dekton, que es lo que llena «encimera madrid» |
| **Pregunta del cliente** | ¿Me hacéis la encimera de madera, laminada o compacta a mi medida (para la cocina, el baño, la lavadora o el escritorio), cuánto cuesta y qué os tengo que mandar? |
| **Contenido mínimo** | 1) **La página se ordena por material**, con un apartado (H2 con ancla) por cada uno, porque así se busca: **madera maciza** (alistonado de roble, haya o abeto [V catálogo] `[confirmar que lo venden como encimera]`; nogal o iroko solo si los trabajan `[confirmar]`), **laminada** (laminado sobre aglomerado hidrófugo o melamina: los nombres que usa la gente son «laminada», «formica» y «melamina» `[confirmar qué hacen]`) y **compacto HPL o fenólico** (Abet de 12 mm: 2100 × 1860; el blanco también en 3050 × 1300 [V]; una encimera de más de 2,10 m llevaría junta salvo en blanco `[confirmar]`). Cada apartado dice para qué va bien, grosor, formato máximo y cómo se cuida. Si un material no se confirma, se quita su apartado y su opción del formulario. 2) **Usos**, cada uno con una línea y foto si la hay: cocina, baño y lavabo, encima de la lavadora y la secadora, escritorio, y exterior (compacto) `[confirmar]`. Las de lavadora, escritorio y lavabo son piezas sencillas sin huecos de placa: el camino de pedido es más corto (ver `recorridos.md`). 3) Precio «desde» por metro y por hueco `[confirmar]`; sin dato: «precio en el presupuesto» y plazo de respuesta. 4) «Qué necesitamos para darte precio: la forma, el largo de cada tramo, el fondo, el material y una foto. Un boceto a mano vale». 5) Cómo medir, con dibujo de recta, L y U: «mide cada tramo por el lado de la pared» y «si dudas, apunta lo que tengas y manda foto» (sin inventar holguras) `[confirmar criterio del taller]`. 6) Tres caminos: recoger en Mendívil 24, entrega o instalada `[confirmar cuáles]`. 7) «¿Ya tienes la encimera? Te la cortamos y te hacemos los huecos, aunque no la compraras aquí» (responde a «cortar encimera ikea», «cortar encimera para fregadero») `[confirmar: solo sale si lo hacen]`. 8) Muestras en la exposición `[confirmar si hay muestras de compacto y de macizo]`. 9) Fotos de encimeras hechas por MEGA `[confirmar si existen]`; sin fotos, foto real del material en el almacén. 10) Preguntas (las de §0.2): ¿madera maciza o laminada?, ¿aguanta la madera el agua junto al fregadero y cómo se trata?, ¿compacto o laminado?, ¿lleva junta si es larga o en L?, ¿tenéis que venir a medir? `[confirmar]`, ¿cuánto tarda? `[confirmar]` |
| **Si crece** | Si Search Console muestra que un material trae visitas por su cuenta, se separa en `/encimeras/madera/` o `/encimeras/compacto/` (F3). Hasta entonces, una sola página fuerte con anclas `[I]` |
| **Acción** | «Pide precio de tu encimera» (formulario de encimera en la propia página) |
| **Enlaces** | Compacto HPL (F2), corte de tablero («si solo necesitas el tablero cortado»), contacto |

### 4.4 Cubrerradiadores `/cubrerradiadores/` [demo opcional]

| | |
|---|---|
| **Búsquedas** | «cubreradiador a medida madrid», «cubre radiador a medida madrid», «precio cubre radiador a medida», «mueble cubre radiador a medida», «cubre radiador blanco a medida», «cubre radiador madera a medida». La gente escribe «cubreradiador» y «cubre radiador»: el texto usa la forma correcta y nombra las otras dos una vez |
| **Pregunta del cliente** | ¿Qué modelos hay, cómo mido mi radiador y cuánto cuesta puesto? |
| **Contenido mínimo** | 10 modelos con foto y su regla de medida [V megasl.com: Serena +5 ancho, +3 alto, +5 fondo; Veritas +8 ancho; Veritas con cajón +15 alto; Caelum +6 ancho y +5 alto; Glass +8, +4 y +6; el resto `[confirmar]`]; 18 acabados en madera y 2 en lacado [V]; corte de rodapié sin coste [V]; precio «desde» (lacados 202 €, madera 164 €, instalación 85 €, publicados en armariosmadrid.online) `[confirmar vigencia e IVA]`; plazo de unos 30 días e instalación en el día [V armariosmadrid.online]; zona de instalación `[confirmar Madrid capital o Comunidad]`; ¿se pierde calor? («No») [V]. Calculadora de medida (ya existe en `web-base/`) |
| **Acción** | «Pide precio de tu cubrerradiador» |

### 4.5 Puertas lacadas `/puertas-lacadas/` [F2]

| | |
|---|---|
| **Búsquedas** | «puertas lacadas blancas madrid», «precio puerta lacada blanca instalada madrid», «puertas lacadas a medida madrid», «precio puertas lacadas en blanco instaladas», «puerta lacada blanca lisa», «puerta lacada blanca 4 rayas», «puerta lacada blanca con cristal» |
| **Pregunta del cliente** | ¿Cuánto me cuesta cambiar todas las puertas del piso y cuánto tardáis? |
| **Contenido mínimo** | Tarifa por modelo, en block e instalada (182–291 € / 243–363 €, IVA aparte, mínimo 5 puertas, transporte incluido, instalación en Madrid capital, herrajes y manivela incluidos, cristales no, instalación en 2 días en la mayoría de casos, retirada de las antiguas) [V megasl.com/ofertas, 28-11-2026] `[confirmar vigencia y unificar con los 294 € IVA incluido de armariosmadrid.online]`. Condiciones arriba, no en letra pequeña. Página ligera (hoy pesa 12 MB [V auditoría]) |
| **Acción** | «Pide precio de tus puertas» (con total orientativo: modelo × número de puertas, sin IVA y con IVA) |

### 4.6 Pide precio `/presupuesto/` [demo]

| | |
|---|---|
| **Búsquedas** | Ninguna (no se indexa: `noindex`, fuera del sitemap) |
| **Pregunta del cliente** | Quiero precio y no sé por dónde empezar |
| **Contenido mínimo** | Pregunta única: «¿Qué necesitas?» con una tarjeta por producto (corte de tablero, encimera, cubrerradiador, puertas, armario, otra cosa). Al elegir, se abre el formulario de ese producto. Si llega con `?producto=encimera`, se abre directo. «Armario» abre el formulario de armariosmadrid.online. «Otra cosa» = formulario general (texto libre + foto) |
| **Acción** | La del formulario elegido |

### 4.7 Contacto y cómo llegar `/contacto/` [demo]

| | |
|---|---|
| **Búsquedas** | «maderas eugenio garcía horario», «mega mendívil», «almacen de maderas cerca» (lo decide la ficha de Google) |
| **Pregunta del cliente** | ¿Dónde estáis, cuándo abrís, tengo que pedir cita y cómo os escribo? |
| **Contenido mínimo** | Dirección (Calle Mendívil 24, 28038 Madrid, Puente de Vallecas), mapa, metro Puente de Vallecas salida C/ Peña Prieta, bus 141 con parada en Mendívil, al lado de la M-30 [V megasl.com/contacto]; **un solo horario** `[confirmar: hay cuatro versiones]`; cita previa `[confirmar si es para todo o solo para armarios]`; teléfono 915 510 262, email megasl@megasl.com, WhatsApp `[confirmar 660 079 491 y quién lo atiende]`; «Nosotros te llamamos» (mañana o tarde), que sustituye a la página actual; formulario general corto; foto de la fachada `[confirmar]`. Sin horario confirmado: «Llámanos antes de venir» |
| **Acción** | Principal: WhatsApp o llamar. Secundaria: formulario general y «cómo llegar» (abre Google Maps) |

### 4.8 Páginas de lanzamiento [F2], en una línea cada una

- **Catálogo de tableros** `/tableros/`: «almacen tableros madera madrid», «tablero mdf / aglomerado / contrachapado
  corte a medida». Lista real de `negocio.md` (melamina, compacto, MDF, aglomerado hidrófugo e ignífugo, rechapado,
  contrachapado fenólico WBP, OSB 3, sándwich, alistonado, cantos, listones, molduras, tarimas, peldaños) con formato
  y grosor, y «te lo cortamos» hacia `/corte-de-tableros/`. Sustituye a las 12 plantillas vacías de hoy.
- **Compacto HPL Abet** `/tableros/compacto-hpl/`: «compacto hpl para encimera», «compacto fenolico encimera»,
  «tablero compacto fenólico a medida», «compacto fenolico donde comprar», «compacto fenólico precio m2»,
  «tablero compacto para exterior», «hpl compacto 12 mm». Nadie lo busca con «Madrid» [V §0.1]: el título va por
  «compacto fenólico HPL a medida» y la encimera, no por la ciudad. Qué es (una línea; la gente lo llama HPL,
  fenólico y Formica), formatos reales, usos (encimera, baño, exterior `[confirmar]`), precio por m² `[confirmar]`,
  «te lo cortamos y canteamos». Hoy ya sale: hay que mantener
  la URL con redirección. Ojo: comprobar si siguen con Abet (Formica sustituye a Abet en algún distribuidor
  [V `busquedas.md` §4]) `[confirmar]`.
- **Quiénes somos** `/quienes-somos/`: 1989, Puente de Vallecas, las personas `[confirmar]`, el taller y la
  exposición (40 modelos de puertas, 26 frentes, 4 interiores, 1 vestidor [V armariosmadrid.online]), foto antigua
  junto a una de hoy si existe `[confirmar]`.
- **Trabajos hechos** `/trabajos/`: fotos reales con pie concreto (material, medida, barrio). Hoy hay pies de foto
  útiles (armario bajo escalera, puertas Mara en haya vaporizada, escalera de haya, acero y cristal) [V].
- **Consejos** `/consejos/`: se migran los textos propios de hoy (acabados de la madera, bisagras de cazoleta,
  seguridad de puertas) y se añaden las guías de medida de cada producto cuando crezcan.

---

## 5. Menú, pie y enlaces internos

### 5.1 Menú (cabecera)

Escritorio, de izquierda a derecha (orden por intención de búsqueda y por lo que el taller vende):
1. Corte de tablero → `/corte-de-tableros/`
2. Encimeras → `/encimeras/`
3. Puertas lacadas → `/puertas-lacadas/` (en la demo, al artículo actual de megasl.com o fuera del menú)
4. Cubrerradiadores → `/cubrerradiadores/`
5. Armarios → `armariosmadrid.online` (con un icono pequeño de «sale de la web» y texto accesible «en nuestra web
   de armarios»)
6. Contacto → `/contacto/`
7. **Botón «Pide precio»** a la derecha → en una página de producto baja al formulario de esa página
   (`#pide-precio`); en el resto abre `/presupuesto/`. El texto del botón lo cierra el redactor.

Sin desplegables: 6 entradas caben. En F2, «Corte de tablero» puede abrir un desplegable con Corte y canteado,
Catálogo de tableros y Compacto HPL si el menú crece.

Móvil (390 px):
- Cabecera: logo, botón de WhatsApp y «Menú». El menú abre la lista de arriba y, al final, teléfono, dirección y
  horario.
- **Barra fija abajo en las páginas de producto**: «Pide precio» (baja al formulario) y «Llamar». Se esconde
  mientras el formulario está en pantalla para no tapar el botón de enviar [I].

### 5.2 Pie

| Lo que hacemos | El almacén | Habla con nosotros | Legal |
|---|---|---|---|
| Corte y canteado de tablero | Quiénes somos (F2) | Calle Mendívil 24, 28038 Madrid | Aviso legal |
| Encimeras a medida | Trabajos hechos (F2) | 915 510 262 | Privacidad |
| Puertas lacadas | Cómo llegar y horario | WhatsApp `[confirmar]` | Cookies (si hay) |
| Cubrerradiadores | Consejos (F2) | megasl@megasl.com | |
| Catálogo de tableros (F2) | | Horario `[confirmar]` | |
| Compacto HPL (F2) | | Pide precio | |
| Armarios a medida (armariosmadrid.online) | | | |

Última línea: Maderas Eugenio García SL, CIF B79302261, desde 1989.

### 5.3 Enlaces internos

| Desde | Hacia | Por qué |
|---|---|---|
| Portada | Las 4–6 páginas de producto, contacto | Cada producto a un clic |
| Corte | Encimeras («¿es para una encimera?»), tableros, compacto, contacto | La encimera es un tablero cortado con huecos; quien corta compara materiales |
| Encimeras | Compacto, corte («si solo necesitas el tablero»), contacto | El compacto es el material más claro para encimera de baño y cocina |
| Compacto | Encimeras, corte | Del material a lo que se hace con él |
| Cubrerradiadores | Puertas lacadas, armariosmadrid.online | Mismo cliente: el que reforma la casa |
| Puertas lacadas | Cubrerradiadores, armariosmadrid.online (frentes de armario lacados) | Ídem |
| Cada producto | `/trabajos/` filtrado por producto (F2), `/contacto/` | Prueba y visita |
| Consejos | La página de producto de cada guía | Cada consejo lleva a pedir |

Reglas: ninguna página huérfana; textos de enlace descriptivos («cómo medir tu cubrerradiador», no «aquí»); migas
de pan en todas las páginas interiores (Inicio > Tableros > Compacto HPL).

---

## 6. Redirecciones 301 (para el lanzamiento, no para la demo)

Las 41 URL del sitemap actual (recorrido del analista, 28-11-2026). Cada una va a la página nueva más parecida;
nunca a la portada si hay algo mejor. Si una página de F2 aún no existe el día del lanzamiento, se usa el destino
entre paréntesis.

| URL de hoy | Destino |
|---|---|
| `/` | `/` |
| `/servicios/` | `/corte-de-tableros/` |
| `/servicios/corte-y-canteado-de-tableros/` | `/corte-de-tableros/` (hoy sale en Google: es la más importante) |
| `/servicios/mecanizado-de-tableros/` | `/corte-de-tableros/` (sección de mecanizado) |
| `/servicios/trabajos-realizados/` | `/trabajos/` (o `/`) |
| `/productos/` | `/tableros/` (o `/corte-de-tableros/`) |
| `/productos/tableros/` | `/tableros/` (o `/corte-de-tableros/`) |
| `/productos/tableros/tablero-en-melamina/` | `/tableros/` (o `/corte-de-tableros/`) |
| `/productos/tableros/tablero-compacto/` | `/tableros/compacto-hpl/` (hoy sale en Google; si no está lista, se mantiene la URL antigua hasta que lo esté) |
| `/productos/tableros/tablero-aglomerado/`, `/tablero-en-mdf/`, `/tablero-rechapado/` | `/tableros/` |
| `/productos/cocinas/` | `/encimeras/` |
| `/productos/complementos/` | `/tableros/` |
| `/productos/suelos/` | `/tableros/` |
| `/productos/cubreradiadores/` | `/cubrerradiadores/` |
| `/productos/puertas/`, `/puertas-en-madera/`, `/puertas-de-entrada/` | `/puertas-lacadas/` (F3: `/puertas/`) |
| `/productos/puertas/puertas-lacadas/` | `/puertas-lacadas/` |
| `/ofertas/` | `/corte-de-tableros/` (la oferta principal era la melamina) |
| `/ofertas/tableros-en-melamina-blanca-textil-cactus-lino-cancun-textil/` | `/corte-de-tableros/` |
| `/ofertas/puertas-lacadas-en-blanco/`, `/ofertas/puertas-baratas/` | `/puertas-lacadas/` |
| `/ofertas/armarios-empotrados/` | `armariosmadrid.online/presupuesto-armarios-a-medida-madrid/` |
| `/ofertas/frentes-de-armario/` | `armariosmadrid.online/armarios-a-medida/` |
| `/productos/armarios-a-medida/` | `armariosmadrid.online/armarios-a-medida/` |
| `/productos/armarios-a-medida/frentes-de-armario-a-medida/` | `armariosmadrid.online/armarios-a-medida/` (F3: `/armarios-en-kit/` si venden kits) |
| `/productos/armarios-a-medida/interiores-de-armario-a-medida/` | `armariosmadrid.online/interiores-de-armario/` (F3: `/armarios-en-kit/`) |
| `/productos/armarios-a-medida/cajoneras-a-medida/` | `armariosmadrid.online/cajoneras/` |
| `/productos/armarios-a-medida/complementos-de-armarios-y-ordenación/` | `armariosmadrid.online/accesorios-para-armarios/` |
| `/contacto/` | `/contacto/` |
| `/nosotros-te-llamamos/` | `/contacto/` |
| `/aviso-legal/` | `/aviso-legal/` |
| `/blog-de-bricolage/`, `/consejos-de-bricolage/`, `/noticias/` | `/consejos/` |
| `/consejos-de-bricolage/{acabados, bisagras, segurización}/` | `/consejos/{slug nuevo}/` (se migra el texto, corregidas las erratas) |
| `/consejos-de-bricolage/montaje-de-armarios-empotrados/` (plantilla vacía) | `armariosmadrid.online/armarios-a-medida/` |

Además: versión sin barra y con mayúsculas → versión canónica; `http` y sin `www` → `https://www.megasl.com/`
`[confirmar dominio canónico con el alojamiento]`. Cada página lleva su canónica propia. Sitemap solo con URL
indexables (sin `/presupuesto/`).

---

## 7. Qué entra en la demo y qué después

### Demo (enlace privado de claude.ai, sin servidor)

| Página | Por qué entra |
|---|---|
| Portada | Presenta el negocio y los dos caminos (lo montas tú / te lo hacemos) |
| Encimeras | El hueco de búsqueda más claro (`busquedas.md` §1 y §11) y la página que hoy no existe. Prueba el objetivo de pedir precio en menos de 1 minuto en el móvil |
| Corte de tablero | Lo que ya sale en Google, con lo que le falta: reglas, plazo, precio y subida de archivo. Es la cara del almacén para el profesional |
| Contacto | Sitio, horario y canales en un solo lugar; aquí se ve el horario único que hay que confirmar |
| `/presupuesto/` | No es una página de contenido: es el formulario común que usan todas. Hay que construirlo igualmente |
| **Cubrerradiadores (opcional, quinta)** | **Justificación:** 1) ya hay calculadora de medida en `web-base/` y regla de medida propia por modelo, así que cuesta poco; 2) es el único recorrido distinto de los otros dos: producto de catálogo con modelo, acabado, medida calculada e instalación en casa (segmento C), que es donde el negocio ha invertido; 3) enseña en la reunión el reparto con armariosmadrid.online, porque las dos webs lo tienen. Si falta tiempo, se cae sin tocar lo demás |

Por qué no puertas lacadas en la demo [I]: su página ya funciona con precio; lo que le falta es aligerarla y
ordenar las condiciones, no un recorrido nuevo. Y necesita foto de 23 modelos sin marca de agua, que no tenemos.

En la demo, todo dato `[confirmar]` se ve como una marca discreta «dato por confirmar» (el modo demo de
`DemoBar.astro`), para que el negocio los rellene en la reunión. En producción, si el dato sigue sin llegar, el
bloque se oculta y la página sigue funcionando.

### Lanzamiento (F2)
Puertas lacadas, catálogo de tableros, compacto HPL, quiénes somos, trabajos, consejos migrados, legal, 404,
endpoint de presupuestos con email y adjuntos, redirecciones de §6, datos estructurados, analítica sin cookies y
ficha de Google al día.

### Después (F3)
Frentes e interiores en kit, otras puertas (acorazadas, madera, cristal) si el negocio quiere, peldaños y
mamperlán dentro de tableros, presupuestador de corte con precio al momento (`competencia.md` §3.3, puntos 9–10)
y cuenta para profesionales. Cada una entra si Search Console o los pedidos que lleguen lo justifican.

---

## 8. Datos estructurados (JSON-LD)

| Dónde | Tipo | Qué lleva | Qué no |
|---|---|---|---|
| Todas (en el layout, con `@graph`) | `HardwareStore` + `HomeAndConstructionBusiness` (multitipo) `[validar en Rich Results Test]` | name «Maderas Eugenio García» (es como se busca la marca), alternateName «MEGA», legalName, address, telephone, email, url, foundingDate 1989, `geo` `[confirmar coordenadas]`, `openingHoursSpecification` **solo cuando el horario esté confirmado**, `sameAs` con la ficha de Google y armariosmadrid.online `[confirmar]` | `aggregateRating` propio (Google no muestra reseñas propias de negocio local) |
| Portada | `WebSite` | name y alternateName (sirve para el nombre del sitio en Google) | `SearchAction` (retirado por Google) |
| Páginas interiores | `BreadcrumbList` | Igual que las migas visibles | — |
| Corte, encimeras, cubrerradiadores, puertas | `Service` con `provider` al negocio y `areaServed` Madrid | `offers` con precio solo donde hay precio publicado y confirmado (melamina, canteado, puertas, cubrerradiadores) | Precios inventados o caducados |
| Preguntas frecuentes | Ninguno | Las preguntas se ven en la página | `FAQPage` (Google dejó de mostrarlo el 7-5-2026, según la skill `schema`) |

---

## 9. Lo que hace falta del negocio para cerrar este mapa

Por orden de impacto en la demo (el resto está en `negocio.md`, preguntas 1–21, y en `busquedas.md`):
1. ¿Vale el reparto megasl.com / armariosmadrid.online? ¿Quién lleva armariosmadrid.online? (preguntas 2 y 7)
2. Encimeras: materiales, si hacen huecos de placa y fregadero, si cortan encimeras que no compraste aquí, precio
   por metro y por hueco, plazo, si entregan o instalan (pregunta 5 y `busquedas.md`, nuevas 1–2).
3. Corte: cuántas piezas entran en el corte gratis, plazo, pieza mínima, medida con o sin canto, tableros ajenos,
   archivos que aceptan (preguntas 11 y 12).
4. Horario único, cita previa y WhatsApp: número y quién lo atiende (preguntas 6 y 9).
5. Permiso para usar las reseñas y para que salgan Santiago y Eugenio (preguntas 15 y 16).
6. Fotos: fachada, máquina, canteadora, exposición, encimeras hechas (pregunta 8).
