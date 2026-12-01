# Recetario · Sesión 3 · «La casa se instala»

**Capacitación en IA · Misión de Observación Electoral · Miércoles 2 de diciembre**
Adriana Vergara · IA Legal Studio

Hoy las skills del lunes se vuelven una casa: el playbook (las reglas), los agentes (que encadenan skills) y el plugin `casa-moe`, que todos instalan igual desde la carpeta `MOE-plugins` en OneDrive. Cada receta dice qué abrir, dónde hacer clic y qué copiar; todos los prompts están completos. **Todo se practica con los insumos ficticios** de la sesión 2, dentro de la carpeta `MOE-practica`. El recuadro **Archivos** de cada receta dice exactamente qué carpeta y qué archivo usar. Los nombres de los menús pueden cambiar con las actualizaciones: si no encuentran uno, búsquenlo por su nombre en la configuración.

## De la habitación a la casa

*El mapa de hoy*

| Hora | Bloque | Qué hacemos |
|---|---|---|
| 9:04 | La fórmula | Hablar, entrevista en globos, pasos, ejecución, revisión y skill; luego dos casos en vivo |
| 9:33 | El playbook | Las reglas de su área, escritas para la IA |
| 9:43 | Agentes | Un agente que encadena skills |
| 9:51 | El plugin | Skills + agentes + playbook en una carpeta, en OneDrive |
| 9:57 | Todos igual | Cada uno lo instala en Claude Code y corre el mismo caso |
| 10:14 | Trazabilidad | El tablero: quién usa qué y cuántas horas libera |
| 10:20 | Navegador y volumen | Claude en Chrome, el agente de ChatGPT y Claude Code con Chrome |
| 10:32 | Codex | La misma skill en otro mundo y el prompt que arma una casa entera |
| 10:48 | Hacia dónde vamos | El cerebro organizacional |


## Las habitaciones que construimos el lunes

*Lo que ya tienen · 3 minutos*

- **Construidas en clase** moe-entrevista-caso-electoral · moe-normativa-contenidos-manipulados · moe-alerta-neutral · moe-borrador-correo-coordinacion · moe-radar-investigador
- **Del kit** moe-investigador · moe-investigacion-profunda · moe-redactor · moe-auditor · moe-entregable · moe-pendientes-del-dia · moe-monitor-legislativo · moe-depurador-bases
- **Nuevas hoy** moe-flujo (la puerta) · moe-construir-playbook · moe-tablero-trazabilidad · y cinco agentes que las encadenan

## La fórmula, en seis pasos

*La técnica mejor guardada · 5 minutos*

- **1 · Hablen** Cuenten el caso con el micrófono, como a un colega.
- **2 · Entrevista en globos** Que la IA pregunte, una por una, con opciones para tocar.
- **3 · Diseño de pasos** Que proponga la cadena de pasos (o de prompts) antes de hacer nada.
- **4 · Ejecución** Que corra paso por paso y pida autorización en cada uno.
- **5 · Revisión** Ustedes revisan cada entregable intermedio, no solo el final.
- **6 · Skill** Cuando el resultado sale perfecto: «Convierte este chat en una skill».

## El video de los formularios del Municipio B

*Caso en vivo 1 · El caso (ficticio) · 3 minutos*

> Soy analista de la regional de la MOE. Anoche, durante los escrutinios de una elección atípica en el Municipio B, empezó a circular un video de 25 segundos en el que, supuestamente, un jurado de votación tacha y reescribe cifras en un formulario E-14. El preconteo da una diferencia de 312 votos entre las dos primeras candidaturas. Una de las campañas dice que el video prueba un fraude y ya anunció reclamaciones; la otra dice que el video es de otra elección y que lo editaron con inteligencia artificial. Un perito contratado por una de las campañas dice que el video "no presenta signos de edición", pero no explica su método. Tres observadores de nuestra red estuvieron en esa comisión escrutadora y reportaron tensión, pero no vieron el momento del video.
>
> Mi coordinadora necesita antes de mañana a las 8:00 qué dice la norma sobre reclamaciones y escrutinios, si la MOE se pronuncia y cómo, sin tomar partido. Tengo el video, el informe del perito, las actas de la comisión y los reportes de los observadores.
>

## Cuenten el caso y miren el flujo correr

*Caso en vivo 1 · Claude · Las skills se activan solas · 7 minutos*

**Paso a paso**

1. Chat nuevo en Claude, con las skills del kit activas.
2. Peguen el prompt y cuenten por voz el caso del Municipio B.
3. Miren qué skill anuncia Claude en cada paso: investigador, redactor, auditor, entregable.
4. Revisen cada entregable intermedio antes de autorizar el siguiente.
5. Descarguen el Word final y abran los comentarios al margen.

**Copien en el chat**

```
Te voy a contar por voz un caso de la regional. Necesito tres cosas para mi coordinadora: qué dicen las normas oficiales sobre reclamaciones y escrutinios, un borrador de pronunciamiento neutral de la MOE y la revisión de ese borrador afirmación por afirmación. Entrégame al final un Word marcado BORRADOR con las observaciones de la revisión como comentarios al margen. Muéstrame cada resultado intermedio y espera mi autorización antes de seguir.
```

El prompt no nombra ninguna skill: Claude reconoce las tareas y las activa sola.


## Los entregables intermedios se revisan, no solo el final

*Caso en vivo 1 · Lo que siempre se revisa · 3 minutos*

- **1 · Ficha de investigación** ¿Abrió cada fuente? ¿Es oficial? ¿La norma está vigente? ¿Dice «propone» un proyecto de ley?
- **2 · Borrador** ¿Es neutral? ¿Afirma autenticidad o fraude? ¿Nombra candidaturas o expone observadores?
- **3 · Semáforo** ¿Quedan rojos? ¿Los amarillos tienen razón? ¿Coincide cada afirmación con su fuente?
- **4 · Word con comentarios** Cada comentario al margen dice qué cambiar y por qué. BORRADOR hasta que una persona apruebe.

## Dos habitaciones más, con sus archivos

*Caso en vivo 2 · Claude · Radar y monitor legislativo · 8 minutos*

**Paso a paso**

1. Chat nuevo. Peguen el prompt 1: el radar responde una pregunta con fuentes oficiales.
2. Abran la ficha: artefacto, Excel y Word.
3. Chat nuevo: adjunten los dos archivos del recuadro.
4. Peguen el prompt 2: el monitor compara las dos versiones.

**Archivos**

- ADJUNTEN · insumos_ficticios › 02_proyecto_de_ley › PL-123-2026C_v1_texto_radicado.md y PL-123-2026C_v2_ponencia_primer_debate.md

**Prompt 1 · Radar en modo pregunta**

```
Usa la skill moe-radar-investigador en modo pregunta: ¿qué decisiones oficiales del CNE o de la Registraduría existen sobre el uso de inteligencia artificial en la propaganda electoral? Solo fuentes oficiales abiertas en esta corrida.
```

**Prompt 2 · Monitor legislativo**

```
Usa la skill moe-monitor-legislativo para comparar las dos versiones adjuntas del Proyecto de Ley 123 de 2026 Cámara: cada cambio artículo por artículo, su efecto para la observación electoral y la ficha legislativa.
```


## El playbook dice cómo trabaja la entidad; la skill, cómo se hace una tarea

*El playbook · 4 minutos*

- **Playbook · uno por entidad o por área** Quiénes somos, qué hacemos, cuántos somos, quién hace qué, cómo lo hacemos y las reglas que nunca se rompen. Todas las skills lo leen antes de trabajar; si una instrucción choca con él, gana el playbook.
- **Skill · una por tarea** Cómo se hace una tarea concreta, paso a paso: investigar, redactar, auditar, entregar. Se activa sola cuando reconoce la tarea. Una casa tiene muchas.

## Construyan el playbook de su área

*Receta · Claude · Playbook de su área · 6 minutos*

**Paso a paso**

1. Chat nuevo en Claude.
2. Peguen el prompt de abajo.
3. Respondan la entrevista en globos; usen la tarea que trajeron.
4. Revisen el borrador del playbook y autoricen.
5. Descarguen el archivo: es el playbook de su área.

**Copien en el chat**

```
Ayúdame a construir el playbook de mi área en la MOE. Entrevístame en globos, una pregunta por vez: qué hace la entidad y qué hace mi área, cuántas personas trabajan en ella, qué hago yo y cómo lo hago paso a paso, qué producimos cada semana, quién revisa y autoriza, qué datos nunca pueden entrar y qué errores no se pueden repetir. Con eso escribe las reglas de la casa para mi área y entrégamelas como archivo .md, listo para agregar al plugin casa-moe.
```

La tarea que trajeron hoy se vuelve una regla que la IA cumple siempre.


## Un agente que encadena skills

*Agentes · Claude Code · 8 minutos*

**Paso a paso**

1. Abran Claude de escritorio › Code, carpeta MOE-practica.
2. Miren el agente de abajo: nombre, para qué sirve y qué skills encadena.
3. Peguen el prompt de abajo para crear el de su área.
4. Revisen el plano y autoricen.
5. Pruébenlo: «Pásale el boletín de esta semana al analista-de-comunicaciones».

**Archivos**

- USA · insumos_ficticios › 04_reportes › reportes_observadores_seudonimizados.md

**Así se ve un agente (analista-de-alertas)**

```
name: analista-de-alertasdescription: encadena entrevista, normativa, alerta neutral y auditoría, y devuelve el memorando en BORRADOR.skills: moe-entrevista-caso-electoral · moe-normativa-contenidos-manipulados · moe-alerta-neutral · moe-auditor
```

**Copien en Claude Code**

```
Crea un agente llamado analista-de-comunicaciones que encadene las skills moe-redactor, moe-auditor y moe-entregable: redacta el boletín semanal con los reportes de insumos_ficticios/04_reportes, lo audita con semáforo y lo entrega en Word BORRADOR. Que lea playbook/reglas.md antes de empezar. Muéstrame el plano antes de crearlo.
```


## Una carpeta que contiene la casa entera

*El plugin · 6 minutos*

**Paso a paso**


**Así se pidió en Claude Code**

```
Empaqueta en un plugin llamado casa-moe todas las skills de la carpeta skills_para_subir_a_Claude, las skills que construimos en clase, los agentes y el playbook con las reglas de la MOE. Crea también el marketplace.json para compartirlo desde una carpeta de OneDrive, súbele la versión a 0.2.0 y valídalo. Muéstrame el plano antes de construir.
```

Paso A el lunes: el chat se volvió skill. Paso B hoy: las skills se vuelven casa.


## Instalen la casa desde OneDrive

*Receta · OneDrive + Claude Code · 10 minutos*

**Paso a paso**

1. Copien la carpeta MOE-plugins del Drive de la clase a su OneDrive y espere a que sincronice.
2. Si Claude no la encuentra: clic derecho en la carpeta › Copiar como ruta y péguensela.
3. Abran Claude de escritorio › Code y peguen el prompt, con su ruta.
4. Reinicien y escriban /plugin: casa-moe aparece activo.
5. Para actualizar cuando la casa cambie: /plugin marketplace update moe.

**Archivos**

- CARPETA · Drive de la clase › MOE-plugins (cópienla a su OneDrive)
- A MANO · /plugin marketplace add "RUTA\MOE-plugins" · /plugin install casa-moe@moe

**Copien en Claude Code**

```
Busca en mi OneDrive la carpeta MOE-plugins e instala desde ahí el plugin casa-moe: agrega ese marketplace con /plugin marketplace add usando la ruta completa de la carpeta y luego /plugin install casa-moe@moe. Cuando termine, dime qué skills y qué agentes quedaron instalados.
```

Un estante, una casa, la misma versión para todo el equipo.


## Todos corren el mismo caso, con la misma casa

*Receta · Claude Code · Todos con la misma casa · 7 minutos*

**Paso a paso**

1. En Claude Code, carpeta MOE-practica, peguen el prompt.
2. Autoricen cada paso del agente.
3. Abran MOE_Trabajo › caso-municipio-a: ficha, alerta, semáforo y Word.
4. Comparen con la persona de al lado: ¿mismas reglas, mismo formato?

**Archivos**

- USA · insumos_ficticios › 06_casos › caso_hipotetico_audio_municipio_A.md

**Copien en Claude Code**

```
Pásale al agente analista-de-alertas de la casa MOE el caso que está en insumos_ficticios/06_casos/caso_hipotetico_audio_municipio_A.md. Trabaja en MOE_Trabajo/caso-municipio-a, pídeme autorización en cada paso y, al terminar, agrega la línea a la bitácora.
```

Mismo caso, mismas reglas, mismo formato: eso es una organización, no un grupo de usuarios.


## El tablero: qué se usa, quién lo usa, cuánto libera

*Trazabilidad · Claude Code · 6 minutos*

**Paso a paso**


**Archivos**

- USA · MOE-plugins › casa-moe › ejemplos › bitacora_ejemplo_FICTICIA.csv

**Copien en Claude Code**

```
Usa la skill moe-tablero-trazabilidad con la bitácora de ejemplo que está en la carpeta ejemplos del plugin casa-moe y ábreme el tablero.
```

La bitácora no guarda el contenido de los casos: solo quién, qué skill, cuándo y en qué estado.


## Cuando el trabajo está en una página web

*Navegador · Claude en Chrome y ChatGPT · 6 minutos*

**Paso a paso**

1. Instalen la extensión Claude en Chrome (Chrome Web Store) e inicien sesión.
2. Abran la página con la que van a trabajar y el panel de Claude.
3. Peguen el prompt 1.
4. En ChatGPT, elijan el modo agente y peguen el prompt 2.
5. Miren cómo navega: ustedes autorizan y pueden detenerlo.

**Prompt 1 · Claude en Chrome**

```
En esta pestaña está el calendario electoral publicado por la Registraduría. Extrae todas las fechas y actividades en una tabla con fecha, actividad, responsable y enlace a la página. No inventes fechas: si algo no aparece, escribe NO CONSTA.
```

**Prompt 2 · ChatGPT en modo agente**

```
Entra a la página de proyectos de ley de la Cámara de Representantes, busca los radicados este mes que mencionen «electoral» o «inteligencia artificial» y entrégame una tabla con número, título, estado y enlace. No inicies sesión ni llenes formularios.
```

Si una página pide iniciar sesión, CAPTCHA o datos personales, se detiene y les avisa.


## Cuando son cien páginas, no una

*Volumen · Claude Code + Chrome · 6 minutos*

**Paso a paso**

1. Abran Claude Code con Chrome: escriban /chrome y elijan Activado.
2. Carpeta MOE-practica. Peguen el prompt.
3. Autoricen el plan y déjenlo trabajar.
4. Abran salida › sentencias.xlsx.

**Archivos**

- DEJA · MOE-practica › salida › sentencias.xlsx

**Copien en Claude Code**

```
Con Chrome, entra a la relatoría de la Corte Constitucional y busca las sentencias de 2025 y 2026 que mencionen «propaganda electoral» o «inteligencia artificial». Abre cada una y arma salida/sentencias.xlsx con una fila por sentencia: número, fecha, magistrado ponente, tema y una cita breve copiada del texto. Si una página no abre, márcala y sigue. Al final dime cuántas revisaste y cuántas no abrieron.
```

Pocas páginas: Claude en Chrome. Muchas páginas y un archivo de salida: Claude Code con Chrome.


## Creen una skill en Codex y llévenla a la casa

*Codex · La misma skill en otro mundo · 10 minutos*

**Paso a paso**

1. Abran Codex (app de escritorio o extensión del editor) en la carpeta MOE-practica.
2. Peguen el prompt: Codex usa su creador de skills.
3. Respondan sus preguntas y autoricen.
4. Copien la carpeta de la skill a casa-moe › skills.
5. Súbanle la versión al plugin y escriban /plugin marketplace update moe.

**Archivos**

- USA · insumos_ficticios › 04_reportes y 01_correos · MOE-plugins › casa-moe › playbook › reglas.md

**Copien en Codex**

```
$skill-creator Crea una skill llamada moe-boletin-semanal que lea insumos_ficticios/04_reportes e insumos_ficticios/01_correos y arme el boletín semanal de la MOE de una página: titulares neutrales, hechos con fuente, cifras solo de los archivos, pendientes para la próxima semana y la marca BORRADOR. Sigue las reglas de MOE-plugins/casa-moe/playbook/reglas.md. Guárdala en .agents/skills y pruébala con los insumos.
```

Una skill es un estándar abierto: la que hace Codex la usa Claude, y viceversa.


## Un prompt que construye una casa entera

*El prompt completo · Claude Code · 6 minutos*


## Las organizaciones que perduran no usan IA aislada: construyen un cerebro

*Hacia dónde vamos · 4 minutos*

- **Uso aislado** Cada persona con su chat, sus prompts y su criterio. El retorno se pierde cuando esa persona se va.
- **La casa** Un plugin con reglas, skills y agentes, que todo el equipo instala igual. Lo que hicimos hoy.
- **El cerebro organizacional** Cada línea de trabajo migrada a su casa, conectadas entre sí, versionadas, medidas y gobernadas.

## Un repositorio donde todo queda, en tiempo real

*Así se ve un cerebro vivo · 3 minutos*

- **Repositorio** Cada casa, cada regla y cada skill en un solo lugar, con su historia.
- **Tiempo real** Un cambio en una regla le llega a todo el equipo, con quién lo hizo y por qué.
- **Métricas** Qué se usa, qué no, cuántas horas libera y qué está pendiente de revisión.
- **Gobernanza** Quién autorizó qué y cuándo: la evidencia que pide la ISO 42001.

## ¿Qué línea de trabajo de la MOE migraría primero a su casa?

*Cierre*

- **Se llevan** La casa MOE instalada, el playbook de su área, un agente propio y una skill hecha en Codex.
- **Para seguir** El recetario con todos los prompts y la carpeta MOE-plugins en OneDrive para actualizar la casa.
