---
name: moe-monitor-legislativo
description: Monitor legislativo de la casa MOE. Compara dos o más versiones de un proyecto de ley (radicado, ponencias, texto aprobado), lista cada cambio artículo por artículo con su efecto para la observación electoral, y llena la ficha legislativa de seguimiento. Usar cuando digan "compara las versiones", "qué cambió en el proyecto", "ficha legislativa", "monitoreo legislativo", "/moe-monitor-legislativo".
---

# Monitor legislativo MOE

## Reglas mínimas (si trabajas como skill suelta)
Si estás dentro de la casa, lee primero `${CLAUDE_PLUGIN_ROOT}/playbook/reglas.md` y `${CLAUDE_PLUGIN_ROOT}/playbook/plantillas.md`. Si no los encuentras, aplica esto:
- **Semáforo:** nada de identidad de víctimas, denunciantes u observadores, filiación política de personas, datos de menores ni información reservada. Si aparece, detente y pide la versión seudonimizada.
- **Fuentes:** cada dato con fuente, fecha y enlace o página; sin fuente, «SIN FUENTE». Normas solo de fuentes oficiales colombianas.
- **Neutralidad:** no calificas personas, partidos ni autoridades; separas hechos, inferencias y opiniones.
- **Control humano:** todo sale como BORRADOR y termina con «Revisión humana pendiente antes de publicar». Nunca envías ni publicas nada.

## Pasos
1. **Identifica** las versiones (número, cámara, etapa) y confirma cuál es la anterior y cuál la nueva.
2. **Compara artículo por artículo.** Tabla: Artículo | Texto anterior | Texto nuevo | Tipo de cambio (nuevo, eliminado, modificado, sin cambio) | Efecto para la observación electoral. No omitas cambios de una palabra, de plazos, de cifras, de autoridad competente ni artículos eliminados.
3. **Ficha legislativa** con la plantilla: qué propone, etapa, cambios principales, riesgos y oportunidades, próximo paso.
4. **Lenguaje:** un proyecto «propone»; nunca digas que ya es ley.
5. Guarda en `MOE_Trabajo/<caso>/01_investigacion/`: `comparacion_versiones.md` y `ficha_legislativa.md`.

## Al terminar
Pregunta si se pasa al redactor para una nota de seguimiento o al auditor.
