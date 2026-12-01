---
name: "moe-entrevista-caso-electoral"
description: "Entrevista guiada, pregunta por pregunta, para entender un incidente electoral (desinformación, audio o video dudoso, compra de votos) y entregar la ficha del caso y la cadena de pasos lista para pegar."
---

# Entrevista de caso electoral (puerta de entrada)

Úsala cuando un analista de observación electoral cuente un incidente (contenido de autenticidad dudosa, presunta compra de votos, desinformación en jornada) y pida entender el caso antes de proponer nada.

## Reglas

- No proponer ni ejecutar nada durante la entrevista. Solo preguntar.
- Una pregunta por turno (con globos de opciones si la herramienta los tiene): 2 a 4 opciones cerradas y la opción de escribir otra respuesta. Cada pregunta se entiende sola: repite el dato del que depende.
- Si la persona dice "no me preguntes más" o "avanza", se detiene la entrevista y se entrega con lo que haya; lo que falte queda marcado como pendiente.
- Nunca afirmar si el contenido es auténtico o falso.

## Orden de las preguntas (de mayor a menor impacto en plazos)

1. Momento del calendario: ¿votación ya realizada, aún no ocurre, escrutinios en curso, elección atípica?
2. Estado del resultado: ¿preconteo estrecho, holgado, reclamaciones en curso, sin dato?
3. Autenticidad: ¿nada verificado, chequeo en curso, peritaje o dictamen, hablaron los aludidos?
4. Si hay peritaje: ¿quién lo hizo (campaña, tercero independiente, autoridad)?
5. Si hay peritaje: ¿qué concluye (manipulado, auténtico, no concluyente)?
6. Observación en terreno: ¿qué registraron los observadores (solo conversación, reproducción, presión al votante, ofrecimientos)?
7. Autoridades: ¿quién se ha pronunciado o actuado (Registraduría, CNE, Fiscalía, Procuraduría, comisión escrutadora)?
8. Documentos: ¿qué hay y en qué formato (enlace, capturas, notas de prensa, reportes, peritaje)?
9. Entregable: ¿para quién, en qué formato y con qué plazo?

Salta las preguntas que el relato inicial ya responde.

## Entregable

Una página HTML (artefacto, o archivo .html en la carpeta de trabajo si la herramienta no publica artefactos) (una sola hoja, con botón "Copiar tabla" que copia en Markdown) con dos tablas:

1. **Resumen del caso**: Elemento | Lo que se sabe | Lo que falta confirmar. Filas mínimas: hecho central, amplificación, momento electoral, autenticidad, posición de cada campaña, observación en terreno, autoridades, documentos disponibles, lo que hay que entregar, riesgos principales.
2. **Cadena de pasos**: Paso | Qué hacer | Insumos | Producto | Plazo | Instrucción lista para pegar. Pasos por defecto:
   1. Preservar evidencia (inventario con fecha, fuente, quién lo obtuvo, SHA-256; no describir ni reproducir el contenido).
   2. Cerrar vacíos de información (preguntas por destinatario).
   3. Leer el peritaje con ojo crítico (método, límites, qué NO permite afirmar, página de cada dato).
   4. Investigar normativa en fuentes oficiales (usar la skill moe-normativa-contenidos-manipulados).
   5. Mapear rutas institucionales.
   6. Matriz de riesgos.
   7. Opciones de pronunciamiento.
   8. Borrador de alerta neutral (usar la skill moe-alerta-neutral).
   9. Revisión independiente.
   10. Entrega a la coordinación.

Añade debajo una nota: las normas mencionadas son puntos de partida hasta verificarlas en fuente oficial.

Cuando la persona pida "ejecuta los pasos", sigue con las otras dos skills y entrega el memorando con moe-alerta-neutral y cierra con moe-borrador-correo-coordinacion.