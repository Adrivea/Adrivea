---
name: "moe-borrador-correo-coordinacion"
description: "Al cerrar el ciclo de alerta neutral, deja en Borradores del correo conectado (Gmail u Outlook) el correo a la coordinadora con el memorando final adjunto. Nunca envía el correo."
---

# Borrador de correo a la coordinación con el memorando final

Úsala siempre como último paso del ciclo de un caso electoral (entrevista → normativa → alerta neutral), cuando el memorando final ya está listo (en Docs o en Word). También cuando la usuaria pida "deja el correo a mi coordinadora".

## Regla absoluta

- NUNCA enviar el correo. Solo crear un borrador con la herramienta de borradores del conector de correo (Gmail u Outlook).
- No usar `send_message`, `forward` ni `reply`, aunque la usuaria lo pida dentro de este flujo. Si lo pide, recordarle que esta skill solo deja borradores y que el envío lo hace ella desde Gmail.

## Pasos

1. **Destinataria.** Usar el correo de la coordinadora que la usuaria haya dado. Si no lo tienes, pregúntalo una vez. No adivinar ni construir direcciones. Si la usuaria no responde, crear el borrador sin destinatario y avisarle.
2. **Exportar el memorando.** Con `export` del conector de Docs (o el Word ya generado), exportar la pestaña del memorando a Word (.docx) por defecto, o a PDF si la usuaria lo prefiere. Guardar el archivo en la carpeta de trabajo con el nombre `Memorando_<caso>_<AAAA-MM-DD>.docx`.
3. **Adjuntar.** En `create_draft`, pasar el adjunto como referencia de archivo (`sha256:<hash>:<ruta absoluta>`), con su `filename` y su `mimeType` (`application/vnd.openxmlformats-officedocument.wordprocessingml.document` o `application/pdf`). Calcular el hash con `sha256sum`.
4. **Redactar el borrador** en texto plano, sin Markdown, con `includeSignature: true`:
   - Asunto: `Memorando final – <caso> – <fecha>`
   - Cuerpo:

     > Hola, [nombre de la coordinadora]:
     >
     > Te comparto el memorando final sobre <caso>, que va adjunto. Incluye la conclusión y la decisión propuesta, el mapa normativo, las rutas institucionales, la matriz de riesgos, las opciones de pronunciamiento y el borrador de alerta.
     >
     > Antes de publicar cualquier alerta quedan estos pendientes: <lista corta de la sección "Revisión y pendientes">.
     >
     > Quedo atenta a tu decisión.

   - Si el adjunto no se pudo crear, poner en el cuerpo el enlace al memorando en Docs y avisarle a la usuaria.
   - El correo no reproduce ni describe el contenido investigado, no nombra candidaturas y no afirma autenticidad ni falsedad. Aplican las mismas reglas de neutralidad de moe-alerta-neutral.
5. **Confirmar** a la usuaria en una línea: el borrador está en Borradores, a quién va, el nombre del adjunto y que no se envió. Incluir el `viewUrl` que devuelve la herramienta.

## Si el correo no está conectado

Decirlo en una línea, sugerir el conector de correo y entregar el asunto y el cuerpo listos para pegar, junto con el memorando exportado.