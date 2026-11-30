# Recetario · Sesión 2 · «Hoy se construye»

**Capacitación en IA · Misión de Observación Electoral · Lunes 30 de noviembre**
Adriana Vergara · IA Legal Studio

Diez recetas, cinco mundos, una casa: primero Claude (la técnica de la voz, el chat, Cowork y Claude Code), luego Codex y ChatGPT, y NotebookLM si da el tiempo. Cada receta dice qué abrir, dónde hacer clic y qué copiar; todos los prompts están completos, listos para copiar y pegar. **Todo se practica con los insumos ficticios** (carpeta `MOE-practica`). Los nombres de los menús pueden cambiar con las actualizaciones de cada herramienta: si no encuentran uno, búsquenlo por su nombre en la configuración.

## Hoy no hay teoría. Hoy se construye.

*Las reglas de hoy*

- **1 · Todo es ficticio** Correos, proyecto de ley, base y caso son inventados. Ningún dato real de la MOE toca la máquina.
- **2 · Cuenta de trabajo** La frontera de la semana pasada: nada de la MOE en cuentas personales.
- **3 · Paso a paso** Cada receta dice qué abrir, dónde hacer clic y qué copiar. Lo tienen en el recetario.

## Lo que vamos a construir, mundo por mundo

*El mapa de hoy*

| Receta | Mundo | Qué construimos | Qué es |
|---|---|---|---|
| 1 | Claude | El caso contado por voz | Técnica |
| 2 | Claude | El investigador, en un proyecto | Agente |
| 3 | Claude | investigador-moe | Skill |
| 4 | Claude | Redactor y auditor: la alerta en Word | Skills y artefacto |
| 5 | Cowork | Las habitaciones corriendo y los pendientes de cada mañana | Skills y tarea programada |
| Extra | Cowork | El radar de noticias diario | Tarea programada |
| 6 | Claude Code | El depurador de bases | Script |
| 7 | Claude Code | La idea: las skills empaquetadas en una casa | Plugin |
| 8 | Codex | Un tablero de la base de hechos | Artefacto con código |
| 9 | ChatGPT | El mismo investigador, en otro mundo | Agente |
| 10 | NotebookLM | El cuaderno cerrado (si da el tiempo) | Fuente cerrada |


## Cinco piezas, una casa

*El vocabulario de hoy · 2 minutos*

- **Agente** Instrucciones fijas más herramientas: recibe un encargo y lo hace con método.
- **Skill** El método de un agente guardado en un archivo. La IA lo usa sola cuando reconoce la tarea.
- **Script** Un programa corto que hace siempre lo mismo, sin errores de copiar y pegar.
- **Plugin** La casa: varias skills, sus reglas y sus scripts, que el equipo instala y usa igual.
- **Tarea programada** Un agente que corre solo, a la hora que usted le diga.
- **Siempre** Una persona revisa y decide. Nada se publica ni se envía solo.

## Prendan el micrófono y cuéntenle el caso

*Receta 1 · Claude · La técnica mejor guardada · 6 minutos*

**Paso a paso**

1. Abran Claude (celular o escritorio) con la cuenta de trabajo. Chat nuevo.
2. Peguen el texto de abajo y envíenlo.
3. Toquen el micrófono y cuenten el caso de la siguiente diapositiva como se lo contarían a un colega.
4. Respondan por voz cada pregunta que les haga.
5. Abran la tabla del caso y las instrucciones del asistente.

**Copien en el chat**

```
Voy a contarte por voz un caso de mi área. No propongas nada todavía. Hazme preguntas, una por una, hasta entender qué pasó, qué documentos hay, qué plazos corren, qué riesgos existen y qué tengo que entregar. Si menciono nombres, reemplázalos por etiquetas. Cuando termines, entrégame una tabla con el resumen del caso y las instrucciones completas de un asistente para este tipo de casos, listas para pegar en un proyecto o convertir en skill.
```

Los analistas escribimos mal los prompts, pero contamos muy bien los casos.


## El audio del Municipio A

*Receta 1 · El caso para contar en voz alta (ficticio) · 3 minutos*

> Soy analista de la regional de la MOE. El sábado por la noche empezó a circular por grupos de WhatsApp del Municipio A un audio de 40 segundos en el que, supuestamente, la candidata a la alcaldía CANDIDATA_02 les ofrece mercados a unos líderes comunales a cambio de votos. El domingo ya lo habían compartido varios concejales y un medio local lo publicó sin verificar. La campaña de la candidata dice que el audio es falso y que lo hicieron con inteligencia artificial; la campaña contraria dice que es auténtico y pide que la Fiscalía investigue. Dos observadores de nuestra red reportaron que el tema ya es conversación en las filas de los puestos de votación. La Registraduría no se ha pronunciado.
>
> Mi coordinadora necesita saber antes del miércoles qué dice la normativa sobre propaganda electoral y contenidos manipulados, si la MOE debería emitir una alerta pública, cómo redactarla sin tomar partido y qué riesgos tiene pronunciarnos o quedarnos callados. Tengo el enlace al audio, capturas de pantalla de los grupos, la nota del medio local y los dos reportes de los observadores.
>

## El investigador y su ficha en tres formatos

*Receta 2 · Claude · Agente · 7 minutos*

**Paso a paso**

1. Abran Claude con la cuenta de trabajo. Configuración › Capacidades: activen la creación de archivos.
2. Proyectos › Crear proyecto: «Investigador MOE».
3. En el proyecto › Instrucciones: peguen el texto de abajo.
4. Chat nuevo con búsqueda web: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»
5. Abran el artefacto. Descarguen y abran el Excel y el Word.

**Copien en Instrucciones**

```
Eres el investigador de la Misión de Observación Electoral (MOE). MISIÓN: responder una pregunta por vez con fuentes oficiales colombianas. FUENTES: solo .gov.co, altas cortes, CNE y Registraduría; abre cada fuente y copia una cita breve; si no pudiste abrirla, dilo. FICHA DE INVESTIGACIÓN: una tabla con fuente, qué dice, enlace, fecha, ¿se abrió? y pertinencia; debajo, tres conclusiones en condicional y lo que no encontraste. ENTREGA LA FICHA EN TRES FORMATOS: como artefacto para verla en pantalla, como archivo Excel (.xlsx) y como archivo Word (.docx), los dos para descargar. REGLAS: no uses nombres de personas reales ni califiques a partidos o autoridades.
```


## Cualquier chat que funcione se vuelve skill

*Receta 3 · Claude · Paso A: del chat a la skill · 10 minutos*

**Paso a paso**

1. Vuelvan al chat del proyecto «Investigador MOE» (receta 2).
2. Configuración › Capacidades: activen las Skills.
3. Peguen el prompt de abajo y descarguen el .zip.
4. Configuración › Capacidades › Skills › Subir y elijan el .zip.
5. Chat nuevo, fuera del proyecto: escriban solo su pregunta. La skill se activa sola.

**Copien en el chat del proyecto**

```
Convierte en una skill llamada investigador-moe todo lo que hicimos en este chat: las instrucciones del proyecto, el formato de la ficha y las tres entregas (artefacto, Excel y Word). Incluye cuándo usarla: cuando pida investigar normas, decisiones o guías oficiales colombianas sobre elecciones. Agrega las fuentes permitidas, los pasos y las reglas de neutralidad y de datos sensibles. Escríbela en español y entrégamela como archivo .zip listo para subir.
```

El mismo prompt sirve para cualquier chat que les funcione: solo cambien el nombre de la skill.


## Redactor y auditor: de la ficha a la alerta

*Receta 4 · Claude · Skills y artefacto · 8 minutos*

**Paso a paso**

1. Configuración › Capacidades › Skills › Subir: moe-redactor.zip y moe-auditor.zip (del kit).
2. Chat nuevo: adjunten 06_casos/caso_hipotetico_audio_municipio_A.md y su ficha de la receta 2.
3. Peguen el prompt 1. La alerta sale como artefacto.
4. Lean la alerta: ¿dice si el audio es falso? No debería.

**Prompt 1 · Redactar**

```
Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.
```


## Auditar, corregir y entregar en Word

*Receta 4 · Continuación · 8 minutos*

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


## Suban las habitaciones y pónganlas a trabajar

*Receta 5 · Cowork · Skills · 7 minutos*

**Paso a paso**

1. Configuración › Capacidades › Skills › Subir: suban del kit moe-flujo, moe-redactor, moe-auditor, moe-entregable y moe-pendientes-del-dia.
2. Abran Claude de escritorio › Cowork.
3. Configuración › Conectores: correo y OneDrive, solo la etiqueta y la carpeta de práctica.
4. Seleccionen la carpeta MOE-practica y peguen el prompt.
5. Autoricen cada paso: investigar, redactar, auditar, entregar.

**Copien en Cowork**

```
Usa la skill moe-flujo con el caso hipotético del Municipio A que está en la carpeta 06_casos.
```

Quedan en MOE_Trabajo/caso-municipio-a la ficha, la alerta, el semáforo y el Word, todo en BORRADOR.


## Borradores listos y una alerta cada mañana

*Receta 5 · Cowork · Tarea programada · 7 minutos*

**Paso a paso**

1. En Cowork, con las skills subidas, peguen el prompt.
2. Para probarla ya, escriban: «Corre ahora la tarea de pendientes del día».
3. Abran la carpeta Borradores de su correo: ahí quedan las respuestas, sin enviar.
4. Revisen su bandeja: les llegó la alerta.

**Copien en Cowork**

```
Programa una tarea para todos los días hábiles a las 7:00 a. m. con la habilidad moe-pendientes-del-dia: revisa los correos con la etiqueta MOE-demo y la carpeta MOE-demo de OneDrive, arma la tabla de pendientes y guárdala en MOE_Trabajo/pendientes. Para cada pendiente que venza hoy o mañana, deja un borrador de respuesta en la carpeta Borradores de mi correo, sin enviarlo. Al terminar, envíame solo a mí un correo con el asunto «ALERTA MOE · Pendientes del día» y un resumen de tres líneas.
```

La casa prepara; ustedes revisan y envían.


## El radar de noticias de la MOE

*Receta extra · Cowork · Tarea programada · 2 minutos*

**Paso a paso**


**Lo que hace cada mañana**

Busca las noticias de las últimas 24 horas sobre violencia política, desinformación, reformas electorales, CNE y Registraduría, financiación de campañas, calendario 2027 y alertas de la Defensoría.

Abre cada enlace, quita repetidas, marca la relevancia para la MOE y les manda el boletín al correo a las 6:30 a. m.


## Radar de noticias MOE

*Receta extra · El prompt completo · Copien y peguen en Cowork*


## Un script que depura la base de hechos

*Receta 6 · Claude Code · Script · 9 minutos*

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


## Las skills también se empaquetan en un plugin

*Receta 7 · Claude Code · Paso B: la idea del plugin · 12 minutos*

**Paso a paso**

1. En Claude Code, carpeta MOE-practica, peguen el prompt.
2. Revisen el plano que propone y autorícenlo.
3. Escriban: «Valida el plugin».
4. La idea para después: un plugin se comparte desde GitHub y el equipo lo instala en Cowork, en Personalizar › Plugins, con las mismas reglas para todos.

**Copien en Claude Code**

```
Con las skills investigador-moe, moe-redactor y moe-auditor y el script scripts/depurar_base.py, créame un plugin llamado mi-casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación depurador-bases que use el script, y una puerta que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.
```

Paso A: el chat se volvió skill. Paso B: las skills se pueden volver una casa que todo el equipo instala igual.


## Un tablero de la base de hechos

*Receta 8 · Codex · Artefacto con código · 6 minutos*

**Paso a paso**

1. Abran Codex (app de escritorio o extensión del editor) con la cuenta de ChatGPT.
2. Abran la carpeta MOE-practica.
3. Peguen el prompt de abajo.
4. Lean lo que propone hacer y apruébenlo.
5. Abran tablero_hechos.html en el navegador.
6. Comparen: ¿cómo trabajó Codex frente a Claude Code?

**Copien en Codex**

```
Con insumos/03_bases/salida/base_limpia.csv (la base que depuramos en la receta 6; si no existe, usa la base original), crea un tablero en un solo archivo, tablero/tablero_hechos.html: total de hechos, hechos por municipio, por tipo de hecho y por mes, con gráficos sencillos y la lista de registros marcados para revisión humana. Usa solo los datos del archivo, sin inventar. Agrega la nota «Datos ficticios para capacitación».
```

Un tablero que se abre en el navegador, hecho a partir de la base limpia.


## El mismo investigador, en otro mundo

*Receta 9 · ChatGPT · Agente · 6 minutos*

**Paso a paso**

1. Abran chatgpt.com con la cuenta de trabajo.
2. Menú de la izquierda › Proyectos › Nuevo proyecto: «Investigador MOE».
3. Configuración del proyecto › Instrucciones: peguen el texto de abajo.
4. Chat nuevo con búsqueda web: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»
5. Descarguen el Excel y el Word.

**Copien en Instrucciones**

```
Eres el investigador de la Misión de Observación Electoral (MOE). MISIÓN: responder una pregunta por vez con fuentes oficiales colombianas. FUENTES: solo .gov.co, altas cortes, CNE y Registraduría; abre cada fuente y copia una cita breve; si no pudiste abrirla, dilo. FICHA DE INVESTIGACIÓN: una tabla con fuente, qué dice, enlace, fecha, ¿se abrió? y pertinencia; debajo, tres conclusiones en condicional y lo que no encontraste. ENTREGA LA FICHA EN TRES FORMATOS: como artefacto para verla en pantalla, como archivo Excel (.xlsx) y como archivo Word (.docx), los dos para descargar. REGLAS: no uses nombres de personas reales ni califiques a partidos o autoridades.
```


## Comparemos los dos mundos

*Receta 9 · Continuación · 6 minutos*

**Paso a paso**

1. Abran la ficha que hizo Claude en la receta 2 y cópienla.
2. En el chat de ChatGPT, peguen el prompt de abajo y, debajo, la ficha de Claude.
3. Lean la tabla: ¿quién abrió más fuentes? ¿Quién inventó menos?

**Copien en ChatGPT**

```
Compara la ficha que acabas de hacer con la ficha que hizo Claude, que pego a continuación: qué fuentes coinciden, cuáles aparecen solo en una, cuáles no se pudieron abrir y qué conclusiones cambian. No agregues fuentes nuevas. Entrega la comparación como una tabla.
```

El mismo agente en dos mundos: lo que importa es el método, no la herramienta.


## El cuaderno cerrado de la MOE

*Receta 10 · NotebookLM · Si da el tiempo, o de tarea*

**Paso a paso**


**Copien en la configuración del chat**

```
Eres analista de la Misión de Observación Electoral. Respondes solo con las fuentes cargadas y citas cada dato. Separas hechos, inferencias y opiniones. Mantienes la neutralidad. Si algo no está en las fuentes, escribes «NO ENCONTRADO EN LAS FUENTES».
```


## Lo que construimos, mundo por mundo

*Lo que construimos hoy*

- **Claude · Agente** El investigador en un proyecto.
- **Claude · Skill** investigador-moe, que se activa sola.
- **Claude · Skills** Redactor y auditor: la alerta en Word.
- **Cowork** Las habitaciones corriendo y los pendientes de las 7:00.
- **Claude Code · Script** El depurador de bases.
- **Claude Code · Plugin** La idea: las skills en una casa.
- **Codex** El tablero de la base de hechos.
- **ChatGPT** El mismo investigador, comparado.
- **NotebookLM** El cuaderno cerrado (o de tarea).

## ¿Qué habitación le falta a la casa de la MOE?

*Cierre*

- **Tarea para el miércoles 2** Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.
- **Sesión 3 · Mié 2 dic · 9:00** La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.
