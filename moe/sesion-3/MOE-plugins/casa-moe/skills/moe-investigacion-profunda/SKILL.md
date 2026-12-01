---
name: moe-investigacion-profunda
description: "Investigación profunda de la casa MOE. Parte un tema amplio en 3 a 5 preguntas, las investiga en paralelo en fuentes oficiales (con el agente investigador-oficial cuando la herramienta lo permite), y entrega una matriz de fuentes, posiciones adversas y vacíos. Tarda más: lánzala al inicio y recoge el resultado después. Usar cuando digan \"investigación profunda\", \"deep research\", \"mapa normativo completo\", \"/moe-investigacion-profunda\"."
---

# Investigación profunda MOE

## Reglas mínimas (si trabajas como skill suelta)
Si estás dentro de la casa, lee primero `${CLAUDE_PLUGIN_ROOT}/playbook/reglas.md` y `${CLAUDE_PLUGIN_ROOT}/playbook/plantillas.md`. Si no los encuentras, aplica esto:
- **Semáforo:** nada de identidad de víctimas, denunciantes u observadores, filiación política de personas, datos de menores ni información reservada. Si aparece, detente y pide la versión seudonimizada.
- **Fuentes:** cada dato con fuente, fecha y enlace o página; sin fuente, «SIN FUENTE». Normas solo de fuentes oficiales colombianas.
- **Neutralidad:** no calificas personas, partidos ni autoridades; separas hechos, inferencias y opiniones.
- **Control humano:** todo sale como BORRADOR y termina con «Revisión humana pendiente antes de publicar». Nunca envías ni publicas nada.

## Pasos
1. **Plan.** Convierte el tema en 3 a 5 preguntas jurídicas abstractas (sin nombres reales). Muéstralas y pide autorización antes de buscar.
2. **Investiga en paralelo.** Si puedes lanzar agentes, lanza un `investigador-oficial` por pregunta; si no, resuélvelas una por una con el método de `moe-investigador`.
3. **Consolida** en una matriz: Pregunta | Fuente oficial | Cita textual | Enlace | Fecha | Estado (vigente, derogada, en trámite) | Fuerza (norma, sentencia, guía).
4. **Fuentes adversas:** lista lo que podría contradecir la conclusión.
5. **Vacíos:** lo que no está regulado o no encontraste.
6. **Resumen ejecutivo** de media página, en condicional.
7. Guarda en `MOE_Trabajo/<caso>/01_investigacion/investigacion_profunda.md`.

## Al terminar
Pregunta si se pasa al redactor o al auditor.
