# Recetario · Sesión 2 · «Hoy se construye»

**Capacitación en IA · Misión de Observación Electoral · Lunes 30 de noviembre**
Adriana Vergara · IA Legal Studio

Nueve recetas, cinco mundos, una casa: primero Claude (chat, Cowork y Claude Code), luego Codex y ChatGPT, y NotebookLM si da el tiempo. Cada receta dice qué abrir, dónde hacer clic y qué copiar. **Todo se practica con los insumos ficticios** (carpeta `MOE-practica`). Los nombres de los menús pueden cambiar con las actualizaciones de cada herramienta: si no encuentran uno, búsquenlo por su nombre en la configuración.

## Hoy no hay teoría. Hoy se construye.

*Las reglas de hoy*

- **1 · Todo es ficticio** Correos, proyecto de ley, base y caso son inventados. Ningún dato real de la MOE toca la máquina.
- **2 · Cuenta de trabajo** La frontera de la semana pasada: nada de la MOE en cuentas personales.
- **3 · Paso a paso** Cada receta dice qué abrir, dónde hacer clic y qué copiar. Lo tienen en el recetario.

## Lo que vamos a construir, mundo por mundo

*El mapa de hoy*

| Receta | Mundo | Qué construimos | Qué es |
|---|---|---|---|
| 1 | Claude | El investigador, en un proyecto | Agente |
| 2 | Claude | investigador-moe | Skill |
| 3 | Claude | Redactor y auditor: la alerta en Word | Skills y artefacto |
| 4 | Cowork | La casa corriendo y los pendientes de cada mañana | Plugin y tarea programada |
| 5 | Claude Code | El depurador de bases | Script |
| 6 | Claude Code | Su propia casa, guardada en GitHub | Plugin |
| 7 | Codex | Un tablero de la base de hechos | Artefacto con código |
| 8 | ChatGPT | El mismo investigador, en otro mundo | Agente |
| 9 | NotebookLM | El cuaderno cerrado (si da el tiempo) | Fuente cerrada |


## Cinco piezas, una casa

*El vocabulario de hoy · 2 minutos*

- **Agente** Instrucciones fijas más herramientas: recibe un encargo y lo hace con método.
- **Skill** El método de un agente guardado en un archivo. La IA lo usa sola cuando reconoce la tarea.
- **Script** Un programa corto que hace siempre lo mismo, sin errores de copiar y pegar.
- **Plugin** La casa: varias skills, sus reglas y sus scripts, que el equipo instala y usa igual.
- **Tarea programada** Un agente que corre solo, a la hora que usted le diga.
- **Siempre** Una persona revisa y decide. Nada se publica ni se envía solo.

## El investigador en un proyecto de Claude

*Receta 1 · Claude · Agente · 6 minutos*

**Paso a paso**

1. Abran claude.ai o Claude de escritorio con la cuenta de trabajo.
2. Menú de la izquierda › Proyectos › Crear proyecto. Nómbrenlo «Investigador MOE».
3. En el proyecto › Instrucciones: peguen el texto de abajo.
4. Chat nuevo dentro del proyecto, con búsqueda web activa.
5. Escriban: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»
6. Abran dos enlaces de la ficha: si no abre, no se usa.

**Copien en Instrucciones**

```
Eres el investigador de la Misión de Observación Electoral. Respondes una pregunta por vez. Buscas solo en fuentes oficiales colombianas (.gov.co, altas cortes, CNE, Registraduría). Abres cada fuente y copias una cita breve; si no pudiste abrirla, lo dices. Entregas una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia. Cierras con tres conclusiones en condicional y lo que no encontraste. No usas nombres de personas reales ni calificas a partidos o autoridades.
```


## Mismo agente, la pregunta de su área

*Receta 1 · Ahora ustedes · 8 minutos*

- **Legal** ¿Qué dice la Ley 1581 de 2012 sobre los datos sensibles de opinión política?
- **Calidad de elecciones** ¿Qué norma regula a los testigos electorales y sus facultades?
- **Observatorio político** ¿Qué ha dicho la Corte Constitucional sobre la protección de líderes sociales?
- **Comunicaciones** ¿Qué reglas oficiales hay sobre la publicación de encuestas electorales?
- **Monitoreo legislativo** ¿En qué va el trámite de proyectos sobre inteligencia artificial en el Congreso?

## Del agente a la skill: el método queda guardado

*Receta 2 · Claude · Skill · 12 minutos*

**Paso a paso**

1. Abran claude.ai o Claude de escritorio con la cuenta de trabajo.
2. Configuración › Capacidades: activen la creación de archivos y las Skills.
3. Chat nuevo: peguen el prompt de abajo.
4. Descarguen el archivo .zip que entrega Claude.
5. Configuración › Capacidades › Skills › Subir y elijan el .zip.
6. Chat nuevo: escriban solo su pregunta. La skill se activa sola.

**Copien en el chat**

```
Crea una skill llamada investigador-moe con estas instrucciones: [peguen aquí las instrucciones del investigador de la receta 1]. Agrega cuándo debe usarse: cuando pida investigar normas, decisiones o guías oficiales colombianas sobre elecciones. Escríbela en español y entrégamela como archivo .zip listo para subir.
```

**Lo que debe pasar**

En el chat nuevo, sin pegar instrucciones, Claude dice que usa investigador-moe y devuelve la ficha.

Plan B: suban moe-investigador.zip del kit.


## Redactor y auditor: de la ficha a la alerta

*Receta 3 · Claude · Skills y artefacto · 9 minutos*

**Paso a paso**

1. Configuración › Capacidades › Skills › Subir: moe-redactor.zip y moe-auditor.zip (del kit).
2. Chat nuevo: adjunten 06_casos/caso_hipotetico_audio_municipio_A.md y su ficha de la receta 1.
3. Peguen el prompt 1. La alerta sale como artefacto.
4. Lean la alerta: ¿dice si el audio es falso? No debería.

**Prompt 1 · Redactar**

```
Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.
```


## Auditar, corregir y entregar en Word

*Receta 3 · Continuación · 9 minutos*

**Paso a paso**

5. Peguen el prompt 2: el semáforo de cada afirmación.
6. Revisen los rojos y amarillos: ¿tiene razón el auditor?
7. Peguen el prompt 3 y descarguen el Word.
8. Repitan con la pieza de su área: boletín, concepto breve o respuesta a prensa.

**Prompt 2 · Auditar**

```
Ahora audita la alerta con el método del Verificador MOE: afirmación por afirmación, tipo, fuente, semáforo, problema y redacción sugerida.
```

**Prompt 3 · Entregar**

```
Corrige la alerta con las redacciones sugeridas y entrégamela en Word con la marca BORRADOR.
```

Uno investiga, otro redacta, otro audita. Entre uno y otro, una persona que autoriza.


## La casa trabajando sola

*Receta 4 · Cowork · Plugin y tarea programada · 14 minutos*

**Paso a paso**

1. Abran Claude de escritorio › Cowork.
2. En Plugins, instalen la casa desde casa-moe-plugin.zip (del kit).
3. Configuración › Conectores: correo y OneDrive, solo la etiqueta y la carpeta de práctica.
4. Seleccionen la carpeta MOE-practica y peguen el prompt 1.
5. Autoricen cada paso: investigar, redactar, auditar, entregar.
6. Peguen el prompt 2 para programar la tarea.

**Prompt 1 · El flujo**

```
Corre el flujo de la casa con el caso hipotético del Municipio A.
```

**Prompt 2 · Programar**

```
Programa una tarea para todos los días hábiles a las 7:00 a. m.: corre moe-pendientes-del-dia sobre la etiqueta MOE-demo del correo y la carpeta MOE-demo de OneDrive, y deja la tabla en MOE_Trabajo/pendientes. Nunca respondas ni reenvíes nada.
```

Mañana a las 7:00, antes del café, los pendientes jurídicos del día ya están listos.


## Un script que depura la base de hechos

*Receta 5 · Claude Code · Script · 10 minutos*

**Paso a paso**

1. Abran Claude de escritorio › pestaña Code.
2. Elijan la carpeta MOE-practica (la de los insumos ficticios).
3. Peguen el prompt de abajo.
4. Lean lo que propone hacer y autorícenlo.
5. Abran la carpeta salida: base limpia, informe y el script.
6. ¿Encontró los 9 errores plantados?

**Copien en Claude Code**

```
En insumos/03_bases hay una base de hechos y un diccionario de municipios, todo ficticio. Escribe un script en Python, scripts/depurar_base.py, que encuentre duplicados, deje las fechas en formato AAAA-MM-DD, corrija mayúsculas y espacios, verifique cada código DIVIPOLA contra el diccionario y marque campos vacíos. No inventes datos faltantes: márcalos para revisión humana. Córrelo y deja base_limpia.csv e informe_cambios.md en insumos/03_bases/salida. Explícame en tres líneas cómo volver a correrlo.
```

Queda un script: la próxima base se depura con un solo comando.


## Su propia casa, guardada en GitHub

*Receta 6 · Claude Code · Plugin · 15 minutos*

**Paso a paso**

1. En la misma sesión de Claude Code, en la carpeta MOE-practica.
2. Peguen el prompt de abajo.
3. Revisen el plano que propone y autorícenlo.
4. Escriban: «Valida el plugin».
5. Escriban: «Sube la casa a un repositorio privado de GitHub con un README para el equipo».
6. Instálenla en Cowork, como en la receta 4.

**Copien en Claude Code**

```
Con las skills investigador-moe, moe-redactor y moe-auditor y el script scripts/depurar_base.py, créame un plugin llamado mi-casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación depurador-bases que use el script, y una puerta que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.
```

Una casa propia, validada y en GitHub, que cualquier persona del equipo instala igual.


## Un tablero de la base de hechos

*Receta 7 · Codex · Artefacto con código · 10 minutos*

**Paso a paso**

1. Abran Codex (app de escritorio o extensión del editor) con la cuenta de ChatGPT.
2. Abran la carpeta MOE-practica.
3. Peguen el prompt de abajo.
4. Lean lo que propone hacer y apruébenlo.
5. Abran tablero_hechos.html en el navegador.
6. Comparen: ¿cómo trabajó Codex frente a Claude Code?

**Copien en Codex**

```
Con insumos/03_bases/salida/base_limpia.csv (la base que depuramos en la receta 5; si no existe, usa la base original), crea un tablero en un solo archivo, tablero/tablero_hechos.html: total de hechos, hechos por municipio, por tipo de hecho y por mes, con gráficos sencillos y la lista de registros marcados para revisión humana. Usa solo los datos del archivo, sin inventar. Agrega la nota «Datos ficticios para capacitación».
```

Un tablero que se abre en el navegador, hecho a partir de la base limpia.


## El mismo investigador, en otro mundo

*Receta 8 · ChatGPT · Agente · 10 minutos*

**Paso a paso**

1. Abran chatgpt.com con la cuenta de trabajo.
2. Menú de la izquierda › Proyectos › Nuevo proyecto: «Investigador MOE».
3. Configuración del proyecto › Instrucciones: peguen las mismas instrucciones de la receta 1.
4. Chat nuevo con búsqueda web y la misma pregunta de la receta 1.
5. Peguen el prompt de abajo con las dos fichas.

**Copien en ChatGPT**

```
Compara estas dos fichas de investigación (la primera la hizo Claude, la segunda tú): qué fuentes coinciden, cuáles aparecen solo en una, cuáles no se pudieron abrir y qué conclusiones cambian. No agregues fuentes nuevas. [Peguen aquí las dos fichas]
```

El mismo agente en dos mundos: lo que importa es el método, no la herramienta.


## El cuaderno cerrado de la MOE

*Receta 9 · NotebookLM · Si da el tiempo, o de tarea*

**Paso a paso**


**Copien en la configuración del chat**

```
Eres analista de la Misión de Observación Electoral. Respondes solo con las fuentes cargadas y citas cada dato. Separas hechos, inferencias y opiniones. Mantienes la neutralidad. Si algo no está en las fuentes, escribes «NO ENCONTRADO EN LAS FUENTES».
```


## Nueve piezas, cinco mundos, una casa

*Lo que construimos hoy*

- **Claude · Agente** El investigador en un proyecto.
- **Claude · Skill** investigador-moe, que se activa sola.
- **Claude · Skills** Redactor y auditor: la alerta en Word.
- **Cowork** La casa corriendo y los pendientes de las 7:00.
- **Claude Code · Script** El depurador de bases.
- **Claude Code · Plugin** Su propia casa, en GitHub.
- **Codex** El tablero de la base de hechos.
- **ChatGPT** El mismo investigador, comparado.
- **NotebookLM** El cuaderno cerrado (o de tarea).

## ¿Qué habitación le falta a la casa de la MOE?

*Cierre*

- **Tarea para el miércoles 2** Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.
- **Sesión 3 · Mié 2 dic · 9:00** La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.
