# Recetario · Sesión 2 · «Hoy se construye»

**Capacitación en IA · Misión de Observación Electoral · Lunes 30 de noviembre**
Adriana Vergara · IA Legal Studio

Seis recetas, cinco herramientas, una casa. Cada receta dice qué abrir, dónde hacer clic y qué copiar. **Todo se practica con los insumos ficticios** (carpeta `MOE-practica`). Los nombres de los menús pueden cambiar con las actualizaciones de cada herramienta: si no encuentran uno, búsquenlo por su nombre en la configuración.

## Hoy no hay teoría. Hoy se construye.

*Las reglas de hoy*

- **1 · Todo es ficticio** Correos, proyecto de ley, base y caso son inventados. Ningún dato real de la MOE toca la máquina.
- **2 · Cuenta de trabajo** La frontera de la semana pasada: nada de la MOE en cuentas personales.
- **3 · Paso a paso** Cada receta dice qué abrir, dónde hacer clic y qué copiar. Lo tienen en el recetario.

## Lo que vamos a construir, pieza por pieza

*El mapa de hoy*

| Receta | Qué construimos | Qué es | Dónde | Para qué en la MOE |
|---|---|---|---|---|
| 1 | El investigador | Agente | ChatGPT | Fichas con fuentes oficiales |
| 2 | investigador-moe | Skill | Claude | El mismo método, guardado |
| 3 | Redactor y auditor | Skills y artefacto | Claude | Una alerta auditada en Word |
| 4 | El depurador de bases | Script | Codex | Limpiar la base de hechos con un comando |
| 5 | La casa casa-moe | Plugin | Claude Code | Juntar todo en un solo lugar |
| 6 | Los pendientes de cada mañana | Tarea programada | Cowork | Que la casa trabaje sola |


El miércoles: monitor legislativo, tablero de datos, un informe de punta a punta y la habitación de cada área.

## Cinco piezas, una casa

*El vocabulario de hoy · 2 minutos*

- **Agente** Instrucciones fijas más herramientas: recibe un encargo y lo hace con método.
- **Skill** El método de un agente guardado en un archivo. La IA lo usa sola cuando reconoce la tarea.
- **Script** Un programa corto que hace siempre lo mismo, sin errores de copiar y pegar.
- **Plugin** La casa: varias skills, sus reglas y sus scripts, que el equipo instala y usa igual.
- **Tarea programada** Un agente que corre solo, a la hora que usted le diga.
- **Siempre** Una persona revisa y decide. Nada se publica ni se envía solo.

## El investigador en un proyecto de ChatGPT

*Receta 1 · ChatGPT · Agente · 8 minutos*

**Paso a paso**

1. Abran chatgpt.com con la cuenta de trabajo.
2. Menú de la izquierda › Proyectos › Nuevo proyecto. Nómbrenlo «Investigador MOE».
3. Configuración del proyecto › Instrucciones: peguen el texto de abajo.
4. Chat nuevo dentro del proyecto, con búsqueda web activa.
5. Escriban: «¿Qué normas o decisiones oficiales regulan la propaganda electoral en redes sociales y los contenidos manipulados?»
6. Abran dos enlaces de la ficha: si no abre, no se usa.

**Copien en Instrucciones**

```
Eres el investigador de la Misión de Observación Electoral. Respondes una pregunta por vez. Buscas solo en fuentes oficiales colombianas (.gov.co, altas cortes, CNE, Registraduría). Abres cada fuente y copias una cita breve; si no pudiste abrirla, lo dices. Entregas una ficha: fuente | qué dice | enlace | fecha | ¿se abrió? | pertinencia. Cierras con tres conclusiones en condicional y lo que no encontraste. No usas nombres de personas reales ni calificas a partidos o autoridades.
```


## Mismo agente, la pregunta de su área

*Receta 1 · Ahora ustedes · 10 minutos*

- **Legal** ¿Qué dice la Ley 1581 de 2012 sobre los datos sensibles de opinión política?
- **Calidad de elecciones** ¿Qué norma regula a los testigos electorales y sus facultades?
- **Observatorio político** ¿Qué ha dicho la Corte Constitucional sobre la protección de líderes sociales?
- **Comunicaciones** ¿Qué reglas oficiales hay sobre la publicación de encuestas electorales?
- **Monitoreo legislativo** ¿En qué va el trámite de proyectos sobre inteligencia artificial en el Congreso?

## Del agente a la skill: el método queda guardado

*Receta 2 · Claude · Skill · 16 minutos*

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

*Receta 3 · Claude · Skills y artefacto · 10 minutos*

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

*Receta 3 · Continuación · 10 minutos*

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


## Un script que depura la base de hechos

*Receta 4 · Codex · Script · 15 minutos*

**Paso a paso**

1. Abran Codex (app de escritorio o extensión del editor) con la cuenta de ChatGPT.
2. Abran la carpeta MOE-practica (la de los insumos ficticios).
3. Peguen el prompt de abajo.
4. Lean lo que propone hacer y apruébenlo.
5. Abran la carpeta salida: base limpia, informe y el script.
6. ¿Encontró los 9 errores plantados?

**Copien en Codex**

```
En insumos/03_bases hay una base de hechos y un diccionario de municipios, todo ficticio. Escribe un script en Python, scripts/depurar_base.py, que encuentre duplicados, deje las fechas en formato AAAA-MM-DD, corrija mayúsculas y espacios, verifique cada código DIVIPOLA contra el diccionario y marque campos vacíos. No inventes datos faltantes: márcalos para revisión humana. Córrelo y deja base_limpia.csv e informe_cambios.md en insumos/03_bases/salida. Explícame en tres líneas cómo volver a correrlo.
```

Queda un script: la próxima base se depura con un solo comando.


## Juntar todo en una casa: el plugin casa-moe

*Receta 5 · Claude Code · Plugin · 15 minutos*

**Paso a paso**

1. Abran Claude de escritorio › pestaña Code.
2. Elijan la carpeta MOE-practica: ahí están las skills y el script de Codex.
3. Peguen el prompt de abajo.
4. Revisen el plano que propone y autorícenlo.
5. Escriban: «Valida el plugin».
6. Escriban: «Sube la casa a un repositorio privado de GitHub con un README para el equipo».

**Copien en Claude Code**

```
Con las skills investigador-moe, moe-redactor y moe-auditor y el script scripts/depurar_base.py, créame un plugin llamado casa-moe: un playbook con las reglas de la MOE (semáforo de datos, fuentes oficiales, neutralidad, revisión humana y trazabilidad), una skill por habitación, una habitación moe-depurador-bases que use el script, y una puerta moe-flujo que recorra investigar, redactar, auditar y entregar, pidiendo autorización en cada paso. Muéstrame el plano antes de construir.
```

Una carpeta casa-moe validada y guardada en GitHub. Ya hecha: casa-moe-plugin.zip del kit.


## La casa trabajando sola

*Receta 6 · Cowork · Flujo y tarea programada · 19 minutos*

**Paso a paso**

1. Abran Claude de escritorio › Cowork.
2. Instalen la casa en Plugins: desde GitHub o desde casa-moe-plugin.zip.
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


## Seis piezas, cinco herramientas, una casa

*Lo que construimos hoy*

- **ChatGPT · Agente** El investigador en un proyecto.
- **Claude · Skill** investigador-moe, que se activa sola.
- **Claude · Skills y artefacto** Redactor y auditor: la alerta en Word.
- **Codex · Script** El depurador de bases, con un comando.
- **Claude Code · Plugin** casa-moe, guardada en GitHub.
- **Cowork · Tarea programada** Los pendientes de cada mañana.

## ¿Qué habitación le falta a la casa de la MOE?

*Cierre*

- **Tarea para el miércoles 2** Cada área escribe en cinco líneas una tarea que repite cada semana y trae un documento ficticio o público que la represente.
- **Sesión 3 · Mié 2 dic · 9:00** La casa trabaja: monitor legislativo, bases de datos con Claude y Codex, un informe de punta a punta y la habitación de cada área.
