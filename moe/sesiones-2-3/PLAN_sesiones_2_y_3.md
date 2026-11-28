# MOE · Sesiones 2 y 3 · Plan de vuelo

**Capacitadora:** Adriana Vergara · IA Legal Studio
**Sesión 2:** lunes 30 de noviembre, 9:00 a 11:00 · **Sesión 3:** miércoles 2 de diciembre, 9:00 a 11:00
**Regla de las dos sesiones:** cero teoría. Todo se hace en vivo, en Claude, con documentos ficticios. Cada demostración tiene un resultado ya corrido como plan B.

---

## 1. La idea en una frase

En dos sesiones, la MOE ve nacer su casa: de un chat a un agente, del agente a una skill, de las skills a un plugin que corre un flujo completo en Cowork, y de ahí a tareas que trabajan solas cada mañana.

| Sesión | Lo que se construye en vivo | Lo que se llevan |
|---|---|---|
| **2 · Lunes 30** | Claude conectado al correo y a OneDrive · el investigador · su skill · redactor, auditor y artefacto · la casa en Cowork · una tarea programada | Las skills instaladas en su Claude y el kit |
| **3 · Miércoles 2** | Monitor legislativo · bases de datos con IA (Claude y Codex) · informe de punta a punta · cada área agrega su habitación | Su propia skill y la ficha de gobierno de cada agente |

## 2. Decisiones de diseño (y por qué)

1. **Ellos no instalan Claude Code.** Tú construyes las casas con Claude Code y las guardas en GitHub; ellos las usan en Claude normal (skills) y en Cowork (plugin). Instalar Claude Code a 20 personas en vivo se come la sesión. La guía de Claude Code va como material opcional para quien quiera.
2. **Todo con documentos ficticios.** Están en `insumos/`. Así se puede mostrar el correo, OneDrive y bases sin tocar un solo dato real (coherente con el semáforo de la sesión 1).
3. **La investigación profunda se lanza al principio y se recoge al final.** Tarda: la arrancas a las 9:12 en una pestaña aparte y la abres a las 10:45.
4. **Cada demostración tiene plan B.** El resultado ya corrido queda en `MOE_Trabajo/` de tu equipo. Si algo se demora, dices «mientras termina, miren el que corrí anoche» y sigues.
5. **NotebookLM no se toca.** Ya lo conocen.
6. **Codex aparece en la sesión 3**, con la misma tarea de bases que Claude, para comparar las dos herramientas.

---

## 3. Preparación (domingo)

**En tu cuenta de demostración**
- [ ] Una etiqueta o carpeta de correo «MOE-demo» con los cinco correos de `insumos/01_correos` (envíatelos a ti misma).
- [ ] Una carpeta de OneDrive «MOE-demo» con `02_proyecto_de_ley`, `04_reportes`, `05_informe` y `06_casos`.
- [ ] Claude de escritorio con Cowork, los conectores de correo y OneDrive activos, y el plugin `casa-moe` instalado.
- [ ] Las nueve skills subidas también en claude.ai (por si Cowork falla), desde `entregables/skills`.
- [ ] Correr una vez de punta a punta el caso del Municipio A con `moe-flujo` y dejar el resultado en `MOE_Trabajo/caso-municipio-a/` (plan B).
- [ ] Correr una vez `moe-depurador-bases`, `moe-monitor-legislativo` y una investigación profunda (plan B de la sesión 3).
- [ ] Probar que las funciones que vas a mostrar están en la cuenta: búsqueda web, investigación, skills, creación de archivos y tareas programadas en Cowork.

**Enviar a los participantes (domingo por la tarde):** el correo de `correo-previo-participantes.md` con `insumos-ficticios.zip` y las skills.

---

## 4. Sesión 2 · Lunes 30 · «Hoy se construye»

| Hora | Bloque | Qué pasa en pantalla |
|---|---|---|
| 9:00 | Arranque | El tráiler: la casa corriendo |
| 9:05 | Demo 1 | Claude conectado al correo y a OneDrive |
| 9:12 | Lanzar | La investigación profunda arranca en otra pestaña |
| 9:15 | Demo 2 | El agente investigador, en vivo |
| 9:35 | Demo 3 | Del chat a la skill |
| 9:55 | Demo 4 | Redactor, artefacto y auditor |
| 10:20 | Demo 5 | La casa en Cowork: GitHub, plugin y flujo completo |
| 10:40 | Demo 6 | La tarea programada de cada mañana |
| 10:45 | Recoger | La investigación profunda de las 9:12 |
| 10:52 | Cierre | Kit y tarea |

### 9:00 · Arranque (5 min) · el tráiler
**En pantalla:** Cowork con la carpeta `MOE_Trabajo/caso-municipio-a/` ya llena: la ficha de investigación, la alerta en Word, el semáforo del auditor y la ficha como artefacto.

**Lo que dices:** «La semana pasada se quedaron con ganas de hacer cosas. Hoy no hay teoría. Miren esto: un caso hipotético entró a las 8 de la mañana y a las 8:20 estaba así: investigado con fuentes oficiales, redactado, auditado y en Word, todo en borrador. A las 11 ustedes van a saber exactamente cómo se hizo, y se van a llevar las piezas instaladas en su Claude. Todo lo que vamos a usar es ficticio: ningún dato real de la MOE toca la máquina.»

### 9:05 · Demo 1 · Claude conectado (7 min)
**Qué haces:** en Claude, muestras en Configuración › Conectores que el correo y OneDrive están conectados (30 segundos). Luego escribes:

```
Revisa los correos con la etiqueta MOE-demo de esta semana y los documentos de la carpeta MOE-demo de OneDrive. Arma una tabla: pendiente | quién lo pide | plazo | tipo (jurídico, prensa, observación, aliados, legislativo) | riesgo | siguiente paso. Marca en rojo lo que vence antes del miércoles. No respondas ni reenvíes ningún correo.
```

**Lo que deben ver:** cinco pendientes, con el concepto jurídico y la alerta del audio en rojo, y el correo del aliado marcado como «confidencial».

**Lo que dices:** «Ojo con dos cosas de la semana pasada. Uno: la IA ve todo lo que yo veo; por eso conecté solo una etiqueta y una carpeta. Dos: esto lo hago con una cuenta de trabajo, nunca con la personal.»

**Plan B:** si el conector falla, sube los cinco archivos de `01_correos` al chat y pide la misma tabla.

### 9:12 · Lanzar la investigación profunda (3 min)
**Qué haces:** en otra pestaña, activas Investigación (Research) y escribes:

```
Investigación profunda: marco normativo y jurisprudencial colombiano sobre contenidos manipulados o generados con inteligencia artificial en la propaganda electoral, y sobre la responsabilidad de campañas y plataformas. Solo fuentes oficiales (Senado, SUIN-Juriscol, Corte Constitucional, Consejo de Estado, CNE, Registraduría). Entrega una matriz: fuente | qué dice (cita) | enlace | fecha | estado. Incluye vacíos y fuentes que vayan en contra.
```

**Lo que dices:** «Esto tarda. La dejamos trabajando sola y la recogemos al final. Así se trabaja con agentes: uno lanza la tarea y sigue con lo suyo.»

### 9:15 · Demo 2 · El agente investigador (20 min)
**Qué haces:** chat nuevo, con búsqueda web activa. Escribes el investigador «a mano», para que vean qué hay adentro:

```
Actúa como investigador de la Misión de Observación Electoral.
Pregunta: ¿qué normas, decisiones o guías oficiales colombianas regulan la propaganda electoral en redes sociales y los contenidos manipulados?
Reglas: busca solo en fuentes oficiales (.gov.co, Senado, SUIN-Juriscol, Corte Constitucional, Consejo de Estado, CNE, Registraduría). Máximo 8 fuentes. Abre cada una y copia una cita textual breve. Si no pudiste abrirla, dilo.
Entrega una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia.
Cierra con tres conclusiones en condicional y lo que no encontraste. No uses nombres de personas reales.
```

**Mientras corre (2 a 4 minutos):** señalas las piezas del agente de la sesión 1: misión, fuentes, reglas, pasos, salida y control humano.

**Al terminar:** abres dos enlaces de la ficha frente a ellos. «Si no lo puedo abrir, no lo puedo usar.»

**Ahora ellos (10 min):** cada área hace la misma ficha con una pregunta de su menú (en el chat de la reunión):
- Legal: ¿qué dice la Ley 1581 de 2012 sobre datos sensibles de opinión política?
- Calidad de elecciones: ¿qué norma regula los testigos electorales y sus facultades?
- Observatorio político: ¿qué reconoce la Corte Constitucional sobre la protección de líderes sociales?
- Comunicaciones: ¿qué reglas oficiales hay sobre encuestas electorales y su publicación?
- Monitoreo legislativo: ¿en qué va el trámite de proyectos sobre inteligencia artificial en el Congreso?

**Plan B:** la ficha ya corrida en `MOE_Trabajo/caso-municipio-a/01_investigacion/`.

### 9:35 · Demo 3 · Del chat a la skill (20 min)
**Qué haces:** en el mismo chat, escribes:

```
Convierte lo que acabamos de hacer en una skill llamada investigador-moe: misión, cuándo usarla, fuentes permitidas, pasos, formato de la ficha, reglas de neutralidad y de datos sensibles. Escríbela en español y entrégamela lista para descargar.
```

Descargas el archivo, vas a Configuración › Capacidades › Skills, lo subes y abres un chat nuevo:

```
Investiga qué dice la normativa colombiana sobre la publicación de encuestas electorales.
```

**Lo que deben ver:** Claude reconoce la tarea y usa la skill solo, sin que vuelvas a pegar instrucciones.

**Lo que dices:** «Esto es lo que cambia todo. Ya no busco el chat donde me quedó bien. El método quedó guardado y lo usa cualquier persona del equipo igual. Del prompt a la habilidad.»

**Ahora ellos (8 min):** suben `moe-investigador.zip` (del kit) en su Claude y prueban con su pregunta del menú.

**Plan B:** si la creación en vivo se enreda, subes directamente `moe-investigador.zip`.

### 9:55 · Demo 4 · Redactor, artefacto y auditor (25 min)
**Qué haces:** con la ficha de la demo 2 y el caso `06_casos/caso_hipotetico_audio_municipio_A.md`:

```
Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.
```

Luego, en el mismo chat:

```
Ahora audita la alerta con el método del Verificador MOE: afirmación por afirmación, tipo, fuente, semáforo, problema y redacción sugerida.
```

Y por último:

```
Corrige la alerta con las redacciones sugeridas y entrégamela en Word con la marca BORRADOR.
```

**Lo que dices:** «Tres agentes, tres trabajos distintos: uno investiga, otro redacta, otro audita. Y entre uno y otro, una persona que autoriza.»

**Ahora ellos (10 min):** repiten con su ficha y piden la pieza de su área: boletín, concepto breve o respuesta a prensa.

**Plan B:** la alerta y el semáforo ya corridos.

### 10:20 · Demo 5 · La casa en Cowork (20 min)
**Qué haces, en este orden:**
1. **GitHub en 2 minutos.** Muestras el repositorio con la casa: `playbook/reglas.md` y las nueve habitaciones. Frase tuya: «El gato con superpoderes: ahí no guardo expedientes, ahí guardo mi cerebro, y cada cambio queda registrado.»
2. **Cómo se construyó, en 2 minutos.** Abres Claude Code en la carpeta y muestras el prompt con el que se armó la casa (anexo A de este plan). «Ya sé que dice code: no se programa ni una línea.»
3. **El flujo en vivo.** En Cowork, con el plugin instalado y la carpeta de insumos abierta:

```
Corre el flujo de la casa con el caso hipotético del Municipio A.
```

La casa hace la entrevista corta, investiga, redacta, audita y entrega, pidiéndote autorización en cada paso. Tú autorizas en voz alta.

**Lo que dices:** «Esto es la caja blanca de la semana pasada: el proceso escrito, las mismas reglas para todos, cada dato con fuente y registro de quién autorizó.»

**Plan B:** si el flujo se demora, autorizas el primer paso en vivo y muestras el resto en la carpeta ya corrida.

### 10:40 · Demo 6 · La tarea programada (5 min)
**Qué haces:** en Cowork, creas una tarea programada:

```
Todos los días hábiles a las 7:00 a. m., corre moe-pendientes-del-dia sobre la etiqueta MOE-demo del correo y la carpeta MOE-demo de OneDrive, y deja la tabla en MOE_Trabajo/pendientes.
```

**Lo que dices:** «Mañana a las 7, antes del café, la casa ya revisó el correo y les dejó los pendientes jurídicos del día. Eso es la era agéntica.»

### 10:45 · Recoger la investigación profunda (7 min)
Abres la pestaña de las 9:12. Muestras la matriz y abres dos fuentes. «Ahora, ¿qué haríamos con esto? Pasarlo por el auditor antes de usarlo.»

### 10:52 · Cierre (8 min)
- Lo que se llevan: el investigador como skill instalada, las nueve skills y la casa en el kit.
- **Tarea para el miércoles:** cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.
- Pregunta final para el chat: «¿Qué habitación le falta a la casa de la MOE?»

---

## 5. Sesión 3 · Miércoles 2 · «La casa trabaja»

| Hora | Bloque | Qué pasa en pantalla |
|---|---|---|
| 9:00 | Arranque | Dos áreas cuentan su tarea repetida |
| 9:05 | Demo 1 | Monitor legislativo |
| 9:30 | Demo 2 | Bases de datos con IA: Claude y Codex |
| 9:55 | Demo 3 | Un informe de punta a punta |
| 10:20 | Laboratorio | Cada área agrega su habitación a la casa |
| 10:45 | Gobierno | La ficha de cada agente |
| 10:52 | Cierre | Puente con la Etapa II |

### 9:05 · Monitor legislativo (25 min)
En Cowork o en Claude con la skill:

```
Compara las dos versiones del Proyecto de Ley 123 de 2026 Cámara y llena la ficha legislativa.
```

**Lo que deben ver:** los cambios de plazo (90 a 60 días), multa (100 a 50 SMLMV, con reincidencia), retiro (48 a 24 horas, solo plataformas grandes, ahora el CNE), la excepción de sátira, el registro de herramientas nuevo y el artículo de pedagogía eliminado.

Luego muestras la tarea programada: «Cada lunes, busca en la Gaceta del Congreso y en el Senado novedades de proyectos sobre elecciones e IA y deja la ficha.»

**Ahora ellos (10 min):** suben `moe-monitor-legislativo.zip` y lo prueban.

### 9:30 · Bases de datos con IA: Claude y Codex (25 min)
Con `03_bases/base_hechos_violencia_politica_FICTICIA.csv` y el diccionario:

```
Depura esta base con el diccionario de municipios. Encuentra duplicados, fechas mal escritas o vacías, códigos que no cuadran y categorías mal escritas. No inventes datos faltantes. Entrega la base limpia como archivo nuevo, el informe de cambios y una tabla por municipio y tipo de hecho.
```

Primero en Claude (con `moe-depurador-bases`) y luego la misma tarea en Codex. Comparas: qué encontró cada uno de los nueve errores plantados (la clave está en `03_bases/LEEME_errores_plantados.md`). Remate: un tablero sencillo como artefacto con la tabla resumen.

**Lo que dices:** «Esto se conecta con lo que vieron con Germán: la IA no corrige sola los datos malos, pero sí los encuentra en segundos. Y el dato que falta no se inventa: va a revisión humana.»

### 9:55 · Un informe de punta a punta (25 min)
Con `05_informe/capitulo_borrador.md` y la guía de estilo:
1. «Audita este capítulo contra la guía de estilo de la MOE» (salen rojos: «claramente», «perdió por culpa de», «ya prohíbe», la cifra sin fuente).
2. «Reescríbelo con la guía de estilo y las fuentes que tenemos; donde falte fuente, deja [FALTA FUENTE].»
3. «Entrégalo en Word y prepara una presentación ejecutiva de 5 diapositivas para la dirección.»

### 10:20 · Laboratorio: cada área agrega su habitación (25 min)
Cada área toma su tarea repetida (de la tarea de la sesión 2) y, en Claude:

```
Voy a contarte una tarea que mi área repite cada semana. Hazme preguntas, una a la vez, hasta entender qué entra, qué pasos sigo, qué reglas no se pueden romper, dónde revisa una persona y qué debe salir. Después escríbeme una skill para hacerla, siguiendo las reglas de la casa MOE (semáforo, fuentes oficiales, neutralidad, borrador y revisión humana).
```

La prueban con su documento ficticio. Dos áreas la muestran. Tú recoges las skills y las subes a la casa en GitHub después de la clase.

### 10:45 · La ficha de gobierno de cada agente (7 min)
Cada skill nueva llena la ficha de la sesión 1: dueño, para qué sirve, datos que usa, cuenta, riesgos, controles, quién revisa, registro. «Con esto la MOE ya tiene el inventario de sus agentes: el primer paso de la ISO/IEC 42001.»

### 10:52 · Cierre (8 min)
Puente con la Etapa II: Juan (comunicación con el mismo método) y José y Germán (casos de uso: las habitaciones de hoy son el punto de partida).

---

## 6. Qué puede salir mal y qué hacer

| Riesgo | Plan |
|---|---|
| La función no está en el plan de la cuenta (Cowork, skills, investigación) | Lo haces tú en pantalla; ellos usan el prompt en el chat normal |
| El conector no autoriza en vivo | Subes los archivos ficticios al chat |
| La investigación se demora | Resultado ya corrido en `MOE_Trabajo/` |
| Alguien quiere subir un documento real | Semáforo: se para y se usa el ficticio |
| Internet lento | Muestras las carpetas ya corridas y los videos de la sesión 1 |

---

## Anexo A · El prompt con el que se construyó la casa (Claude Code)

```
Estudia las carpetas de esta capacitación (insumos y reglas de la MOE) y créame un plugin llamado casa-moe con un playbook de reglas (semáforo de datos, fuentes oficiales, neutralidad, control humano y trazabilidad), un archivo de plantillas y una skill por habitación: investigador, investigación profunda, redactor, auditor, entregables, pendientes del día, monitor legislativo, depurador de bases y una puerta que recorra el flujo con autorización en cada paso. Agrega dos agentes: investigador-oficial y auditor-independiente. Muéstrame el plano antes de construir y valida el plugin al terminar.
```

## Anexo B · Archivos de esta carpeta

| Archivo | Qué es |
|---|---|
| `PLAN_sesiones_2_y_3.md` | Este plan |
| `guion-sesion-2.md` | Guion de la sesión 2, alineado con su presentación: https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv |
| `correo-previo-participantes.md` | El correo que se envía antes de la sesión 2 |
| `guia-claude-code-opcional.md` | Guía de Claude Code para quien quiera instalarlo |
| `insumos/` | Documentos ficticios (correos, proyecto de ley, base, reportes, informe, caso) |
| `casa-moe/` | El plugin con sus nueve habitaciones, dos agentes y el playbook |
| `entregables/` | Los .zip para enviar: insumos, plugin y cada skill |
