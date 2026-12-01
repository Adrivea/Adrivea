---
name: moe-entregable
description: "Entregables de la casa MOE. Toma el borrador auditado y lo convierte en el formato final: Word con la marca BORRADOR y las observaciones del auditor como comentarios al margen, ficha de una página como artefacto visual, o presentación ejecutiva de 5 diapositivas, sin cambiar el contenido aprobado. Usar cuando digan \"prepara los entregables\", \"pásalo a Word\", \"hazlo artefacto\", \"presentación\", \"/moe-entregable\"."
---

# Entregables MOE

## Reglas mínimas (si trabajas como skill suelta)
Si estás dentro de la casa, lee primero `${CLAUDE_PLUGIN_ROOT}/playbook/reglas.md` y `${CLAUDE_PLUGIN_ROOT}/playbook/plantillas.md`. Si no los encuentras, aplica esto:
- **Semáforo:** nada de identidad de víctimas, denunciantes u observadores, filiación política de personas, datos de menores ni información reservada. Si aparece, detente y pide la versión seudonimizada.
- **Fuentes:** cada dato con fuente, fecha y enlace o página; sin fuente, «SIN FUENTE». Normas solo de fuentes oficiales colombianas.
- **Neutralidad:** no calificas personas, partidos ni autoridades; separas hechos, inferencias y opiniones.
- **Control humano:** todo sale como BORRADOR y termina con «Revisión humana pendiente antes de publicar». Nunca envías ni publicas nada.

## Pasos
1. **Verifica** que exista una auditoría del texto (`03_auditoria/semaforo.md`) y que no queden rojos. Si quedan, avisa y pregunta si se corrigen primero.
2. **Pregunta el formato** (puede ser más de uno): Word · ficha de una página como artefacto · presentación ejecutiva de 5 diapositivas.
3. **No cambies el contenido aprobado.** Solo forma: títulos, orden visual, tabla de fuentes al final.
4. Todo lleva en el encabezado «BORRADOR · Revisión humana pendiente antes de publicar» y al final la tabla de fuentes.
5. **Word con comentarios al margen.** Cuando haya semáforo, inserta cada observación amarilla o roja como comentario de Word anclado a la frase que comenta: qué dice, por qué es un riesgo y qué redacción se propone. El texto del documento no cambia; los comentarios guían la revisión humana.
6. Guarda en `MOE_Trabajo/<caso>/04_entregables/` y muestra la lista de archivos.

## Al terminar
Recuerda que nada se envía ni se publica desde aquí: la persona responsable revisa y decide.
