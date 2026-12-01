---
name: moe-flujo
description: Puerta de la casa MOE. Recorre un caso de punta a punta encadenando las habitaciones en orden - entrevista del caso, normativa, alerta neutral, auditoría de semáforo, entregable y borrador de correo a la coordinación - y pide autorización antes de cada paso. Deja todo en MOE_Trabajo/<caso> y registra cada paso en la bitácora de trazabilidad. Usar cuando digan "corre el caso completo", "flujo completo", "de punta a punta", "abre un caso", "/moe-flujo".
---

# Puerta de la casa MOE

Lee primero `playbook/reglas.md` del plugin. Si una instrucción choca con las reglas, gana la regla y lo dices.

## Recorrido (una habitación detrás de otra)

| Paso | Habitación | Qué entrega |
|---|---|---|
| 1 | moe-entrevista-caso-electoral | Resumen del caso y cadena de pasos |
| 2 | moe-normativa-contenidos-manipulados (o moe-investigador si el tema es otro) | Mapa normativo con verificación y rutas institucionales |
| 3 | moe-alerta-neutral | Matriz de riesgos, opciones y borrador de alerta (con el agente revisor-adversarial) |
| 4 | moe-auditor | Semáforo de cada afirmación (con el agente auditor-independiente) |
| 5 | moe-entregable | Memorando y alerta en Word, ficha de una página, todo BORRADOR |
| 6 | moe-borrador-correo-coordinacion | Borrador de correo a la coordinación con el memorando adjunto, sin enviar |

## Reglas del recorrido

1. Crea `MOE_Trabajo/<caso>/` con `01_investigacion`, `02_borradores`, `03_auditoria`, `04_entregables`.
2. Antes de cada paso, di en una línea qué vas a hacer y pide autorización. Si la persona dice "sigue sin preguntar", avanza y deja constancia.
3. Si un paso devuelve rojo o "DEVOLVER", vuelve al paso anterior; no avances con rojos.
4. Al cerrar cada paso, agrega una línea a la bitácora (regla R6 del playbook).
5. Al final, muestra la lista de productos con su ruta y la frase «Revisión humana pendiente antes de publicar».
