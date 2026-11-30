---
name: moe-pendientes-del-dia
description: Pendientes del día de la casa MOE. Lee los correos y documentos recientes de las carpetas que el usuario indique (correo y OneDrive o Drive conectados, o la carpeta de insumos) y arma una tabla de pendientes jurídicos y de observación con plazo, responsable sugerido y riesgo, deja borradores de respuesta sin enviarlos y, si se pide, manda una alerta solo a la propia persona. Pensada para correr como tarea programada cada mañana. Usar cuando digan "qué tengo pendiente", "revisa mi correo", "pendientes del día", "agenda jurídica", "/moe-pendientes-del-dia".
---

# Pendientes del día MOE

## Reglas mínimas (si trabajas como skill suelta)
Si estás dentro de la casa, lee primero `${CLAUDE_PLUGIN_ROOT}/playbook/reglas.md` y `${CLAUDE_PLUGIN_ROOT}/playbook/plantillas.md`. Si no los encuentras, aplica esto:
- **Semáforo:** nada de identidad de víctimas, denunciantes u observadores, filiación política de personas, datos de menores ni información reservada. Si aparece, detente y pide la versión seudonimizada.
- **Fuentes:** cada dato con fuente, fecha y enlace o página; sin fuente, «SIN FUENTE». Normas solo de fuentes oficiales colombianas.
- **Neutralidad:** no calificas personas, partidos ni autoridades; separas hechos, inferencias y opiniones.
- **Control humano:** todo sale como BORRADOR y termina con «Revisión humana pendiente antes de publicar». Nunca envías ni publicas nada.

## Pasos
1. **Fuentes.** Usa solo lo que el usuario autorizó: la etiqueta o carpeta de correo indicada, la carpeta de OneDrive o Drive indicada, o `insumos/01_correos` en la capacitación. No abras otras carpetas.
2. **Lee** los mensajes y documentos de las últimas 24 horas (o el periodo que te digan).
3. **Tabla:** Pendiente | Quién lo pide | Plazo | Tipo (jurídico, prensa, observación, aliados, legislativo) | Riesgo (alto, medio, bajo) | Siguiente paso sugerido | Habitación de la casa que puede ayudar.
4. **Alertas:** marca en rojo lo que vence hoy o mañana y cualquier documento que diga «confidencial» o contenga datos sensibles (no lo resumas en detalle).
5. **Borradores:** para cada pendiente que venza hoy o mañana, deja un borrador de respuesta neutral en la carpeta Borradores del correo, **sin enviarlo**. Nunca respondas, reenvíes, borres ni muevas correos o archivos.
5b. **Alerta:** si la persona lo pidió, al terminar envíale **solo a ella** un correo con el asunto «ALERTA MOE · Pendientes del día» y un resumen de tres líneas. A nadie más.
6. Guarda en `MOE_Trabajo/pendientes/AAAA-MM-DD.md`.
