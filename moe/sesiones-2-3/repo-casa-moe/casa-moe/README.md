# Casa MOE · plugin de práctica

Plugin para Claude (Cowork y Claude Code) construido para la capacitación en IA de la MOE. **Funciona con los insumos ficticios de la capacitación; no está pensado para datos reales sin la revisión de gobierno de la MOE.**

## Habitaciones

| Habitación | Para qué | Cómo se pide |
|---|---|---|
| `moe-flujo` | Puerta: recorre el caso de punta a punta, con autorización en cada paso | «Corre el flujo de la casa con el caso del Municipio A» |
| `moe-investigador` | Investigación rápida en fuentes oficiales, con ficha | «Investiga qué dice la normativa sobre…» |
| `moe-investigacion-profunda` | Varias preguntas en paralelo y matriz de fuentes | «Investigación profunda sobre…» |
| `moe-redactor` | Alerta, boletín, concepto breve o capítulo con las plantillas | «Redacta la alerta» |
| `moe-auditor` | Semáforo de cada afirmación (el Verificador MOE de la sesión 1) | «Audita este borrador» |
| `moe-entregable` | Word, ficha como artefacto o presentación, marcados BORRADOR | «Prepara los entregables» |
| `moe-pendientes-del-dia` | Lee correo y carpetas y arma la tabla de pendientes jurídicos | «¿Qué tengo pendiente hoy?» o tarea programada |
| `moe-monitor-legislativo` | Compara versiones de un proyecto de ley y llena la ficha | «Compara las versiones del PL 123» |
| `moe-depurador-bases` | Encuentra duplicados, fechas y códigos malos en una base | «Depura la base de hechos» |

Las reglas comunes están en `playbook/reglas.md` (semáforo, fuentes, neutralidad, control humano, trazabilidad) y los formatos en `playbook/plantillas.md`.

## Instalar
- **Cowork o Claude Code:** agregar el marketplace del repositorio de GitHub donde vive la casa e instalar `casa-moe`.
- **Claude en el navegador o la app:** cada habitación se puede subir sola como skill (los archivos `.zip` de la carpeta `entregables/skills`).

## Instalar desde GitHub (Claude Code)

```
/plugin marketplace add adrivea/adrivea
/plugin install casa-moe@casas-ia-legal-studio
```

Para compartirla con la MOE conviene moverla a un repositorio propio (por ejemplo `casa-moe`), porque este repositorio es privado y contiene otros proyectos.
