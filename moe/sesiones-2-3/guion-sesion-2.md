# MOE · Sesión 2 · Guion · «Hoy se construye»

**Lunes 30 de noviembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv (15 diapositivas organizadas en seis recetas; estas mismas notas están como notas del orador)
**Plan completo y preparación:** `PLAN_sesiones_2_y_3.md` · **Insumos ficticios:** `insumos/` · **Casa:** `casa-moe/`

**Cómo leer este guion**
- `[PANTALLA]` y las líneas con › son lo que se ve en la diapositiva: los pasos numerados y los prompts para copiar.
- Los participantes tienen el mismo paso a paso en `recetario-sesion-2.md`.
- **Lo que dices** es lo que hablas. *(Cursiva entre paréntesis)* es lo que haces.
- Cada diapositiva trae la hora y los minutos; todo suma 120.
- Cada demostración tiene plan B: el resultado ya corrido en `MOE_Trabajo/` de tu equipo.

**Antes de entrar**
- Correo con la etiqueta «MOE-demo» (los cinco correos ficticios) y carpeta «MOE-demo» en OneDrive con los insumos.
- Un proyecto «Investigador MOE» ya creado en ChatGPT y Codex abierto en la carpeta MOE-practica (plan B de las recetas 1 y 4).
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

### Diapositiva 3 · Lo que vamos a construir, pieza por pieza · 9:02 (2 min)

`[PANTALLA]`

> El mapa de hoy  
> Lo que vamos a construir, pieza por pieza  
> Receta | Qué construimos | Qué es | Dónde | Para qué en la MOE  
> 1 | El investigador | Agente | ChatGPT | Fichas con fuentes oficiales  
> 2 | investigador-moe | Skill | Claude | El mismo método, guardado  
> 3 | Redactor y auditor | Skills y artefacto | Claude | Una alerta auditada en Word  
> 4 | El depurador de bases | Script | Codex | Limpiar la base de hechos con un comando  
> 5 | La casa casa-moe | Plugin | Claude Code | Juntar todo en un solo lugar  
> 6 | Los pendientes de cada mañana | Tarea programada | Cowork | Que la casa trabaje sola  
> El miércoles: monitor legislativo, tablero de datos, un informe de punta a punta y la habitación de cada área.  

**Lo que dices:** Este es el mapa de hoy. Seis recetas, y cada una construye una pieza distinta en una herramienta distinta: un agente en ChatGPT, una skill en Claude, el redactor y el auditor en Claude, un script en Codex, la casa como plugin en Claude Code y una tarea programada en Cowork. Cada pieza se apoya en la anterior. Al final, todas juntas son la casa de la MOE. El miércoles seguimos con el monitor legislativo, un tablero de datos, un informe de punta a punta y la habitación de cada área.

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

## RECETA 1 · CHATGPT · AGENTE INVESTIGADOR · 9:06 – 9:24

### Diapositiva 5 · El investigador en un proyecto de ChatGPT · 9:06 (8 min)

`[PANTALLA]`

> Receta 1 · ChatGPT · Agente · 8 minutos  
> El investigador en un proyecto de ChatGPT  
> 1  
> Abran chatgpt.com con la cuenta de trabajo.  
> 2  
> Menú de la izquierda › Proyectos › Nuevo proyecto. Nómbrenlo «Investigador MOE».  
> 3  
> Configuración del proyecto › Instrucciones : peguen el texto de la derecha.  
> 4  
> Chat nuevo dentro del proyecto, con búsqueda web activa.  
> 5  
> Escriban: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»  
> 6  
> Abran dos enlaces de la ficha: si no abre, no se usa.  
> Copien en Instrucciones  
> Eres el investigador de la Misión de Observación Electoral. Respondes una pregunta por vez. Buscas solo en fuentes oficiales colombianas (.gov.co, altas cortes, CNE, Registraduría). Abres cada fuente y copias una cita breve; si no pudiste abrirla, lo dices. Entregas una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia. Cierras con tres conclusiones en condicional y lo que no encontraste. No usas nombres de personas reales ni calificas a partidos o autoridades.  

**Lo que dices:** Receta 1. Vamos a crear nuestro primer agente, y lo hacemos en ChatGPT. Paso 1: abran chatgpt.com con la cuenta de trabajo. Paso 2: en el menú de la izquierda, Proyectos, Nuevo proyecto, y lo llaman «Investigador MOE». Paso 3: en la configuración del proyecto, Instrucciones, pegan el texto que les dejé en el chat. Esas instrucciones son el agente: misión, fuentes, reglas, formato y control. Paso 4: chat nuevo dentro del proyecto, con búsqueda web activa. Paso 5: la pregunta de prueba. Paso 6: abran dos enlaces de la ficha. Si no abre, no se usa. Fíjense que ya no tienen que pegar las instrucciones en cada chat: viven en el proyecto. *(Hazlo en pantalla al mismo tiempo que lo explicas.)*

### Diapositiva 6 · Mismo agente, la pregunta de su área · 9:14 (10 min)

`[PANTALLA]`

> Receta 1 · Ahora ustedes · 10 minutos  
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

**Lo que dices:** Ahora ustedes: en su proyecto «Investigador MOE», un chat nuevo con la pregunta de su área. Abran dos enlaces y cuéntenme en el chat si de verdad dicen lo que la ficha dice. Guarden la ficha: la vamos a usar en la receta 3.


---

## RECETA 2 · CLAUDE · SKILL · 9:24 – 9:40

### Diapositiva 7 · Del agente a la skill: el método queda guardado · 9:24 (16 min)

`[PANTALLA]`

> Receta 2 · Claude · Skill · 16 minutos  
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

**Lo que dices:** Receta 2. Lo que hicimos en ChatGPT vive en un proyecto. Ahora vamos a convertirlo en una skill en Claude: el método guardado en un archivo que Claude usa solo cuando reconoce la tarea, en cualquier chat. Paso 1: abran Claude con la cuenta de trabajo. Paso 2: Configuración, Capacidades, activen la creación de archivos y las Skills. Paso 3: chat nuevo y peguen el prompt, con las instrucciones de la receta 1 donde dice. Paso 4: descarguen el zip. Paso 5: Configuración, Capacidades, Skills, Subir. Paso 6: chat nuevo, solo la pregunta. Miren: Claude dice que está usando investigador-moe. Ya no busco el chat donde me quedó bien: del prompt a la habilidad. Si algo se enreda, suban el archivo moe-investigador del kit.


---

## RECETA 3 · CLAUDE · REDACTOR Y AUDITOR · 9:40 – 10:00

### Diapositiva 8 · Redactor y auditor: de la ficha a la alerta · 9:40 (10 min)

`[PANTALLA]`

> Receta 3 · Claude · Skills y artefacto · 10 minutos  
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

### Diapositiva 9 · Auditar, corregir y entregar en Word · 9:50 (10 min)

`[PANTALLA]`

> Receta 3 · Continuación · 10 minutos  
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

## RECETA 4 · CODEX · SCRIPT · 10:00 – 10:15

### Diapositiva 10 · Un script que depura la base de hechos · 10:00 (15 min)

`[PANTALLA]`

> Receta 4 · Codex · Script · 15 minutos  
> Un script que depura la base de hechos  
> 1  
> Abran Codex (app de escritorio o extensión del editor) con la cuenta de ChatGPT.  
> 2  
> Abran la carpeta MOE-practica (la de los insumos ficticios).  
> 3  
> Peguen el prompt de la derecha.  
> 4  
> Lean lo que propone hacer y apruébenlo.  
> 5  
> Abran la carpeta salida : base limpia, informe y el script.  
> 6  
> ¿Encontró los 9 errores plantados?  
> Copien en Codex  
> En insumos/03_bases hay una base de hechos y un diccionario de municipios, todo ficticio. Escribe un script en Python, scripts/depurar_base.py, que encuentre duplicados, deje las fechas en formato AAAA-MM-DD, corrija mayúsculas y espacios, verifique cada código DIVIPOLA contra el diccionario y marque campos vacíos. No inventes datos faltantes: márcalos para revisión humana. Córrelo y deja base_limpia.csv e informe_cambios.md en insumos/03_bases/salida. Explícame en tres líneas cómo volver a correrlo.  
> Queda un script: la próxima base se depura con un solo comando.  

**Lo que dices:** Receta 4, y aquí cambiamos de herramienta: Codex, el agente de OpenAI que trabaja sobre archivos. Paso 1: abran Codex con la cuenta de ChatGPT. Paso 2: abran la carpeta de práctica. Paso 3: el prompt. Paso 4: Codex les dice qué va a hacer; léanlo y apruébenlo. Paso 5: abran la carpeta salida: la base limpia, el informe de cambios y el script. Paso 6: comparemos con la clave: había nueve errores plantados. La diferencia con un chat: aquí queda un script. La próxima base se depura con un solo comando, sin volver a explicar nada. Quien no tenga Codex, siga en pantalla; la misma tarea la hace Claude con la skill moe-depurador-bases del kit.


---

## RECETA 5 · CLAUDE CODE · PLUGIN · 10:15 – 10:30

### Diapositiva 11 · Juntar todo en una casa: el plugin casa-moe · 10:15 (15 min)

`[PANTALLA]`

> Receta 5 · Claude Code · Plugin · 15 minutos  
> Juntar todo en una casa: el plugin casa-moe  
> 1  
> Abran Claude de escritorio › pestaña Code.  
> 2  
> Elijan la carpeta MOE-practica : ahí están las skills y el script de Codex.  
> 3  
> Peguen el prompt de la derecha.  
> 4  
> Revisen el plano que propone y autorícenlo.  
> 5  
> Escriban: «Valida el plugin».  
> 6  
> Escriban: «Sube la casa a un repositorio privado de GitHub con un README para el equipo».  
> Copien en Claude Code  
> Con las skills investigador-moe, moe-redactor y moe-auditor y el script scripts/depurar_base.py, créame un plugin llamado casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación moe-depurador-bases que use el script, y una puerta moe-flujo que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.  
> Una carpeta casa-moe validada y guardada en GitHub. Ya hecha: casa-moe-plugin.zip del kit.  

**Lo que dices:** Receta 5. Ya tenemos un agente, tres skills y un script regados en tres herramientas. Ahora los juntamos en una casa con Claude Code, que es Claude trabajando dentro de mis carpetas. Ya sé que dice code: no se programa ni una línea. Esta receta la hago yo en pantalla; quien tenga Claude Code puede seguirla. Paso 1 y 2: Claude de escritorio, pestaña Code, carpeta de práctica. Paso 3: el prompt. Paso 4: me muestra el plano; ningún maestro de obra serio pega un ladrillo sin que uno firme el plano. Paso 5: que lo valide. Paso 6: que lo suba a GitHub, el gato con superpoderes, donde guardo mi cerebro y cada cambio queda registrado. Si no les da el tiempo, la casa ya hecha está en el kit.


---

## RECETA 6 · COWORK · FLUJO Y TAREA PROGRAMADA · 10:30 – 10:50

### Diapositiva 12 · Lo que se hace diez veces, se automatiza · 10:30 (1 min)

`[PANTALLA]`

> Receta 6 · Lo que vamos a lograr  
> Lo que se hace diez veces, se automatiza  
> [VIDEO] Video: doce reportes de observadores avanzan por cinco estaciones (llega el reporte, se seudonimiza, se clasifica y verifica, control humano, alerta o informe) y la bandeja queda en cero.  
> *Pie:* Ejemplo ficticio · El control humano nunca se quita  

**Lo que dices:** *(Deja correr el video.)* Lo que uno hace dos veces vale la pena diseñarlo, y lo que hace diez veces vale la pena automatizarlo. Esto es lo que vamos a lograr con la última receta: la casa corriendo un flujo completo, con el control humano que nunca se quita, y una tarea que trabaja sola cada mañana.

### Diapositiva 13 · La casa trabajando sola · 10:31 (19 min)

`[PANTALLA]`

> Receta 6 · Cowork · Flujo y tarea programada · 19 minutos  
> La casa trabajando sola  
> 1  
> Abran Claude de escritorio › Cowork.  
> 2  
> Instalen la casa en Plugins : desde GitHub o desde casa-moe-plugin.zip.  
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

**Lo que dices:** Última receta. Paso 1: Claude de escritorio, Cowork. Paso 2: instalen la casa, desde GitHub o desde el zip del kit. Paso 3: conecten el correo y OneDrive, pero solo la etiqueta y la carpeta de práctica: la IA ve lo que ustedes ven. Paso 4: seleccionen la carpeta y peguen el prompt 1. Paso 5: la casa hace la entrevista, investiga, redacta, audita y entrega, y en cada paso les pregunta si autorizan. Esto es la caja blanca: el proceso escrito, las mismas reglas para todos y el registro de quién autorizó. Paso 6: el prompt 2, y queda programada la revisión de cada mañana. Nunca responde ni reenvía nada: solo prepara. Eso es la era agéntica. Plan B: si el flujo se demora, autorizo el primer paso en vivo y les muestro el resto ya corrido.


---

## CIERRE · 10:50 – 11:00

### Diapositiva 14 · Seis piezas, cinco herramientas, una casa · 10:50 (5 min)

`[PANTALLA]`

> Lo que construimos hoy  
> Seis piezas, cinco herramientas, una casa  
> ChatGPT · Agente  
> El investigador en un proyecto.  
> Claude · Skill  
> investigador-moe, que se activa sola.  
> Claude · Skills y artefacto  
> Redactor y auditor: la alerta en Word.  
> Codex · Script  
> El depurador de bases, con un comando.  
> Claude Code · Plugin  
> casa-moe, guardada en GitHub.  
> Cowork · Tarea programada  
> Los pendientes de cada mañana.  

**Lo que dices:** Recapitulemos con el mismo mapa del principio. Un agente en ChatGPT, una skill en Claude, el redactor y el auditor con su artefacto, un script en Codex, la casa como plugin en Claude Code y una tarea programada en Cowork. Seis piezas, cinco herramientas, una casa. Y todo el paso a paso lo tienen en el recetario.

### Diapositiva 15 · ¿Qué habitación le falta a la casa de la MOE? · 10:55 (5 min)

`[PANTALLA]`

> Cierre  
> ¿Qué habitación le falta a la casa de la MOE?  
> Tarea para el miércoles 2  
> Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.  
> Sesión 3 · Mié 2 dic · 9:00  
> La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué habitación le falta a la casa de la MOE? Lo que escriban es el insumo del miércoles. La tarea: cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente. El miércoles la casa trabaja: monitor legislativo, bases de datos con Claude y con Codex, un informe de punta a punta, y cada área construye su propia habitación. Muchas gracias.

