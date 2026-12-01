# MOE · Sesión 3 · Guion · «La casa se instala»

**Miércoles 2 de diciembre · 9:00 a 11:00 (2 horas) · Capacitadora: Adriana Vergara · IA Legal Studio**
**Presentación:** https://claude.ai/artifact/REU91AJxWcDuu2DLxBFKJN (22 diapositivas; estas mismas notas están como notas del orador)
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
> 9:04 | La fórmula | Hablar, entrevista en globos, pasos, ejecución, revisión y skill; luego dos casos en vivo  
> 9:33 | El playbook | Las reglas de su área, escritas para la IA  
> 9:43 | Agentes | Un agente que encadena skills  
> 9:51 | El plugin | Skills + agentes + playbook en una carpeta, en OneDrive  
> 9:57 | Todos igual | Cada uno lo instala en Claude Code y corre el mismo caso  
> 10:14 | Trazabilidad | El tablero: quién usa qué y cuántas horas libera  
> 10:20 | Navegador y volumen | Claude en Chrome, el agente de ChatGPT y Claude Code con Chrome  
> 10:32 | Codex | La misma skill en otro mundo y el prompt que arma una casa entera  
> 10:48 | Hacia dónde vamos | El cerebro organizacional  

**Lo que dices:** Este es el mapa de hoy. Primero la fórmula de la técnica de la voz y las skills del lunes, corriendo solas en dos casos en vivo. Después las tres piezas que convierten skills sueltas en una casa: el playbook, que son las reglas; los agentes, que encadenan skills; y el plugin, que lo empaqueta todo. Lo guardamos en OneDrive y cada uno lo instala igual en Claude Code. Luego la trazabilidad, el navegador para cuando hay que trabajar en páginas web, Codex, y al final hacia dónde van las organizaciones.


---

## LA FÓRMULA Y DOS CASOS EN VIVO · 9:04 – 9:33

### Diapositiva 3 · Las habitaciones que construimos el lunes · 9:04 (3 min)

`[PANTALLA]`

> Lo que ya tienen · 3 minutos  
> Las habitaciones que construimos el lunes  
> Construidas en clase  
> moe-entrevista-caso-electoral · moe-normativa-contenidos-manipulados · moe-alerta-neutral · moe-borrador-correo-coordinacion · moe-radar-investigador  
> Del kit  
> moe-investigador · moe-investigacion-profunda · moe-redactor · moe-auditor · moe-entregable · moe-pendientes-del-dia · moe-monitor-legislativo · moe-depurador-bases  
> Nuevas hoy  
> moe-flujo (la puerta) · moe-construir-playbook · moe-tablero-trazabilidad · y cinco agentes que las encadenan  
> Dónde verlas: Configuración › Capacidades › Skills. Cada una se activa sola cuando reconoce la tarea, o se llama por su nombre.  

**Lo que dices:** Antes de construir, miremos lo que ya tienen. Abran Configuración, Capacidades, Skills. Las amarillas las construimos en clase, a partir de la técnica de la voz: la entrevista del caso, la normativa, la alerta neutral, el borrador del correo a la coordinadora y el radar. Las azules son las del kit: investigador, redactor, auditor y compañía. Y las verdes son las nuevas de hoy: la puerta que recorre todo, la que construye playbooks y la del tablero de trazabilidad. Dieciséis habitaciones. El problema: cada una está suelta, en la cuenta de cada quien. Hoy las volvemos una casa.

### Diapositiva 4 · La fórmula, en seis pasos · 9:07 (5 min)

`[PANTALLA]`

> La técnica mejor guardada · 5 minutos  
> La fórmula, en seis pasos  
> 1 · Hablen  
> Cuenten el caso con el micrófono, como a un colega.  
> 2 · Entrevista en globos  
> Que la IA pregunte, una por una, con opciones para tocar.  
> 3 · Diseño de pasos  
> Que proponga la cadena de pasos (o de prompts) antes de hacer nada.  
> 4 · Ejecución  
> Que corra paso por paso y pida autorización en cada uno.  
> 5 · Revisión  
> Ustedes revisan cada entregable intermedio, no solo el final.  
> 6 · Skill  
> Cuando el resultado sale perfecto: «Convierte este chat en una skill».  
> Sin skills: «Te voy a contar un caso por voz. Primero entrevístame en globos, una pregunta por vez. Después diseña la cadena de pasos para resolverlo y muéstramela. Cuando la apruebe, ejecútala paso a paso y muéstrame cada entregable antes de seguir».  
> Con skills: solo cuenten el caso. El flujo corre solo.  

**Lo que dices:** Antes de los casos, les dejo la fórmula, la que mejor me ha funcionado. Cuando todavía no tienen skills: uno, hablen; cuenten el caso con el micrófono. Dos, pídanle que los entreviste en globos, una pregunta por vez, con opciones para tocar. Tres, que diseñe la cadena de pasos, o de prompts, antes de hacer nada. Cuatro, que la ejecute paso por paso, pidiendo autorización. Cinco, ustedes revisan cada entregable intermedio, no solo el final. Y seis: cuando el resultado salga perfecto, le dicen «convierte este chat en una skill». Ese es el prompt del recuadro. Y cuando ya tienen las skills, como ustedes desde el lunes, ya no hay que hacer nada de eso: cuentan el caso y el flujo corre solo. Eso es lo que vamos a ver ahora.

### Diapositiva 5 · El video de los formularios del Municipio B · 9:12 (3 min)

`[PANTALLA]`

> Caso en vivo 1 · El caso (ficticio) · 3 minutos  
> El video de los formularios del Municipio B  
> Soy analista de la regional de la MOE. Anoche, durante los escrutinios de una elección atípica en el Municipio B, empezó a circular un video de 25 segundos en el que, supuestamente, un jurado de votación tacha y reescribe cifras en un formulario E-14. El preconteo da una diferencia de 312 votos entre las dos primeras candidaturas. Una de las campañas dice que el video prueba un fraude y ya anunció reclamaciones; la otra dice que el video es de otra elección y que lo editaron con inteligencia artificial. Un perito contratado por una de las campañas dice que el video "no presenta signos de edición", pero no explica su método. Tres observadores de nuestra red estuvieron en esa comisión escrutadora y reportaron tensión, pero no vieron el momento del video.  
> Mi coordinadora necesita antes de mañana a las 8:00 qué dice la norma sobre reclamaciones y escrutinios, si la MOE se pronuncia y cómo, sin tomar partido. Tengo el video, el informe del perito, las actas de la comisión y los reportes de los observadores.  

**Lo que dices:** Este es el caso nuevo, y es más difícil que el del lunes: escrutinios en curso, una diferencia estrecha, un peritaje de parte sin método y observadores que no vieron el momento clave. Se los voy a contar a Claude por voz, tal cual, y ustedes lo pueden contar con sus palabras. Todo es ficticio.

### Diapositiva 6 · Cuenten el caso y miren el flujo correr · 9:15 (7 min)

`[PANTALLA]`

> Caso en vivo 1 · Claude · Las skills se activan solas · 7 minutos  
> Cuenten el caso y miren el flujo correr  
> 1  
> Chat nuevo en Claude, con las skills del kit activas.  
> 2  
> Peguen el prompt y cuenten por voz el caso del Municipio B.  
> 3  
> Miren qué skill anuncia Claude en cada paso: investigador, redactor, auditor, entregable.  
> 4  
> Revisen cada entregable intermedio antes de autorizar el siguiente.  
> 5  
> Descarguen el Word final y abran los comentarios al margen.  
> Copien en el chat  
> Te voy a contar por voz un caso de la regional. Necesito tres cosas para mi coordinadora: qué dicen las normas oficiales sobre reclamaciones y escrutinios, un borrador de pronunciamiento neutral de la MOE y la revisión de ese borrador afirmación por afirmación. Entrégame al final un Word marcado BORRADOR con las observaciones de la revisión como comentarios al margen. Muéstrame cada resultado intermedio y espera mi autorización antes de seguir.  
> El prompt no nombra ninguna skill: Claude reconoce las tareas y las activa sola.  

**Lo que dices:** Ahora sí, el caso nuevo. Fíjense en el prompt: no dice «usa tal skill». Dice lo que necesito: las normas, el borrador y la revisión, y un Word con comentarios al margen. Como ya tienen instaladas las skills del kit, Claude reconoce cada tarea y activa sola la que corresponde: el investigador para las normas, el redactor para el borrador, el auditor para el semáforo y el entregable para el Word. Les cuento el caso por voz y miramos el flujo correr. *(Hazlo en vivo con el micrófono; señala en pantalla cada vez que Claude anuncia una skill.)*

### Diapositiva 7 · Los entregables intermedios se revisan, no solo el final · 9:22 (3 min)

`[PANTALLA]`

> Caso en vivo 1 · Lo que siempre se revisa · 3 minutos  
> Los entregables intermedios se revisan, no solo el final  
> 1 · Ficha de investigación  
> ¿Abrió cada fuente? ¿Es oficial? ¿La norma está vigente? ¿Dice «propone» un proyecto de ley?  
> 2 · Borrador  
> ¿Es neutral? ¿Afirma autenticidad o fraude? ¿Nombra candidaturas o expone observadores?  
> 3 · Semáforo  
> ¿Quedan rojos? ¿Los amarillos tienen razón? ¿Coincide cada afirmación con su fuente?  
> 4 · Word con comentarios  
> Cada comentario al margen dice qué cambiar y por qué. BORRADOR hasta que una persona apruebe.  

**Lo que dices:** Esto es lo que hay que revisar siempre, en cada paso, no solo al final. La ficha: que cada fuente se haya abierto, sea oficial y esté vigente. El borrador: que sea neutral, que no afirme fraude ni autenticidad y que no exponga a nadie. El semáforo: que no queden rojos y que los amarillos tengan razón. Y el Word: los comentarios al margen les dicen qué cambiar y por qué, como lo haría un revisor de la oficina. Nada sale sin que una persona lo apruebe. *(Abre el Word en vivo y muestra los comentarios al margen.)*

### Diapositiva 8 · Dos habitaciones más, con sus archivos · 9:25 (8 min)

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

## PLAYBOOK, AGENTES Y PLUGIN · 9:33 – 9:57

### Diapositiva 9 · El playbook dice cómo trabaja la entidad; la skill, cómo se hace una tarea · 9:33 (4 min)

`[PANTALLA]`

> El playbook · 4 minutos  
> El playbook dice cómo trabaja la entidad; la skill, cómo se hace una tarea  
> Playbook · uno por entidad o por área  
> Quiénes somos, qué hacemos, cuántos somos, quién hace qué, cómo lo hacemos y las reglas que nunca se rompen. Todas las skills lo leen antes de trabajar; si una instrucción choca con él, gana el playbook.  
> Skill · una por tarea  
> Cómo se hace una tarea concreta, paso a paso: investigar, redactar, auditar, entregar. Se activa sola cuando reconoce la tarea. Una casa tiene muchas.  
> Las reglas de la casa MOE: R1 Semáforo de datos · R2 Fuentes oficiales · R3 Neutralidad · R4 Control humano · R5 Carpeta por caso · R6 Bitácora de uso  

**Lo que dices:** ¿Para qué sirve el playbook? Es la diferencia entre una persona que sabe hacer una tarea y una organización que sabe cómo trabaja. La skill dice cómo se hace una tarea: investigar, redactar, auditar. El playbook dice cómo trabaja la entidad: quiénes somos, qué hacemos, cuántos somos, quién hace qué, cómo lo hacemos y qué reglas no se rompen nunca. Hay un playbook por entidad o por área, y muchas skills. Todas las skills lo leen antes de trabajar, y si una instrucción choca con una regla, gana la regla. El de la MOE tiene seis: semáforo, fuentes oficiales, neutralidad, control humano, carpeta por caso y bitácora. Sin playbook, cada persona tiene su propia IA. Con playbook, la organización tiene un solo criterio.

### Diapositiva 10 · Construyan el playbook de su área · 9:37 (6 min)

`[PANTALLA]`

> Receta · Claude · Playbook de su área · 6 minutos  
> Construyan el playbook de su área  
> 1  
> Chat nuevo en Claude.  
> 2  
> Peguen el prompt de la derecha.  
> 3  
> Respondan la entrevista en globos; usen la tarea que trajeron.  
> 4  
> Revisen el borrador del playbook y autoricen.  
> 5  
> Descarguen el archivo: es el playbook de su área.  
> Copien en el chat  
> Ayúdame a construir el playbook de mi área en la MOE. Entrevístame en globos, una pregunta por vez: qué hace la entidad y qué hace mi área, cuántas personas trabajan en ella, qué hago yo y cómo lo hago paso a paso, qué producimos cada semana, quién revisa y autoriza, qué datos nunca pueden entrar y qué errores no se pueden repetir. Con eso escribe las reglas de la casa para mi área y entrégamelas como archivo.md, listo para agregar al plugin casa-moe.  
> La tarea que trajeron hoy se vuelve una regla que la IA cumple siempre.  

**Lo que dices:** Ahora cada área construye el suyo. El prompt le pide a Claude que los entreviste en globos, como en la fórmula: qué hace la entidad y qué hace su área, cuántos trabajan, qué hacen ustedes y cómo lo hacen, qué producen cada semana, quién revisa y autoriza, qué datos nunca entran y qué errores no se pueden repetir. Esa última es oro: es la memoria del área. Usen la tarea que trajeron. Al final les entrega el playbook en un archivo, listo para meterlo en la casa. Quien tenga instalada la casa verá que se activa sola la skill moe-construir-playbook.

### Diapositiva 11 · Un agente que encadena skills · 9:43 (8 min)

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

### Diapositiva 12 · Una carpeta que contiene la casa entera · 9:51 (6 min)

`[PANTALLA]`

> El plugin · 6 minutos  
> Una carpeta que contiene la casa entera  
> MOE-plugins/ ← en OneDrive   .claude-plugin/marketplace.json ← el estante   casa-moe/     .claude-plugin/plugin.json ← nombre y versión     skills/ ← 16 habitaciones     agents/ ← 5 agentes     playbook/ ← las reglas     scripts/ ← el tablero  
> Así se pidió en Claude Code  
> Empaqueta en un plugin llamado casa-moe todas las skills de la carpeta skills_para_subir_a_Claude, las skills que construimos en clase, los agentes y el playbook con las reglas de la MOE. Crea también el marketplace.json para compartirlo desde una carpeta de OneDrive, súbele la versión a 0.2.0 y valídalo. Muéstrame el plano antes de construir.  
> Paso A el lunes: el chat se volvió skill. Paso B hoy: las skills se vuelven casa.  

**Lo que dices:** Y aquí está la casa. Un plugin no es nada mágico: es una carpeta. Adentro, las dieciséis skills, los cinco agentes, el playbook y un script. Arriba, un archivo que se llama marketplace, que es el estante desde donde todos instalan. Lo pedí con este prompt en Claude Code: empaqueta todo, crea el estante para OneDrive, sube la versión y valídalo. Ya está listo y está en la carpeta compartida. El lunes vimos el paso A: el chat se vuelve skill. Hoy el paso B: las skills se vuelven casa.


---

## LA MISMA CASA PARA TODOS · ONEDRIVE, CLAUDE CODE Y TRAZABILIDAD · 9:57 – 10:20

### Diapositiva 13 · Instalen la casa desde OneDrive · 9:57 (10 min)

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

### Diapositiva 14 · Todos corren el mismo caso, con la misma casa · 10:07 (7 min)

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

### Diapositiva 15 · El tablero: qué se usa, quién lo usa, cuánto libera · 10:14 (6 min)

`[PANTALLA]`

> Trazabilidad · Claude Code · 6 minutos  
> El tablero: qué se usa, quién lo usa, cuánto libera  
> Copien en Claude Code  
> Usa la skill moe-tablero-trazabilidad con la bitácora de ejemplo que está en la carpeta ejemplos del plugin casa-moe y ábreme el tablero.  
> USA · MOE-plugins › casa-moe › ejemplos › bitacora_ejemplo_FICTICIA.csv  
> La bitácora no guarda el contenido de los casos: solo quién, qué skill, cuándo y en qué estado.  

**Lo que dices:** ¿Cómo sabe una dirección si esto sirve? Midiendo. Cada skill de la casa, al cerrar, deja una línea en una bitácora: fecha, persona, área, skill, caso, producto, estado de revisión y minutos ahorrados. Ojo: no guarda el contenido del caso. Con esa bitácora, la skill del tablero arma esto: corridas, personas, horas liberadas y, en rojo, lo que está pendiente de revisión humana. Estos datos son ficticios. Pídanselo a Claude Code con la bitácora de ejemplo.


---

## NAVEGADOR, VOLUMEN Y CODEX · 10:20 – 10:48

### Diapositiva 16 · Cuando el trabajo está en una página web · 10:20 (6 min)

`[PANTALLA]`

> Navegador · Claude en Chrome y ChatGPT · 6 minutos  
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

### Diapositiva 17 · Cuando son cien páginas, no una · 10:26 (6 min)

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

### Diapositiva 18 · Creen una skill en Codex y llévenla a la casa · 10:32 (10 min)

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

### Diapositiva 19 · Un prompt que construye una casa entera · 10:42 (6 min)

`[PANTALLA]`

> El prompt completo · Claude Code · 6 minutos  
> Un prompt que construye una casa entera  
> Vas a construir la casa de IA del área de comunicaciones de la MOE como un plugin de Claude Code llamado casa-comunicaciones. 1) Entrevístame con cinco preguntas, una por una, sobre lo que produce el área cada semana, quién revisa y qué errores no se pueden repetir. 2) Escribe el playbook en playbook/reglas.md con semáforo de datos, fuentes oficiales, neutralidad, control humano y bitácora de uso. 3) Crea cuatro skills: monitoreo de medios, boletín semanal, respuesta a prensa y auditor de semáforo. 4) Crea dos agentes: uno que encadene monitoreo y boletín, y otro que encadene respuesta a prensa y auditor. 5) Crea una puerta que recorra todo pidiendo autorización en cada paso. 6) Crea el marketplace.json para compartirlo desde OneDrive y valida el plugin. 7) Prueba el boletín con insumos_ficticios/04_reportes. Muéstrame el plano completo antes de crear cualquier archivo y no uses datos reales.  
> Lo que hoy hicimos en dos horas, en un solo encargo: entrevista, playbook, skills, agentes, puerta y plugin.  

**Lo que dices:** Y para que vean cómo se ve todo junto: un solo prompt que construye una casa entera para un área. Entrevista, playbook, cuatro skills, dos agentes, la puerta, el estante para OneDrive, la validación y una prueba. Lo pego en Claude Code y miramos el plano que propone. No lo vamos a terminar en clase: lo importante es que vean el orden. Primero las reglas, después las habitaciones, después quién las recorre, y al final el paquete para compartir. *(Pégalo en vivo y muestra el plano.)*


---

## HACIA DÓNDE VAMOS Y CIERRE · 10:48 – 11:00

### Diapositiva 20 · Las organizaciones que perduran no usan IA aislada: construyen un cerebro · 10:48 (4 min)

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

### Diapositiva 21 · Un repositorio donde todo queda, en tiempo real · 10:52 (3 min)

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

### Diapositiva 22 · ¿Qué línea de trabajo de la MOE migraría primero a su casa? · 10:55 (5 min)

`[PANTALLA]`

> Cierre  
> ¿Qué línea de trabajo de la MOE migraría primero a su casa?  
> Se llevan  
> La casa MOE instalada, el playbook de su área, un agente propio y una skill hecha en Codex.  
> Para seguir  
> El recetario con todos los prompts y la carpeta MOE-plugins en OneDrive para actualizar la casa.  
> *Pie:* Adriana Vergara · IA Legal Studio  

**Lo que dices:** Última pregunta para el chat: ¿qué línea de trabajo de la MOE migraría primero a su casa? Se llevan la casa instalada, el playbook de su área, un agente propio y una skill hecha en Codex. Y el recetario con todos los prompts. Muchas gracias por estas tres sesiones.

