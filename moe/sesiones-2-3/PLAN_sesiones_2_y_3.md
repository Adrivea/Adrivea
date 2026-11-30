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

## 4. Sesión 2 · Lunes 30 · «Hoy se construye» (por recetas)

Diez recetas: la primera es la técnica de la voz (contarle el caso a Claude con el micrófono). Cada una dice qué abrir, dónde hacer clic y qué copiar, y termina convertida en una pieza de la casa. Primero el mundo Claude (chat, Cowork y Claude Code), después Codex y ChatGPT, y NotebookLM si da el tiempo. El detalle está en `guion-sesion-2.md` (para ti) y `recetario-sesion-2.md` (para los participantes), los dos sacados de la presentación https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv.

| Hora | Receta | Mundo | Qué se construye |
|---|---|---|---|
| 9:00 | Arranque | — | Reglas, mapa de lo que vamos a construir y las cinco piezas |
| 9:06 | 1 | Claude | El investigador como agente, en un proyecto con instrucciones |
| 9:20 | 2 | Claude | investigador-moe: del agente a la skill |
| 9:32 | 3 | Claude | Redactor y auditor: la alerta como artefacto, auditada y en Word |
| 9:50 | 4 | Cowork | La casa del kit corriendo el flujo y la tarea programada de cada mañana |
| 10:05 | 5 | Claude Code | Un script que depura la base de hechos |
| 10:15 | 6 | Claude Code | Su propia casa como plugin, guardada en GitHub |
| 10:30 | 7 | Codex | Un tablero de la base de hechos |
| 10:40 | 8 | ChatGPT | El mismo investigador, para comparar los dos mundos |
| 10:50 | 9 | NotebookLM | El cuaderno cerrado, si da el tiempo (si no, de tarea) |
| 10:52 | Cierre | — | Lo que construimos y la tarea para el miércoles |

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
| `recetario-sesion-2.md` | El paso a paso de las seis recetas para los participantes |
| `guion-sesion-2.md` | Guion de la sesión 2, alineado con su presentación: https://claude.ai/artifact/NqoAvTsHTZak7JpQ51u4Gv |
| `correo-previo-participantes.md` | El correo que se envía antes de la sesión 2 |
| `guia-claude-code-opcional.md` | Guía de Claude Code para quien quiera instalarlo |
| `insumos/` | Documentos ficticios (correos, proyecto de ley, base, reportes, informe, caso) |
| `casa-moe/` | El plugin con sus nueve habitaciones, dos agentes y el playbook |
| `entregables/` | Los .zip para enviar: insumos, plugin y cada skill |
