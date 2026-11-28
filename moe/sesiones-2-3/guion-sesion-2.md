# MOE · Sesión 2 · Guion · «Hoy se construye»

**Lunes 30 de noviembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv (21 diapositivas; estas mismas notas están como notas del orador)
**Plan completo y preparación:** `PLAN_sesiones_2_y_3.md` · **Insumos ficticios:** `insumos/` · **Casa:** `casa-moe/`

**Cómo leer este guion**
- `[PANTALLA]` y las líneas con › son lo que se ve en la diapositiva, incluidos los prompts que vas a escribir.
- **Lo que dices** es lo que hablas. *(Cursiva entre paréntesis)* es lo que haces.
- Cada diapositiva trae la hora y los minutos; todo suma 120.
- Cada demostración tiene plan B: el resultado ya corrido en `MOE_Trabajo/` de tu equipo.

**Antes de entrar**
- Correo con la etiqueta «MOE-demo» (los cinco correos ficticios) y carpeta «MOE-demo» en OneDrive con los insumos.
- Cowork con conectores activos y `casa-moe` instalada; las nueve skills subidas en claude.ai por si Cowork falla.
- Caso del Municipio A corrido de punta a punta en `MOE_Trabajo/caso-municipio-a/` (tráiler y plan B).
- Los prompts de hoy listos para pegar en el chat de la reunión (están todos en este guion).

---

## ARRANQUE · 9:00 – 9:05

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
> 3 · Claude abierto  
> Lo que yo haga, ustedes lo repiten con los prompts que dejo en el chat.  

**Lo que dices:** Tres reglas para hoy. Uno: todo lo que vamos a usar es ficticio; los correos, el proyecto de ley, la base de datos y el caso son inventados, así que podemos conectar, subir y probar sin miedo. Dos: la frontera de la semana pasada sigue vigente; nada de la MOE en cuentas personales. Tres: tengan Claude abierto. Cada cosa que yo haga, les dejo el prompt en el chat y ustedes la repiten.

### Diapositiva 3 · Seis cosas que vamos a construir · 9:02 (1 min)

`[PANTALLA]`

> Hoy · 2 horas · 9:00 a 11:00  
> Seis cosas que vamos a construir  
> Hora | Qué construimos  
> 9:05 | 1 · Claude conectado al correo y a OneDrive  
> 9:12 | Lanzamos una investigación profunda que trabaja sola  
> 9:15 | 2 · El agente investigador  
> 9:35 | 3 · Del chat a la skill  
> 9:55 | 4 · Redactor, artefacto y auditor  
> 10:20 | 5 · La casa de la MOE en Cowork: GitHub, plugin y flujo completo  
> 10:40 | 6 · Una tarea programada que trabaja cada mañana  
> 10:45 | Recogemos la investigación profunda · Cierre  

**Lo que dices:** Este es el mapa: seis cosas que vamos a construir, una detrás de la otra, y cada una se apoya en la anterior. Al final, todas juntas forman la casa de la MOE.

### Diapositiva 4 · Un caso entró a las 8:00. A las 8:20 estaba así. · 9:03 (2 min)

`[PANTALLA]`

> El tráiler  
> Un caso entró a las 8:00. A las 8:20 estaba así.  
> 01 · Investigación  
> Ficha con fuentes oficiales abiertas y enlazadas.  
> 02 · Borrador  
> Alerta de una página, neutral, cada dato con fuente.  
> 03 · Auditoría  
> Semáforo de cada afirmación antes de publicar.  
> 04 · Entregables  
> Word y ficha visual, marcados BORRADOR.  
> A las 11 van a saber exactamente cómo se hizo, y se lo van a llevar instalado.  
> *Pie:* Caso hipotético: el audio del Municipio A  

**Lo que dices:** *(Abre Cowork y muestra la carpeta MOE_Trabajo/caso-municipio-a ya llena.)* Miren esto. Un caso hipotético entró a las 8 de la mañana: un audio que circula en el Municipio A atribuido a una candidata, que su campaña dice que fue hecho con IA. A las 8:20 la casa lo había investigado con fuentes oficiales, había redactado una alerta neutral, la había auditado afirmación por afirmación y la había dejado en Word, todo en borrador para que una persona revise. A las 11 ustedes van a saber exactamente cómo se hizo. Arrancamos.


---

## 1 · CLAUDE CONECTADO Y LA INVESTIGACIÓN PROFUNDA · 9:05 – 9:15

### Diapositiva 5 · Los pendientes de la semana, en una tabla · 9:05 (7 min)

`[PANTALLA]`

> 1 · Claude conectado · 7 minutos  
> Los pendientes de la semana, en una tabla  
> «Revisa los correos con la etiqueta MOE-demo de esta semana y los documentos de la carpeta MOE-demo de OneDrive. Arma una tabla: pendiente | quién lo pide | plazo | tipo (jurídico, prensa, observación, aliados, legislativo) | riesgo | siguiente paso. Marca en rojo lo que vence antes del miércoles. No respondas ni reenvíes ningún correo.»  
> Ojo 1  
> La IA ve todo lo que usted ve: conecten solo una etiqueta y una carpeta.  
> Ojo 2  
> Con cuenta de trabajo, nunca con la personal.  

**Lo que dices:** *(Muestra en Configuración, Conectores, que el correo y OneDrive están conectados: treinta segundos.)* Ahora escribo este prompt. *(Pégalo y espera.)* Miren: cinco pendientes, con el concepto jurídico y la alerta del audio en rojo porque vencen antes del miércoles, y el correo del aliado marcado como confidencial. Dos cosas de la semana pasada: la IA ve todo lo que yo veo, por eso conecté solo una etiqueta y una carpeta; y esto se hace con una cuenta de trabajo, nunca con la personal. Plan B: si el conector falla, subo los cinco correos ficticios al chat y pido la misma tabla.

### Diapositiva 6 · Lanzamos una investigación profunda y la dejamos trabajando · 9:12 (3 min)

`[PANTALLA]`

> Mientras tanto · 3 minutos  
> Lanzamos una investigación profunda y la dejamos trabajando  
> «Investigación profunda: marco normativo y jurisprudencial colombiano sobre contenidos manipulados o generados con inteligencia artificial en la propaganda electoral, y sobre la responsabilidad de campañas y plataformas. Solo fuentes oficiales (Senado, SUIN-Juriscol, Corte Constitucional, Consejo de Estado, CNE, Registraduría). Entrega una matriz: fuente | qué dice (cita) | enlace | fecha | estado. Incluye vacíos y fuentes que vayan en contra.»  
> La recogemos a las 10:45.  

**Lo que dices:** *(En otra pestaña, activa Investigación y pega el prompt.)* Esto tarda: por eso lo lanzo ahora y lo recogemos al final. Así se trabaja con agentes: uno lanza la tarea y sigue con lo suyo, como cuando uno le deja un encargo a alguien del equipo.


---

## 2 · EL AGENTE INVESTIGADOR · 9:15 – 9:35

### Diapositiva 7 · Un investigador escrito a mano · 9:15 (8 min)

`[PANTALLA]`

> 2 · El agente investigador · 8 minutos  
> Un investigador escrito a mano  
> «Actúa como investigador de la Misión de Observación Electoral. Pregunta: ¿qué normas, decisiones o guías oficiales colombianas regulan la propaganda electoral en redes sociales y los contenidos manipulados? Reglas: busca solo en fuentes oficiales (.gov.co, Senado, SUIN-Juriscol, Corte Constitucional, Consejo de Estado, CNE, Registraduría). Máximo 8 fuentes. Abre cada una y copia una cita textual breve. Si no pudiste abrirla, dilo. Entrega una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia. Cierra con tres conclusiones en condicional y lo que no encontraste. No uses nombres de personas reales.»  
> Las piezas del agente: misión · fuentes · reglas · pasos · salida · control humano  

**Lo que dices:** *(Chat nuevo, con búsqueda web activa. Pega el prompt.)* Escribo el investigador a mano para que vean qué tiene adentro. Mientras corre, que son dos a cuatro minutos, les señalo las piezas del agente de la semana pasada: la misión, las fuentes, las reglas, los pasos, la salida y el control humano. *(Cuando termine, abre dos enlaces de la ficha frente a ellos.)* Si no lo puedo abrir, no lo puedo usar. Plan B: la ficha ya corrida en la carpeta del caso.

### Diapositiva 8 · Cada área, su ficha de investigación · 9:23 (12 min)

`[PANTALLA]`

> Ahora ustedes · 12 minutos  
> Cada área, su ficha de investigación  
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
> *Pie:* Usen el mismo prompt y cambien solo la pregunta · Abran dos enlaces  

**Lo que dices:** Ahora ustedes. Copien el prompt del investigador que les dejé en el chat y cambien solo la pregunta por la de su área. Cuando les salga la ficha, abran dos enlaces y cuéntenme en el chat si de verdad dicen lo que la ficha dice. Tienen diez minutos; en los dos últimos, una o dos áreas me cuentan qué encontraron.


---

## 3 · DEL CHAT A LA SKILL · 9:35 – 9:55

### Diapositiva 9 · Que el método quede guardado · 9:35 (6 min)

`[PANTALLA]`

> 3 · Del chat a la skill · 6 minutos  
> Que el método quede guardado  
> «Convierte lo que acabamos de hacer en una skill llamada investigador-moe: misión, cuándo usarla, fuentes permitidas, pasos, formato de la ficha, reglas de neutralidad y de datos sensibles. Escríbela en español y entrégamela lista para descargar.»  
> Paso 1  
> Claude escribe la skill y la entrega como archivo.  
> Paso 2  
> Configuración › Capacidades › Skills › subir el archivo.  
> Paso 3  
> Chat nuevo: la pedimos sin pegar instrucciones.  

**Lo que dices:** *(En el mismo chat del investigador, pega el prompt.)* Ahora viene lo que cambia todo. Le pido a Claude que convierta lo que acabamos de hacer en una skill: un paso del proceso, escrito, que aplica igual cada vez. Me la entrega como archivo, la descargo, voy a Configuración, Capacidades, Skills, y la subo. Plan B: si la creación en vivo se enreda, subo directamente el archivo moe-investigador del kit.

### Diapositiva 10 · Del prompt a la habilidad · 9:41 (14 min)

`[PANTALLA]`

> 3 · Del chat a la skill · Probémosla  
> Del prompt a la habilidad  
> «Investiga qué dice la normativa colombiana sobre la publicación de encuestas electorales.»  
> Ya no busco el chat donde me quedó bien. El método quedó guardado y cualquier persona del equipo lo usa igual.  
> Ahora ustedes · 8 minutos  
> Suban moe-investigador.zip (del kit) en su Claude y prueben con la pregunta de su área en un chat nuevo.  

**Lo que dices:** *(Chat nuevo. Pega el prompt.)* Miren: no le pegué ninguna instrucción. Claude reconoce la tarea y usa la skill sola: busca en fuentes oficiales, arma la ficha, cierra en condicional. Esto es lo que les decía: ya no busco el chat donde me quedó bien. El método quedó guardado y lo usa cualquier persona del equipo igual. Del prompt a la habilidad. Ahora ustedes: suban el archivo moe-investigador del kit y pruébenlo con la pregunta de su área.


---

## 4 · REDACTOR, ARTEFACTO Y AUDITOR · 9:55 – 10:20

### Diapositiva 11 · De la ficha a la alerta · 9:55 (7 min)

`[PANTALLA]`

> 4 · Redactor y artefacto · 7 minutos  
> De la ficha a la alerta  
> «Con la ficha de investigación y el caso adjunto, redacta una alerta pública de una página para la MOE: título neutro, hechos con fuente, qué dice la normativa y su estado, recomendación en condicional a la autoridad competente. No afirmes si el audio es auténtico o falso. Créala como artefacto.»  
> Adjunto: 06_casos/caso_hipotetico_audio_municipio_A.md  

**Lo que dices:** *(Adjunta el caso hipotético y pega el prompt.)* Ahora el redactor. Con la ficha y el caso, le pido una alerta de una página con la estructura de la MOE: título neutro, hechos con fuente, qué dice la norma y su estado, y una recomendación en condicional. Y una regla de oro: que no diga si el audio es auténtico o falso, porque eso no lo sabemos. Lo pido como artefacto para verlo como documento. Plan B: la alerta ya corrida.

### Diapositiva 12 · auditor · 10:02 (8 min)

`[PANTALLA]`

> 4 · El auditor · 8 minutos · Antes de publicar, el semáforo  
> [VIDEO] Video: un agente revisa un borrador de boletín afirmación por afirmación y le pone semáforo: verificada, para revisar, sin fuente y opinión.  
> «Ahora audita la alerta con el método del Verificador MOE: afirmación por afirmación, tipo, fuente, semáforo, problema y redacción sugerida.» · Luego: «Corrige la alerta con las redacciones sugeridas y entrégamela en Word con la marca BORRADOR.»  
> *Pie:* El Verificador de la sesión 1, ahora como habitación de la casa  

**Lo que dices:** *(Deja correr el video mientras explicas.)* Esto es lo que va a hacer el auditor: el mismo Verificador MOE de la semana pasada. *(Vuelve al chat de la alerta y pega el primer prompt.)* Afirmación por afirmación, con su semáforo. *(Cuando salga, pega el segundo.)* Y ahora que corrija con las redacciones sugeridas y me lo entregue en Word, marcado como borrador. Plan B: el semáforo ya corrido.

### Diapositiva 13 · Uno investiga, otro redacta, otro audita. Entre uno y otro, una persona que autoriza. · 10:10 (10 min)

`[PANTALLA]`

> 4 · Lo que acaba de pasar  
> Uno investiga, otro redacta, otro audita. Entre uno y otro, una persona que autoriza.  
> Ahora ustedes · 10 minutos  
> Con su ficha, pidan la pieza de su área (boletín, concepto breve o respuesta a prensa) y pásenla por el auditor.  

**Lo que dices:** Fíjense en lo que acaba de pasar: tres agentes, tres trabajos distintos. Uno investiga, otro redacta, otro audita. Y entre uno y otro, una persona que lee y autoriza. Ahora ustedes: con la ficha que hicieron, pidan la pieza de su área, un boletín, un concepto breve o una respuesta a prensa, y pásenla por el auditor. Diez minutos.


---

## 5 · LA CASA EN COWORK · 10:20 – 10:40

### Diapositiva 14 · El gato con superpoderes: ahí guardo mi cerebro · 10:20 (3 min)

`[PANTALLA]`

> 5 · La casa de la MOE · 3 minutos  
> El gato con superpoderes: ahí guardo mi cerebro  
> GitHub  
> No guardo expedientes: guardo las reglas y las habilidades. Cada cambio queda registrado: quién, qué y cuándo.  
> La casa casa-moe  
> Un playbook (semáforo, fuentes, neutralidad, control humano) y nueve habitaciones.  
> Habitaciones: puerta del flujo · investigador · investigación profunda · redactor · auditor · entregables · pendientes del día · monitor legislativo · depurador de bases  

**Lo que dices:** *(Muestra el repositorio en GitHub.)* El día que escuché la palabra GitHub dije: ¿y eso qué es, un gato con superpoderes? Pues ahí no guardo expedientes: ahí guardo mi cerebro. Las reglas de la casa y las habilidades. Y cada cambio queda registrado: quién lo hizo y cuándo, como una memoria notarial. Esta es la casa de la MOE: un playbook con las reglas que vimos la semana pasada, y nueve habitaciones.

### Diapositiva 15 · Con Claude Code, sin programar una línea · 10:23 (3 min)

`[PANTALLA]`

> 5 · Cómo se construyó · 3 minutos  
> Con Claude Code, sin programar una línea  
> «Estudia las carpetas de esta capacitación (insumos y reglas de la MOE) y créame un plugin llamado casa-moe con un playbook de reglas (semáforo de datos, fuentes oficiales, neutralidad, control humano y trazabilidad), un archivo de plantillas y una skill por habitación: investigador, investigación profunda, redactor, auditor, entregables, pendientes del día, monitor legislativo, depurador de bases y una puerta que recorra el flujo con autorización en cada paso. Agrega dos agentes: investigador-oficial y auditor-independiente. Muéstrame el plano antes de construir y valida el plugin al terminar.»  
> Ustedes no tienen que instalarlo: la casa ya está lista para usar en Cowork.  

**Lo que dices:** *(Abre Claude Code en la carpeta de la casa.)* ¿Cómo se construyó? Con Claude Code, que es Claude trabajando dentro de mis carpetas. Ya sé que dice code: tranquilos, no se programa ni una línea. Este fue el prompt. Fíjense en la frase «muéstrame el plano antes de construir»: ningún maestro de obra serio pega un ladrillo sin que uno firme el plano. Ustedes no tienen que instalar Claude Code; les mandé una guía opcional para quien quiera. La casa ya está lista para usarla en Cowork.

### Diapositiva 16 · El flujo completo, con autorización en cada paso · 10:26 (14 min)

`[PANTALLA]`

> 5 · La casa en Cowork · 14 minutos  
> El flujo completo, con autorización en cada paso  
> «Corre el flujo de la casa con el caso hipotético del Municipio A.»  
> 1 · Investigar  
> Ficha con fuentes oficiales  
> 2 · Redactar  
> Alerta de una página  
> 3 · Auditar  
> Semáforo y correcciones  
> 4 · Entregar  
> Word y ficha visual  
> La caja blanca: el proceso escrito, las mismas reglas para todos y registro de quién autorizó.  

**Lo que dices:** *(En Cowork, con el plugin instalado y la carpeta de insumos abierta, pega el prompt.)* Ahora la casa entera. La puerta me hace una entrevista corta, luego investiga, redacta, audita y entrega, y en cada paso me pregunta si autorizo. Yo autorizo en voz alta. Esto es la caja blanca de la semana pasada: el proceso escrito, las mismas reglas para todos, cada dato con fuente y un registro de quién autorizó cada paso. Plan B: si se demora, autorizo el primer paso en vivo y les muestro el resto en la carpeta ya corrida.


---

## 6 · LA TAREA PROGRAMADA · 10:40 – 10:45

### Diapositiva 17 · Lo que se hace diez veces, se automatiza · 10:40 (2 min)

`[PANTALLA]`

> 6 · La casa trabajando sola  
> Lo que se hace diez veces, se automatiza  
> [VIDEO] Video: doce reportes de observadores avanzan por cinco estaciones (llega el reporte, se seudonimiza, se clasifica y verifica, control humano, alerta o informe) y la bandeja queda en cero.  
> *Pie:* Ejemplo ficticio · El control humano nunca se quita  

**Lo que dices:** *(Deja correr el video.)* Lo que uno hace dos veces vale la pena diseñarlo, y lo que hace diez veces vale la pena automatizarlo. Imagínense el día de elecciones: llegan los reportes, se seudonimizan, se clasifican y verifican, pasan por el control humano, que nunca se quita, y salen la alerta o el informe. Y lo más sencillo de automatizar es lo del día a día.

### Diapositiva 18 · Mañana a las 7:00, antes del café · 10:42 (3 min)

`[PANTALLA]`

> 6 · Tarea programada · 3 minutos  
> Mañana a las 7:00, antes del café  
> «Todos los días hábiles a las 7:00 a. m., corre moe-pendientes-del-dia sobre la etiqueta MOE-demo del correo y la carpeta MOE-demo de OneDrive, y deja la tabla en MOE_Trabajo/pendientes.»  
> La casa revisa el correo y les deja los pendientes jurídicos del día. Nunca responde ni reenvía nada.  

**Lo que dices:** *(En Cowork, crea la tarea programada con este prompt.)* Mañana a las 7, antes del café, la casa ya revisó el correo y la carpeta y les dejó la tabla de pendientes jurídicos del día. Y fíjense en la regla: nunca responde, reenvía, borra ni mueve nada. Solo prepara. Eso es la era agéntica.


---

## RECOGER Y CERRAR · 10:45 – 11:00

### Diapositiva 19 · ¿Qué hacemos con la investigación profunda? · 10:45 (7 min)

`[PANTALLA]`

> Recogemos · 7 minutos  
> ¿Qué hacemos con la investigación profunda?  
> 1 · Abrirla  
> La matriz que lanzamos a las 9:12.  
> 2 · Abrir dos fuentes  
> ¿Dicen lo que la matriz dice que dicen?  
> 3 · Pasarla por el auditor  
> Antes de usar nada, semáforo.  

**Lo que dices:** *(Abre la pestaña de las 9:12.)* Mientras construíamos todo lo demás, esto trabajó solo. Miren la matriz. Abramos dos fuentes y verifiquemos que digan lo que la matriz dice que dicen. ¿Y qué haríamos con esto antes de usarlo? Pasarlo por el auditor. Siempre.

### Diapositiva 20 · No se van con apuntes. Se van con la casa. · 10:52 (4 min)

`[PANTALLA]`

> Lo que se llevan hoy  
> No se van con apuntes. Se van con la casa.  
> 1  
> El investigador  
> Instalado como skill en su Claude.  
> 2  
> Las nueve habitaciones  
> En el kit, listas para subir.  
> 3  
> Su pieza auditada  
> Boletín, concepto o respuesta, con semáforo.  
> 4  
> Los prompts  
> Todos los de hoy, en el chat y en el kit.  

**Lo que dices:** Recapitulemos. Se llevan el investigador instalado como skill en su Claude, las nueve habitaciones de la casa en el kit, listas para subir, la pieza de su área ya auditada y todos los prompts de hoy.

### Diapositiva 21 · ¿Qué habitación le falta a la casa de la MOE? · 10:56 (4 min)

`[PANTALLA]`

> Cierre  
> ¿Qué habitación le falta a la casa de la MOE?  
> Tarea para el miércoles 2  
> Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.  
> Sesión 3 · Mié 2 dic · 9:00  
> La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué habitación le falta a la casa de la MOE? Lo que escriban es el insumo del miércoles. La tarea: cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente. El miércoles la casa trabaja: monitor legislativo, bases de datos con Claude y con Codex, un informe de punta a punta, y cada área construye su propia habitación. Muchas gracias.

