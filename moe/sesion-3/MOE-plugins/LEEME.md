# MOE-plugins · la casa MOE para instalar

Esta carpeta es un **marketplace** de Claude Code: un estante con el plugin `casa-moe`. Se guarda en OneDrive (o en Drive) y todo el equipo instala desde aquí **el mismo plugin**, con las mismas reglas.

## Qué trae casa-moe (versión 0.2.0)

- **16 skills:** las que construimos en clase (entrevista del caso, normativa de contenidos manipulados, alerta neutral, borrador a la coordinación, radar e investigador) y las del kit (investigador, investigación profunda, redactor, auditor, entregable, pendientes del día, monitor legislativo, depurador de bases), más la puerta `moe-flujo`, `moe-construir-playbook` y `moe-tablero-trazabilidad`.
- **5 agentes:** analista-de-alertas y analista-de-datos (encadenan skills), revisor-adversarial, auditor-independiente e investigador-oficial.
- **Playbook:** `playbook/reglas.md` (semáforo, fuentes, neutralidad, control humano, trazabilidad, bitácora) y `playbook/plantillas.md`.
- **Script:** `scripts/tablero_trazabilidad.py` y un ejemplo ficticio en `ejemplos/`.

## Instalar (cada persona, una sola vez)

1. Sincronicen la carpeta `MOE-plugins` de OneDrive en su computador y copien su ruta (clic derecho › Copiar como ruta).
2. Abran Claude Code (terminal o Claude de escritorio › Code) y escriban:
   ```
   /plugin marketplace add "RUTA-DE-ONEDRIVE\MOE-plugins"
   /plugin install casa-moe@moe
   ```
   O pídanselo en palabras: «Instala el plugin casa-moe del marketplace que está en RUTA-DE-ONEDRIVE\MOE-plugins».
3. Reinicien Claude Code y escriban `/plugin` para ver que casa-moe está activo.

## Actualizar cuando la casa cambie

Quien administra la casa edita la carpeta en OneDrive y sube el número de versión en `casa-moe/.claude-plugin/plugin.json`. Cada persona escribe:
```
/plugin marketplace update moe
```

## Reglas

Todo sale en BORRADOR, con revisión humana. Solo insumos ficticios o información verde del semáforo. Nunca se envía nada a terceros: solo borradores.
