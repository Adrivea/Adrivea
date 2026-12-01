---
name: moe-construir-playbook
description: Construye el playbook de un área de la MOE (sus reglas de trabajo para la IA) mediante una entrevista corta y lo deja como playbook/<area>.md listo para que todas las skills lo lean. Usar cuando digan "construyamos el playbook", "las reglas de mi área", "playbook de jurídica", "playbook de comunicaciones", "/moe-construir-playbook".
---

# Construir el playbook de un área

Un playbook es el reglamento de la casa para un área: lo que la IA siempre hace, lo que nunca hace y cómo entrega. Las skills lo leen antes de trabajar.

## Para qué sirve

La skill dice cómo se hace una tarea; el playbook dice cómo trabaja la entidad: quiénes somos, qué hacemos, cuántos somos, quién hace qué, cómo lo hacemos y qué reglas no se rompen. Hay uno por entidad o por área, y todas las skills lo leen.

## Entrevista (en globos, una pregunta por turno, con opciones si la herramienta lo permite)

1. ¿Qué hace la entidad y qué hace su área?
2. ¿Cuántas personas trabajan en el área y qué rol tiene cada una?
3. ¿Qué hace usted y cómo lo hace, paso a paso?
4. ¿Qué producen cada semana (boletines, conceptos, informes, respuestas a prensa, bases)?
5. ¿Quién revisa y autoriza cada producto antes de que salga?
6. ¿Qué datos nunca pueden entrar (semáforo rojo) y cuáles solo seudonimizados (amarillo)? ¿Qué fuentes valen?
7. ¿Qué palabras o afirmaciones están prohibidas por neutralidad?
8. ¿Qué errores ya les han pasado y no se pueden repetir?

## Entregable

`playbook/<area>.md` con esta estructura, en frases cortas y verificables:

- Quiénes somos y qué hacemos · Roles · Cómo trabajamos (paso a paso) · R1 Semáforo de datos · R2 Fuentes · R3 Neutralidad · R4 Formato de entrega · R5 Control humano (quién autoriza) · R6 Trazabilidad (bitácora) · R7 Errores que no se repiten · Plantillas del área.

Muestra el borrador, pide autorización y solo entonces guárdalo. Termina diciendo qué skills deberían leerlo y cómo agregarlo al plugin (una línea en la puerta: «Lee también playbook/<area>.md»).
