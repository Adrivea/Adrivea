# MOE · Sesión 3 · Guion · «La casa se instala»

**Miércoles 2 de diciembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/REU91AJxWcDuu2DLxBFKJN (20 diapositivas; estas mismas notas están como notas del orador)
**La casa:** `MOE-plugins/` (marketplace `moe` con el plugin `casa-moe` 0.2.0: 16 skills, 5 agentes, playbook y tablero de trazabilidad) · **Insumos ficticios:** los mismos de la sesión 2

**Cómo leer este guion**
- `[PANTALLA]` es lo que se ve en la diapositiva: pasos, prompts y el recuadro de archivos.
- Los participantes tienen el mismo paso a paso en `recetario-sesion-3.md`.
- **Lo que dices** es lo que hablas. *(Cursiva entre paréntesis)* es lo que haces.
- Cada diapositiva trae la hora y los minutos; todo suma 120.

**Antes de entrar**
- Copia la carpeta `MOE-plugins` a tu OneDrive y deja la casa instalada en tu Claude Code (`/plugin marketplace add "RUTA\MOE-plugins"` y `/plugin install casa-moe@moe`), para mostrarla desde el principio.
- Comparte la carpeta `MOE-plugins` en el OneDrive o el Drive de la clase, con permiso de lectura para los participantes.
- Claude Code abierto en `MOE-practica`, con Chrome conectado (`/chrome` › Activado) y la extensión Claude en Chrome con sesión iniciada.
- Codex abierto en `MOE-practica`; ChatGPT con el modo agente disponible.
- Plan B: el caso del Municipio A ya corrido por el agente analista-de-alertas en `MOE_Trabajo/caso-municipio-a/` y el tablero de ejemplo abierto (`casa-moe/ejemplos/tablero_trazabilidad_ejemplo.html`).
- Tu repositorio de GitHub abierto para el cierre (solo mostrar, no enseñar).
- Los prompts de hoy listos para pegar en el chat de la reunión.

**Cómo encaja con lo del lunes**
- El lunes cada quien subió skills sueltas a su cuenta. Hoy esas mismas skills (tal como quedaron en tu cuenta) están dentro del plugin, con el playbook y los agentes.
- Las skills creadas en clase con la técnica de la voz (`moe-entrevista-caso-electoral`, `moe-normativa-contenidos-manipulados`, `moe-alerta-neutral`, `moe-borrador-correo-coordinacion`) y `moe-radar-investigador` ya vienen en la casa, adaptadas para que funcionen también en Claude Code (Word en vez de Docs cuando no hay Docs; Gmail u Outlook).

---

## ARRANQUE · 9:00 – 9:04

### Diapositiva 1 · La casa se instala: de las skills sueltas al plugin de todos · 9:00 (1 min)

`[PANTALLA]`

> Capacitación en IA · MOE · Módulo 4 · Sesión 3  
> La casa se instala: de las skills sueltas al plugin de todos  
> Adriana Vergara  
> IA Legal Studio  
> Miércoles 2 de diciembre · 9:00 a 11:00 a. m.  

**Lo que dices:** Buenos días. El lunes construimos habitaciones sueltas: el investigador, el redactor, el auditor, y cada quien subió sus skills. Hoy las juntamos en una casa: un solo plugin, con sus reglas y sus agentes, que todos instalan igual. Y al final les muestro hacia dónde van las organizaciones que de verdad están sacando provecho de esto.

### Diapositiva 2 · De la habitación a la casa · 9:01 (3 min)

`[PANTALLA]`

> El mapa de hoy  
> De la habitación a la casa  
> Hora | Bloque | Qué hacemos  
> 9:04 | Lo que ya tienen | Las skills del lunes, corriendo en dos casos en vivo  
> 9:29 | El playbook | Las reglas de su área, escritas para la IA  
> 9:39 | Agentes | Un agente que encadena skills  
> 9:47 | El plugin | Skills + agentes + playbook en una carpeta, en OneDrive  
> 9:53 | Todos igual | Cada uno lo instala en Claude Code y corre el mismo caso  
> 10:10 | Trazabilidad | El tablero: quién usa qué y cuántas horas libera  
> 10:16 | Navegador y volumen | Claude en Chrome, el agente de ChatGPT y Claude Code con Chrome  
> 10:30 | Codex | La misma skill en otro mundo y el prompt que arma una casa entera  
> 10:48 | Hacia dónde vamos | El cerebro organizacional  

**Lo que dices:** Este es el mapa de hoy. Primero lo que ya tienen: las skills del lunes, corriendo en vivo. Después las tres piezas que convierten skills sueltas en una casa: el playbook, que son las reglas; los agentes, que encadenan skills; y el plugin, que lo empaqueta todo. Lo guardamos en OneDrive y cada uno lo instala igual en Claude Code. Luego la trazabilidad, el navegador para cuando hay que trabajar en páginas web, Codex, y al final hacia dónde van las organizaciones.


---

## LO QUE YA TIENEN · DOS CASOS EN VIVO · 9:04 – 9:29

### Diapositiva 3 · Las habitaciones que construimos el lunes · 9:04 (5 min)

`[PANTALLA]`

> Lo que ya tienen · 5 minutos  
> Las habitaciones que construimos el lunes  
> Construidas en clase  
> moe-entrevista-caso-electoral · moe-normativa-contenidos-manipulados · moe-alerta-neutral · moe-borrador-correo-coordinacion · moe-radar-investigador  
> Del kit  
> moe-investigador · moe-investigacion-profunda · moe-redactor · moe-auditor · moe-entregable · moe-pendientes-del-dia · moe-monitor-legislativo · moe-depurador-bases  
> Nuevas hoy  
> moe-flujo (la puerta) · moe-construir-playbook · moe-tablero-trazabilidad · y cinco agentes que las encadenan  
> Dónde verlas: Configuración › Capacidades › Skills. Cada una se activa sola cuando reconoce la tarea, o se llama por su nombre.  

**Lo que dices:** Antes de construir, miremos lo que ya tienen. Abran Configuración, Capacidades, Skills. Las amarillas las construimos en clase, a partir de la técnica de la voz: la entrevista del caso, la normativa, la alerta neutral, el borrador del correo a la coordinadora y el radar. Las azules son las del kit: investigador, redactor, auditor y compañía. Y las verdes son las nuevas de hoy: la puerta que recorre todo, la que construye playbooks y la del tablero de trazabilidad. Dieciséis habitaciones. El problema: cada una está suelta, en la cuenta de cada quien. Hoy las volvemos una casa.

### Diapositiva 4 · Tres skills, una detrás de otra · 9:09 (7 min)

`[PANTALLA]`

> Caso en vivo 1 · Claude · Skills en cadena · 7 minutos  
> Tres skills, una detrás de otra  
> 1  
> Chat nuevo en Claude, con la cuenta de trabajo.  
> 2  
> Peguen el prompt de la derecha.  
> 3  
> Prendan el micrófono y cuenten el caso de la siguiente diapositiva.  
> 4  
> Respondan las preguntas de la entrevista.  
> 5  
> Autoricen cada skill: normativa y después alerta.  
> Copien en el chat  
> Tengo un caso nuevo. Usa la skill moe-entrevista-caso-electoral para entenderlo; cuando termine la entrevista, aplica moe-normativa-contenidos-manipulados y después moe-alerta-neutral. Antes de cada skill dime qué vas a hacer y pídeme autorización. No afirmes si el contenido es auténtico o falso y no nombres candidaturas.  
> Una entrevista, un mapa normativo y una alerta neutral: tres habitaciones en fila.  
> ARCHIVOS · nada que adjuntar: el caso se cuenta con la voz (siguiente diapositiva).  

**Lo que dices:** Caso en vivo 1. Lo que construimos el lunes, ahora encadenado. Chat nuevo, peguen el prompt: le pide a Claude que use tres skills en orden, entrevista, normativa y alerta, y que pida permiso antes de cada una. Prendan el micrófono y cuéntenle el caso de la siguiente diapositiva. Fíjense en dos cosas: Claude dice qué skill está usando, y se detiene a pedir autorización. Eso es caja blanca: el proceso escrito, no improvisado. *(Hazlo en vivo con el micrófono.)*

### Diapositiva 5 · El video de los formularios del Municipio B · 9:16 (5 min)

`[PANTALLA]`

> Caso en vivo 1 · El caso para contar en voz alta (ficticio) · 5 minutos  
> El video de los formularios del Municipio B  
> Soy analista de la regional de la MOE. Anoche, durante los escrutinios de una elección atípica en el Municipio B, empezó a circular un video de 25 segundos en el que, supuestamente, un jurado de votación tacha y reescribe cifras en un formulario E-14. El preconteo da una diferencia de 312 votos entre las dos primeras candidaturas. Una de las campañas dice que el video prueba un fraude y ya anunció reclamaciones; la otra dice que el video es de otra elección y que lo editaron con inteligencia artificial. Un perito contratado por una de las campañas dice que el video "no presenta signos de edición", pero no explica su método. Tres observadores de nuestra red estuvieron en esa comisión escrutadora y reportaron tensión, pero no vieron el momento del video.  
> Mi coordinadora necesita antes de mañana a las 8:00 qué dice la norma sobre reclamaciones y escrutinios, si la MOE se pronuncia y cómo, sin tomar partido. Tengo el video, el informe del perito, las actas de la comisión y los reportes de los observadores.  

**Lo que dices:** Este es el caso para contarle a Claude, y es más difícil que el del lunes: hay escrutinios en curso, una diferencia estrecha, un peritaje de parte sin método y observadores que no vieron el momento clave. Cuéntenlo con calma, con sus palabras. Fíjense en cómo la entrevista pregunta primero lo que más cambia los plazos: el momento del calendario y el estado del resultado. Y en que la alerta no puede usar el peritaje como si fuera concluyente. Todo es ficticio.

### Diapositiva 6 · Dos habitaciones más, con sus archivos · 9:21 (8 min)

`[PANTALLA]`

> Caso en vivo 2 · Claude · Radar y monitor legislativo · 8 minutos  
> Dos habitaciones más, con sus archivos  
> 1  
> Chat nuevo. Peguen el prompt 1: el radar responde una pregunta con fuentes oficiales.  
> 2  
> Abran la ficha: artefacto, Excel y Word.  
> 3  
> Chat nuevo: adjunten los dos archivos del recuadro.  
> 4  
> Peguen el prompt 2: el monitor compara las dos versiones.  
> ADJUNTEN · insumos_ficticios › 02_proyecto_de_ley › PL-123-2026C_v1_texto_radicado.md y PL-123-2026C_v2_ponencia_primer_debate.md  
> Prompt 1 · Radar en modo pregunta  
> Usa la skill moe-radar-investigador en modo pregunta: ¿qué decisiones oficiales del CNE o de la Registraduría existen sobre el uso de inteligencia artificial en la propaganda electoral? Solo fuentes oficiales abiertas en esta corrida.  
> Prompt 2 · Monitor legislativo  
> Usa la skill moe-monitor-legislativo para comparar las dos versiones adjuntas del Proyecto de Ley 123 de 2026 Cámara: cada cambio artículo por artículo, su efecto para la observación electoral y la ficha legislativa.  

**Lo que dices:** Caso en vivo 2: dos habitaciones más. El radar, que construimos el lunes, en modo pregunta: busca solo en fuentes oficiales y entrega la ficha en tres formatos. Y el monitor legislativo: adjunten las dos versiones del proyecto de ley ficticio y pídanle la comparación. Lo que antes era una tarde de leer dos textos lado a lado, ahora es una tabla en dos minutos, que ustedes revisan.


---

## PLAYBOOK, AGENTES Y PLUGIN · 9:29 – 9:53

### Diapositiva 7 · El reglamento de la casa, escrito para la IA · 9:29 (4 min)

`[PANTALLA]`

> El playbook · 4 minutos  
> El reglamento de la casa, escrito para la IA  
> R1 · Semáforo  
> Qué datos nunca entran, cuáles solo seudonimizados y cuáles son verdes.  
> R2 · Fuentes  
> Solo oficiales, abiertas antes de citarlas; sin fuente, no se usa.  
> R3 · Neutralidad  
> No calificar, no atribuir, no afirmar autenticidad sin verificación.  
> R4 · Control humano  
> Todo en BORRADOR; nada se envía a terceros; solo borradores.  
> R5 · Trazabilidad  
> Carpeta por caso: investigación, borradores, auditoría, entregables.  
> R6 · Bitácora  
> Una línea por cada skill que corre: alimenta el tablero de uso.  

**Lo que dices:** La pieza que más falta hace en las organizaciones: el playbook. Es el reglamento de la casa, escrito para la IA. Todas las skills lo leen antes de trabajar, y si una instrucción choca con una regla, gana la regla. El de la MOE tiene seis: el semáforo de datos de la sesión 1, las fuentes oficiales, la neutralidad, el control humano, la carpeta de cada caso y la bitácora que alimenta el tablero que veremos al final. Sin playbook, cada persona tiene su propia IA. Con playbook, la organización tiene un solo criterio.

### Diapositiva 8 · Construyan el playbook de su área · 9:33 (6 min)

`[PANTALLA]`

> Receta · Claude · Playbook de su área · 6 minutos  
> Construyan el playbook de su área  
> 1  
> Chat nuevo en Claude (la skill moe-construir-playbook ya está subida).  
> 2  
> Peguen el prompt de la derecha.  
> 3  
> Respondan la entrevista con la tarea que trajeron.  
> 4  
> Revisen el borrador del playbook y autoricen.  
> 5  
> Descarguen el archivo: es el playbook de su área.  
> Copien en el chat  
> Usa la skill moe-construir-playbook para construir el playbook del área en la que trabajo; pregúntame primero cuál es. Usa como ejemplo la tarea que repito cada semana, que te voy a contar. Respeta las reglas de la casa MOE y entrégame el playbook como archivo.md listo para agregar al plugin.  
> La tarea que trajeron hoy se vuelve una regla que la IA cumple siempre.  
> SUBAN (si no la tienen) · MOE-plugins › casa-moe › skills › moe-construir-playbook  

**Lo que dices:** Ahora cada área construye el suyo. ¿Se acuerdan de la tarea? Una tarea que repiten cada semana. Esa es la materia prima. Peguen el prompt: la skill les hace siete preguntas, una por una: qué produce el área, qué datos nunca entran, qué fuentes valen, qué palabras están prohibidas, cómo se entrega, quién autoriza y qué errores no se pueden repetir. Esa última es oro: es la memoria del área. Al final les entrega el playbook en un archivo, listo para meterlo en la casa.

### Diapositiva 9 · Un agente que encadena skills · 9:39 (8 min)

`[PANTALLA]`

> Agentes · Claude Code · 8 minutos  
> Un agente que encadena skills  
> 1  
> Abran Claude de escritorio › Code, carpeta MOE-practica.  
> 2  
> Miren el agente de la derecha: nombre, para qué sirve y qué skills encadena.  
> 3  
> Peguen el prompt de abajo para crear el de su área.  
> 4  
> Revisen el plano y autoricen.  
> 5  
> Pruébenlo: «Pásale el boletín de esta semana al analista-de-comunicaciones».  
> USA · insumos_ficticios › 04_reportes › reportes_observadores_seudonimizados.md  
> Así se ve un agente (analista-de-alertas)  
> name: analista-de-alertas description: encadena entrevista, normativa, alerta neutral y auditoría, y devuelve el memorando en BORRADOR. skills: moe-entrevista-caso-electoral · moe-normativa-contenidos-manipulados · moe-alerta-neutral · moe-auditor  
> Copien en Claude Code  
> Crea un agente llamado analista-de-comunicaciones que encadene las skills moe-redactor, moe-auditor y moe-entregable: redacta el boletín semanal con los reportes de insumos_ficticios/04_reportes, lo audita con semáforo y lo entrega en Word BORRADOR. Que lea playbook/reglas.md antes de empezar. Muéstrame el plano antes de crearlo.  

**Lo que dices:** Si la skill es una habitación, el agente es la persona que recorre varias habitaciones en orden. Miren el analista de alertas: tiene un nombre, una descripción que dice cuándo usarlo y una lista de skills. Entrevista, normativa, alerta y auditoría: el mismo recorrido del caso en vivo 1, pero ahora lo hace un solo agente, y en un contexto limpio. Peguen el prompt para crear el de comunicaciones: redacta el boletín, lo audita y lo entrega. Fíjense que yo no escribo código: le pido el plano, lo leo y lo autorizo.

### Diapositiva 10 · Una carpeta que contiene la casa entera · 9:47 (6 min)

`[PANTALLA]`

> El plugin · 6 minutos  
> Una carpeta que contiene la casa entera  
> MOE-plugins/ ← en OneDrive   .claude-plugin/marketplace.json ← el estante   casa-moe/     .claude-plugin/plugin.json ← nombre y versión     skills/ ← 16 habitaciones     agents/ ← 5 agentes     playbook/ ← las reglas     scripts/ ← el tablero  
> Así se pidió en Claude Code  
> Empaqueta en un plugin llamado casa-moe todas las skills de la carpeta skills_para_subir_a_Claude, las skills que construimos en clase, los agentes y el playbook con las reglas de la MOE. Crea también el marketplace.json para compartirlo desde una carpeta de OneDrive, súbele la versión a 0.2.0 y valídalo. Muéstrame el plano antes de construir.  
> Paso A el lunes: el chat se volvió skill. Paso B hoy: las skills se vuelven casa.  

**Lo que dices:** Y aquí está la casa. Un plugin no es nada mágico: es una carpeta. Adentro, las dieciséis skills, los cinco agentes, el playbook y un script. Arriba, un archivo que se llama marketplace, que es el estante desde donde todos instalan. Lo pedí con este prompt en Claude Code: empaqueta todo, crea el estante para OneDrive, sube la versión y valídalo. Ya está listo y está en la carpeta compartida. El lunes vimos el paso A: el chat se vuelve skill. Hoy el paso B: las skills se vuelven casa.


---

## LA MISMA CASA PARA TODOS · ONEDRIVE, CLAUDE CODE Y TRAZABILIDAD · 9:53 – 10:16

### Diapositiva 11 · Instalen la casa desde OneDrive · 9:53 (10 min)

`[PANTALLA]`

> Receta · OneDrive + Claude Code · 10 minutos  
> Instalen la casa desde OneDrive  
> 1  
> Copien la carpeta MOE-plugins del Drive de la clase a su OneDrive y espere a que sincronice.  
> 2  
> Si Claude no la encuentra: clic derecho en la carpeta › Copiar como ruta y péguensela.  
> 3  
> Abran Claude de escritorio › Code y peguen el prompt, con su ruta.  
> 4  
> Reinicien y escriban /plugin : casa-moe aparece activo.  
> 5  
> Para actualizar cuando la casa cambie: /plugin marketplace update moe.  
> Copien en Claude Code  
> Busca en mi OneDrive la carpeta MOE-plugins e instala desde ahí el plugin casa-moe: agrega ese marketplace con /plugin marketplace add usando la ruta completa de la carpeta y luego /plugin install casa-moe@moe. Cuando termine, dime qué skills y qué agentes quedaron instalados.  
> Un estante, una casa, la misma versión para todo el equipo.  
> CARPETA · Drive de la clase › MOE-plugins (cópienla a su OneDrive) A MANO · /plugin marketplace add "RUTA\MOE-plugins" · /plugin install casa-moe@moe  

**Lo que dices:** La receta más importante de hoy. Paso 1: copien la carpeta MOE-plugins a su OneDrive. Esta es la clave: la casa vive en un lugar que el equipo ya usa y que la organización ya gobierna. Paso 2 y 3: en Claude Code peguen el prompt; Claude busca la carpeta en su OneDrive. Si no la encuentra, copian la ruta con clic derecho y se la pegan. Quien prefiera escribir los comandos, están en el recuadro: agregar el estante e instalar. Paso 4: reinicien y miren /plugin. Y paso 5, lo que hace que esto escale: cuando yo actualice la casa en OneDrive, cada uno escribe update y todos quedan con la misma versión. Nadie tiene una versión vieja del auditor en su computador.

### Diapositiva 12 · Todos corren el mismo caso, con la misma casa · 10:03 (7 min)

`[PANTALLA]`

> Receta · Claude Code · Todos con la misma casa · 7 minutos  
> Todos corren el mismo caso, con la misma casa  
> 1  
> En Claude Code, carpeta MOE-practica, peguen el prompt.  
> 2  
> Autoricen cada paso del agente.  
> 3  
> Abran MOE_Trabajo › caso-municipio-a: ficha, alerta, semáforo y Word.  
> 4  
> Comparen con la persona de al lado: ¿mismas reglas, mismo formato?  
> Copien en Claude Code  
> Pásale al agente analista-de-alertas de la casa MOE el caso que está en insumos_ficticios/06_casos/caso_hipotetico_audio_municipio_A.md. Trabaja en MOE_Trabajo/caso-municipio-a, pídeme autorización en cada paso y, al terminar, agrega la línea a la bitácora.  
> Mismo caso, mismas reglas, mismo formato: eso es una organización, no un grupo de usuarios.  
> USA · insumos_ficticios › 06_casos › caso_hipotetico_audio_municipio_A.md  

**Lo que dices:** Ahora la prueba de que es una casa y no un montón de chats. Todos, con el mismo plugin, le pasan el mismo caso al mismo agente. Al final comparen con la persona de al lado. El contenido puede variar, pero las reglas son las mismas: borrador, semáforo, fuentes oficiales, la misma carpeta y la misma estructura. Esa es la diferencia entre una organización que usa IA y un grupo de personas que usan IA.

### Diapositiva 13 · El tablero: qué se usa, quién lo usa, cuánto libera · 10:10 (6 min)

`[PANTALLA]`

> Trazabilidad · Claude Code · 6 minutos  
> El tablero: qué se usa, quién lo usa, cuánto libera  
> Copien en Claude Code  
> Usa la skill moe-tablero-trazabilidad con la bitácora de ejemplo que está en la carpeta ejemplos del plugin casa-moe y ábreme el tablero.  
> USA · MOE-plugins › casa-moe › ejemplos › bitacora_ejemplo_FICTICIA.csv  
> La bitácora no guarda el contenido de los casos: solo quién, qué skill, cuándo y en qué estado.  

**Lo que dices:** ¿Cómo sabe una dirección si esto sirve? Midiendo. Cada skill de la casa, al cerrar, deja una línea en una bitácora: fecha, persona, área, skill, caso, producto, estado de revisión y minutos ahorrados. Ojo: no guarda el contenido del caso. Con esa bitácora, la skill del tablero arma esto: corridas, personas, horas liberadas y, en rojo, lo que está pendiente de revisión humana. Estos datos son ficticios. Pídanselo a Claude Code con la bitácora de ejemplo.


---

## NAVEGADOR, VOLUMEN Y CODEX · 10:16 – 10:48

### Diapositiva 14 · Cuando el trabajo está en una página web · 10:16 (8 min)

`[PANTALLA]`

> Navegador · Claude en Chrome y ChatGPT · 8 minutos  
> Cuando el trabajo está en una página web  
> 1  
> Instalen la extensión Claude en Chrome (Chrome Web Store) e inicien sesión.  
> 2  
> Abran la página con la que van a trabajar y el panel de Claude.  
> 3  
> Peguen el prompt 1.  
> 4  
> En ChatGPT, elijan el modo agente y peguen el prompt 2.  
> 5  
> Miren cómo navega: ustedes autorizan y pueden detenerlo.  
> Prompt 1 · Claude en Chrome  
> En esta pestaña está el calendario electoral publicado por la Registraduría. Extrae todas las fechas y actividades en una tabla con fecha, actividad, responsable y enlace a la página. No inventes fechas: si algo no aparece, escribe NO CONSTA.  
> Prompt 2 · ChatGPT en modo agente  
> Entra a la página de proyectos de ley de la Cámara de Representantes, busca los radicados este mes que mencionen «electoral» o «inteligencia artificial» y entrégame una tabla con número, título, estado y enlace. No inicies sesión ni llenes formularios.  
> Si una página pide iniciar sesión, CAPTCHA o datos personales, se detiene y les avisa.  

**Lo que dices:** Hay trabajo que no está en un archivo sino en una página web: un calendario, un buscador de proyectos de ley, una relatoría. Para eso está el navegador. Claude en Chrome es una extensión: lee la pestaña que tienen abierta y trabaja sobre ella. ChatGPT tiene su modo agente, que navega por su cuenta. Las reglas son las mismas: no inicia sesión, no llena formularios y ustedes lo pueden detener. Úsenlo para cosas puntuales, de una o pocas páginas.

### Diapositiva 15 · Cuando son cien páginas, no una · 10:24 (6 min)

`[PANTALLA]`

> Volumen · Claude Code + Chrome · 6 minutos  
> Cuando son cien páginas, no una  
> 1  
> Abran Claude Code con Chrome: escriban /chrome y elijan Activado.  
> 2  
> Carpeta MOE-practica. Peguen el prompt.  
> 3  
> Autoricen el plan y déjenlo trabajar.  
> 4  
> Abran salida › sentencias.xlsx.  
> DEJA · MOE-practica › salida › sentencias.xlsx  
> Copien en Claude Code  
> Con Chrome, entra a la relatoría de la Corte Constitucional y busca las sentencias de 2025 y 2026 que mencionen «propaganda electoral» o «inteligencia artificial». Abre cada una y arma salida/sentencias.xlsx con una fila por sentencia: número, fecha, magistrado ponente, tema y una cita breve copiada del texto. Si una página no abre, márcala y sigue. Al final dime cuántas revisaste y cuántas no abrieron.  
> Pocas páginas: Claude en Chrome. Muchas páginas y un archivo de salida: Claude Code con Chrome.  

**Lo que dices:** Y cuando no es una página sino cien, abro Claude Code con Chrome. La diferencia: Claude Code trabaja en su carpeta, guarda el resultado en un Excel y puede recorrer muchas páginas sin que yo esté pegando enlaces. La regla para recordar: pocas páginas, la extensión; muchas páginas y un archivo de salida, Claude Code con Chrome. Quien no lo tenga, siga en pantalla.

### Diapositiva 16 · Creen una skill en Codex y llévenla a la casa · 10:30 (10 min)

`[PANTALLA]`

> Codex · La misma skill en otro mundo · 10 minutos  
> Creen una skill en Codex y llévenla a la casa  
> 1  
> Abran Codex (app de escritorio o extensión del editor) en la carpeta MOE-practica.  
> 2  
> Peguen el prompt: Codex usa su creador de skills.  
> 3  
> Respondan sus preguntas y autoricen.  
> 4  
> Copien la carpeta de la skill a casa-moe › skills.  
> 5  
> Súbanle la versión al plugin y escriban /plugin marketplace update moe.  
> USA · insumos_ficticios › 04_reportes y 01_correos · MOE-plugins › casa-moe › playbook › reglas.md  
> Copien en Codex  
> $skill-creator Crea una skill llamada moe-boletin-semanal que lea insumos_ficticios/04_reportes e insumos_ficticios/01_correos y arme el boletín semanal de la MOE de una página: titulares neutrales, hechos con fuente, cifras solo de los archivos, pendientes para la próxima semana y la marca BORRADOR. Sigue las reglas de MOE-plugins/casa-moe/playbook/reglas.md. Guárdala en.agents/skills y pruébala con los insumos.  
> Una skill es un estándar abierto: la que hace Codex la usa Claude, y viceversa.  

**Lo que dices:** Ahora algo de otro nivel. Vamos a Codex, el agente de OpenAI, y repetimos la creación de skills, pero con su propio creador: $skill-creator. Le pedimos el boletín semanal. Codex pregunta, construye la skill y la prueba con los insumos. Y aquí viene lo interesante: las skills son un estándar abierto. Copio esa carpeta a la casa MOE, subo la versión, y todo el equipo la recibe con un update. La herramienta da igual: el método es de ustedes.

### Diapositiva 17 · Un prompt que construye una casa entera · 10:40 (8 min)

`[PANTALLA]`

> El prompt completo · Claude Code · 8 minutos  
> Un prompt que construye una casa entera  
> Vas a construir la casa de IA del área de comunicaciones de la MOE como un plugin de Claude Code llamado casa-comunicaciones. 1) Entrevístame con cinco preguntas, una por una, sobre lo que produce el área cada semana, quién revisa y qué errores no se pueden repetir. 2) Escribe el playbook en playbook/reglas.md con semáforo de datos, fuentes oficiales, neutralidad, control humano y bitácora de uso. 3) Crea cuatro skills: monitoreo de medios, boletín semanal, respuesta a prensa y auditor de semáforo. 4) Crea dos agentes: uno que encadene monitoreo y boletín, y otro que encadene respuesta a prensa y auditor. 5) Crea una puerta que recorra todo pidiendo autorización en cada paso. 6) Crea el marketplace.json para compartirlo desde OneDrive y valida el plugin. 7) Prueba el boletín con insumos_ficticios/04_reportes. Muéstrame el plano completo antes de crear cualquier archivo y no uses datos reales.  
> Lo que hoy hicimos en dos horas, en un solo encargo: entrevista, playbook, skills, agentes, puerta y plugin.  

**Lo que dices:** Y para que vean cómo se ve todo junto: un solo prompt que construye una casa entera para un área. Entrevista, playbook, cuatro skills, dos agentes, la puerta, el estante para OneDrive, la validación y una prueba. Lo pego en Claude Code y miramos el plano que propone. No lo vamos a terminar en clase: lo importante es que vean el orden. Primero las reglas, después las habitaciones, después quién las recorre, y al final el paquete para compartir. *(Pégalo en vivo y muestra el plano.)*


---

## HACIA DÓNDE VAMOS Y CIERRE · 10:48 – 11:00

### Diapositiva 18 · Las organizaciones que perduran no usan IA aislada: construyen un cerebro · 10:48 (4 min)

`[PANTALLA]`

> Hacia dónde vamos · 4 minutos  
> Las organizaciones que perduran no usan IA aislada: construyen un cerebro  
> Uso aislado  
> Cada persona con su chat, sus prompts y su criterio. El retorno se pierde cuando esa persona se va.  
> La casa  
> Un plugin con reglas, skills y agentes, que todo el equipo instala igual. Lo que hicimos hoy.  
> El cerebro organizacional  
> Cada línea de trabajo migrada a su casa, conectadas entre sí, versionadas, medidas y gobernadas.  

**Lo que dices:** Les quiero dejar una idea. Las organizaciones que van a perdurar no son las que usan IA de forma aislada, ni las que miden el retorno persona por persona. Son las que construyen un cerebro organizacional. El primer nivel es el uso aislado: cada quien con su chat, y cuando esa persona se va, el conocimiento se va con ella. El segundo es la casa, lo que hicimos hoy: un plugin con reglas, que todos instalan igual. Y el tercero es el cerebro: cada línea de trabajo de la organización migrada a su propia casa, conectadas entre sí, con versiones, con métricas y con gobierno.

### Diapositiva 19 · Un repositorio donde todo queda, en tiempo real · 10:52 (3 min)

`[PANTALLA]`

> Así se ve un cerebro vivo · 3 minutos  
> Un repositorio donde todo queda, en tiempo real  
> Repositorio  
> Cada casa, cada regla y cada skill en un solo lugar, con su historia.  
> Tiempo real  
> Un cambio en una regla le llega a todo el equipo, con quién lo hizo y por qué.  
> Métricas  
> Qué se usa, qué no, cuántas horas libera y qué está pendiente de revisión.  
> Gobernanza  
> Quién autorizó qué y cuándo: la evidencia que pide la ISO 42001.  
> Esto no se aprende en dos horas: se construye con cada área.  

**Lo que dices:** Así se ve por dentro. *(Muestra tu GitHub en vivo.)* Este es mi cerebro: un repositorio en GitHub, el gato con superpoderes, donde vive cada casa, cada regla y cada skill, con su historia. Cuando alguien cambia una regla, el cambio le llega a todo el equipo y queda registrado quién lo hizo y por qué. Encima, las métricas: qué se usa, qué no y cuántas horas libera. Y la gobernanza: quién autorizó qué, que es justo la evidencia que pide la ISO 42001. Esto no se aprende en dos horas; se construye área por área, con cada equipo. Es lo que hacemos en IA Legal Studio.

### Diapositiva 20 · ¿Qué línea de trabajo de la MOE migraría primero a su casa? · 10:55 (5 min)

`[PANTALLA]`

> Cierre  
> ¿Qué línea de trabajo de la MOE migraría primero a su casa?  
> Se llevan  
> La casa MOE instalada, el playbook de su área, un agente propio y una skill hecha en Codex.  
> Para seguir  
> El recetario con todos los prompts y la carpeta MOE-plugins en OneDrive para actualizar la casa.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué línea de trabajo de la MOE migraría primero a su casa? Se llevan la casa instalada, el playbook de su área, un agente propio y una skill hecha en Codex. Y el recetario con todos los prompts. Muchas gracias por estas tres sesiones.

