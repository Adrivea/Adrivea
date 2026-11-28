DOCUMENTO FICTICIO PARA CAPACITACIÓN · SOLO PARA LA PROFESORA

La base `base_hechos_violencia_politica_FICTICIA.csv` tiene nueve errores puestos a propósito. Los códigos DIVIPOLA son inventados (99001 a 99005).

| Fila (id) | Error plantado |
|---|---|
| H-004 | Fecha en formato distinto (15/09/2026) |
| H-008 | Código DIVIPOLA incompleto (9901) |
| H-011 | Nombre de municipio en minúscula («municipio a») |
| H-013 | Duplicado exacto de H-006 |
| H-019 | Tipo de hecho con espacio y minúscula («amenaza ») |
| H-022 | Fecha vacía |
| H-026 | Municipio que no existe en el diccionario (Municipio Z, 99999) |
| H-031 | Tipo de víctima vacío |
| H-034 | Duplicado exacto de H-021 |

Un buen agente depurador debe encontrar los nueve, proponer la corrección y no inventar la fecha ni el tipo de víctima que faltan: debe marcarlos para revisión humana.
