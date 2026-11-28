# MOE · Sesión 2 · Guion · «Hoy se construye»

**Lunes 30 de noviembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv (18 diapositivas organizadas en nueve recetas: Claude, Cowork y Claude Code primero; luego Codex, ChatGPT y NotebookLM; estas mismas notas están como notas del orador)
**Plan completo y preparación:** `PLAN_sesiones_2_y_3.md` · **Insumos ficticios:** `insumos/` · **Casa:** `casa-moe/`

**Cómo leer este guion**
- `[PANTALLA]` y las líneas con › son lo que se ve en la diapositiva: los pasos numerados y los prompts para copiar.
- Los participantes tienen el mismo paso a paso en `recetario-sesion-2.md`.
- **Lo que dices** es lo que hablas. *(Cursiva entre paréntesis)* es lo que haces.
- Cada diapositiva trae la hora y los minutos; todo suma 120.
- Cada demostración tiene plan B: el resultado ya corrido en `MOE_Trabajo/` de tu equipo.

**Antes de entrar**
- Correo con la etiqueta «MOE-demo» (los cinco correos ficticios) y carpeta «MOE-demo» en OneDrive con los insumos.
- Proyectos «Investigador MOE» ya creados en Claude y en ChatGPT, Claude Code y Codex abiertos en la carpeta MOE-practica (plan B de las recetas 1, 5, 7 y 8).
- Cowork con conectores activos y `casa-moe` instalada; las nueve skills subidas en claude.ai por si Cowork falla.
- Caso del Municipio A corrido de punta a punta en `MOE_Trabajo/caso-municipio-a/` (tráiler y plan B).
- Los prompts de hoy listos para pegar en el chat de la reunión (están todos en este guion).

---

## ARRANQUE · 9:00 – 9:06

### Diapositiva 1 · Hoy se construye: del chat a la casa de la MOE · 9:00 (1 min)

`[PANTALLA]`

> Capacitación en IA · MOE · Módulo 4 · Sesión 2  
> Hoy se construye: del chat a la casa de la MOE  
> Adriana Vergara  
> IA Legal Studio  
> Lunes 30 de noviembre · 9:00 a 11:00 a. m.  

**Lo que dices:** Buenos días. La semana pasada se fueron las dos horas volando y se quedaron con ganas de hacer cosas. Hoy es al revés: no hay teoría. Todo lo que van a ver lo vamos a construir en vivo, en Claude, y se lo van a llevar instalado.

### Diapositiva 2 · Hoy no hay teoría. Hoy se construye. · 9:01 (1 min)

`[PANTALLA]`

> Las reglas de hoy  
> Hoy no hay teoría. Hoy se construye.  
> 1 · Todo es ficticio  
> Correos, proyecto de ley, base y caso son inventados. Ningún dato real de la MOE toca la máquina.  
> 2 · Cuenta de trabajo  
> La frontera de la semana pasada: nada de la MOE en cuentas personales.  
> 3 · Paso a paso  
> Cada receta dice qué abrir, dónde hacer clic y qué copiar. Lo tienen en el recetario.  

**Lo que dices:** Tres reglas para hoy. Uno: todo lo que vamos a usar es ficticio; los correos, el proyecto de ley, la base de datos y el caso son inventados, así que podemos conectar, subir y probar sin miedo. Dos: la frontera de la semana pasada sigue vigente; nada de la MOE en cuentas personales. Tres: hoy trabajamos por recetas. Cada una les dice qué abrir, dónde hacer clic y qué copiar, y la tienen completa en el recetario que les mandé. Tengan abiertos ChatGPT y Claude.

### Diapositiva 3 · Lo que vamos a construir, mundo por mundo · 9:02 (2 min)

`[PANTALLA]`

> El mapa de hoy  
> Lo que vamos a construir, mundo por mundo  
> Receta | Mundo | Qué construimos | Qué es  
> 1 | Claude | El investigador, en un proyecto | Agente  
> 2 | Claude | investigador-moe | Skill  
> 3 | Claude | Redactor y auditor: la alerta en Word | Skills y artefacto  
> 4 | Cowork | La casa corriendo y los pendientes de cada mañana | Plugin y tarea programada  
> 5 | Claude Code | El depurador de bases | Script  
> 6 | Claude Code | Su propia casa, guardada en GitHub | Plugin  
> 7 | Codex | Un tablero de la base de hechos | Artefacto con código  
> 8 | ChatGPT | El mismo investigador, en otro mundo | Agente  
> 9 | NotebookLM | El cuaderno cerrado (si da el tiempo) | Fuente cerrada  

**Lo que dices:** Este es el mapa de hoy, mundo por mundo. Empezamos en Claude: el investigador en un proyecto, su skill, y el redactor y el auditor. Seguimos en Cowork, con la casa corriendo sola y una tarea programada. Cerramos el mundo Claude con Claude Code: un script y su propia casa, guardada en GitHub. Después vamos a Codex, con un tablero, y a ChatGPT, con el mismo investigador para comparar. Y si da el tiempo, NotebookLM. Cada pieza se apoya en la anterior.

### Diapositiva 4 · Cinco piezas, una casa · 9:04 (2 min)

`[PANTALLA]`

> El vocabulario de hoy · 2 minutos  
> Cinco piezas, una casa  
> Agente  
> Instrucciones fijas más herramientas: recibe un encargo y lo hace con método.  
> Skill  
> El método de un agente guardado en un archivo. La IA lo usa sola cuando reconoce la tarea.  
> Script  
> Un programa corto que hace siempre lo mismo, sin errores de copiar y pegar.  
> Plugin  
> La casa: varias skills, sus reglas y sus scripts, que el equipo instala y usa igual.  
> Tarea programada  
> Un agente que corre solo, a la hora que usted le diga.  
> Siempre  
> Una persona revisa y decide. Nada se publica ni se envía solo.  

**Lo que dices:** Cinco palabras y nada más de teoría. Un agente es un encargo con instrucciones fijas y herramientas. Una skill es ese método guardado en un archivo, que la IA usa sola cuando reconoce la tarea. Un script es un programa corto que hace siempre lo mismo. Un plugin es la casa: varias skills con sus reglas y sus scripts, que todo el equipo instala igual. Y una tarea programada es un agente que corre solo a la hora que uno le dice. Y siempre, siempre, una persona revisa y decide.


---

## MUNDO CLAUDE · RECETAS 1 A 3 · 9:06 – 9:50

### Diapositiva 5 · El investigador en un proyecto de Claude · 9:06 (6 min)

`[PANTALLA]`

> Receta 1 · Claude · Agente · 6 minutos  
> El investigador en un proyecto de Claude  
> 1  
> Abran claude.ai o Claude de escritorio con la cuenta de trabajo.  
> 2  
> Menú de la izquierda › Proyectos › Crear proyecto. Nómbrenlo «Investigador MOE».  
> 3  
> En el proyecto › Instrucciones : peguen el texto de la derecha.  
> 4  
> Chat nuevo dentro del proyecto, con búsqueda web activa.  
> 5  
> Escriban: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»  
> 6  
> Abran dos enlaces de la ficha: si no abre, no se usa.  
> Copien en Instrucciones  
> Eres el investigador de la Misión de Observación Electoral. Respondes una pregunta por vez. Buscas solo en fuentes oficiales colombianas (.gov.co, altas cortes, CNE, Registraduría). Abres cada fuente y copias una cita breve; si no pudiste abrirla, lo dices. Entregas una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia. Cierras con tres conclusiones en condicional y lo que no encontraste. No usas nombres de personas reales ni calificas a partidos o autoridades.  

**Lo que dices:** Receta 1, y empezamos en el mundo Claude. Vamos a crear nuestro primer agente. Paso 1: abran Claude con la cuenta de trabajo. Paso 2: en el menú de la izquierda, Proyectos, Crear proyecto, y lo llaman «Investigador MOE». Paso 3: en Instrucciones del proyecto pegan el texto que les dejé en el chat. Esas instrucciones son el agente: misión, fuentes, reglas, formato y control. Paso 4: chat nuevo dentro del proyecto, con búsqueda web activa. Paso 5: la pregunta de prueba. Paso 6: abran dos enlaces. Si no abre, no se usa. Fíjense que ya no tienen que pegar las instrucciones en cada chat: viven en el proyecto. *(Hazlo en pantalla mientras lo explicas.)*

### Diapositiva 6 · Mismo agente, la pregunta de su área · 9:12 (8 min)

`[PANTALLA]`

> Receta 1 · Ahora ustedes · 8 minutos  
> Mismo agente, la pregunta de su área  
> Legal  
> ¿Qué dice la Ley 1581 de 2012 sobre los datos sensibles de opinión política?  
> Calidad de elecciones  
> ¿Qué norma regula a los testigos electorales y sus facultades?  
> Observatorio político  
> ¿Qué ha dicho la Corte Constitucional sobre la protección de líderes sociales?  
> Comunicaciones  
> ¿Qué reglas oficiales hay sobre la publicación de encuestas electorales?  
> Monitoreo legislativo  
> ¿En qué va el trámite de proyectos sobre inteligencia artificial en el Congreso?  
> *Pie:* Guarden su ficha: la usamos en la receta 3  

**Lo que dices:** Ahora ustedes: en su proyecto «Investigador MOE» de Claude, un chat nuevo con la pregunta de su área. Abran dos enlaces y cuéntenme en el chat si de verdad dicen lo que la ficha dice. Guarden la ficha: la vamos a usar en la receta 3.

### Diapositiva 7 · Del agente a la skill: el método queda guardado · 9:20 (12 min)

`[PANTALLA]`

> Receta 2 · Claude · Skill · 12 minutos  
> Del agente a la skill: el método queda guardado  
> 1  
> Abran claude.ai o Claude de escritorio con la cuenta de trabajo.  
> 2  
> Configuración › Capacidades : activen la creación de archivos y las Skills.  
> 3  
> Chat nuevo: peguen el prompt de la derecha.  
> 4  
> Descarguen el archivo.zip que entrega Claude.  
> 5  
> Configuración › Capacidades › Skills › Subir y elijan el.zip.  
> 6  
> Chat nuevo: escriban solo su pregunta. La skill se activa sola.  
> Copien en el chat  
> Crea una skill llamada investigador-moe con estas instrucciones: [peguen aquí las instrucciones del investigador de la receta 1]. Agrega cuándo debe usarse: cuando pida investigar normas, decisiones o guías oficiales colombianas sobre elecciones. Escríbela en español y entrégamela como archivo.zip listo para subir.  
> Lo que debe pasar  
> En el chat nuevo, sin pegar instrucciones, Claude dice que usa investigador-moe y devuelve la ficha.  
> Plan B: suban moe-investigador.zip del kit.  

**Lo que dices:** Receta 2. Lo que hicimos vive en un proyecto: solo funciona ahí adentro. Ahora vamos a convertirlo en una skill: el método guardado en un archivo que Claude usa solo cuando reconoce la tarea, en cualquier chat. Paso 1: abran Claude con la cuenta de trabajo. Paso 2: Configuración, Capacidades, activen la creación de archivos y las Skills. Paso 3: chat nuevo y peguen el prompt, con las instrucciones de la receta 1 donde dice. Paso 4: descarguen el zip. Paso 5: Configuración, Capacidades, Skills, Subir. Paso 6: chat nuevo, solo la pregunta. Miren: Claude dice que está usando investigador-moe. Ya no busco el chat donde me quedó bien: del prompt a la habilidad. Si algo se enreda, suban el archivo moe-investigador del kit.

### Diapositiva 8 · Redactor y auditor: de la ficha a la alerta · 9:32 (9 min)

`[PANTALLA]`

> Receta 3 · Claude · Skills y artefacto · 9 minutos  
> Redactor y auditor: de la ficha a la alerta  
> 1  
> Configuración › Capacidades › Skills › Subir : moe-redactor.zip y moe-auditor.zip (del kit).  
> 2  
> Chat nuevo: adjunten 06_casos/caso_hipotetico_audio_municipio_A.md y su ficha de la receta 1.  
> 3  
> Peguen el prompt 1. La alerta sale como artefacto.  
> 4  
> Lean la alerta: ¿dice si el audio es falso? No debería.  
> Prompt 1 · Redactar  
> Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.  

**Lo que dices:** Receta 3. Ya tenemos investigador. Ahora dos habitaciones más: el redactor y el auditor. Paso 1: suban las skills moe-redactor y moe-auditor del kit. Paso 2: chat nuevo y adjunten el caso hipotético del Municipio A y su ficha. Paso 3: el prompt 1, que pide la alerta como artefacto para verla como documento. Paso 4: léanla. Regla de oro: que no diga si el audio es auténtico o falso, porque eso no lo sabemos.

### Diapositiva 9 · Auditar, corregir y entregar en Word · 9:41 (9 min)

`[PANTALLA]`

> Receta 3 · Continuación · 9 minutos  
> Auditar, corregir y entregar en Word  
> 5  
> Peguen el prompt 2: el semáforo de cada afirmación.  
> 6  
> Revisen los rojos y amarillos: ¿tiene razón el auditor?  
> 7  
> Peguen el prompt 3 y descarguen el Word.  
> 8  
> Repitan con la pieza de su área: boletín, concepto breve o respuesta a prensa.  
> Prompt 2 · Auditar  
> Ahora audita la alerta con el método del Verificador MOE: afirmación por afirmación, tipo, fuente, semáforo, problema y redacción sugerida.  
> Prompt 3 · Entregar  
> Corrige la alerta con las redacciones sugeridas y entrégamela en Word con la marca BORRADOR.  
> Uno investiga, otro redacta, otro audita. Entre uno y otro, una persona que autoriza.  

**Lo que dices:** Paso 5: el prompt 2, y el auditor le pone semáforo a cada afirmación, como el Verificador de la sesión 1. Paso 6: revisen si tiene razón. Paso 7: el prompt 3, y descarguen el Word marcado como borrador. Paso 8: repitan con la pieza de su área. Fíjense: tres agentes, tres trabajos distintos, y entre uno y otro una persona que autoriza.


---

## MUNDO CLAUDE · RECETA 4 · COWORK · 9:50 – 10:05

### Diapositiva 10 · Lo que se hace diez veces, se automatiza · 9:50 (1 min)

`[PANTALLA]`

> Receta 4 · Lo que vamos a lograr  
> Lo que se hace diez veces, se automatiza  
> [VIDEO] Video: doce reportes de observadores avanzan por cinco estaciones (llega el reporte, se seudonimiza, se clasifica y verifica, control humano, alerta o informe) y la bandeja queda en cero.  
> *Pie:* Ejemplo ficticio · El control humano nunca se quita  

**Lo que dices:** *(Deja correr el video.)* Lo que uno hace dos veces vale la pena diseñarlo, y lo que hace diez veces vale la pena automatizarlo. Esto es lo que vamos a lograr con la receta 4, en Cowork: la casa corriendo un flujo completo, con el control humano que nunca se quita, y una tarea que trabaja sola cada mañana.

### Diapositiva 11 · La casa trabajando sola · 9:51 (14 min)

`[PANTALLA]`

> Receta 4 · Cowork · Plugin y tarea programada · 14 minutos  
> La casa trabajando sola  
> 1  
> Abran Claude de escritorio › Cowork.  
> 2  
> En Plugins, instalen la casa desde casa-moe-plugin.zip (del kit).  
> 3  
> Configuración › Conectores : correo y OneDrive, solo la etiqueta y la carpeta de práctica.  
> 4  
> Seleccionen la carpeta MOE-practica y peguen el prompt 1.  
> 5  
> Autoricen cada paso: investigar, redactar, auditar, entregar.  
> 6  
> Peguen el prompt 2 para programar la tarea.  
> Prompt 1 · El flujo  
> Corre el flujo de la casa con el caso hipotético del Municipio A.  
> Prompt 2 · Programar  
> Programa una tarea para todos los días hábiles a las 7:00 a. m.: corre moe-pendientes-del-dia sobre la etiqueta MOE-demo del correo y la carpeta MOE-demo de OneDrive, y deja la tabla en MOE_Trabajo/pendientes. Nunca respondas ni reenvíes nada.  
> Mañana a las 7:00, antes del café, los pendientes jurídicos del día ya están listos.  

**Lo que dices:** Receta 4, todavía en el mundo Claude, pero ahora en Cowork, donde Claude trabaja sobre sus carpetas y sus herramientas. Paso 1: Claude de escritorio, Cowork. Paso 2: instalen la casa de la MOE que les mandé en el kit; tiene las mismas habitaciones que acabamos de hacer a mano, y más. Paso 3: conecten el correo y OneDrive, pero solo la etiqueta y la carpeta de práctica: la IA ve lo que ustedes ven. Paso 4: seleccionen la carpeta y peguen el prompt 1. Paso 5: la casa investiga, redacta, audita y entrega, y en cada paso les pregunta si autorizan. Esto es la caja blanca: el proceso escrito, las mismas reglas para todos y el registro de quién autorizó. Paso 6: el prompt 2, y queda programada la revisión de cada mañana. Nunca responde ni reenvía nada: solo prepara. Plan B: si el flujo se demora, autorizo el primer paso en vivo y les muestro el resto ya corrido.


---

## MUNDO CLAUDE · RECETAS 5 Y 6 · CLAUDE CODE · 10:05 – 10:30

### Diapositiva 12 · Un script que depura la base de hechos · 10:05 (10 min)

`[PANTALLA]`

> Receta 5 · Claude Code · Script · 10 minutos  
> Un script que depura la base de hechos  
> 1  
> Abran Claude de escritorio › pestaña Code.  
> 2  
> Elijan la carpeta MOE-practica (la de los insumos ficticios).  
> 3  
> Peguen el prompt de la derecha.  
> 4  
> Lean lo que propone hacer y autorícenlo.  
> 5  
> Abran la carpeta salida : base limpia, informe y el script.  
> 6  
> ¿Encontró los 9 errores plantados?  
> Copien en Claude Code  
> En insumos/03_bases hay una base de hechos y un diccionario de municipios, todo ficticio. Escribe un script en Python, scripts/depurar_base.py, que encuentre duplicados, deje las fechas en formato AAAA-MM-DD, corrija mayúsculas y espacios, verifique cada código DIVIPOLA contra el diccionario y marque campos vacíos. No inventes datos faltantes: márcalos para revisión humana. Córrelo y deja base_limpia.csv e informe_cambios.md en insumos/03_bases/salida. Explícame en tres líneas cómo volver a correrlo.  
> Queda un script: la próxima base se depura con un solo comando.  

**Lo que dices:** Receta 5, y entramos a Claude Code, que es Claude trabajando dentro de sus carpetas. Ya sé que dice code: no se programa ni una línea; Claude escribe el programa y ustedes autorizan. Paso 1 y 2: Claude de escritorio, pestaña Code, y la carpeta de práctica. Paso 3: el prompt. Paso 4: Claude les dice qué va a hacer; léanlo y autoricen. Paso 5: abran la carpeta salida: la base limpia, el informe de cambios y el script. Paso 6: comparemos con la clave: había nueve errores plantados. La diferencia con un chat: aquí queda un script. La próxima base se depura con un solo comando, sin volver a explicar nada. Quien no tenga Claude Code, siga en pantalla.

### Diapositiva 13 · Su propia casa, guardada en GitHub · 10:15 (15 min)

`[PANTALLA]`

> Receta 6 · Claude Code · Plugin · 15 minutos  
> Su propia casa, guardada en GitHub  
> 1  
> En la misma sesión de Claude Code, en la carpeta MOE-practica.  
> 2  
> Peguen el prompt de la derecha.  
> 3  
> Revisen el plano que propone y autorícenlo.  
> 4  
> Escriban: «Valida el plugin».  
> 5  
> Escriban: «Sube la casa a un repositorio privado de GitHub con un README para el equipo».  
> 6  
> Instálenla en Cowork, como en la receta 4.  
> Copien en Claude Code  
> Con las skills investigador-moe, moe-redactor y moe-auditor y el script scripts/depurar_base.py, créame un plugin llamado mi-casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación depurador-bases que use el script, y una puerta que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.  
> Una casa propia, validada y en GitHub, que cualquier persona del equipo instala igual.  

**Lo que dices:** Receta 6, y con esta cerramos el mundo Claude. Ya tenemos skills regadas y un script. Ahora los juntamos en su propia casa. Esta receta la hago yo en pantalla; quien tenga Claude Code puede seguirla. Paso 1 y 2: en la misma sesión de Claude Code, el prompt. Paso 3: me muestra el plano; ningún maestro de obra serio pega un ladrillo sin que uno firme el plano. Paso 4: que lo valide. Paso 5: que lo suba a GitHub, el gato con superpoderes: ahí no guardo expedientes, ahí guardo mi cerebro, y cada cambio queda registrado. Paso 6: se instala en Cowork igual que la casa del kit. Así se construyó la casa que corrimos en la receta 4.


---

## RECETA 7 · CODEX · 10:30 – 10:40

### Diapositiva 14 · Un tablero de la base de hechos · 10:30 (10 min)

`[PANTALLA]`

> Receta 7 · Codex · Artefacto con código · 10 minutos  
> Un tablero de la base de hechos  
> 1  
> Abran Codex (app de escritorio o extensión del editor) con la cuenta de ChatGPT.  
> 2  
> Abran la carpeta MOE-practica.  
> 3  
> Peguen el prompt de la derecha.  
> 4  
> Lean lo que propone hacer y apruébenlo.  
> 5  
> Abran tablero_hechos.html en el navegador.  
> 6  
> Comparen: ¿cómo trabajó Codex frente a Claude Code?  
> Copien en Codex  
> Con insumos/03_bases/salida/base_limpia.csv (la base que depuramos en la receta 5; si no existe, usa la base original), crea un tablero en un solo archivo, tablero/tablero_hechos.html: total de hechos, hechos por municipio, por tipo de hecho y por mes, con gráficos sencillos y la lista de registros marcados para revisión humana. Usa solo los datos del archivo, sin inventar. Agrega la nota «Datos ficticios para capacitación».  
> Un tablero que se abre en el navegador, hecho a partir de la base limpia.  

**Lo que dices:** Receta 7: salimos del mundo Claude y vamos a Codex, el agente de OpenAI que trabaja sobre archivos y código. Paso 1: abran Codex con la cuenta de ChatGPT. Paso 2: la carpeta de práctica. Paso 3: el prompt; usa la base que limpiamos con Claude Code en la receta 5. Paso 4: Codex les dice qué va a hacer; apruébenlo. Paso 5: abran el tablero en el navegador. Paso 6: comparemos: ¿cómo pidió autorización, qué explicó, qué tan rápido fue frente a Claude Code? Dos herramientas, el mismo método. Quien no tenga Codex, siga en pantalla.


---

## RECETA 8 · CHATGPT · 10:40 – 10:50

### Diapositiva 15 · El mismo investigador, en otro mundo · 10:40 (10 min)

`[PANTALLA]`

> Receta 8 · ChatGPT · Agente · 10 minutos  
> El mismo investigador, en otro mundo  
> 1  
> Abran chatgpt.com con la cuenta de trabajo.  
> 2  
> Menú de la izquierda › Proyectos › Nuevo proyecto : «Investigador MOE».  
> 3  
> Configuración del proyecto › Instrucciones : peguen las mismas instrucciones de la receta 1.  
> 4  
> Chat nuevo con búsqueda web y la misma pregunta de la receta 1.  
> 5  
> Peguen el prompt de la derecha con las dos fichas.  
> Copien en ChatGPT  
> Compara estas dos fichas de investigación (la primera la hizo Claude, la segunda tú): qué fuentes coinciden, cuáles aparecen solo en una, cuáles no se pudieron abrir y qué conclusiones cambian. No agregues fuentes nuevas. [Peguen aquí las dos fichas]  
> El mismo agente en dos mundos: lo que importa es el método, no la herramienta.  

**Lo que dices:** Receta 8: ChatGPT. Vamos a hacer el mismo investigador de la receta 1, pero en el mundo de OpenAI, para comparar. Paso 1 y 2: chatgpt.com, Proyectos, Nuevo proyecto. Paso 3: las mismas instrucciones de la receta 1. Paso 4: la misma pregunta. Paso 5: le pedimos que compare su ficha con la de Claude. ¿Qué aprendemos? Que el agente es el método: las instrucciones viajan de un mundo a otro. Las herramientas cambian cada semana; el método se queda con ustedes.


---

## RECETA 9 · NOTEBOOKLM (SI DA EL TIEMPO) Y CIERRE · 10:50 – 11:00

### Diapositiva 16 · El cuaderno cerrado de la MOE · 10:50 (2 min)

`[PANTALLA]`

> Receta 9 · NotebookLM · Si da el tiempo, o de tarea  
> El cuaderno cerrado de la MOE  
> 1  
> Abran notebooklm.google.com con la cuenta de la MOE.  
> 2  
> Cuaderno nuevo: «Investigación · [tema de su área]».  
> 3  
> Carguen solo fuentes verdes: las normas y sentencias de su ficha.  
> 4  
> Configuren el chat con el texto de la derecha y pregunten.  
> Copien en la configuración del chat  
> Eres analista de la Misión de Observación Electoral. Respondes solo con las fuentes cargadas y citas cada dato. Separas hechos, inferencias y opiniones. Mantienes la neutralidad. Si algo no está en las fuentes, escribes «NO ENCONTRADO EN LAS FUENTES».  

**Lo que dices:** Si nos da el tiempo, la última receta: NotebookLM, que ya conocen. La idea es cerrar el círculo: las fuentes que encontró el investigador se cargan en un cuaderno cerrado, y ahí se les pregunta solo a ellas. Si no da el tiempo, queda de tarea: está completa en el recetario.

### Diapositiva 17 · Nueve piezas, cinco mundos, una casa · 10:52 (4 min)

`[PANTALLA]`

> Lo que construimos hoy  
> Nueve piezas, cinco mundos, una casa  
> Claude · Agente  
> El investigador en un proyecto.  
> Claude · Skill  
> investigador-moe, que se activa sola.  
> Claude · Skills  
> Redactor y auditor: la alerta en Word.  
> Cowork  
> La casa corriendo y los pendientes de las 7:00.  
> Claude Code · Script  
> El depurador de bases.  
> Claude Code · Plugin  
> Su propia casa, en GitHub.  
> Codex  
> El tablero de la base de hechos.  
> ChatGPT  
> El mismo investigador, comparado.  
> NotebookLM  
> El cuaderno cerrado (o de tarea).  

**Lo que dices:** Recapitulemos con el mismo mapa del principio. En Claude: un agente, una skill, el redactor y el auditor. En Cowork: la casa corriendo y una tarea programada. En Claude Code: un script y su propia casa en GitHub. En Codex: un tablero. En ChatGPT: el mismo investigador para comparar. Y NotebookLM, de tarea si no alcanzó. Todo el paso a paso lo tienen en el recetario.

### Diapositiva 18 · ¿Qué habitación le falta a la casa de la MOE? · 10:56 (4 min)

`[PANTALLA]`

> Cierre  
> ¿Qué habitación le falta a la casa de la MOE?  
> Tarea para el miércoles 2  
> Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.  
> Sesión 3 · Mié 2 dic · 9:00  
> La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué habitación le falta a la casa de la MOE? Lo que escriban es el insumo del miércoles. La tarea: cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente. El miércoles la casa trabaja: monitor legislativo, bases de datos con Claude y con Codex, un informe de punta a punta, y cada área construye su propia habitación. Muchas gracias.

