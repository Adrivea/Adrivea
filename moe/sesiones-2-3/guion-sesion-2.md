# MOE · Sesión 2 · Guion · «Hoy se construye»

**Lunes 30 de noviembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv (23 diapositivas visibles organizadas en diez recetas, de la técnica de la voz como receta 1 al cuaderno de NotebookLM, más el radar de noticias: Claude, Cowork y Claude Code primero; luego Codex, ChatGPT y NotebookLM; estas mismas notas están como notas del orador)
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

### Diapositiva 2 · Lo que vamos a construir, mundo por mundo · 9:01 (3 min)

`[PANTALLA]`

> El mapa de hoy  
> Lo que vamos a construir, mundo por mundo  
> Receta | Mundo | Qué construimos | Qué es  
> 1 | Claude | El caso contado por voz | Técnica  
> 2 | Claude | El investigador, en un proyecto | Agente  
> 3 | Claude | investigador-moe | Skill  
> 4 | Claude | Redactor y auditor: la alerta en Word | Skills y artefacto  
> 5 | Cowork | Las habitaciones corriendo y los pendientes de cada mañana | Skills y tarea programada  
> Extra | Cowork | El radar de noticias diario | Tarea programada  
> 6 | Claude Code | El depurador de bases | Script  
> 7 | Claude Code | La idea: las skills empaquetadas en una casa | Plugin  
> 8 | Codex | Un tablero de la base de hechos | Artefacto con código  
> 9 | ChatGPT | El mismo investigador, en otro mundo | Agente  
> 10 | NotebookLM | El cuaderno cerrado (si da el tiempo) | Fuente cerrada  

**Lo que dices:** Este es el mapa de hoy, mundo por mundo. Empezamos en Claude: el investigador en un proyecto, su skill, y el redactor y el auditor. Seguimos en Cowork, con la casa corriendo sola y una tarea programada. Cerramos el mundo Claude con Claude Code: un script y su propia casa, guardada en GitHub. Después vamos a Codex, con un tablero, y a ChatGPT, con el mismo investigador para comparar. Y si da el tiempo, NotebookLM. Cada pieza se apoya en la anterior.

### Diapositiva 3 · Cinco piezas, una casa · 9:04 (2 min)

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

## MUNDO CLAUDE · RECETAS 1 A 4 · 9:06 – 9:52

### Diapositiva 4 · Brainstorming: prendan el micrófono y cuéntenle el caso · 9:06 (6 min)

`[PANTALLA]`

> Receta 1 · Claude · La técnica mejor guardada · 6 minutos  
> Brainstorming: prendan el micrófono y cuéntenle el caso  
> 1  
> Abran Claude (celular o escritorio) con la cuenta de trabajo. Chat nuevo.  
> 2  
> Peguen el texto de la derecha y envíenlo.  
> 3  
> Toquen el micrófono y cuenten el caso de la siguiente diapositiva como se lo contarían a un colega.  
> 4  
> Respondan por voz cada pregunta que les haga.  
> 5  
> Abran la tabla del caso y las instrucciones del asistente.  
> Copien en el chat  
> Voy a contarte por voz un caso de mi área. No propongas nada todavía. Hazme preguntas, una por una, hasta entender qué pasó, qué documentos hay, qué plazos corren, qué riesgos existen y qué tengo que entregar. Cuando termines, entrégame una tabla con el resumen del caso y la cadena de pasos, listas para pegar en un proyecto y convertir en skills.  
> ARCHIVOS · nada que adjuntar: el caso se cuenta con la voz. Por escrito está en insumos_ficticios › 06_casos › caso_hipotetico_audio_municipio_A.md  

**Lo que dices:** Receta 1, y arrancamos con el secreto mejor guardado. Los abogados y los analistas escribimos mal los prompts, pero hablamos muy bien. Entonces no escriban: hablen. Paso 1: abran Claude, en el celular o en el escritorio, con la cuenta de trabajo, y un chat nuevo. Paso 2: peguen este texto. Paso 3: prendan el micrófono y cuéntenle el caso de la siguiente diapositiva como se lo contarían a un colega en un café, con los enredos y todo. Paso 4: Claude les va a hacer preguntas una por una, como un buen asociado; respondan por voz. Paso 5: al final les entrega dos cosas: la tabla del caso y las instrucciones de un asistente para este tipo de casos, que más adelante vamos a pegar en un proyecto y volver skill. *(Hazlo en vivo con el micrófono.)*

### Diapositiva 5 · El audio del Municipio A · 9:12 (3 min)

`[PANTALLA]`

> Receta 1 · El caso para contar en voz alta (ficticio) · 3 minutos  
> El audio del Municipio A  
> Soy analista de la regional de la MOE. El sábado por la noche empezó a circular por grupos de WhatsApp del Municipio A un audio de 40 segundos en el que, supuestamente, la candidata a la alcaldía CANDIDATA_02 les ofrece mercados a unos líderes comunales a cambio de votos. El domingo ya lo habían compartido varios concejales y un medio local lo publicó sin verificar. La campaña de la candidata dice que el audio es falso y que lo hicieron con inteligencia artificial; la campaña contraria dice que es auténtico y pide que la Fiscalía investigue. Dos observadores de nuestra red reportaron que el tema ya es conversación en las filas de los puestos de votación. La Registraduría no se ha pronunciado.  
> Mi coordinadora necesita saber antes del miércoles qué dice la normativa sobre propaganda electoral y contenidos manipulados, si la MOE debería emitir una alerta pública, cómo redactarla sin tomar partido y qué riesgos tiene pronunciarnos o quedarnos callados. Tengo el enlace al audio, capturas de pantalla de los grupos, la nota del medio local y los dos reportes de los observadores.  

**Lo que dices:** Este es el caso que les voy a contar en voz alta, y ustedes también pueden contarlo con sus palabras. Fíjense en que tiene todo lo que tiene un caso real: quién soy, qué pasó y cuándo, quién dice qué, qué hay de evidencia, qué no sabemos y qué necesito entregar y para cuándo. Cuéntenlo con calma, sin leerlo palabra por palabra, y dejen que Claude les pregunte lo que falta. Todo es ficticio: la candidata, el municipio y los observadores son etiquetas.

### Diapositiva 6 · El investigador y su ficha en tres formatos · 9:15 (9 min)

`[PANTALLA]`

> Receta 2 · Claude · Agente · 7 minutos  
> El investigador y su ficha en tres formatos  
> 1  
> Abran Claude con la cuenta de trabajo. Configuración › Capacidades : activen la creación de archivos.  
> 2  
> Proyectos › Crear proyecto : «Investigador MOE».  
> 3  
> En el proyecto › Instrucciones : peguen el texto de la derecha.  
> 4  
> Chat nuevo con búsqueda web : «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»  
> 5  
> Abran el artefacto. Descarguen y abran el Excel y el Word.  
> ARCHIVOS · nada que adjuntar: el investigador busca en fuentes oficiales de la web.  
> Copien en Instrucciones  
> Eres el investigador de la Misión de Observación Electoral (MOE). MISIÓN: responder una pregunta por vez con fuentes oficiales colombianas. FUENTES: solo.gov.co, altas cortes, CNE y Registraduría; abre cada fuente y copia una cita breve; si no pudiste abrirla, dilo. FICHA DE INVESTIGACIÓN: una tabla con fuente, qué dice, enlace, fecha, ¿se abrió? y pertinencia; debajo, tres conclusiones en condicional y lo que no encontraste. ENTREGA LA FICHA EN TRES FORMATOS: como artefacto para verla en pantalla, como archivo Excel (.xlsx) y como archivo Word (.docx), los dos para descargar. REGLAS: no uses nombres de personas reales ni califiques a partidos o autoridades.  

**Lo que dices:** Receta 2. Con la técnica de la voz ya vimos cómo sacar un buen encargo; ahora vamos a crear nuestro primer agente: el investigador. Paso 1: abran Claude con la cuenta de trabajo y, en Configuración, Capacidades, activen la creación de archivos, porque vamos a pedir Excel y Word. Paso 2: Proyectos, Crear proyecto, «Investigador MOE». Paso 3: en Instrucciones pegan el texto que les dejé en el chat. Fíjense cómo está organizado: misión, fuentes, cómo es la ficha, en qué formatos se entrega y las reglas. Eso es el agente. Paso 4: chat nuevo con búsqueda web y la pregunta. Paso 5: miren lo que sale: la ficha como artefacto, que se ve en pantalla, y además un Excel y un Word para descargar. Ábranlos. Ya no tienen que pegar las instrucciones en cada chat: viven en el proyecto.

### Diapositiva 7 · Cualquier chat que funcione se vuelve skill · 9:24 (12 min)

`[PANTALLA]`

> Receta 3 · Claude · Paso A: del chat a la skill · 10 minutos  
> Cualquier chat que funcione se vuelve skill  
> 1  
> Vuelvan al chat del proyecto «Investigador MOE» (receta 2).  
> 2  
> Configuración › Capacidades : activen las Skills.  
> 3  
> Peguen el prompt de la derecha y descarguen el.zip.  
> 4  
> Configuración › Capacidades › Skills › Subir y elijan el.zip.  
> 5  
> Chat nuevo, fuera del proyecto: escriban solo su pregunta. La skill se activa sola.  
> Copien en el chat del proyecto  
> Convierte en una skill llamada investigador-moe todo lo que hicimos en este chat: las instrucciones del proyecto, el formato de la ficha y las tres entregas (artefacto, Excel y Word). Incluye cuándo usarla: cuando pida investigar normas, decisiones o guías oficiales colombianas sobre elecciones. Agrega las fuentes permitidas, los pasos y las reglas de neutralidad y de datos sensibles. Escríbela en español y entrégamela como archivo.zip listo para subir.  
> El mismo prompt sirve para cualquier chat que les funcione: solo cambien el nombre de la skill.  
> ARCHIVOS · nada que adjuntar. Sale investigador-moe.zip : guárdenlo en su carpeta MOE-practica.  

**Lo que dices:** Receta 3, y aquí está el primer paso de lo que más me importa que se lleven. Paso A: cualquier chat que les funcione se puede volver una skill. Vuelvan al chat del proyecto de la receta 2. Activen las Skills. Peguen el prompt: le pide a Claude que convierta todo lo que hicimos, las instrucciones, la ficha y los tres formatos, en una skill. Descarguen el zip y súbanlo en Configuración, Capacidades, Skills. Ahora abran un chat nuevo, fuera del proyecto, y escriban solo la pregunta. Claude dice que está usando investigador-moe. Ya no busco el chat donde me quedó bien: del prompt a la habilidad. Y este mismo prompt sirve para cualquier chat: el de la voz, el de un concepto, el que sea. Plan B: subir moe-investigador del kit.

### Diapositiva 8 · Redactor y auditor: de la ficha a la alerta · 9:36 (8 min)

`[PANTALLA]`

> Receta 4 · Claude · Skills y artefacto · 8 minutos  
> Redactor y auditor: de la ficha a la alerta  
> 1  
> Configuración › Capacidades › Skills › Subir : moe-redactor.zip y moe-auditor.zip (del kit).  
> 2  
> Chat nuevo: adjunten los dos archivos del recuadro de abajo.  
> 3  
> Peguen el prompt 1. La alerta sale como artefacto.  
> 4  
> Lean la alerta: ¿dice si el audio es falso? No debería.  
> Prompt 1 · Redactar  
> Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.  
> SUBAN · skills_para_subir_a_Claude › moe-redactor.zip y moe-auditor.zip ADJUNTEN · insumos_ficticios › 06_casos › caso_hipotetico_audio_municipio_A.md + el Word de la ficha (receta 2)  

**Lo que dices:** Receta 4. Ya tenemos investigador. Ahora dos habitaciones más: el redactor y el auditor. Paso 1: suban las skills moe-redactor y moe-auditor del kit. Paso 2: chat nuevo y adjunten el caso hipotético del Municipio A y su ficha. Paso 3: el prompt 1, que pide la alerta como artefacto para verla como documento. Paso 4: léanla. Regla de oro: que no diga si el audio es auténtico o falso, porque eso no lo sabemos.

### Diapositiva 9 · Auditar, corregir y entregar en Word · 9:44 (8 min)

`[PANTALLA]`

> Receta 4 · Continuación · 8 minutos  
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
> PASO 8 · ADJUNTEN · insumos_ficticios › 05_informe › guia_de_estilo_FICTICIA.md  

**Lo que dices:** Paso 5: el prompt 2, y el auditor le pone semáforo a cada afirmación, como el Verificador de la sesión 1. Paso 6: revisen si tiene razón. Paso 7: el prompt 3, y descarguen el Word marcado como borrador. Paso 8: repitan con la pieza de su área. Fíjense: tres agentes, tres trabajos distintos, y entre uno y otro una persona que autoriza.


---

## MUNDO CLAUDE · RECETA 5 Y RADAR DE NOTICIAS · COWORK · 9:52 – 10:11

### Diapositiva 10 · Lo que se hace diez veces, se automatiza · 9:52 (1 min)

`[PANTALLA]`

> Receta 5 · Lo que vamos a lograr  
> Lo que se hace diez veces, se automatiza  
> [VIDEO] Video: doce reportes de observadores avanzan por cinco estaciones (llega el reporte, se seudonimiza, se clasifica y verifica, control humano, alerta o informe) y la bandeja queda en cero.  
> *Pie:* Ejemplo ficticio · El control humano nunca se quita  

**Lo que dices:** *(Deja correr el video.)* Lo que uno hace dos veces vale la pena diseñarlo, y lo que hace diez veces vale la pena automatizarlo. Esto es lo que vamos a lograr con la receta 5, en Cowork: la casa corriendo un flujo completo, con el control humano que nunca se quita, y una tarea que trabaja sola cada mañana.

### Diapositiva 11 · Suban las habitaciones y pónganlas a trabajar · 9:53 (7 min)

`[PANTALLA]`

> Receta 5 · Cowork · Skills · 7 minutos  
> Suban las habitaciones y pónganlas a trabajar  
> 1  
> Configuración › Capacidades › Skills › Subir : suban los cuatro.zip del recuadro (redactor y auditor ya los subieron).  
> 2  
> Abran Claude de escritorio › Cowork.  
> 3  
> Configuración › Conectores : correo y OneDrive, solo la etiqueta y la carpeta de práctica.  
> 4  
> Seleccionen la carpeta MOE-practica y peguen el prompt.  
> 5  
> Autoricen cada paso: investigar, redactar, auditar, entregar.  
> Copien en Cowork  
> Usa la skill moe-flujo con el caso hipotético del Municipio A: insumos_ficticios/06_casos/caso_hipotetico_audio_municipio_A.md.  
> Quedan en MOE_Trabajo/caso-municipio-a la ficha, la alerta, el semáforo y el Word, todo en BORRADOR.  
> SUBAN · skills_para_subir_a_Claude › moe-flujo.zip, moe-investigador.zip, moe-entregable.zip y moe-pendientes-del-dia.zip CARPETA · MOE-practica, con insumos_ficticios adentro LEE · insumos_ficticios › 06_casos › caso_hipotetico_audio_municipio_A.md  

**Lo que dices:** Receta 5, todavía en el mundo Claude, pero ahora en Cowork, donde Claude trabaja sobre sus carpetas y sus herramientas. Paso 1: suban las demás habitaciones, los cuatro.zip del recuadro, igual que subieron el redactor y el auditor: Configuración, Capacidades, Skills, Subir. Paso 2: Claude de escritorio, Cowork. Paso 3: conecten el correo y OneDrive, solo la etiqueta y la carpeta de práctica: la IA ve lo que ustedes ven. Paso 4: el prompt. Paso 5: la puerta del flujo usa una habitación detrás de otra: investiga, redacta, audita y entrega, y en cada paso les pregunta si autorizan. Esto es la caja blanca: el proceso escrito, las mismas reglas para todos y el registro de quién autorizó. Plan B: si se demora, autorizo el primer paso en vivo y muestro el resto ya corrido.

### Diapositiva 12 · Borradores listos y una alerta cada mañana · 10:00 (7 min)

`[PANTALLA]`

> Receta 5 · Cowork · Tarea programada · 7 minutos  
> Borradores listos y una alerta cada mañana  
> 1  
> En Cowork, con las skills subidas, peguen el prompt.  
> 2  
> Para probarla ya, escriban: «Corre ahora la tarea de pendientes del día».  
> 3  
> Abran la carpeta Borradores de su correo: ahí quedan las respuestas, sin enviar.  
> 4  
> Revisen su bandeja: les llegó la alerta.  
> LEE · insumos_ficticios › 01_correos › correo-01 a correo-05 DEJA · borradores en su correo y la tabla en MOE_Trabajo › pendientes  
> Copien en Cowork  
> Programa una tarea para todos los días hábiles a las 7:00 a. m. con la habilidad moe-pendientes-del-dia: revisa los correos de la carpeta MOE-practica/insumos_ficticios/01_correos (en el trabajo real, la etiqueta de correo y la carpeta de OneDrive que yo indique), arma la tabla de pendientes y guárdala en MOE_Trabajo/pendientes. Para cada pendiente que venza hoy o mañana, deja un borrador de respuesta en la carpeta Borradores de mi correo, sin enviarlo. Al terminar, envíame solo a mí un correo con el asunto «ALERTA MOE · Pendientes del día» y un resumen de tres líneas.  
> La casa prepara; ustedes revisan y envían.  

**Lo que dices:** Y ahora, lo que hace que esto se sienta de verdad como tener un equipo. Paso 1: el prompt de la tarea programada. Fíjense en lo que pide: todos los días hábiles a las 7 revisa la etiqueta y la carpeta, arma la tabla de pendientes, deja borradores de respuesta para lo urgente, y me manda una alerta solo a mí. Paso 2: para no esperar a mañana, la corremos ya. Paso 3: abran la carpeta Borradores del correo: ahí están las respuestas, listas para revisar, pero sin enviar. Paso 4: miren la bandeja: llegó la alerta. Mañana a las 7, antes del café, esto ya está hecho. La casa prepara; ustedes revisan y envían. Eso es la era agéntica.

### Diapositiva 13 · El radar de noticias de la MOE · 10:07 (2 min)

`[PANTALLA]`

> Receta extra · Cowork · Tarea programada · 2 minutos  
> El radar de noticias de la MOE  
> 1  
> Abran Claude de escritorio › Cowork.  
> 2  
> Configuración › Conectores : revisen que el correo esté conectado.  
> 3  
> Peguen el prompt de la siguiente diapositiva.  
> 4  
> Para probarlo ya, escriban: «Corre ahora el radar de noticias MOE».  
> Lo que hace cada mañana  
> Busca las noticias de las últimas 24 horas sobre violencia política, desinformación, reformas electorales, CNE y Registraduría, financiación de campañas, calendario 2027 y alertas de la Defensoría.  
> Abre cada enlace, quita repetidas, marca la relevancia para la MOE y les manda el boletín al correo a las 6:30 a. m.  
> ARCHIVOS · nada que adjuntar: busca en la web y escribe a su correo.  

**Lo que dices:** Y un regalo antes de pasar a Claude Code: el radar de noticias. Es otra tarea programada, pero esta vez no revisa su correo, sino los medios. Cada mañana a las 6:30 busca las noticias de las últimas 24 horas sobre los temas de la MOE: violencia política, desinformación, reformas electorales, decisiones del CNE y la Registraduría, financiación de campañas, el calendario de 2027 y las alertas de la Defensoría. Abre cada enlace, quita las repetidas, les marca qué tan relevante es para la MOE y les manda el boletín al correo. Pasos: Cowork, revisar que el correo esté conectado, pegar el prompt de la siguiente diapositiva y, para probarlo ya, pedirle que lo corra ahora.

### Diapositiva 14 · Radar de noticias MOE · 10:09 (2 min)

`[PANTALLA]`

> Receta extra · El prompt completo · Copien y peguen en Cowork  
> Radar de noticias MOE  
> Programa una tarea para todos los días a las 6:30 a. m., hora de Colombia, llamada «Radar de noticias MOE». MISIÓN: eres el radar de noticias de la Misión de Observación Electoral; cada mañana buscas en la web las noticias de las últimas 24 horas sobre los temas de la MOE y me envías un boletín por correo. TEMAS: violencia política contra candidatos, dirigentes, líderes sociales y funcionarios electorales; desinformación y contenidos hechos con IA; proyectos de ley y reformas electorales en el Congreso; decisiones del CNE y la Registraduría; financiación de campañas y delitos electorales; calendario e inscripción de cédulas para las elecciones territoriales de 2027; alertas tempranas de la Defensoría y pronunciamientos de la Procuraduría. FUENTES: medios nacionales y regionales, verificadores (Colombiacheck, La Silla Vacía Detector) y fuentes oficiales; nada de blogs anónimos ni cuentas sin respaldo. REGLAS: abre cada enlace; si no abre o tiene más de 24 horas, no lo incluyas; no inventes noticias, cifras ni citas; si no hay nada de un tema, escribe «Sin novedades»; una noticia repetida va una sola vez; resume con neutralidad, sin calificar a personas, partidos ni autoridades. CORREO: asunto «Radar MOE» con la fecha de hoy; un resumen de tres líneas; una sección por tema con titular, medio, fecha, enlace, resumen de dos líneas y relevancia (alta, media o baja); al final, una tabla con las de relevancia alta. ENVÍO: solo a mí, a nadie más, y guarda una copia en la carpeta MOE_Trabajo/radar.  

**Lo que dices:** Este es el prompt completo; se los dejo en el chat. Fíjense en cómo está organizado, igual que el investigador: misión, temas, fuentes, reglas, formato del correo y envío. Si alguien lo quiere solo para su área, le basta con cambiar la lista de temas. Y la regla de siempre: solo me lo manda a mí, a nadie más.


---

## MUNDO CLAUDE · RECETAS 6 Y 7 · CLAUDE CODE · 10:11 – 10:32

### Diapositiva 15 · Un script que depura la base de hechos · 10:11 (9 min)

`[PANTALLA]`

> Receta 6 · Claude Code · Script · 9 minutos  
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
> CARPETA · MOE-practica USA · insumos_ficticios › 03_bases › base_hechos_violencia_politica_FICTICIA.csv y diccionario_municipios_FICTICIO.csv  
> Copien en Claude Code  
> En insumos_ficticios/03_bases hay una base de hechos y un diccionario de municipios, todo ficticio. Escribe un script en Python, scripts/depurar_base.py, que encuentre duplicados, deje las fechas en formato AAAA-MM-DD, corrija mayúsculas y espacios, verifique cada código DIVIPOLA contra el diccionario y marque campos vacíos. No inventes datos faltantes: márcalos para revisión humana. Córrelo y deja base_limpia.csv e informe_cambios.md en insumos_ficticios/03_bases/salida. Explícame en tres líneas cómo volver a correrlo.  
> Queda un script: la próxima base se depura con un solo comando.  

**Lo que dices:** Receta 6, y entramos a Claude Code, que es Claude trabajando dentro de sus carpetas. Ya sé que dice code: no se programa ni una línea; Claude escribe el programa y ustedes autorizan. Paso 1 y 2: Claude de escritorio, pestaña Code, y la carpeta de práctica. Paso 3: el prompt. Paso 4: Claude les dice qué va a hacer; léanlo y autoricen. Paso 5: abran la carpeta salida: la base limpia, el informe de cambios y el script. Paso 6: comparemos con la clave: había nueve errores plantados. La diferencia con un chat: aquí queda un script. La próxima base se depura con un solo comando, sin volver a explicar nada. Quien no tenga Claude Code, siga en pantalla.

### Diapositiva 16 · Las skills también se empaquetan en un plugin · 10:20 (12 min)

`[PANTALLA]`

> Receta 7 · Claude Code · Paso B: la idea del plugin · 12 minutos  
> Las skills también se empaquetan en un plugin  
> 1  
> En Claude Code, carpeta MOE-practica, peguen el prompt.  
> 2  
> Revisen el plano que propone y autorícenlo.  
> 3  
> Escriban: «Valida el plugin».  
> 4  
> La idea para después: un plugin se comparte desde GitHub y el equipo lo instala en Cowork, en Personalizar › Plugins, con las mismas reglas para todos.  
> CARPETA · MOE-practica, con la carpeta skills_para_subir_a_Claude copiada adentro USA · moe-investigador.zip, moe-redactor.zip, moe-auditor.zip y scripts › depurar_base.py (receta 6)  
> Copien en Claude Code  
> Con las skills de la carpeta skills_para_subir_a_Claude (moe-investigador.zip, moe-redactor.zip y moe-auditor.zip) y el script scripts/depurar_base.py, créame un plugin llamado mi-casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación depurador-bases que use el script, y una puerta que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.  
> Paso A: el chat se volvió skill. Paso B: las skills se pueden volver una casa que todo el equipo instala igual.  

**Lo que dices:** Receta 7, y con esta cerramos el mundo Claude. En la receta 3 vimos el paso A: un chat se vuelve skill, y ya subieron varias. Ahora les dejo la idea del paso B: las skills se pueden empaquetar en un plugin, que es la casa, con sus reglas y sus scripts. Esta la hago yo en pantalla con Claude Code. Paso 1: el prompt. Paso 2: me muestra el plano; ningún maestro de obra serio pega un ladrillo sin que uno firme el plano. Paso 3: que lo valide. Y la idea para después: un plugin se comparte desde GitHub, el gato con superpoderes, donde guardo mi cerebro y cada cambio queda registrado, y el equipo lo instala en Cowork, en Personalizar, Plugins. Así todos trabajan con las mismas reglas. Hoy nos quedamos con la idea; lo importante es que ya saben subir skills.


---

## RECETA 8 · CODEX · 10:32 – 10:38

### Diapositiva 17 · Un tablero de la base de hechos · 10:32 (6 min)

`[PANTALLA]`

> Receta 8 · Codex · Artefacto con código · 6 minutos  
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
> Con insumos_ficticios/03_bases/salida/base_limpia.csv (la base que depuramos en la receta 6; si no existe, usa la base original), crea un tablero en un solo archivo, tablero/tablero_hechos.html: total de hechos, hechos por municipio, por tipo de hecho y por mes, con gráficos sencillos y la lista de registros marcados para revisión humana. Usa solo los datos del archivo, sin inventar. Agrega la nota «Datos ficticios para capacitación».  
> Un tablero que se abre en el navegador, hecho a partir de la base limpia.  
> CARPETA · MOE-practica USA · insumos_ficticios › 03_bases › salida › base_limpia.csv (sale de la receta 6)  

**Lo que dices:** Receta 8: salimos del mundo Claude y vamos a Codex, el agente de OpenAI que trabaja sobre archivos y código. Paso 1: abran Codex con la cuenta de ChatGPT. Paso 2: la carpeta de práctica. Paso 3: el prompt; usa la base que limpiamos con Claude Code en la receta 6. Paso 4: Codex les dice qué va a hacer; apruébenlo. Paso 5: abran el tablero en el navegador. Paso 6: comparemos: ¿cómo pidió autorización, qué explicó, qué tan rápido fue frente a Claude Code? Dos herramientas, el mismo método. Quien no tenga Codex, siga en pantalla.


---

## RECETA 9 · CHATGPT · 10:38 – 10:50

### Diapositiva 18 · El mismo investigador, en otro mundo · 10:38 (6 min)

`[PANTALLA]`

> Receta 9 · ChatGPT · Agente · 6 minutos  
> El mismo investigador, en otro mundo  
> 1  
> Abran chatgpt.com con la cuenta de trabajo.  
> 2  
> Menú de la izquierda › Proyectos › Nuevo proyecto : «Investigador MOE».  
> 3  
> Configuración del proyecto › Instrucciones : peguen el texto de la derecha.  
> 4  
> Chat nuevo con búsqueda web : «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»  
> 5  
> Descarguen el Excel y el Word.  
> ARCHIVOS · nada que adjuntar: el investigador busca en fuentes oficiales de la web.  
> Copien en Instrucciones  
> Eres el investigador de la Misión de Observación Electoral (MOE). MISIÓN: responder una pregunta por vez con fuentes oficiales colombianas. FUENTES: solo.gov.co, altas cortes, CNE y Registraduría; abre cada fuente y copia una cita breve; si no pudiste abrirla, dilo. FICHA DE INVESTIGACIÓN: una tabla con fuente, qué dice, enlace, fecha, ¿se abrió? y pertinencia; debajo, tres conclusiones en condicional y lo que no encontraste. ENTREGA LA FICHA EN TRES FORMATOS: como artefacto para verla en pantalla, como archivo Excel (.xlsx) y como archivo Word (.docx), los dos para descargar. REGLAS: no uses nombres de personas reales ni califiques a partidos o autoridades.  

**Lo que dices:** Receta 9: ChatGPT. Vamos a hacer el mismo investigador de la receta 2, con las mismas instrucciones, pero en el mundo de OpenAI. Paso 1 y 2: chatgpt.com, Proyectos, Nuevo proyecto. Paso 3: las mismas instrucciones, que les dejo completas en el chat. Paso 4: la misma pregunta. Paso 5: descarguen el Excel y el Word que entrega ChatGPT.

### Diapositiva 19 · Comparemos los dos mundos · 10:44 (6 min)

`[PANTALLA]`

> Receta 9 · Continuación · 6 minutos  
> Comparemos los dos mundos  
> 1  
> Abran la ficha que hizo Claude en la receta 2 y cópienla.  
> 2  
> En el chat de ChatGPT, peguen el prompt de la derecha y, debajo, la ficha de Claude.  
> 3  
> Lean la tabla: ¿quién abrió más fuentes? ¿Quién inventó menos?  
> Copien en ChatGPT  
> Compara la ficha que acabas de hacer con la ficha que hizo Claude, que pego a continuación: qué fuentes coinciden, cuáles aparecen solo en una, cuáles no se pudieron abrir y qué conclusiones cambian. No agregues fuentes nuevas. Entrega la comparación como una tabla.  
> El mismo agente en dos mundos: lo que importa es el método, no la herramienta.  
> USEN · el Word de la ficha que hizo Claude en la receta 2.  

**Lo que dices:** Ahora comparemos. Copien la ficha que hizo Claude en la receta 2 y péguenla en ChatGPT, debajo de este prompt. ¿Qué aprendemos? Que el agente es el método: las instrucciones viajan de un mundo a otro. Las herramientas cambian cada semana; el método se queda con ustedes.


---

## RECETA 10 · NOTEBOOKLM (SI DA EL TIEMPO) Y CIERRE · 10:50 – 11:00

### Diapositiva 20 · El cuaderno cerrado de la MOE · 10:50 (1 min)

`[PANTALLA]`

> Receta 10 · NotebookLM · Si da el tiempo, o de tarea  
> El cuaderno cerrado de la MOE  
> 1  
> Abran notebooklm.google.com con la cuenta de la MOE.  
> 2  
> Cuaderno nuevo: «Investigación · PL 123 de 2026».  
> 3  
> Carguen los tres archivos del recuadro (solo fuentes verdes).  
> 4  
> Configuren el chat con el texto de la derecha y pregunten.  
> Copien en la configuración del chat  
> Eres analista de la Misión de Observación Electoral. Respondes solo con las fuentes cargadas y citas cada dato. Separas hechos, inferencias y opiniones. Mantienes la neutralidad. Si algo no está en las fuentes, escribes «NO ENCONTRADO EN LAS FUENTES».  
> CARGUEN · insumos_ficticios › 02_proyecto_de_ley › PL-123-2026C_v1_texto_radicado.md y PL-123-2026C_v2_ponencia_primer_debate.md + el Word de la ficha (receta 2)  

**Lo que dices:** Si nos da el tiempo, la última receta: NotebookLM, que ya conocen. La idea es cerrar el círculo: las fuentes que encontró el investigador se cargan en un cuaderno cerrado, y ahí se les pregunta solo a ellas. Si no da el tiempo, queda de tarea: está completa en el recetario.

### Diapositiva 21 · Lo que construimos, mundo por mundo · 10:51 (4 min)

`[PANTALLA]`

> Lo que construimos hoy  
> Lo que construimos, mundo por mundo  
> Claude · Agente  
> El investigador en un proyecto.  
> Claude · Skill  
> investigador-moe, que se activa sola.  
> Claude · Skills  
> Redactor y auditor: la alerta en Word.  
> Cowork  
> Las habitaciones corriendo y los pendientes de las 7:00.  
> Claude Code · Script  
> El depurador de bases.  
> Claude Code · Plugin  
> La idea: las skills en una casa.  
> Codex  
> El tablero de la base de hechos.  
> ChatGPT  
> El mismo investigador, comparado.  
> NotebookLM  
> El cuaderno cerrado (o de tarea).  

**Lo que dices:** Recapitulemos con el mismo mapa del principio. En Claude: un agente, una skill, el redactor y el auditor. En Cowork: la casa corriendo y una tarea programada. En Claude Code: un script y su propia casa en GitHub. En Codex: un tablero. En ChatGPT: el mismo investigador para comparar. Y NotebookLM, de tarea si no alcanzó. Todo el paso a paso lo tienen en el recetario.

### Diapositiva 22 · ¿Qué habitación le falta a la casa de la MOE? · 10:55 (5 min)

`[PANTALLA]`

> Cierre  
> ¿Qué habitación le falta a la casa de la MOE?  
> Tarea para el miércoles 2  
> Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.  
> Sesión 3 · Mié 2 dic · 9:00  
> La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué habitación le falta a la casa de la MOE? Lo que escriban es el insumo del miércoles. La tarea: cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente. El miércoles la casa trabaja: monitor legislativo, bases de datos con Claude y con Codex, un informe de punta a punta, y cada área construye su propia habitación. Muchas gracias.

