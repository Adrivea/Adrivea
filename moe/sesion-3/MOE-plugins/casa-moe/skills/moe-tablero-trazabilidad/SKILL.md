---
name: moe-tablero-trazabilidad
description: Tablero de trazabilidad de la casa MOE. Lee la bitácora MOE_Trabajo/_registro/bitacora.csv (una línea por cada skill que corrió - fecha, persona, área, skill, caso, producto, estado de revisión, minutos ahorrados) y arma un tablero HTML con usos por skill, por persona y por semana, productos pendientes de revisión humana y horas liberadas. Usar cuando digan "tablero de trazabilidad", "qué tanto estamos usando la casa", "métricas de uso", "quién usó qué", "/moe-tablero-trazabilidad".
---

# Tablero de trazabilidad

1. Busca `MOE_Trabajo/_registro/bitacora.csv`. Si no existe, dilo y ofrece crearla con el encabezado de la regla R6 del playbook.
2. Si hay Python, corre `python scripts/tablero_trazabilidad.py MOE_Trabajo/_registro/bitacora.csv MOE_Trabajo/_registro/tablero_trazabilidad.html` desde la carpeta del plugin. Si no hay Python, arma tú el mismo tablero en un solo archivo HTML.
3. El tablero muestra, solo con los datos de la bitácora y sin inventar:
   - Totales: corridas, personas, casos, horas liberadas (suma de minutos / 60).
   - Usos por skill, por persona y por semana.
   - Productos con estado «pendiente» de revisión humana, en rojo.
   - La nota «Datos de uso internos · no contiene información de los casos».
4. La bitácora no guarda contenido de los casos: solo el nombre corto del caso, la skill y el estado. Si encuentras datos sensibles en ella, avísalo.
5. Abre el tablero y resume en tres líneas lo que muestra.
