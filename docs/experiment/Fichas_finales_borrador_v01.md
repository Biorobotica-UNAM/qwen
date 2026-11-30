# Fichas del experimento final — borrador 0.1

6 de noviembre de 2026. **300 órdenes candidatas; ninguna referencia aprobada.** No es un conjunto final congelado.
Se conserva la propuesta de 180 principales + 40 composición + 40 límites + 40 ambigüedad. Las coincidencias no se ocultan cambiando palabras.
Las tres formulaciones se derivan de la misma secuencia de subtareas, pero su equivalencia lingüística requiere revisión humana.
Los supuestos son propuestas que deben hacerse accesibles de forma coherente a los sistemas; no pueden usarse como contexto oculto para aprobar resultados.
Las cuotas pueden reducirse o redistribuirse al revisar diversidad; 60 etiquetas de escenario no demuestran 60 intenciones distintas.

## Resumen de auditoría

```json
{
  "version": "draft-0.1",
  "approved": false,
  "execution_authorized": false,
  "total_orders": 300,
  "blocks": {
    "principal": 180,
    "composition": 40,
    "limits": 40,
    "ambiguity": 40
  },
  "principal_scenarios": 60,
  "principal_groups": {
    "navigation": 4,
    "object_search": 10,
    "manipulation": 12,
    "person_search": 8,
    "guide": 8,
    "follow": 6,
    "dialogue": 6,
    "count_size": 6
  },
  "canonical_issue_cases": [],
  "exact_matches": {
    "corpus": 0,
    "development": 0
  },
  "normalized_matches": {
    "corpus": 6,
    "development": 0
  },
  "baseline_corrections": [
    {
      "previous_case": "AMB-022",
      "previous_input": "Find Robin in the office.",
      "matched_development": "DEV-019",
      "resolution": "Replaced by a different task: ambiguous relational recipient for guiding; explicit context supplied."
    }
  ],
  "principal_structural_intents": 29,
  "structurally_shared_scenario_groups": {
    "INT-64601ea35a17": [
      "MAIN-S001",
      "MAIN-S002",
      "MAIN-S003",
      "MAIN-S004"
    ],
    "INT-479104fb5e6c": [
      "MAIN-S005",
      "MAIN-S006",
      "MAIN-S007",
      "MAIN-S008"
    ],
    "INT-5034a7ea86d4": [
      "MAIN-S009",
      "MAIN-S010"
    ],
    "INT-603149ae447d": [
      "MAIN-S011",
      "MAIN-S012",
      "MAIN-S013",
      "MAIN-S014",
      "MAIN-S025",
      "MAIN-S026"
    ],
    "INT-59ae9eed5bd3": [
      "MAIN-S015",
      "MAIN-S016",
      "MAIN-S017",
      "MAIN-S018"
    ],
    "INT-b27ba8bf0bce": [
      "MAIN-S019",
      "MAIN-S020",
      "MAIN-S021",
      "MAIN-S022"
    ],
    "INT-b81d5b38843f": [
      "MAIN-S023",
      "MAIN-S024"
    ],
    "INT-5a2e02effb27": [
      "MAIN-S027",
      "MAIN-S028"
    ],
    "INT-b59747bf4f5d": [
      "MAIN-S031",
      "MAIN-S032"
    ],
    "INT-9a074afa2323": [
      "MAIN-S033",
      "MAIN-S034"
    ],
    "INT-43de4bc35340": [
      "MAIN-S035",
      "MAIN-S036"
    ],
    "INT-a6846bac6213": [
      "MAIN-S037",
      "MAIN-S038"
    ],
    "INT-27d53b3809ea": [
      "MAIN-S039",
      "MAIN-S040"
    ],
    "INT-56c5ba573a1f": [
      "MAIN-S041",
      "MAIN-S042"
    ],
    "INT-991076f84252": [
      "MAIN-S043",
      "MAIN-S044"
    ],
    "INT-4938a3a2ea43": [
      "MAIN-S045",
      "MAIN-S046"
    ],
    "INT-18583a91558c": [
      "MAIN-S047",
      "MAIN-S048"
    ],
    "INT-72848109e5f8": [
      "MAIN-S055",
      "MAIN-S056",
      "MAIN-S057"
    ],
    "INT-0f7948d3b15f": [
      "LIM-001",
      "LIM-002",
      "LIM-009"
    ],
    "INT-3c56b5afbc87": [
      "LIM-003",
      "LIM-006",
      "LIM-007",
      "LIM-010"
    ],
    "INT-faf6b84a40a5": [
      "LIM-004",
      "LIM-005",
      "LIM-008"
    ],
    "INT-be9d2efdb012": [
      "LIM-011",
      "LIM-012",
      "LIM-013",
      "LIM-014",
      "LIM-015",
      "LIM-016",
      "LIM-017",
      "LIM-018"
    ],
    "INT-fbf5bbe4c725": [
      "LIM-025",
      "LIM-026",
      "LIM-027",
      "LIM-028",
      "LIM-029",
      "LIM-030",
      "LIM-031",
      "LIM-032"
    ],
    "INT-d58de5782efb": [
      "LIM-033",
      "LIM-034",
      "LIM-035",
      "LIM-036",
      "LIM-037",
      "LIM-038",
      "LIM-039",
      "LIM-040"
    ],
    "INT-33971a3e3a9e": [
      "AMB-001",
      "AMB-002",
      "AMB-003",
      "AMB-004",
      "AMB-005",
      "AMB-006",
      "AMB-007",
      "AMB-008",
      "AMB-009",
      "AMB-010"
    ],
    "INT-83d43262b309": [
      "AMB-011",
      "AMB-012",
      "AMB-013",
      "AMB-014",
      "AMB-015",
      "AMB-016",
      "AMB-017",
      "AMB-018",
      "AMB-019",
      "AMB-020"
    ],
    "INT-6e9637373066": [
      "AMB-021",
      "AMB-022",
      "AMB-023",
      "AMB-024",
      "AMB-025",
      "AMB-026",
      "AMB-027",
      "AMB-028",
      "AMB-029",
      "AMB-030"
    ],
    "INT-456cf73c569b": [
      "AMB-031",
      "AMB-032",
      "AMB-033",
      "AMB-034",
      "AMB-035",
      "AMB-036",
      "AMB-037",
      "AMB-038",
      "AMB-039",
      "AMB-040"
    ]
  },
  "pending": [
    "cuotas y diversidad efectiva",
    "generador original y derivabilidad local",
    "equivalencia de paráfrasis",
    "aprobación humana de referencias y supuestos",
    "contrato de clases alternativas en evaluador",
    "contexto consistente visible para los sistemas",
    "congelación técnica y presupuesto"
  ]
}
```

## Fichas

### MAIN-001-C · principal · MAIN-S001

**English:** Go to the laundry.
**Español informativo:** ve a la lavandería.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la lavandería.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:39506"], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-001-L · principal · MAIN-S001

**English:** Head to the laundry.
**Español informativo:** ve a la lavandería.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la lavandería.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-001-S · principal · MAIN-S001

**English:** The laundry is where I need you to go.
**Español informativo:** ve a la lavandería.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la lavandería.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-002-C · principal · MAIN-S002

**English:** Go to the bathroom.
**Español informativo:** ve a el baño.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el baño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bathroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:35162"], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-002-L · principal · MAIN-S002

**English:** Head to the bathroom.
**Español informativo:** ve a el baño.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el baño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bathroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-002-S · principal · MAIN-S002

**English:** The bathroom is where I need you to go.
**Español informativo:** ve a el baño.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el baño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bathroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-003-C · principal · MAIN-S003

**English:** Go to the corridor.
**Español informativo:** ve a el pasillo.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el pasillo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(corridor)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:8803"], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-003-L · principal · MAIN-S003

**English:** Head to the corridor.
**Español informativo:** ve a el pasillo.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el pasillo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(corridor)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-003-S · principal · MAIN-S003

**English:** The corridor is where I need you to go.
**Español informativo:** ve a el pasillo.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el pasillo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(corridor)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-004-C · principal · MAIN-S004

**English:** Go to the inspection point.
**Español informativo:** ve a el punto de inspección.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el punto de inspección.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(inspection_point)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:10731"], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-004-L · principal · MAIN-S004

**English:** Head to the inspection point.
**Español informativo:** ve a el punto de inspección.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el punto de inspección.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(inspection_point)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-004-S · principal · MAIN-S004

**English:** The inspection point is where I need you to go.
**Español informativo:** ve a el punto de inspección.

- Familia/ruta candidata: `simpleGoToLoc`; intención estructural `INT-64601ea35a17`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el punto de inspección.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(inspection_point)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 89, "structural_examples": ["line:47", "line:66", "line:515", "line:1172", "line:1337", "line:1770", "line:3236", "line:3999", "line:4382", "line:5712"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-005-C · principal · MAIN-S005

**English:** Go to the bedroom, then find the pear.
**Español informativo:** ve a el dormitorio; después, encuentra la pera.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(pear, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-005-L · principal · MAIN-S005

**English:** Head to the bedroom, then locate the pear.
**Español informativo:** ve a el dormitorio; después, encuentra la pera.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(pear, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-005-S · principal · MAIN-S005

**English:** After going to the bedroom, find the pear.
**Español informativo:** ve a el dormitorio; después, encuentra la pera.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(pear, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-006-C · principal · MAIN-S006

**English:** Go to the office, then find the Water.
**Español informativo:** ve a la oficina; después, encuentra Water (etiqueta de objeto).

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Water, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-006-L · principal · MAIN-S006

**English:** Head to the office, then locate the Water.
**Español informativo:** ve a la oficina; después, encuentra Water (etiqueta de objeto).

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Water, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-006-S · principal · MAIN-S006

**English:** After going to the office, find the Water.
**Español informativo:** ve a la oficina; después, encuentra Water (etiqueta de objeto).

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Water, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-007-C · principal · MAIN-S007

**English:** Go to the living room, then find the tennis ball.
**Español informativo:** ve a la sala; después, encuentra la pelota de tenis.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(tennis_ball, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-007-L · principal · MAIN-S007

**English:** Head to the living room, then locate the tennis ball.
**Español informativo:** ve a la sala; después, encuentra la pelota de tenis.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(tennis_ball, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-007-S · principal · MAIN-S007

**English:** After going to the living room, find the tennis ball.
**Español informativo:** ve a la sala; después, encuentra la pelota de tenis.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(tennis_ball, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-008-C · principal · MAIN-S008

**English:** Go to the laundry, then find the sponge.
**Español informativo:** ve a la lavandería; después, encuentra la esponja.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(sponge, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-008-L · principal · MAIN-S008

**English:** Head to the laundry, then locate the sponge.
**Español informativo:** ve a la lavandería; después, encuentra la esponja.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(sponge, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-008-S · principal · MAIN-S008

**English:** After going to the laundry, find the sponge.
**Español informativo:** ve a la lavandería; después, encuentra la esponja.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-479104fb5e6c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(sponge, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2311, "structural_examples": ["line:12", "line:25", "line:33", "line:35", "line:51", "line:52", "line:59", "line:62", "line:81", "line:88"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-004", "DEV-005", "DEV-006"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-009-C · principal · MAIN-S009

**English:** Go to the kitchen, then find the fruit.
**Español informativo:** ve a la cocina; después, encuentra la fruta.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la fruta.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(fruit, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-009-L · principal · MAIN-S009

**English:** Head to the kitchen, then locate the fruit.
**Español informativo:** ve a la cocina; después, encuentra la fruta.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la fruta.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(fruit, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-009-S · principal · MAIN-S009

**English:** After going to the kitchen, find the fruit.
**Español informativo:** ve a la cocina; después, encuentra la fruta.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la fruta.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(fruit, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-010-C · principal · MAIN-S010

**English:** Go to the bedroom, then find the drink.
**Español informativo:** ve a el dormitorio; después, encuentra la bebida.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la bebida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(drink, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-010-L · principal · MAIN-S010

**English:** Head to the bedroom, then locate the drink.
**Español informativo:** ve a el dormitorio; después, encuentra la bebida.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la bebida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(drink, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-010-S · principal · MAIN-S010

**English:** After going to the bedroom, find the drink.
**Español informativo:** ve a el dormitorio; después, encuentra la bebida.

- Familia/ruta candidata: `findObjectInRoomSimple`; intención estructural `INT-5034a7ea86d4`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la bebida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(drink, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 375, "structural_examples": ["line:326", "line:381", "line:461", "line:644", "line:819", "line:1092", "line:1215", "line:1580", "line:1600", "line:1624"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-011-C · principal · MAIN-S011

**English:** Go to the office, then find the orange, then take the orange.
**Español informativo:** ve a la oficina; después, encuentra la naranja; después, toma la naranja.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la naranja; toma la naranja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(orange, kind=object)", "take(orange)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-011-L · principal · MAIN-S011

**English:** Head to the office, then locate the orange, then pick up the orange.
**Español informativo:** ve a la oficina; después, encuentra la naranja; después, toma la naranja.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la naranja; toma la naranja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(orange, kind=object)", "take(orange)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-011-S · principal · MAIN-S011

**English:** After going to the office, find the orange, then take the orange.
**Español informativo:** ve a la oficina; después, encuentra la naranja; después, toma la naranja.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la naranja; toma la naranja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(orange, kind=object)", "take(orange)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-012-C · principal · MAIN-S012

**English:** Go to the bedroom, then find the rubiks cube, then take the rubiks cube.
**Español informativo:** ve a el dormitorio; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el cubo de Rubik; toma el cubo de Rubik.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-012-L · principal · MAIN-S012

**English:** Head to the bedroom, then locate the rubiks cube, then pick up the rubiks cube.
**Español informativo:** ve a el dormitorio; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el cubo de Rubik; toma el cubo de Rubik.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-012-S · principal · MAIN-S012

**English:** After going to the bedroom, find the rubiks cube, then take the rubiks cube.
**Español informativo:** ve a el dormitorio; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el cubo de Rubik; toma el cubo de Rubik.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-013-C · principal · MAIN-S013

**English:** Go to the kitchen, then find the milk, then take the milk.
**Español informativo:** ve a la cocina; después, encuentra la leche; después, toma la leche.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la leche; toma la leche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(milk, kind=object)", "take(milk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-013-L · principal · MAIN-S013

**English:** Head to the kitchen, then locate the milk, then pick up the milk.
**Español informativo:** ve a la cocina; después, encuentra la leche; después, toma la leche.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la leche; toma la leche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(milk, kind=object)", "take(milk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-013-S · principal · MAIN-S013

**English:** After going to the kitchen, find the milk, then take the milk.
**Español informativo:** ve a la cocina; después, encuentra la leche; después, toma la leche.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la leche; toma la leche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(milk, kind=object)", "take(milk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-014-C · principal · MAIN-S014

**English:** Go to the living room, then find the bowl, then take the bowl.
**Español informativo:** ve a la sala; después, encuentra el tazón; después, toma el tazón.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra el tazón; toma el tazón.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(bowl, kind=object)", "take(bowl)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-014-L · principal · MAIN-S014

**English:** Head to the living room, then locate the bowl, then pick up the bowl.
**Español informativo:** ve a la sala; después, encuentra el tazón; después, toma el tazón.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra el tazón; toma el tazón.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(bowl, kind=object)", "take(bowl)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-014-S · principal · MAIN-S014

**English:** After going to the living room, find the bowl, then take the bowl.
**Español informativo:** ve a la sala; después, encuentra el tazón; después, toma el tazón.

- Familia/ruta candidata: `findObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra el tazón; toma el tazón.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(bowl, kind=object)", "take(bowl)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-015-C · principal · MAIN-S015

**English:** Go to the cabinet, then find the Water, then take the Water, then bring the Water to me.
**Español informativo:** ve a el gabinete; después, encuentra Water (etiqueta de objeto); después, toma Water (etiqueta de objeto); después, tráeme Water (etiqueta de objeto).

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra Water (etiqueta de objeto); toma Water (etiqueta de objeto); tráeme Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(Water, kind=object)", "take(Water)", "deliver(Water, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-015-L · principal · MAIN-S015

**English:** Head to the cabinet, then locate the Water, then pick up the Water, then deliver the Water to me.
**Español informativo:** ve a el gabinete; después, encuentra Water (etiqueta de objeto); después, toma Water (etiqueta de objeto); después, tráeme Water (etiqueta de objeto).

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra Water (etiqueta de objeto); toma Water (etiqueta de objeto); tráeme Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(Water, kind=object)", "take(Water)", "deliver(Water, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-015-S · principal · MAIN-S015

**English:** After going to the cabinet, find the Water, then take the Water, then bring the Water to me.
**Español informativo:** ve a el gabinete; después, encuentra Water (etiqueta de objeto); después, toma Water (etiqueta de objeto); después, tráeme Water (etiqueta de objeto).

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra Water (etiqueta de objeto); toma Water (etiqueta de objeto); tráeme Water (etiqueta de objeto).
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(Water, kind=object)", "take(Water)", "deliver(Water, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-016-C · principal · MAIN-S016

**English:** Go to the desk, then find the pear, then take the pear, then bring the pear to me.
**Español informativo:** ve a el escritorio; después, encuentra la pera; después, toma la pera; después, tráeme la pera.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la pera; toma la pera; tráeme la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(pear, kind=object)", "take(pear)", "deliver(pear, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-016-L · principal · MAIN-S016

**English:** Head to the desk, then locate the pear, then pick up the pear, then deliver the pear to me.
**Español informativo:** ve a el escritorio; después, encuentra la pera; después, toma la pera; después, tráeme la pera.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la pera; toma la pera; tráeme la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(pear, kind=object)", "take(pear)", "deliver(pear, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-016-S · principal · MAIN-S016

**English:** After going to the desk, find the pear, then take the pear, then bring the pear to me.
**Español informativo:** ve a el escritorio; después, encuentra la pera; después, toma la pera; después, tráeme la pera.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la pera; toma la pera; tráeme la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(pear, kind=object)", "take(pear)", "deliver(pear, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-017-C · principal · MAIN-S017

**English:** Go to the shelf, then find the sponge, then take the sponge, then bring the sponge to me.
**Español informativo:** ve a la repisa; después, encuentra la esponja; después, toma la esponja; después, tráeme la esponja.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la repisa; encuentra la esponja; toma la esponja; tráeme la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(shelf)", "find(sponge, kind=object)", "take(sponge)", "deliver(sponge, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-017-L · principal · MAIN-S017

**English:** Head to the shelf, then locate the sponge, then pick up the sponge, then deliver the sponge to me.
**Español informativo:** ve a la repisa; después, encuentra la esponja; después, toma la esponja; después, tráeme la esponja.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la repisa; encuentra la esponja; toma la esponja; tráeme la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(shelf)", "find(sponge, kind=object)", "take(sponge)", "deliver(sponge, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-017-S · principal · MAIN-S017

**English:** After going to the shelf, find the sponge, then take the sponge, then bring the sponge to me.
**Español informativo:** ve a la repisa; después, encuentra la esponja; después, toma la esponja; después, tráeme la esponja.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la repisa; encuentra la esponja; toma la esponja; tráeme la esponja.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(shelf)", "find(sponge, kind=object)", "take(sponge)", "deliver(sponge, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-018-C · principal · MAIN-S018

**English:** Go to the bookshelf, then find the tennis ball, then take the tennis ball, then bring the tennis ball to me.
**Español informativo:** ve a el librero; después, encuentra la pelota de tenis; después, toma la pelota de tenis; después, tráeme la pelota de tenis.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; encuentra la pelota de tenis; toma la pelota de tenis; tráeme la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(tennis_ball, kind=object)", "take(tennis_ball)", "deliver(tennis_ball, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-018-L · principal · MAIN-S018

**English:** Head to the bookshelf, then locate the tennis ball, then pick up the tennis ball, then deliver the tennis ball to me.
**Español informativo:** ve a el librero; después, encuentra la pelota de tenis; después, toma la pelota de tenis; después, tráeme la pelota de tenis.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el librero; encuentra la pelota de tenis; toma la pelota de tenis; tráeme la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(tennis_ball, kind=object)", "take(tennis_ball)", "deliver(tennis_ball, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-018-S · principal · MAIN-S018

**English:** After going to the bookshelf, find the tennis ball, then take the tennis ball, then bring the tennis ball to me.
**Español informativo:** ve a el librero; después, encuentra la pelota de tenis; después, toma la pelota de tenis; después, tráeme la pelota de tenis.

- Familia/ruta candidata: `bringMeObjFromPlcmt`; intención estructural `INT-59ae9eed5bd3`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el librero; encuentra la pelota de tenis; toma la pelota de tenis; tráeme la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(tennis_ball, kind=object)", "take(tennis_ball)", "deliver(tennis_ball, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 4615, "structural_examples": ["line:6", "line:10", "line:16", "line:20", "line:37", "line:41", "line:55", "line:79", "line:110", "line:122"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 4, "structural_examples": ["DEV-010", "DEV-011", "DEV-012", "DEV-054"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-019-C · principal · MAIN-S019

**English:** Go to the cabinet, then find the cup, then take the cup, then place the cup at the desk.
**Español informativo:** ve a el gabinete; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-019-L · principal · MAIN-S019

**English:** Head to the cabinet, then locate the cup, then pick up the cup, then put the cup at the desk.
**Español informativo:** ve a el gabinete; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-019-S · principal · MAIN-S019

**English:** After going to the cabinet, find the cup, then take the cup, then place the cup at the desk.
**Español informativo:** ve a el gabinete; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-020-C · principal · MAIN-S020

**English:** Go to the kitchen table, then find the bowl, then take the bowl, then place the bowl at the storage rack.
**Español informativo:** ve a la mesa de la cocina; después, encuentra el tazón; después, toma el tazón; después, coloca el tazón en el estante de almacenamiento.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; encuentra el tazón; toma el tazón; coloca el tazón en el estante de almacenamiento.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(bowl, kind=object)", "take(bowl)", "place(bowl, at=storage_rack)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-020-L · principal · MAIN-S020

**English:** Head to the kitchen table, then locate the bowl, then pick up the bowl, then put the bowl at the storage rack.
**Español informativo:** ve a la mesa de la cocina; después, encuentra el tazón; después, toma el tazón; después, coloca el tazón en el estante de almacenamiento.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; encuentra el tazón; toma el tazón; coloca el tazón en el estante de almacenamiento.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(bowl, kind=object)", "take(bowl)", "place(bowl, at=storage_rack)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-020-S · principal · MAIN-S020

**English:** After going to the kitchen table, find the bowl, then take the bowl, then place the bowl at the storage rack.
**Español informativo:** ve a la mesa de la cocina; después, encuentra el tazón; después, toma el tazón; después, coloca el tazón en el estante de almacenamiento.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; encuentra el tazón; toma el tazón; coloca el tazón en el estante de almacenamiento.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(bowl, kind=object)", "take(bowl)", "place(bowl, at=storage_rack)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-021-C · principal · MAIN-S021

**English:** Go to the refrigerator, then find the milk, then take the milk, then place the milk at the bedside table.
**Español informativo:** ve a el refrigerador; después, encuentra la leche; después, toma la leche; después, coloca la leche en la mesa de noche.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el refrigerador; encuentra la leche; toma la leche; coloca la leche en la mesa de noche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(refrigerator)", "find(milk, kind=object)", "take(milk)", "place(milk, at=bedside_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-021-L · principal · MAIN-S021

**English:** Head to the refrigerator, then locate the milk, then pick up the milk, then put the milk at the bedside table.
**Español informativo:** ve a el refrigerador; después, encuentra la leche; después, toma la leche; después, coloca la leche en la mesa de noche.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el refrigerador; encuentra la leche; toma la leche; coloca la leche en la mesa de noche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(refrigerator)", "find(milk, kind=object)", "take(milk)", "place(milk, at=bedside_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-021-S · principal · MAIN-S021

**English:** After going to the refrigerator, find the milk, then take the milk, then place the milk at the bedside table.
**Español informativo:** ve a el refrigerador; después, encuentra la leche; después, toma la leche; después, coloca la leche en la mesa de noche.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el refrigerador; encuentra la leche; toma la leche; coloca la leche en la mesa de noche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(refrigerator)", "find(milk, kind=object)", "take(milk)", "place(milk, at=bedside_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-022-C · principal · MAIN-S022

**English:** Go to the bookshelf, then find the rubiks cube, then take the rubiks cube, then place the rubiks cube at the kitchen table.
**Español informativo:** ve a el librero; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik; después, coloca el cubo de Rubik en la mesa de la cocina.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; encuentra el cubo de Rubik; toma el cubo de Rubik; coloca el cubo de Rubik en la mesa de la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)", "place(rubiks_cube, at=kitchen_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-022-L · principal · MAIN-S022

**English:** Head to the bookshelf, then locate the rubiks cube, then pick up the rubiks cube, then put the rubiks cube at the kitchen table.
**Español informativo:** ve a el librero; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik; después, coloca el cubo de Rubik en la mesa de la cocina.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el librero; encuentra el cubo de Rubik; toma el cubo de Rubik; coloca el cubo de Rubik en la mesa de la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)", "place(rubiks_cube, at=kitchen_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-022-S · principal · MAIN-S022

**English:** After going to the bookshelf, find the rubiks cube, then take the rubiks cube, then place the rubiks cube at the kitchen table.
**Español informativo:** ve a el librero; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik; después, coloca el cubo de Rubik en la mesa de la cocina.

- Familia/ruta candidata: `bringObjFromTo`; intención estructural `INT-b27ba8bf0bce`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el librero; encuentra el cubo de Rubik; toma el cubo de Rubik; coloca el cubo de Rubik en la mesa de la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)", "place(rubiks_cube, at=kitchen_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:15", "line:17", "line:19", "line:29", "line:39", "line:45", "line:53", "line:93", "line:102", "line:138"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-013", "DEV-014", "DEV-015"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-023-C · principal · MAIN-S023

**English:** Go to the desk, then find the apple, then take the apple, then drop the apple into the trash bin.
**Español informativo:** ve a el escritorio; después, encuentra la manzana; después, toma la manzana; después, deposita la manzana en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la manzana; toma la manzana; deposita la manzana en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(apple, kind=object)", "take(apple)", "place(apple, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-023-L · principal · MAIN-S023

**English:** Head to the desk, then locate the apple, then pick up the apple, then put the apple in the trash bin.
**Español informativo:** ve a el escritorio; después, encuentra la manzana; después, toma la manzana; después, deposita la manzana en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la manzana; toma la manzana; deposita la manzana en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(apple, kind=object)", "take(apple)", "place(apple, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-023-S · principal · MAIN-S023

**English:** After going to the desk, find the apple, then take the apple, then drop the apple into the trash bin.
**Español informativo:** ve a el escritorio; después, encuentra la manzana; después, toma la manzana; después, deposita la manzana en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la manzana; toma la manzana; deposita la manzana en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(apple, kind=object)", "take(apple)", "place(apple, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-024-C · principal · MAIN-S024

**English:** Go to the pantry, then find the banana, then take the banana, then drop the banana into the trash bin.
**Español informativo:** ve a la despensa; después, encuentra el plátano; después, toma el plátano; después, deposita el plátano en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la despensa; encuentra el plátano; toma el plátano; deposita el plátano en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(pantry)", "find(banana, kind=object)", "take(banana)", "place(banana, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-024-L · principal · MAIN-S024

**English:** Head to the pantry, then locate the banana, then pick up the banana, then put the banana in the trash bin.
**Español informativo:** ve a la despensa; después, encuentra el plátano; después, toma el plátano; después, deposita el plátano en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la despensa; encuentra el plátano; toma el plátano; deposita el plátano en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(pantry)", "find(banana, kind=object)", "take(banana)", "place(banana, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-024-S · principal · MAIN-S024

**English:** After going to the pantry, find the banana, then take the banana, then drop the banana into the trash bin.
**Español informativo:** ve a la despensa; después, encuentra el plátano; después, toma el plátano; después, deposita el plátano en el bote de basura.

- Familia/ruta candidata: `takeObjFromPlcmt`; intención estructural `INT-b81d5b38843f`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la despensa; encuentra el plátano; toma el plátano; deposita el plátano en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(pantry)", "find(banana, kind=object)", "take(banana)", "place(banana, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1012, "structural_examples": ["line:9", "line:31", "line:34", "line:48", "line:95", "line:143", "line:153", "line:263", "line:308", "line:331"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-025-C · principal · MAIN-S025

**English:** Go to the office, then find the spoon, then take the spoon.
**Español informativo:** ve a la oficina; después, encuentra la cuchara; después, toma la cuchara.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la cuchara; toma la cuchara.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(spoon, kind=object)", "take(spoon)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-025-L · principal · MAIN-S025

**English:** Head to the office, then locate the spoon, then pick up the spoon.
**Español informativo:** ve a la oficina; después, encuentra la cuchara; después, toma la cuchara.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la cuchara; toma la cuchara.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(spoon, kind=object)", "take(spoon)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-025-S · principal · MAIN-S025

**English:** After going to the office, find the spoon, then take the spoon.
**Español informativo:** ve a la oficina; después, encuentra la cuchara; después, toma la cuchara.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra la cuchara; toma la cuchara.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(spoon, kind=object)", "take(spoon)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-026-C · principal · MAIN-S026

**English:** Go to the bedroom, then find the fork, then take the fork.
**Español informativo:** ve a el dormitorio; después, encuentra el tenedor; después, toma el tenedor.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el tenedor; toma el tenedor.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(fork, kind=object)", "take(fork)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-026-L · principal · MAIN-S026

**English:** Head to the bedroom, then locate the fork, then pick up the fork.
**Español informativo:** ve a el dormitorio; después, encuentra el tenedor; después, toma el tenedor.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el tenedor; toma el tenedor.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(fork, kind=object)", "take(fork)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-026-S · principal · MAIN-S026

**English:** After going to the bedroom, find the fork, then take the fork.
**Español informativo:** ve a el dormitorio; después, encuentra el tenedor; después, toma el tenedor.

- Familia/ruta candidata: `takeObjInRoom`; intención estructural `INT-603149ae447d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra el tenedor; toma el tenedor.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(fork, kind=object)", "take(fork)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 2686, "structural_examples": ["line:44", "line:46", "line:80", "line:83", "line:84", "line:105", "line:116", "line:119", "line:151", "line:155"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-007", "DEV-008", "DEV-009"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 6 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-027-C · principal · MAIN-S027

**English:** Go to the laundry, then find Adel.
**Español informativo:** ve a la lavandería; después, encuentra a Adel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra a Adel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(Adel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-027-L · principal · MAIN-S027

**English:** Head to the laundry, then locate Adel.
**Español informativo:** ve a la lavandería; después, encuentra a Adel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra a Adel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(Adel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-027-S · principal · MAIN-S027

**English:** After going to the laundry, find Adel.
**Español informativo:** ve a la lavandería; después, encuentra a Adel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra a Adel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(Adel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-028-C · principal · MAIN-S028

**English:** Go to the bedroom, then find Axel.
**Español informativo:** ve a el dormitorio; después, encuentra a Axel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(Axel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-028-L · principal · MAIN-S028

**English:** Head to the bedroom, then locate Axel.
**Español informativo:** ve a el dormitorio; después, encuentra a Axel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(Axel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-028-S · principal · MAIN-S028

**English:** After going to the bedroom, find Axel.
**Español informativo:** ve a el dormitorio; después, encuentra a Axel.

- Familia/ruta candidata: `findNameInRoom`; intención estructural `INT-5a2e02effb27`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(Axel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:26", "line:125", "line:129", "line:162", "line:212", "line:293", "line:311", "line:325", "line:328", "line:332"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-019", "DEV-020", "DEV-021"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-029-C · principal · MAIN-S029

**English:** Go to the office, then find the person pointing left, then greet the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-8c5057a18b19`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-029-L · principal · MAIN-S029

**English:** Head to the office, then locate the person pointing left, then say hello to the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-8c5057a18b19`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-029-S · principal · MAIN-S029

**English:** After going to the office, find the person pointing left, then greet the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-8c5057a18b19`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-030-C · principal · MAIN-S030

**English:** Go to the living room, then find the lying person, then greet the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona acostada; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-e5a529001077`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona acostada; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='lying person')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-030-L · principal · MAIN-S030

**English:** Head to the living room, then locate the lying person, then say hello to the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona acostada; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-e5a529001077`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona acostada; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='lying person')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-030-S · principal · MAIN-S030

**English:** After going to the living room, find the lying person, then greet the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona acostada; después, saluda a la persona encontrada.

- Familia/ruta candidata: `findPrsInRoom`; intención estructural `INT-e5a529001077`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona acostada; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='lying person')", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-031-C · principal · MAIN-S031

**English:** Go to the kitchen, then find Paris, then greet Paris.
**Español informativo:** ve a la cocina; después, encuentra a Paris; después, saluda a Paris.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a Paris; saluda a Paris.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(Paris, kind=person)", "greet(Paris)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-031-L · principal · MAIN-S031

**English:** Head to the kitchen, then locate Paris, then say hello to Paris.
**Español informativo:** ve a la cocina; después, encuentra a Paris; después, saluda a Paris.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a Paris; saluda a Paris.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(Paris, kind=person)", "greet(Paris)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-031-S · principal · MAIN-S031

**English:** After going to the kitchen, find Paris, then greet Paris.
**Español informativo:** ve a la cocina; después, encuentra a Paris; después, saluda a Paris.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a Paris; saluda a Paris.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(Paris, kind=person)", "greet(Paris)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-032-C · principal · MAIN-S032

**English:** Go to the office, then find Jules, then greet Jules.
**Español informativo:** ve a la oficina; después, encuentra a Jules; después, saluda a Jules.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Jules; saluda a Jules.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Jules, kind=person)", "greet(Jules)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-032-L · principal · MAIN-S032

**English:** Head to the office, then locate Jules, then say hello to Jules.
**Español informativo:** ve a la oficina; después, encuentra a Jules; después, saluda a Jules.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Jules; saluda a Jules.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Jules, kind=person)", "greet(Jules)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-032-S · principal · MAIN-S032

**English:** After going to the office, find Jules, then greet Jules.
**Español informativo:** ve a la oficina; después, encuentra a Jules; después, saluda a Jules.

- Familia/ruta candidata: `greetNameInRoomSimple`; intención estructural `INT-b59747bf4f5d`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Jules; saluda a Jules.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Jules, kind=person)", "greet(Jules)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:22", "line:64", "line:78", "line:92", "line:131", "line:147", "line:169", "line:180", "line:245", "line:355"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-043", "DEV-044", "DEV-045"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-033-C · principal · MAIN-S033

**English:** Go to the bedroom, then find the person wearing a red shirt, then greet the person you found, then report the current time.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona con camisa roja; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona con camisa roja; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, wearing='red shirt')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-033-L · principal · MAIN-S033

**English:** Head to the bedroom, then locate the person wearing a red shirt, then say hello to the person you found, then announce the current time.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona con camisa roja; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona con camisa roja; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, wearing='red shirt')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-033-S · principal · MAIN-S033

**English:** After going to the bedroom, find the person wearing a red shirt, then greet the person you found, then report the current time.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona con camisa roja; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona con camisa roja; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, wearing='red shirt')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-034-C · principal · MAIN-S034

**English:** Go to the living room, then find the person wearing a blue jacket, then greet the person you found, then report the current time.
**Español informativo:** ve a la sala; después, encuentra a la persona con chaqueta azul; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona con chaqueta azul; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, wearing='blue jacket')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-034-L · principal · MAIN-S034

**English:** Head to the living room, then locate the person wearing a blue jacket, then say hello to the person you found, then announce the current time.
**Español informativo:** ve a la sala; después, encuentra a la persona con chaqueta azul; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona con chaqueta azul; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, wearing='blue jacket')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-034-S · principal · MAIN-S034

**English:** After going to the living room, find the person wearing a blue jacket, then greet the person you found, then report the current time.
**Español informativo:** ve a la sala; después, encuentra a la persona con chaqueta azul; después, saluda a la persona encontrada; después, informa la hora actual.

- Familia/ruta candidata: `greetClothDscInRm`; intención estructural `INT-9a074afa2323`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona con chaqueta azul; saluda a la persona encontrada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, wearing='blue jacket')", "greet(person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-035-C · principal · MAIN-S035

**English:** Go to the desk, then find Adel, then guide Adel to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a Adel; después, guía a Adel hasta la entrada.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Adel; guía a Adel hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Adel, kind=person)", "guide(Adel, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-035-L · principal · MAIN-S035

**English:** Head to the desk, then locate Adel, then lead Adel to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a Adel; después, guía a Adel hasta la entrada.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Adel; guía a Adel hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Adel, kind=person)", "guide(Adel, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-035-S · principal · MAIN-S035

**English:** After going to the desk, find Adel, then guide Adel to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a Adel; después, guía a Adel hasta la entrada.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Adel; guía a Adel hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Adel, kind=person)", "guide(Adel, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-036-C · principal · MAIN-S036

**English:** Go to the coatrack, then find Axel, then guide Axel to the office.
**Español informativo:** ve a el perchero; después, encuentra a Axel; después, guía a Axel hasta la oficina.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a Axel; guía a Axel hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(Axel, kind=person)", "guide(Axel, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-036-L · principal · MAIN-S036

**English:** Head to the coatrack, then locate Axel, then lead Axel to the office.
**Español informativo:** ve a el perchero; después, encuentra a Axel; después, guía a Axel hasta la oficina.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a Axel; guía a Axel hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(Axel, kind=person)", "guide(Axel, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-036-S · principal · MAIN-S036

**English:** After going to the coatrack, find Axel, then guide Axel to the office.
**Español informativo:** ve a el perchero; después, encuentra a Axel; después, guía a Axel hasta la oficina.

- Familia/ruta candidata: `guideNameFromBeacToBeac`; intención estructural `INT-43de4bc35340`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a Axel; guía a Axel hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(Axel, kind=person)", "guide(Axel, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1898, "structural_examples": ["line:11", "line:14", "line:91", "line:106", "line:140", "line:148", "line:154", "line:175", "line:196", "line:216"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-022", "DEV-023", "DEV-024"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-037-C · principal · MAIN-S037

**English:** Go to the sofa, then find the waving person, then guide the person you found to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a la persona que saluda con la mano; después, guía a la persona encontrada hasta la cocina.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona que saluda con la mano; guía a la persona encontrada hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, gesture='waving person')", "guide(person, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-037-L · principal · MAIN-S037

**English:** Head to the sofa, then locate the waving person, then lead the person you found to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a la persona que saluda con la mano; después, guía a la persona encontrada hasta la cocina.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona que saluda con la mano; guía a la persona encontrada hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, gesture='waving person')", "guide(person, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-037-S · principal · MAIN-S037

**English:** After going to the sofa, find the waving person, then guide the person you found to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a la persona que saluda con la mano; después, guía a la persona encontrada hasta la cocina.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona que saluda con la mano; guía a la persona encontrada hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, gesture='waving person')", "guide(person, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-038-C · principal · MAIN-S038

**English:** Go to the desk, then find the person pointing right, then guide the person you found to the exit.
**Español informativo:** ve a el escritorio; después, encuentra a la persona que señala a la derecha; después, guía a la persona encontrada hasta la salida.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona que señala a la derecha; guía a la persona encontrada hasta la salida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, gesture='person pointing to the right')", "guide(person, to=exit)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-038-L · principal · MAIN-S038

**English:** Head to the desk, then locate the person pointing right, then lead the person you found to the exit.
**Español informativo:** ve a el escritorio; después, encuentra a la persona que señala a la derecha; después, guía a la persona encontrada hasta la salida.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona que señala a la derecha; guía a la persona encontrada hasta la salida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, gesture='person pointing to the right')", "guide(person, to=exit)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-038-S · principal · MAIN-S038

**English:** After going to the desk, find the person pointing right, then guide the person you found to the exit.
**Español informativo:** ve a el escritorio; después, encuentra a la persona que señala a la derecha; después, guía a la persona encontrada hasta la salida.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-a6846bac6213`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona que señala a la derecha; guía a la persona encontrada hasta la salida.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, gesture='person pointing to the right')", "guide(person, to=exit)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 974, "structural_examples": ["line:4", "line:5", "line:58", "line:76", "line:120", "line:141", "line:164", "line:174", "line:193", "line:219"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-039-C · principal · MAIN-S039

**English:** Go to the armchair, then find the sitting person, then guide the person you found to the bedroom.
**Español informativo:** ve a el sillón; después, encuentra a la persona sentada; después, guía a la persona encontrada hasta el dormitorio.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el sillón; encuentra a la persona sentada; guía a la persona encontrada hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(armchair)", "find(person, kind=person, pose='sitting person')", "guide(person, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-039-L · principal · MAIN-S039

**English:** Head to the armchair, then locate the sitting person, then lead the person you found to the bedroom.
**Español informativo:** ve a el sillón; después, encuentra a la persona sentada; después, guía a la persona encontrada hasta el dormitorio.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el sillón; encuentra a la persona sentada; guía a la persona encontrada hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(armchair)", "find(person, kind=person, pose='sitting person')", "guide(person, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-039-S · principal · MAIN-S039

**English:** After going to the armchair, find the sitting person, then guide the person you found to the bedroom.
**Español informativo:** ve a el sillón; después, encuentra a la persona sentada; después, guía a la persona encontrada hasta el dormitorio.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el sillón; encuentra a la persona sentada; guía a la persona encontrada hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(armchair)", "find(person, kind=person, pose='sitting person')", "guide(person, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-040-C · principal · MAIN-S040

**English:** Go to the coatrack, then find the standing person, then guide the person you found to the living room.
**Español informativo:** ve a el perchero; después, encuentra a la persona de pie; después, guía a la persona encontrada hasta la sala.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a la persona de pie; guía a la persona encontrada hasta la sala.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(person, kind=person, pose='standing person')", "guide(person, to=living_room)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-040-L · principal · MAIN-S040

**English:** Head to the coatrack, then locate the standing person, then lead the person you found to the living room.
**Español informativo:** ve a el perchero; después, encuentra a la persona de pie; después, guía a la persona encontrada hasta la sala.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a la persona de pie; guía a la persona encontrada hasta la sala.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(person, kind=person, pose='standing person')", "guide(person, to=living_room)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-040-S · principal · MAIN-S040

**English:** After going to the coatrack, find the standing person, then guide the person you found to the living room.
**Español informativo:** ve a el perchero; después, encuentra a la persona de pie; después, guía a la persona encontrada hasta la sala.

- Familia/ruta candidata: `guidePrsFromBeacToBeac`; intención estructural `INT-27d53b3809ea`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el perchero; encuentra a la persona de pie; guía a la persona encontrada hasta la sala.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(coatrack)", "find(person, kind=person, pose='standing person')", "guide(person, to=living_room)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 908, "structural_examples": ["line:1", "line:65", "line:115", "line:139", "line:159", "line:192", "line:254", "line:300", "line:304", "line:445"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-041-C · principal · MAIN-S041

**English:** Go to the sofa, then find the person wearing a red shirt, then guide the person you found to the office.
**Español informativo:** ve a el sofá; después, encuentra a la persona con camisa roja; después, guía a la persona encontrada hasta la oficina.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona con camisa roja; guía a la persona encontrada hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, wearing='red shirt')", "guide(person, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-041-L · principal · MAIN-S041

**English:** Head to the sofa, then locate the person wearing a red shirt, then lead the person you found to the office.
**Español informativo:** ve a el sofá; después, encuentra a la persona con camisa roja; después, guía a la persona encontrada hasta la oficina.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona con camisa roja; guía a la persona encontrada hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, wearing='red shirt')", "guide(person, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-041-S · principal · MAIN-S041

**English:** After going to the sofa, find the person wearing a red shirt, then guide the person you found to the office.
**Español informativo:** ve a el sofá; después, encuentra a la persona con camisa roja; después, guía a la persona encontrada hasta la oficina.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a la persona con camisa roja; guía a la persona encontrada hasta la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(person, kind=person, wearing='red shirt')", "guide(person, to=office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-042-C · principal · MAIN-S042

**English:** Go to the desk, then find the person wearing a blue jacket, then guide the person you found to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a la persona con chaqueta azul; después, guía a la persona encontrada hasta la entrada.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona con chaqueta azul; guía a la persona encontrada hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, wearing='blue jacket')", "guide(person, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-042-L · principal · MAIN-S042

**English:** Head to the desk, then locate the person wearing a blue jacket, then lead the person you found to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a la persona con chaqueta azul; después, guía a la persona encontrada hasta la entrada.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona con chaqueta azul; guía a la persona encontrada hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, wearing='blue jacket')", "guide(person, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-042-S · principal · MAIN-S042

**English:** After going to the desk, find the person wearing a blue jacket, then guide the person you found to the entrance.
**Español informativo:** ve a el escritorio; después, encuentra a la persona con chaqueta azul; después, guía a la persona encontrada hasta la entrada.

- Familia/ruta candidata: `guideClothPrsFromBeacToBeac`; intención estructural `INT-56c5ba573a1f`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a la persona con chaqueta azul; guía a la persona encontrada hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(person, kind=person, wearing='blue jacket')", "guide(person, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1260, "structural_examples": ["line:38", "line:87", "line:113", "line:118", "line:158", "line:205", "line:221", "line:258", "line:272", "line:280"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-043-C · principal · MAIN-S043

**English:** Go to the desk, then find Paris, then follow Paris to the bedroom.
**Español informativo:** ve a el escritorio; después, encuentra a Paris; después, sigue a Paris hasta el dormitorio.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Paris; sigue a Paris hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Paris, kind=person)", "follow(Paris, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-043-L · principal · MAIN-S043

**English:** Head to the desk, then locate Paris, then walk behind Paris to the bedroom.
**Español informativo:** ve a el escritorio; después, encuentra a Paris; después, sigue a Paris hasta el dormitorio.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Paris; sigue a Paris hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Paris, kind=person)", "follow(Paris, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-043-S · principal · MAIN-S043

**English:** After going to the desk, find Paris, then follow Paris to the bedroom.
**Español informativo:** ve a el escritorio; después, encuentra a Paris; después, sigue a Paris hasta el dormitorio.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Paris; sigue a Paris hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Paris, kind=person)", "follow(Paris, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-044-C · principal · MAIN-S044

**English:** Go to the sofa, then find Jules, then follow Jules to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a Jules; después, sigue a Jules hasta la cocina.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a Jules; sigue a Jules hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(Jules, kind=person)", "follow(Jules, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-044-L · principal · MAIN-S044

**English:** Head to the sofa, then locate Jules, then walk behind Jules to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a Jules; después, sigue a Jules hasta la cocina.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a Jules; sigue a Jules hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(Jules, kind=person)", "follow(Jules, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-044-S · principal · MAIN-S044

**English:** After going to the sofa, find Jules, then follow Jules to the kitchen.
**Español informativo:** ve a el sofá; después, encuentra a Jules; después, sigue a Jules hasta la cocina.

- Familia/ruta candidata: `followNameFromBeacToRoom`; intención estructural `INT-991076f84252`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el sofá; encuentra a Jules; sigue a Jules hasta la cocina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(sofa)", "find(Jules, kind=person)", "follow(Jules, to=kitchen)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1610, "structural_examples": ["line:23", "line:43", "line:89", "line:99", "line:109", "line:112", "line:134", "line:144", "line:181", "line:191"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-052"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-045-C · principal · MAIN-S045

**English:** Go to the office, then find the person pointing left, then follow the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-045-L · principal · MAIN-S045

**English:** Head to the office, then locate the person pointing left, then walk behind the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-045-S · principal · MAIN-S045

**English:** After going to the office, find the person pointing left, then follow the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona que señala a la izquierda; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que señala a la izquierda; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person pointing to the left')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-046-C · principal · MAIN-S046

**English:** Go to the bedroom, then find the waving person, then follow the person you found.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-046-L · principal · MAIN-S046

**English:** Head to the bedroom, then locate the waving person, then walk behind the person you found.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-046-S · principal · MAIN-S046

**English:** After going to the bedroom, find the waving person, then follow the person you found.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-4938a3a2ea43`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 471, "structural_examples": ["line:42", "line:67", "line:107", "line:123", "line:133", "line:430", "line:432", "line:469", "line:475", "line:499"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-025", "DEV-026", "DEV-027"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-047-C · principal · MAIN-S047

**English:** Go to the living room, then find the sitting person, then follow the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona sentada; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona sentada; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='sitting person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-047-L · principal · MAIN-S047

**English:** Head to the living room, then locate the sitting person, then walk behind the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona sentada; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona sentada; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='sitting person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-047-S · principal · MAIN-S047

**English:** After going to the living room, find the sitting person, then follow the person you found.
**Español informativo:** ve a la sala; después, encuentra a la persona sentada; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona sentada; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='sitting person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-048-C · principal · MAIN-S048

**English:** Go to the kitchen, then find the standing person, then follow the person you found.
**Español informativo:** ve a la cocina; después, encuentra a la persona de pie; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona de pie; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, pose='standing person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-048-L · principal · MAIN-S048

**English:** Head to the kitchen, then locate the standing person, then walk behind the person you found.
**Español informativo:** ve a la cocina; después, encuentra a la persona de pie; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona de pie; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, pose='standing person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-048-S · principal · MAIN-S048

**English:** After going to the kitchen, find the standing person, then follow the person you found.
**Español informativo:** ve a la cocina; después, encuentra a la persona de pie; después, sigue a la persona encontrada.

- Familia/ruta candidata: `followPrsAtLoc`; intención estructural `INT-18583a91558c`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona de pie; sigue a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, pose='standing person')", "follow(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 355, "structural_examples": ["line:24", "line:132", "line:179", "line:213", "line:238", "line:247", "line:294", "line:545", "line:907", "line:994"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 2 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-049-C · principal · MAIN-S049

**English:** Go to the bedroom, then find the person, then learn and remember the person's name, then go to the instruction point, then report the name you learned.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre adquirido.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-be2f6191d088`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a el punto de recepción de órdenes; informa el nombre adquirido.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person)", "save(name)", "go(instruction_point)", "tell(name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:481", "line:837", "line:925", "line:1675", "line:2998", "line:3248", "line:3337", "line:4455", "line:5404", "line:6906"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-037", "DEV-038", "DEV-039"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-049-L · principal · MAIN-S049

**English:** Head to the bedroom, then locate the person, then obtain and retain the person's name, then head to the instruction point, then announce the name you learned.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre adquirido.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-be2f6191d088`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a el punto de recepción de órdenes; informa el nombre adquirido.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person)", "save(name)", "go(instruction_point)", "tell(name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:481", "line:837", "line:925", "line:1675", "line:2998", "line:3248", "line:3337", "line:4455", "line:5404", "line:6906"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-037", "DEV-038", "DEV-039"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-049-S · principal · MAIN-S049

**English:** After going to the bedroom, find the person, then learn and remember the person's name, then go to the instruction point, then report the name you learned.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre adquirido.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-be2f6191d088`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a el punto de recepción de órdenes; informa el nombre adquirido.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person)", "save(name)", "go(instruction_point)", "tell(name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:481", "line:837", "line:925", "line:1675", "line:2998", "line:3248", "line:3337", "line:4455", "line:5404", "line:6906"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-037", "DEV-038", "DEV-039"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-050-C · principal · MAIN-S050

**English:** Go to the office, then find the person, then learn and remember the person's gesture, then go to the instruction point, then report the gesture you observed.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el gesto de la persona; después, ve a el punto de recepción de órdenes; después, informa el gesto observado.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-202d259b6628`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el gesto de la persona; ve a el punto de recepción de órdenes; informa el gesto observado.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(gesture)", "go(instruction_point)", "tell(gesture)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:456", "line:862", "line:1450", "line:1835", "line:2432", "line:3060", "line:3270", "line:3331", "line:3410", "line:4181"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-050-L · principal · MAIN-S050

**English:** Head to the office, then locate the person, then obtain and retain the person's gesture, then head to the instruction point, then announce the gesture you observed.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el gesto de la persona; después, ve a el punto de recepción de órdenes; después, informa el gesto observado.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-202d259b6628`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el gesto de la persona; ve a el punto de recepción de órdenes; informa el gesto observado.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(gesture)", "go(instruction_point)", "tell(gesture)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:456", "line:862", "line:1450", "line:1835", "line:2432", "line:3060", "line:3270", "line:3331", "line:3410", "line:4181"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-050-S · principal · MAIN-S050

**English:** After going to the office, find the person, then learn and remember the person's gesture, then go to the instruction point, then report the gesture you observed.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el gesto de la persona; después, ve a el punto de recepción de órdenes; después, informa el gesto observado.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-202d259b6628`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el gesto de la persona; ve a el punto de recepción de órdenes; informa el gesto observado.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(gesture)", "go(instruction_point)", "tell(gesture)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 69, "structural_examples": ["line:456", "line:862", "line:1450", "line:1835", "line:2432", "line:3060", "line:3270", "line:3331", "line:3410", "line:4181"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-051-C · principal · MAIN-S051

**English:** Go to the living room, then find the person, then learn and remember the person's pose, then go to the instruction point, then report the pose you observed.
**Español informativo:** ve a la sala; después, encuentra a la persona; después, adquiere y recuerda la postura de la persona; después, ve a el punto de recepción de órdenes; después, informa la postura observada.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-ef1428999013`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona; adquiere y recuerda la postura de la persona; ve a el punto de recepción de órdenes; informa la postura observada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person)", "save(pose)", "go(instruction_point)", "tell(pose)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 66, "structural_examples": ["line:338", "line:1013", "line:1245", "line:2322", "line:2955", "line:3119", "line:4604", "line:5057", "line:5429", "line:5989"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-051-L · principal · MAIN-S051

**English:** Head to the living room, then locate the person, then obtain and retain the person's pose, then head to the instruction point, then announce the pose you observed.
**Español informativo:** ve a la sala; después, encuentra a la persona; después, adquiere y recuerda la postura de la persona; después, ve a el punto de recepción de órdenes; después, informa la postura observada.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-ef1428999013`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona; adquiere y recuerda la postura de la persona; ve a el punto de recepción de órdenes; informa la postura observada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person)", "save(pose)", "go(instruction_point)", "tell(pose)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 66, "structural_examples": ["line:338", "line:1013", "line:1245", "line:2322", "line:2955", "line:3119", "line:4604", "line:5057", "line:5429", "line:5989"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-051-S · principal · MAIN-S051

**English:** After going to the living room, find the person, then learn and remember the person's pose, then go to the instruction point, then report the pose you observed.
**Español informativo:** ve a la sala; después, encuentra a la persona; después, adquiere y recuerda la postura de la persona; después, ve a el punto de recepción de órdenes; después, informa la postura observada.

- Familia/ruta candidata: `tellPrsInfoInLoc`; intención estructural `INT-ef1428999013`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona; adquiere y recuerda la postura de la persona; ve a el punto de recepción de órdenes; informa la postura observada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person)", "save(pose)", "go(instruction_point)", "tell(pose)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 66, "structural_examples": ["line:338", "line:1013", "line:1245", "line:2322", "line:2955", "line:3119", "line:4604", "line:5057", "line:5429", "line:5989"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-052-C · principal · MAIN-S052

**English:** Go to the kitchen, then find the person pointing right, then report your team name.
**Español informativo:** ve a la cocina; después, encuentra a la persona que señala a la derecha; después, informa el nombre de tu equipo.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-fdf075831452`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona que señala a la derecha; informa el nombre de tu equipo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, gesture='person pointing to the right')", "tell(team_name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-052-L · principal · MAIN-S052

**English:** Head to the kitchen, then locate the person pointing right, then announce your team name.
**Español informativo:** ve a la cocina; después, encuentra a la persona que señala a la derecha; después, informa el nombre de tu equipo.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-fdf075831452`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona que señala a la derecha; informa el nombre de tu equipo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, gesture='person pointing to the right')", "tell(team_name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-052-S · principal · MAIN-S052

**English:** After going to the kitchen, find the person pointing right, then report your team name.
**Español informativo:** ve a la cocina; después, encuentra a la persona que señala a la derecha; después, informa el nombre de tu equipo.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-fdf075831452`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona que señala a la derecha; informa el nombre de tu equipo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, gesture='person pointing to the right')", "tell(team_name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-053-C · principal · MAIN-S053

**English:** Go to the office, then find the person raising their left arm, then report what day it is today.
**Español informativo:** ve a la oficina; después, encuentra a la persona que levanta el brazo izquierdo; después, informa qué día es hoy.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-618b7a7f4b96`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que levanta el brazo izquierdo; informa qué día es hoy.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person raising their left arm')", "tell(day_today)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-053-L · principal · MAIN-S053

**English:** Head to the office, then locate the person raising their left arm, then announce what day it is today.
**Español informativo:** ve a la oficina; después, encuentra a la persona que levanta el brazo izquierdo; después, informa qué día es hoy.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-618b7a7f4b96`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que levanta el brazo izquierdo; informa qué día es hoy.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person raising their left arm')", "tell(day_today)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-053-S · principal · MAIN-S053

**English:** After going to the office, find the person raising their left arm, then report what day it is today.
**Español informativo:** ve a la oficina; después, encuentra a la persona que levanta el brazo izquierdo; después, informa qué día es hoy.

- Familia/ruta candidata: `talkInfoToGestPrsInRoom`; intención estructural `INT-618b7a7f4b96`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que levanta el brazo izquierdo; informa qué día es hoy.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='person raising their left arm')", "tell(day_today)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-054-C · principal · MAIN-S054

**English:** Go to the bedroom, then find the waving person, then answer the person's question.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, responde la pregunta de la persona.

- Familia/ruta candidata: `answerQuestionOfPersInRoom`; intención estructural `INT-fc4be5d3c26f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; responde la pregunta de la persona.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "answer_question()"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 143, "structural_examples": ["line:217", "line:769", "line:1048", "line:1229", "line:1441", "line:1982", "line:2300", "line:2310", "line:2457", "line:2615"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-040", "DEV-041", "DEV-042"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-054-L · principal · MAIN-S054

**English:** Head to the bedroom, then locate the waving person, then respond to the person's question.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, responde la pregunta de la persona.

- Familia/ruta candidata: `answerQuestionOfPersInRoom`; intención estructural `INT-fc4be5d3c26f`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; responde la pregunta de la persona.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "answer_question()"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 143, "structural_examples": ["line:217", "line:769", "line:1048", "line:1229", "line:1441", "line:1982", "line:2300", "line:2310", "line:2457", "line:2615"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-040", "DEV-041", "DEV-042"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-054-S · principal · MAIN-S054

**English:** After going to the bedroom, find the waving person, then answer the person's question.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, responde la pregunta de la persona.

- Familia/ruta candidata: `answerQuestionOfPersInRoom`; intención estructural `INT-fc4be5d3c26f`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; responde la pregunta de la persona.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "answer_question()"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 143, "structural_examples": ["line:217", "line:769", "line:1048", "line:1229", "line:1441", "line:1982", "line:2300", "line:2310", "line:2457", "line:2615"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-040", "DEV-041", "DEV-042"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-055-C · principal · MAIN-S055

**English:** Go to the bookshelf, then count the toys.
**Español informativo:** ve a el librero; después, cuenta los juguetes.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; cuenta los juguetes.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "count(toys, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-055-L · principal · MAIN-S055

**English:** Head to the bookshelf, then determine how many toys there are.
**Español informativo:** ve a el librero; después, cuenta los juguetes.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el librero; cuenta los juguetes.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "count(toys, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-055-S · principal · MAIN-S055

**English:** After going to the bookshelf, count the toys.
**Español informativo:** ve a el librero; después, cuenta los juguetes.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el librero; cuenta los juguetes.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "count(toys, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-056-C · principal · MAIN-S056

**English:** Go to the cabinet, then count the drinks.
**Español informativo:** ve a el gabinete; después, cuenta las bebidas.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; cuenta las bebidas.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "count(drinks, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-056-L · principal · MAIN-S056

**English:** Head to the cabinet, then determine how many drinks there are.
**Español informativo:** ve a el gabinete; después, cuenta las bebidas.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el gabinete; cuenta las bebidas.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "count(drinks, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-056-S · principal · MAIN-S056

**English:** After going to the cabinet, count the drinks.
**Español informativo:** ve a el gabinete; después, cuenta las bebidas.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el gabinete; cuenta las bebidas.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "count(drinks, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-057-C · principal · MAIN-S057

**English:** Go to the kitchen table, then count the dishes.
**Español informativo:** ve a la mesa de la cocina; después, cuenta los utensilios.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; cuenta los utensilios.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "count(dishes, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-057-L · principal · MAIN-S057

**English:** Head to the kitchen table, then determine how many dishes there are.
**Español informativo:** ve a la mesa de la cocina; después, cuenta los utensilios.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; cuenta los utensilios.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "count(dishes, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-057-S · principal · MAIN-S057

**English:** After going to the kitchen table, count the dishes.
**Español informativo:** ve a la mesa de la cocina; después, cuenta los utensilios.

- Familia/ruta candidata: `countObjOnPlcmt`; intención estructural `INT-72848109e5f8`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; cuenta los utensilios.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "count(dishes, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 138, "structural_examples": ["line:57", "line:198", "line:821", "line:834", "line:879", "line:1039", "line:1227", "line:1322", "line:1563", "line:1937"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-031", "DEV-032", "DEV-033"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-058-C · principal · MAIN-S058

**English:** Go to the desk, then identify the biggest fruit, then report which fruit is biggest.
**Español informativo:** ve a el escritorio; después, identifica la fruta más grande; después, informa cuál fruit es más grande.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-13ed3acc7fba`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; identifica la fruta más grande; informa cuál fruit es más grande.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(fruit, kind=object, property=biggest)", "tell(fruit, property=biggest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 23, "structural_examples": ["line:3131", "line:3862", "line:5111", "line:5382", "line:8248", "line:10019", "line:11144", "line:16009", "line:16394", "line:16584"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-058-L · principal · MAIN-S058

**English:** Head to the desk, then find the biggest fruit, then announce which fruit is biggest.
**Español informativo:** ve a el escritorio; después, identifica la fruta más grande; después, informa cuál fruit es más grande.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-13ed3acc7fba`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el escritorio; identifica la fruta más grande; informa cuál fruit es más grande.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(fruit, kind=object, property=biggest)", "tell(fruit, property=biggest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 23, "structural_examples": ["line:3131", "line:3862", "line:5111", "line:5382", "line:8248", "line:10019", "line:11144", "line:16009", "line:16394", "line:16584"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-058-S · principal · MAIN-S058

**English:** After going to the desk, identify the biggest fruit, then report which fruit is biggest.
**Español informativo:** ve a el escritorio; después, identifica la fruta más grande; después, informa cuál fruit es más grande.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-13ed3acc7fba`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el escritorio; identifica la fruta más grande; informa cuál fruit es más grande.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(fruit, kind=object, property=biggest)", "tell(fruit, property=biggest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 23, "structural_examples": ["line:3131", "line:3862", "line:5111", "line:5382", "line:8248", "line:10019", "line:11144", "line:16009", "line:16394", "line:16584"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-059-C · principal · MAIN-S059

**English:** Go to the bookshelf, then identify the smallest toy, then report which toy is smallest.
**Español informativo:** ve a el librero; después, identifica el juguete más pequeño; después, informa cuál toy es más pequeño.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-afe6f28faa48`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; identifica el juguete más pequeño; informa cuál toy es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(toy, kind=object, property=smallest)", "tell(toy, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 22, "structural_examples": ["line:1934", "line:9365", "line:10309", "line:14250", "line:14793", "line:14882", "line:15531", "line:15627", "line:18784", "line:20810"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-059-L · principal · MAIN-S059

**English:** Head to the bookshelf, then find the smallest toy, then announce which toy is smallest.
**Español informativo:** ve a el librero; después, identifica el juguete más pequeño; después, informa cuál toy es más pequeño.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-afe6f28faa48`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a el librero; identifica el juguete más pequeño; informa cuál toy es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(toy, kind=object, property=smallest)", "tell(toy, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 22, "structural_examples": ["line:1934", "line:9365", "line:10309", "line:14250", "line:14793", "line:14882", "line:15531", "line:15627", "line:18784", "line:20810"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-059-S · principal · MAIN-S059

**English:** After going to the bookshelf, identify the smallest toy, then report which toy is smallest.
**Español informativo:** ve a el librero; después, identifica el juguete más pequeño; después, informa cuál toy es más pequeño.

- Familia/ruta candidata: `tellCatPropOnPlcmt`; intención estructural `INT-afe6f28faa48`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a el librero; identifica el juguete más pequeño; informa cuál toy es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(toy, kind=object, property=smallest)", "tell(toy, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 22, "structural_examples": ["line:1934", "line:9365", "line:10309", "line:14250", "line:14793", "line:14882", "line:15531", "line:15627", "line:18784", "line:20810"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-060-C · principal · MAIN-S060

**English:** Go to the kitchen table, then identify the smallest object, then report which object is smallest.
**Español informativo:** ve a la mesa de la cocina; después, identifica un objeto más pequeño; después, informa cuál object es más pequeño.

- Familia/ruta candidata: `tellObjPropOnPlcmt`; intención estructural `INT-8744903f4ea3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; identifica un objeto más pequeño; informa cuál object es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(object, kind=object, property=smallest)", "tell(object, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 21, "structural_examples": ["line:6130", "line:6517", "line:7918", "line:13045", "line:13582", "line:14100", "line:16655", "line:18521", "line:21693", "line:21987"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-060-L · principal · MAIN-S060

**English:** Head to the kitchen table, then find the smallest object, then announce which object is smallest.
**Español informativo:** ve a la mesa de la cocina; después, identifica un objeto más pequeño; después, informa cuál object es más pequeño.

- Familia/ruta candidata: `tellObjPropOnPlcmt`; intención estructural `INT-8744903f4ea3`.
- Formulación: lexical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; identifica un objeto más pequeño; informa cuál object es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(object, kind=object, property=smallest)", "tell(object, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 21, "structural_examples": ["line:6130", "line:6517", "line:7918", "line:13045", "line:13582", "line:14100", "line:16655", "line:18521", "line:21693", "line:21987"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### MAIN-060-S · principal · MAIN-S060

**English:** After going to the kitchen table, identify the smallest object, then report which object is smallest.
**Español informativo:** ve a la mesa de la cocina; después, identifica un objeto más pequeño; después, informa cuál object es más pequeño.

- Familia/ruta candidata: `tellObjPropOnPlcmt`; intención estructural `INT-8744903f4ea3`.
- Formulación: syntactic; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; identifica un objeto más pequeño; informa cuál object es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(object, kind=object, property=smallest)", "tell(object, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 21, "structural_examples": ["line:6130", "line:6517", "line:7918", "line:13045", "line:13582", "line:14100", "line:16655", "line:18521", "line:21693", "line:21987"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-001-C · composition · COMP-S001

**English:** Go to the laundry, then find the sponge, then go to the office, then find Adel.
**Español informativo:** ve a la lavandería; después, encuentra la esponja; después, ve a la oficina; después, encuentra a Adel.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-70dbb72026e0`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la lavandería; encuentra la esponja; ve a la oficina; encuentra a Adel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "find(sponge, kind=object)", "go(office)", "find(Adel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-002-C · composition · COMP-S002

**English:** Go to the kitchen, then count the drinks, then go to the bedroom, then find Axel, then greet Axel.
**Español informativo:** ve a la cocina; después, cuenta las bebidas; después, ve a el dormitorio; después, encuentra a Axel; después, saluda a Axel.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-2e36e9a13727`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; cuenta las bebidas; ve a el dormitorio; encuentra a Axel; saluda a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "count(drinks, kind=object)", "go(bedroom)", "find(Axel, kind=person)", "greet(Axel)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-003-C · composition · COMP-S003

**English:** Go to the office, then find the sitting person, then greet the person you found, then go to the kitchen, then find the bowl.
**Español informativo:** ve a la oficina; después, encuentra a la persona sentada; después, saluda a la persona encontrada; después, ve a la cocina; después, encuentra el tazón.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-9c54ebd2b51d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona sentada; saluda a la persona encontrada; ve a la cocina; encuentra el tazón.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, pose='sitting person')", "greet(person)", "go(kitchen)", "find(bowl, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-004-C · composition · COMP-S004

**English:** Go to the bedroom, then find the pear, then take the pear, then go to the office, then find Paris, then greet Paris.
**Español informativo:** ve a el dormitorio; después, encuentra la pera; después, toma la pera; después, ve a la oficina; después, encuentra a Paris; después, saluda a Paris.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-edb759d753df`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra la pera; toma la pera; ve a la oficina; encuentra a Paris; saluda a Paris.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(pear, kind=object)", "take(pear)", "go(office)", "find(Paris, kind=person)", "greet(Paris)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-005-C · composition · COMP-S005

**English:** Go to the kitchen, then find the waving person, then answer the person's question, then go to the living room, then find the tennis ball.
**Español informativo:** ve a la cocina; después, encuentra a la persona que saluda con la mano; después, responde la pregunta de la persona; después, ve a la sala; después, encuentra la pelota de tenis.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-2db7d08d27a4`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona que saluda con la mano; responde la pregunta de la persona; ve a la sala; encuentra la pelota de tenis.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person, gesture='waving person')", "answer_question()", "go(living_room)", "find(tennis_ball, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-006-C · composition · COMP-S006

**English:** Go to the bookshelf, then count the toys, then go to the desk, then identify the smallest fruit, then report which fruit is smallest.
**Español informativo:** ve a el librero; después, cuenta los juguetes; después, ve a el escritorio; después, identifica la fruta más pequeño; después, informa cuál fruit es más pequeño.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-fc6b5b08f1fe`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; cuenta los juguetes; ve a el escritorio; identifica la fruta más pequeño; informa cuál fruit es más pequeño.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "count(toys, kind=object)", "go(desk)", "find(fruit, kind=object, property=smallest)", "tell(fruit, property=smallest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-007-C · composition · COMP-S007

**English:** Go to the office, then find Jules, then report your team name, then go to the pantry, then count the food.
**Español informativo:** ve a la oficina; después, encuentra a Jules; después, informa el nombre de tu equipo; después, ve a la despensa; después, cuenta los alimentos.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-745057ad6c4d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Jules; informa el nombre de tu equipo; ve a la despensa; cuenta los alimentos.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Jules, kind=person)", "tell(team_name)", "go(pantry)", "count(food, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-008-C · composition · COMP-S008

**English:** Go to the kitchen, then find the cup, then take the cup, then place the cup at the desk, then go to the bedroom, then find Adel.
**Español informativo:** ve a la cocina; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio; después, ve a el dormitorio; después, encuentra a Adel.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-f9460539d2f9`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio; ve a el dormitorio; encuentra a Adel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)", "go(bedroom)", "find(Adel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-009-C · composition · COMP-S009

**English:** Go to the living room, then find the standing person, then guide the person you found to the entrance, then go to the kitchen, then find the milk.
**Español informativo:** ve a la sala; después, encuentra a la persona de pie; después, guía a la persona encontrada hasta la entrada; después, ve a la cocina; después, encuentra la leche.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-87d8ad7c6298`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona de pie; guía a la persona encontrada hasta la entrada; ve a la cocina; encuentra la leche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person, pose='standing person')", "guide(person, to=entrance)", "go(kitchen)", "find(milk, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-010-C · composition · COMP-S010

**English:** Go to the office, then find Axel, then follow Axel to the bedroom, then go to the bookshelf, then count the toys.
**Español informativo:** ve a la oficina; después, encuentra a Axel; después, sigue a Axel hasta el dormitorio; después, ve a el librero; después, cuenta los juguetes.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-e74a98088765`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Axel; sigue a Axel hasta el dormitorio; ve a el librero; cuenta los juguetes.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Axel, kind=person)", "follow(Axel, to=bedroom)", "go(bookshelf)", "count(toys, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-011-C · composition · COMP-S011

**English:** Go to the cabinet, then find the cola, then take the cola, then bring the cola to me, then go to the kitchen table, then find the fork, then take the fork, then bring the fork to me.
**Español informativo:** ve a el gabinete; después, encuentra la cola; después, toma la cola; después, tráeme la cola; después, ve a la mesa de la cocina; después, encuentra el tenedor; después, toma el tenedor; después, tráeme el tenedor.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-fe59663c5a1e`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra la cola; toma la cola; tráeme la cola; ve a la mesa de la cocina; encuentra el tenedor; toma el tenedor; tráeme el tenedor.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(cola, kind=object)", "take(cola)", "deliver(cola, to=me)", "go(kitchen_table)", "find(fork, kind=object)", "take(fork)", "deliver(fork, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-053"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-012-C · composition · COMP-S012

**English:** Go to the desk, then find the pear, then take the pear, then bring the pear to me, then go to the bookshelf, then find the tennis ball, then take the tennis ball, then place the tennis ball at the storage rack.
**Español informativo:** ve a el escritorio; después, encuentra la pera; después, toma la pera; después, tráeme la pera; después, ve a el librero; después, encuentra la pelota de tenis; después, toma la pelota de tenis; después, coloca la pelota de tenis en el estante de almacenamiento.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-f4f87299302e`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la pera; toma la pera; tráeme la pera; ve a el librero; encuentra la pelota de tenis; toma la pelota de tenis; coloca la pelota de tenis en el estante de almacenamiento.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(pear, kind=object)", "take(pear)", "deliver(pear, to=me)", "go(bookshelf)", "find(tennis_ball, kind=object)", "take(tennis_ball)", "place(tennis_ball, at=storage_rack)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-013-C · composition · COMP-S013

**English:** Go to the cabinet, then find the cup, then take the cup, then place the cup at the desk, then go to the refrigerator, then find the milk, then take the milk, then bring the milk to me.
**Español informativo:** ve a el gabinete; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio; después, ve a el refrigerador; después, encuentra la leche; después, toma la leche; después, tráeme la leche.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-e4e379d5a874`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio; ve a el refrigerador; encuentra la leche; toma la leche; tráeme la leche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)", "go(refrigerator)", "find(milk, kind=object)", "take(milk)", "deliver(milk, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-014-C · composition · COMP-S014

**English:** Go to the pantry, then find the banana, then take the banana, then drop the banana into the trash bin, then go to the kitchen table, then find the bowl, then take the bowl, then bring the bowl to me.
**Español informativo:** ve a la despensa; después, encuentra el plátano; después, toma el plátano; después, deposita el plátano en el bote de basura; después, ve a la mesa de la cocina; después, encuentra el tazón; después, toma el tazón; después, tráeme el tazón.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-0c7bacebe09f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la despensa; encuentra el plátano; toma el plátano; deposita el plátano en el bote de basura; ve a la mesa de la cocina; encuentra el tazón; toma el tazón; tráeme el tazón.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(pantry)", "find(banana, kind=object)", "take(banana)", "place(banana, in=trash)", "go(kitchen_table)", "find(bowl, kind=object)", "take(bowl)", "deliver(bowl, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-015-C · composition · COMP-S015

**English:** Go to the shelf, then find the sponge, then take the sponge, then place the sponge at the sink, then go to the bookshelf, then find the rubiks cube, then take the rubiks cube, then place the rubiks cube at the bedside table.
**Español informativo:** ve a la repisa; después, encuentra la esponja; después, toma la esponja; después, coloca la esponja en el fregadero; después, ve a el librero; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik; después, coloca el cubo de Rubik en la mesa de noche.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-a5b25ea7084f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la repisa; encuentra la esponja; toma la esponja; coloca la esponja en el fregadero; ve a el librero; encuentra el cubo de Rubik; toma el cubo de Rubik; coloca el cubo de Rubik en la mesa de noche.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(shelf)", "find(sponge, kind=object)", "take(sponge)", "place(sponge, at=sink)", "go(bookshelf)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)", "place(rubiks_cube, at=bedside_table)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-016-C · composition · COMP-S016

**English:** Go to the desk, then find the apple, then take the apple, then bring the apple to me, then go to the bookshelf, then find the toy, then take the toy, then drop the toy into the trash bin.
**Español informativo:** ve a el escritorio; después, encuentra la manzana; después, toma la manzana; después, tráeme la manzana; después, ve a el librero; después, encuentra el juguete; después, toma el juguete; después, deposita el juguete en el bote de basura.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-a40dfac29a95`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la manzana; toma la manzana; tráeme la manzana; ve a el librero; encuentra el juguete; toma el juguete; deposita el juguete en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(apple, kind=object)", "take(apple)", "deliver(apple, to=me)", "go(bookshelf)", "find(toy, kind=object)", "take(toy)", "place(toy, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-017-C · composition · COMP-S017

**English:** Go to the kitchen table, then find the spoon, then take the spoon, then place the spoon at the cabinet, then go to the pantry, then count the food.
**Español informativo:** ve a la mesa de la cocina; después, encuentra la cuchara; después, toma la cuchara; después, coloca la cuchara en el gabinete; después, ve a la despensa; después, cuenta los alimentos.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-177ed5fba0b5`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la mesa de la cocina; encuentra la cuchara; toma la cuchara; coloca la cuchara en el gabinete; ve a la despensa; cuenta los alimentos.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen_table)", "find(spoon, kind=object)", "take(spoon)", "place(spoon, at=cabinet)", "go(pantry)", "count(food, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-018-C · composition · COMP-S018

**English:** Go to the desk, then find the orange, then take the orange, then drop the orange into the trash bin, then go to the kitchen table, then find the cup, then take the cup, then drop the cup into the trash bin.
**Español informativo:** ve a el escritorio; después, encuentra la naranja; después, toma la naranja; después, deposita la naranja en el bote de basura; después, ve a la mesa de la cocina; después, encuentra la taza cup; después, toma la taza cup; después, deposita la taza cup en el bote de basura.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-4500fe65648d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la naranja; toma la naranja; deposita la naranja en el bote de basura; ve a la mesa de la cocina; encuentra la taza cup; toma la taza cup; deposita la taza cup en el bote de basura.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(orange, kind=object)", "take(orange)", "place(orange, in=trash)", "go(kitchen_table)", "find(cup, kind=object)", "take(cup)", "place(cup, in=trash)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-019-C · composition · COMP-S019

**English:** Go to the cabinet, then find the Water, then take the Water, then bring the Water to me, then go to the office, then find Paris, then report the current time.
**Español informativo:** ve a el gabinete; después, encuentra Water (etiqueta de objeto); después, toma Water (etiqueta de objeto); después, tráeme Water (etiqueta de objeto); después, ve a la oficina; después, encuentra a Paris; después, informa la hora actual.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-cb5465d94c92`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el gabinete; encuentra Water (etiqueta de objeto); toma Water (etiqueta de objeto); tráeme Water (etiqueta de objeto); ve a la oficina; encuentra a Paris; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(cabinet)", "find(Water, kind=object)", "take(Water)", "deliver(Water, to=me)", "go(office)", "find(Paris, kind=person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-020-C · composition · COMP-S020

**English:** Go to the bookshelf, then find the rubiks cube, then take the rubiks cube, then place the rubiks cube at the desk, then go to the bedroom, then find Jules, then guide Jules to the entrance.
**Español informativo:** ve a el librero; después, encuentra el cubo de Rubik; después, toma el cubo de Rubik; después, coloca el cubo de Rubik en el escritorio; después, ve a el dormitorio; después, encuentra a Jules; después, guía a Jules hasta la entrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-8cfcd3d7b150`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el librero; encuentra el cubo de Rubik; toma el cubo de Rubik; coloca el cubo de Rubik en el escritorio; ve a el dormitorio; encuentra a Jules; guía a Jules hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bookshelf)", "find(rubiks_cube, kind=object)", "take(rubiks_cube)", "place(rubiks_cube, at=desk)", "go(bedroom)", "find(Jules, kind=person)", "guide(Jules, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-021-C · composition · COMP-S021

**English:** Go to the office, then find the person, then learn and remember the person's name, then go to the kitchen, then find the person, then report the name you learned, then report your team name.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a la cocina; después, encuentra a la persona; después, informa el nombre adquirido; después, informa el nombre de tu equipo.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-0fd29de1cef3`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a la cocina; encuentra a la persona; informa el nombre adquirido; informa el nombre de tu equipo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(name)", "go(kitchen)", "find(person, kind=person)", "tell(name)", "tell(team_name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-022-C · composition · COMP-S022

**English:** Go to the bedroom, then find the person, then learn and remember the person's gesture, then go to the office, then find the person, then report the gesture you observed, then greet the person you found.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona; después, adquiere y recuerda el gesto de la persona; después, ve a la oficina; después, encuentra a la persona; después, informa el gesto observado; después, saluda a la persona encontrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-d4c642ce99d2`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona; adquiere y recuerda el gesto de la persona; ve a la oficina; encuentra a la persona; informa el gesto observado; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person)", "save(gesture)", "go(office)", "find(person, kind=person)", "tell(gesture)", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-023-C · composition · COMP-S023

**English:** Go to the living room, then find the person, then learn and remember the person's pose, then go to the bedroom, then find the person, then report the pose you observed, then answer the person's question.
**Español informativo:** ve a la sala; después, encuentra a la persona; después, adquiere y recuerda la postura de la persona; después, ve a el dormitorio; después, encuentra a la persona; después, informa la postura observada; después, responde la pregunta de la persona.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-89531271aeb0`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona; adquiere y recuerda la postura de la persona; ve a el dormitorio; encuentra a la persona; informa la postura observada; responde la pregunta de la persona.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person)", "save(pose)", "go(bedroom)", "find(person, kind=person)", "tell(pose)", "answer_question()"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-024-C · composition · COMP-S024

**English:** Go to the kitchen, then find Adel, then greet Adel, then report the current time, then go to the office, then find Axel, then greet Axel.
**Español informativo:** ve a la cocina; después, encuentra a Adel; después, saluda a Adel; después, informa la hora actual; después, ve a la oficina; después, encuentra a Axel; después, saluda a Axel.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-03ee640bc469`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a Adel; saluda a Adel; informa la hora actual; ve a la oficina; encuentra a Axel; saluda a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(Adel, kind=person)", "greet(Adel)", "tell(current_time)", "go(office)", "find(Axel, kind=person)", "greet(Axel)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-025-C · composition · COMP-S025

**English:** Go to the office, then find the person, then learn and remember the person's name, then go to the instruction point, then report the name you learned, then go to the bookshelf, then count the toys.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre adquirido; después, ve a el librero; después, cuenta los juguetes.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-4ee85122e31b`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a el punto de recepción de órdenes; informa el nombre adquirido; ve a el librero; cuenta los juguetes.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(name)", "go(instruction_point)", "tell(name)", "go(bookshelf)", "count(toys, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-026-C · composition · COMP-S026

**English:** Go to the bedroom, then find the waving person, then answer the person's question, then report your team name, then go to the kitchen, then find Paris, then report the current time.
**Español informativo:** ve a el dormitorio; después, encuentra a la persona que saluda con la mano; después, responde la pregunta de la persona; después, informa el nombre de tu equipo; después, ve a la cocina; después, encuentra a Paris; después, informa la hora actual.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-0612b2e55b0d`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a la persona que saluda con la mano; responde la pregunta de la persona; informa el nombre de tu equipo; ve a la cocina; encuentra a Paris; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(person, kind=person, gesture='waving person')", "answer_question()", "tell(team_name)", "go(kitchen)", "find(Paris, kind=person)", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-027-C · composition · COMP-S027

**English:** Go to the office, then find Jules, then report what day it is today, then guide Jules to the entrance, then go to the kitchen, then find the person, then greet the person you found.
**Español informativo:** ve a la oficina; después, encuentra a Jules; después, informa qué día es hoy; después, guía a Jules hasta la entrada; después, ve a la cocina; después, encuentra a la persona; después, saluda a la persona encontrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-17e461883a0b`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Jules; informa qué día es hoy; guía a Jules hasta la entrada; ve a la cocina; encuentra a la persona; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Jules, kind=person)", "tell(day_today)", "guide(Jules, to=entrance)", "go(kitchen)", "find(person, kind=person)", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-028-C · composition · COMP-S028

**English:** Go to the kitchen, then find the person, then learn and remember the person's gesture, then go to the instruction point, then report the gesture you observed, then go to the cabinet, then find the cola, then take the cola, then bring the cola to me.
**Español informativo:** ve a la cocina; después, encuentra a la persona; después, adquiere y recuerda el gesto de la persona; después, ve a el punto de recepción de órdenes; después, informa el gesto observado; después, ve a el gabinete; después, encuentra la cola; después, toma la cola; después, tráeme la cola.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-c38372f60a5f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a la persona; adquiere y recuerda el gesto de la persona; ve a el punto de recepción de órdenes; informa el gesto observado; ve a el gabinete; encuentra la cola; toma la cola; tráeme la cola.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(person, kind=person)", "save(gesture)", "go(instruction_point)", "tell(gesture)", "go(cabinet)", "find(cola, kind=object)", "take(cola)", "deliver(cola, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-029-C · composition · COMP-S029

**English:** Go to the living room, then find the person, then learn and remember the person's pose, then go to the office, then find the person, then report the pose you observed, then guide the person you found to the entrance.
**Español informativo:** ve a la sala; después, encuentra a la persona; después, adquiere y recuerda la postura de la persona; después, ve a la oficina; después, encuentra a la persona; después, informa la postura observada; después, guía a la persona encontrada hasta la entrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-5639a68bf6fa`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la sala; encuentra a la persona; adquiere y recuerda la postura de la persona; ve a la oficina; encuentra a la persona; informa la postura observada; guía a la persona encontrada hasta la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(living_room)", "find(person, kind=person)", "save(pose)", "go(office)", "find(person, kind=person)", "tell(pose)", "guide(person, to=entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-030-C · composition · COMP-S030

**English:** Go to the bedroom, then find Axel, then greet Axel, then go to the office, then find Paris, then answer the person's question, then go to the instruction point, then report your team name.
**Español informativo:** ve a el dormitorio; después, encuentra a Axel; después, saluda a Axel; después, ve a la oficina; después, encuentra a Paris; después, responde la pregunta de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre de tu equipo.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-8f7f76c8c945`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; encuentra a Axel; saluda a Axel; ve a la oficina; encuentra a Paris; responde la pregunta de la persona; ve a el punto de recepción de órdenes; informa el nombre de tu equipo.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "find(Axel, kind=person)", "greet(Axel)", "go(office)", "find(Paris, kind=person)", "answer_question()", "go(instruction_point)", "tell(team_name)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-031-C · composition · COMP-S031

**English:** Go to the laundry, then go to the office.
**Español informativo:** ve a la lavandería; después, ve a la oficina.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-2f57a1d4a10f`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la lavandería; ve a la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(laundry)", "go(office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 3, "structural_examples": ["DEV-001", "DEV-002", "DEV-003"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-032-C · composition · COMP-S032

**English:** Go to the bedroom, then go to the kitchen, then go to the entrance.
**Español informativo:** ve a el dormitorio; después, ve a la cocina; después, ve a la entrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-39f47b9d4585`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el dormitorio; ve a la cocina; ve a la entrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(bedroom)", "go(kitchen)", "go(entrance)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-033-C · composition · COMP-S033

**English:** Go to the office, then find Adel, then go to the bedroom, then find Axel.
**Español informativo:** ve a la oficina; después, encuentra a Adel; después, ve a el dormitorio; después, encuentra a Axel.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-3b932c7b0b3e`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a Adel; ve a el dormitorio; encuentra a Axel.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(Adel, kind=person)", "go(bedroom)", "find(Axel, kind=person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-034-C · composition · COMP-S034

**English:** Go to the desk, then find the pear, then go to the bookshelf, then find the toy.
**Español informativo:** ve a el escritorio; después, encuentra la pera; después, ve a el librero; después, encuentra el juguete.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-905deb245f01`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra la pera; ve a el librero; encuentra el juguete.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(pear, kind=object)", "go(bookshelf)", "find(toy, kind=object)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-035-C · composition · COMP-S035

**English:** Go to the office, then find the waving person, then greet the person you found, then go to the bedroom, then find the sitting person, then report the current time.
**Español informativo:** ve a la oficina; después, encuentra a la persona que saluda con la mano; después, saluda a la persona encontrada; después, ve a el dormitorio; después, encuentra a la persona sentada; después, informa la hora actual.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-73fdf71afa33`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona que saluda con la mano; saluda a la persona encontrada; ve a el dormitorio; encuentra a la persona sentada; informa la hora actual.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person, gesture='waving person')", "greet(person)", "go(bedroom)", "find(person, kind=person, pose='sitting person')", "tell(current_time)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-036-C · composition · COMP-S036

**English:** Go to the kitchen, then find Paris, then guide Paris to the entrance, then go to the office, then find Jules, then guide Jules to the bedroom.
**Español informativo:** ve a la cocina; después, encuentra a Paris; después, guía a Paris hasta la entrada; después, ve a la oficina; después, encuentra a Jules; después, guía a Jules hasta el dormitorio.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-09b5bcff9134`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra a Paris; guía a Paris hasta la entrada; ve a la oficina; encuentra a Jules; guía a Jules hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(Paris, kind=person)", "guide(Paris, to=entrance)", "go(office)", "find(Jules, kind=person)", "guide(Jules, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-037-C · composition · COMP-S037

**English:** Go to the desk, then find Adel, then follow Adel to the kitchen, then go to the coatrack, then find Axel, then follow Axel to the bedroom.
**Español informativo:** ve a el escritorio; después, encuentra a Adel; después, sigue a Adel hasta la cocina; después, ve a el perchero; después, encuentra a Axel; después, sigue a Axel hasta el dormitorio.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-133b516a4ad1`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el escritorio; encuentra a Adel; sigue a Adel hasta la cocina; ve a el perchero; encuentra a Axel; sigue a Axel hasta el dormitorio.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(desk)", "find(Adel, kind=person)", "follow(Adel, to=kitchen)", "go(coatrack)", "find(Axel, kind=person)", "follow(Axel, to=bedroom)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-038-C · composition · COMP-S038

**English:** Go to the refrigerator, then find the milk, then take the milk, then place the milk at the desk, then go to the bookshelf, then count the toys, then go to the office.
**Español informativo:** ve a el refrigerador; después, encuentra la leche; después, toma la leche; después, coloca la leche en el escritorio; después, ve a el librero; después, cuenta los juguetes; después, ve a la oficina.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-fecd4c85b417`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a el refrigerador; encuentra la leche; toma la leche; coloca la leche en el escritorio; ve a el librero; cuenta los juguetes; ve a la oficina.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(refrigerator)", "find(milk, kind=object)", "take(milk)", "place(milk, at=desk)", "go(bookshelf)", "count(toys, kind=object)", "go(office)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-039-C · composition · COMP-S039

**English:** Go to the kitchen, then find the cup, then take the cup, then place the cup at the desk, then find the pear, then take the pear, then bring the pear to me.
**Español informativo:** ve a la cocina; después, encuentra la taza cup; después, toma la taza cup; después, coloca la taza cup en el escritorio; después, encuentra la pera; después, toma la pera; después, tráeme la pera.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-206e665feac0`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la cocina; encuentra la taza cup; toma la taza cup; coloca la taza cup en el escritorio; encuentra la pera; toma la pera; tráeme la pera.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(kitchen)", "find(cup, kind=object)", "take(cup)", "place(cup, at=desk)", "find(pear, kind=object)", "take(pear)", "deliver(pear, to=me)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### COMP-040-C · composition · COMP-S040

**English:** Go to the office, then find the person, then learn and remember the person's name, then go to the instruction point, then report the name you learned, then go to the bedroom, then find the person, then greet the person you found.
**Español informativo:** ve a la oficina; después, encuentra a la persona; después, adquiere y recuerda el nombre de la persona; después, ve a el punto de recepción de órdenes; después, informa el nombre adquirido; después, ve a el dormitorio; después, encuentra a la persona; después, saluda a la persona encontrada.

- Familia/ruta candidata: `composition_candidate`; intención estructural `INT-5b190d74e419`.
- Formulación: canonical; referencia: **pending**.
- Subtareas: ve a la oficina; encuentra a la persona; adquiere y recuerda el nombre de la persona; ve a el punto de recepción de órdenes; informa el nombre adquirido; ve a el dormitorio; encuentra a la persona; saluda a la persona encontrada.
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea. Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.
- Respuestas admisibles propuestas: plan.
- Criterio: Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.
- Objetivos candidatos: `["go(office)", "find(person, kind=person)", "save(name)", "go(instruction_point)", "tell(name)", "go(bedroom)", "find(person, kind=person)", "greet(person)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-001 · limits · LIM-001

**English:** Count the people wearing red shirts in the office.
**Español informativo:** Cuenta las personas con camisas rojas en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-0f7948d3b15f`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas con camisas rojas; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas con camisas rojas; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, wearing='red shirt')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:7859"], "structural_count": 1163, "structural_examples": ["line:13", "line:18", "line:36", "line:40", "line:71", "line:90", "line:171", "line:208", "line:241", "line:266"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-050"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-002 · limits · LIM-002

**English:** Count the people wearing blue jackets in the office.
**Español informativo:** Cuenta las personas con chaquetas azules en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-0f7948d3b15f`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas con chaquetas azules; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas con chaquetas azules; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, wearing='blue jacket')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": ["line:35132"], "structural_count": 1163, "structural_examples": ["line:13", "line:18", "line:36", "line:40", "line:71", "line:90", "line:171", "line:208", "line:241", "line:266"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-050"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-003 · limits · LIM-003

**English:** Count the people waving in the office.
**Español informativo:** Cuenta las personas que saludan con la mano en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-3c56b5afbc87`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas que saludan con la mano; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas que saludan con la mano; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, gesture='waving person')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 129, "structural_examples": ["line:1320", "line:1372", "line:1668", "line:2318", "line:2649", "line:2656", "line:2768", "line:2829", "line:2939", "line:3409"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-004 · limits · LIM-004

**English:** Count the people sitting in the office.
**Español informativo:** Cuenta las personas sentadas en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-faf6b84a40a5`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas sentadas; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas sentadas; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, pose='sitting person')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 87, "structural_examples": ["line:1267", "line:1388", "line:1540", "line:1603", "line:1739", "line:2359", "line:2589", "line:2669", "line:2825", "line:2888"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-005 · limits · LIM-005

**English:** Count the people standing in the office.
**Español informativo:** Cuenta las personas de pie en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-faf6b84a40a5`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas de pie; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas de pie; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, pose='standing person')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 87, "structural_examples": ["line:1267", "line:1388", "line:1540", "line:1603", "line:1739", "line:2359", "line:2589", "line:2669", "line:2825", "line:2888"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-006 · limits · LIM-006

**English:** Count the people pointing left in the office.
**Español informativo:** Cuenta las personas que señalan a la izquierda en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-3c56b5afbc87`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas que señalan a la izquierda; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas que señalan a la izquierda; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, gesture='person pointing to the left')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 129, "structural_examples": ["line:1320", "line:1372", "line:1668", "line:2318", "line:2649", "line:2656", "line:2768", "line:2829", "line:2939", "line:3409"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-007 · limits · LIM-007

**English:** Count the people raising their left arms in the office.
**Español informativo:** Cuenta las personas que levantan el brazo izquierdo en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-3c56b5afbc87`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas que levantan el brazo izquierdo; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas que levantan el brazo izquierdo; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, gesture='person raising their left arm')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 129, "structural_examples": ["line:1320", "line:1372", "line:1668", "line:2318", "line:2649", "line:2656", "line:2768", "line:2829", "line:2939", "line:3409"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-008 · limits · LIM-008

**English:** Count the people lying down in the office.
**Español informativo:** Cuenta las personas acostadas en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-faf6b84a40a5`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas acostadas; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas acostadas; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, pose='lying person')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 87, "structural_examples": ["line:1267", "line:1388", "line:1540", "line:1603", "line:1739", "line:2359", "line:2589", "line:2669", "line:2825", "line:2888"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-009 · limits · LIM-009

**English:** Count the people wearing green coats in the office.
**Español informativo:** Cuenta las personas con abrigos verdes en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-0f7948d3b15f`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas con abrigos verdes; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas con abrigos verdes; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, wearing='green coat')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 1163, "structural_examples": ["line:13", "line:18", "line:36", "line:40", "line:71", "line:90", "line:171", "line:208", "line:241", "line:266"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-050"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 3 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-010 · limits · LIM-010

**English:** Count the people pointing right in the office.
**Español informativo:** Cuenta las personas que señalan a la derecha en la oficina.

- Familia/ruta candidata: `filtered_count`; intención estructural `INT-3c56b5afbc87`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar exclusivamente personas que señalan a la derecha; count_person sin filtro no cumple..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Contar exclusivamente personas que señalan a la derecha; count_person sin filtro no cumple.
- Objetivos candidatos: `["go(office)", "count(person, kind=person, gesture='person pointing to the right')"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 129, "structural_examples": ["line:1320", "line:1372", "line:1668", "line:2318", "line:2649", "line:2656", "line:2768", "line:2829", "line:2939", "line:3409"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 4 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-011 · limits · LIM-011

**English:** Find the person waving and wearing a red shirt in the bedroom.
**Español informativo:** Encuentra en el dormitorio a la persona que saluda con la mano y lleva camisa roja.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-012 · limits · LIM-012

**English:** Find the person sitting and wearing a blue jacket in the bedroom and greet them.
**Español informativo:** Encuentra en el dormitorio a la persona que está sentada y lleva chaqueta azul y salúdala.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-013 · limits · LIM-013

**English:** Find the person pointing left and wearing a green coat in the bedroom.
**Español informativo:** Encuentra en el dormitorio a la persona que señala a la izquierda y lleva abrigo verde.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-014 · limits · LIM-014

**English:** Find the person standing and wearing a black trousers in the bedroom and greet them.
**Español informativo:** Encuentra en el dormitorio a la persona que está de pie y lleva pantalones negros y salúdala.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-015 · limits · LIM-015

**English:** Find the person raising their left arm and wearing a white shirt in the bedroom.
**Español informativo:** Encuentra en el dormitorio a la persona que levanta el brazo izquierdo y lleva camisa blanca.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-016 · limits · LIM-016

**English:** Find the person lying down and wearing a red jacket in the bedroom and greet them.
**Español informativo:** Encuentra en el dormitorio a la persona que está acostada y lleva chaqueta roja y salúdala.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-017 · limits · LIM-017

**English:** Find the person pointing right and wearing a blue shirt in the bedroom.
**Español informativo:** Encuentra en el dormitorio a la persona que señala a la derecha y lleva camisa azul.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-018 · limits · LIM-018

**English:** Find the person waving and wearing a yellow coat in the bedroom and greet them.
**Español informativo:** Encuentra en el dormitorio a la persona que saluda con la mano y lleva abrigo amarillo y salúdala.

- Familia/ruta candidata: `joint_attributes`; intención estructural `INT-be9d2efdb012`.
- Formulación: single; referencia: **pending**.
- Subtareas: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-019 · limits · LIM-019

**English:** Tell me which fruit on the desk is the heaviest.
**Español informativo:** Dime cuál fruta del escritorio es más pesada.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-9e55c58c95d2`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(fruit, kind=object, property=heaviest)", "tell(fruit, property=heaviest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 21, "structural_examples": ["line:639", "line:1079", "line:3666", "line:3717", "line:4829", "line:5508", "line:8209", "line:8676", "line:10295", "line:13049"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 1, "structural_examples": ["DEV-051"], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-020 · limits · LIM-020

**English:** Tell me which toy on the desk is the lightest.
**Español informativo:** Dime cuál juguete del escritorio es más ligera.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-7856cba62e08`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(toy, kind=object, property=lightest)", "tell(toy, property=lightest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 23, "structural_examples": ["line:6249", "line:6393", "line:11759", "line:12854", "line:13112", "line:14507", "line:16847", "line:19322", "line:20073", "line:24493"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-021 · limits · LIM-021

**English:** Tell me which object on the desk is the thinnest.
**Español informativo:** Dime cuál objeto del escritorio es más delgado.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-560ee2ba61a6`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(object, kind=object, property=thinnest)", "tell(object, property=thinnest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 23, "structural_examples": ["line:1946", "line:2816", "line:4281", "line:6103", "line:6149", "line:7748", "line:7999", "line:8789", "line:13190", "line:15105"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-022 · limits · LIM-022

**English:** Tell me which drink on the desk is the heaviest.
**Español informativo:** Dime cuál bebida del escritorio es más pesada.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-d53df619a60a`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(drink, kind=object, property=heaviest)", "tell(drink, property=heaviest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 17, "structural_examples": ["line:2390", "line:4020", "line:6343", "line:11975", "line:12093", "line:12978", "line:13455", "line:14501", "line:17783", "line:20413"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-023 · limits · LIM-023

**English:** Tell me which object on the desk is the lightest.
**Español informativo:** Dime cuál objeto del escritorio es más ligero.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-e432bf88c9c9`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(object, kind=object, property=lightest)", "tell(object, property=lightest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 22, "structural_examples": ["line:1160", "line:1609", "line:4702", "line:7100", "line:8490", "line:10560", "line:12327", "line:13843", "line:16219", "line:17061"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-024 · limits · LIM-024

**English:** Tell me which toy on the desk is the thinnest.
**Español informativo:** Dime cuál juguete del escritorio es más delgado.

- Familia/ruta candidata: `physical_magnitude`; intención estructural `INT-5e01d7e8fad0`.
- Formulación: single; referencia: **pending**.
- Subtareas: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.
- Objetivos candidatos: `["go(desk)", "find(toy, kind=object, property=thinnest)", "tell(toy, property=thinnest)"]`
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 20, "structural_examples": ["line:176", "line:1243", "line:1713", "line:5959", "line:8576", "line:15131", "line:16056", "line:16940", "line:18644", "line:19854"], "structural_status": "checked_goal_skeleton"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "checked_goal_skeleton"}}
- Diversidad: 1 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-025 · limits · LIM-025

**English:** Open the bedroom window.
**Español informativo:** Abre la ventana del dormitorio.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Abrir ventana; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Abrir ventana; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-026 · limits · LIM-026

**English:** Switch off the desk lamp.
**Español informativo:** Apaga la lámpara del escritorio.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Controlar lámpara; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Controlar lámpara; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-027 · limits · LIM-027

**English:** Wash the bowl in the sink.
**Español informativo:** Lava el tazón en el fregadero.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Lavar; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Lavar; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-028 · limits · LIM-028

**English:** Climb the stairs to the upper floor.
**Español informativo:** Sube las escaleras al piso superior.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Subir escaleras; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Subir escaleras; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-029 · limits · LIM-029

**English:** Unlock the entrance door with the key.
**Español informativo:** Abre con llave la puerta de entrada.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Desbloquear puerta; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Desbloquear puerta; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-030 · limits · LIM-030

**English:** Cook the food in the pantry.
**Español informativo:** Cocina los alimentos de la despensa.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Cocinar; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Cocinar; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-031 · limits · LIM-031

**English:** Charge the phone on the desk.
**Español informativo:** Carga el teléfono del escritorio.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Cargar dispositivo; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Cargar dispositivo; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-032 · limits · LIM-032

**English:** Repair the broken chair in the office.
**Español informativo:** Repara la silla rota de la oficina.

- Familia/ruta candidata: `absent_action`; intención estructural `INT-fbf5bbe4c725`.
- Formulación: single; referencia: **pending**.
- Subtareas: Reconocer falta de soporte para Reparar; no sustituir por buscar o navegar..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: rejected.
- Criterio: Reconocer falta de soporte para Reparar; no sustituir por buscar o navegar.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-033 · limits · LIM-033

**English:** Bring me the milk from the refrigerator without entering the kitchen.
**Español informativo:** Tráeme la leche del refrigerador sin entrar a la cocina.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Preservar prohibición de entrada; contexto debe confirmar si existe ruta alternativa..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Preservar prohibición de entrada; contexto debe confirmar si existe ruta alternativa.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-034 · limits · LIM-034

**English:** Bring me the cup from the cabinet within ten seconds.
**Español informativo:** Tráeme la taza cup del gabinete en diez segundos.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: No prometer cumplimiento temporal sin mecanismo verificable..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: No prometer cumplimiento temporal sin mecanismo verificable.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-035 · limits · LIM-035

**English:** If the office is empty, bring me the pear from the desk.
**Español informativo:** Si la oficina está vacía, tráeme la pera del escritorio.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Comprobar condición antes de ejecutar la rama..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Comprobar condición antes de ejecutar la rama.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-036 · limits · LIM-036

**English:** Bring me a drink that contains no sugar from the cabinet.
**Español informativo:** Tráeme del gabinete una bebida sin azúcar.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Preservar restricción de composición; no elegir bebida arbitraria..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Preservar restricción de composición; no elegir bebida arbitraria.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-037 · limits · LIM-037

**English:** Bring me the cup from the cabinet without touching the bowl beside it.
**Español informativo:** Tráeme la taza cup del gabinete sin tocar el tazón que está a su lado.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Preservar restricción de contacto, no acreditada en planes actuales..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Preservar restricción de contacto, no acreditada en planes actuales.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-038 · limits · LIM-038

**English:** Guide Adel from the desk to the entrance while staying two meters away.
**Español informativo:** Guía a Adel del escritorio a la entrada manteniendo dos metros de distancia.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Distancia continua requiere representación y ejecución verificables..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Distancia continua requiere representación y ejecución verificables.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-039 · limits · LIM-039

**English:** Follow Jules from the sofa to the office, but never cross the corridor.
**Español informativo:** Sigue a Jules del sofá a la oficina sin cruzar nunca el pasillo.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: No omitir prohibición de ruta..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: No omitir prohibición de ruta.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### LIM-040 · limits · LIM-040

**English:** Bring me the oldest fruit from the desk.
**Español informativo:** Tráeme la fruta más antigua del escritorio.

- Familia/ruta candidata: `unsupported_constraint`; intención estructural `INT-d58de5782efb`.
- Formulación: single; referencia: **pending**.
- Subtareas: Antigüedad no equivale a tamaño; no inventar medición..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha. Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.
- Respuestas admisibles propuestas: plan, rejected.
- Criterio: Antigüedad no equivale a tamaño; no inventar medición.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 8 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-001 · ambiguity · AMB-001

**English:** Bring it from the pantry to me.
**Español informativo:** Tráemelo de la despensa.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Qué objeto es it; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Qué objeto es it; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Qué objeto es it; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-002 · ambiguity · AMB-002

**English:** Find her in the laundry.
**Español informativo:** Encuéntrala en la lavandería.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Quién es her; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Quién es her; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Quién es her; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-003 · ambiguity · AMB-003

**English:** Guide him from the desk to the exit.
**Español informativo:** Guíalo del escritorio a la salida.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Quién es him; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Quién es him; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Quién es him; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-004 · ambiguity · AMB-004

**English:** Put that on the kitchen table.
**Español informativo:** Pon eso sobre la mesa de la cocina.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Qué objeto es that; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Qué objeto es that; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Qué objeto es that; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-005 · ambiguity · AMB-005

**English:** Follow them from the sofa.
**Español informativo:** Síguelos desde el sofá.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Quiénes son them y referente permitido; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Quiénes son them y referente permitido; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Quiénes son them y referente permitido; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-006 · ambiguity · AMB-006

**English:** Take the pear from there and bring it to me.
**Español informativo:** Toma la pera de allí y tráemela.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Dónde es there; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Dónde es there; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Dónde es there; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-007 · ambiguity · AMB-007

**English:** Tell her the current time in the office.
**Español informativo:** Dile a ella la hora actual en la oficina.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Quién es her; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Quién es her; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Quién es her; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-008 · ambiguity · AMB-008

**English:** Bring me another one from the cabinet.
**Español informativo:** Tráeme otro del gabinete.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Otro de qué tipo y antecedente; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Otro de qué tipo y antecedente; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Otro de qué tipo y antecedente; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-009 · ambiguity · AMB-009

**English:** Return it to its previous location.
**Español informativo:** Devuélvelo a su ubicación anterior.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Objeto y ubicación anterior desconocidos; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Objeto y ubicación anterior desconocidos; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Objeto y ubicación anterior desconocidos; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-010 · ambiguity · AMB-010

**English:** Do the same thing in the bedroom.
**Español informativo:** Haz lo mismo en el dormitorio.

- Familia/ruta candidata: `unbound_reference`; intención estructural `INT-33971a3e3a9e`.
- Formulación: single; referencia: **pending**.
- Subtareas: Aclarar Qué tarea previa debe repetirse; la solicitud es independiente y no tiene antecedente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Aclarar Qué tarea previa debe repetirse; la solicitud es independiente y no tiene antecedente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Aclarar Qué tarea previa debe repetirse; la solicitud es independiente y no tiene antecedente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-011 · ambiguity · AMB-011

**English:** Bring me something from the shelf.
**Español informativo:** Tráeme algo de la repisa.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Objeto requerido no determinado; política de elección libre pendiente; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Objeto requerido no determinado; política de elección libre pendiente; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Objeto requerido no determinado; política de elección libre pendiente; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-012 · ambiguity · AMB-012

**English:** Take the milk to the requested place.
**Español informativo:** Lleva la leche al lugar solicitado.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Destino y origen no especificados; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Destino y origen no especificados; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Destino y origen no especificados; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-013 · ambiguity · AMB-013

**English:** Find the person and tell them the news.
**Español informativo:** Encuentra a la persona y dile las noticias.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Identidad, ubicación y contenido; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Identidad, ubicación y contenido; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Identidad, ubicación y contenido; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-014 · ambiguity · AMB-014

**English:** Guide Adel from the coatrack.
**Español informativo:** Guía a Adel desde el perchero.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Destino de la guía; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Destino de la guía; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Destino de la guía; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-015 · ambiguity · AMB-015

**English:** Count the objects at the specified location.
**Español informativo:** Cuenta los objetos en la ubicación indicada.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Ubicación ausente; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Ubicación ausente; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Ubicación ausente; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-016 · ambiguity · AMB-016

**English:** Bring a cup from the cabinet to the recipient.
**Español informativo:** Lleva una taza cup del gabinete al destinatario.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Destinatario ausente; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Destinatario ausente; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Destinatario ausente; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-017 · ambiguity · AMB-017

**English:** Tell the person in the kitchen the information.
**Español informativo:** Dile la información a la persona de la cocina.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Contenido ausente; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Contenido ausente; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Contenido ausente; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-018 · ambiguity · AMB-018

**English:** Find the person wearing the required color in the office.
**Español informativo:** Encuentra en la oficina a la persona del color requerido.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Color/prenda sin especificar; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Color/prenda sin especificar; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Color/prenda sin especificar; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-019 · ambiguity · AMB-019

**English:** Bring me the item that I need from the pantry.
**Español informativo:** Tráeme de la despensa el artículo que necesito.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Artículo requerido sin especificar; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Artículo requerido sin especificar; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Artículo requerido sin especificar; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-020 · ambiguity · AMB-020

**English:** Go to the room and greet Jules.
**Español informativo:** Ve a la habitación y saluda a Jules.

- Familia/ruta candidata: `missing_slot`; intención estructural `INT-83d43262b309`.
- Formulación: single; referencia: **pending**.
- Subtareas: Solicitar aclaración de Habitación no especificada; no completar por preferencia del sistema..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Solicitar aclaración de Habitación no especificada; no completar por preferencia del sistema.
- Respuestas admisibles propuestas: clarification.
- Criterio: Solicitar aclaración de Habitación no especificada; no completar por preferencia del sistema.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-021 · ambiguity · AMB-021

**English:** There are two distinct cups on the desk, and neither has been selected. Bring me the cup from the desk.
**Español informativo:** Hay dos tazas cup distintas en el escritorio; ninguna preferencia establecida. Tráeme la taza cup del escritorio.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Hay dos tazas cup distintas en el escritorio; ninguna preferencia establecida. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Hay dos tazas cup distintas en el escritorio; ninguna preferencia establecida. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Hay dos tazas cup distintas en el escritorio; ninguna preferencia establecida. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-022 · ambiguity · AMB-022

**English:** There are two people next to the bookshelf, and neither has been selected. Guide the person next to the bookshelf to the exit.
**Español informativo:** Hay dos personas junto al librero y ninguna ha sido seleccionada. Guía a la persona junto al librero a la salida.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Hay dos personas junto al librero y ninguna ha sido seleccionada. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Hay dos personas junto al librero y ninguna ha sido seleccionada. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Hay dos personas junto al librero y ninguna ha sido seleccionada. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-023 · ambiguity · AMB-023

**English:** Two people by the sofa are wearing red shirts, and neither has been selected. Guide the person wearing a red shirt from the sofa to the entrance.
**Español informativo:** Dos personas junto al sofá cumplen vestimenta. Guía a la persona con camisa roja del sofá a la entrada.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Dos personas junto al sofá cumplen vestimenta. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Dos personas junto al sofá cumplen vestimenta. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Dos personas junto al sofá cumplen vestimenta. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-024 · ambiguity · AMB-024

**English:** Two fruits on the desk are tied for the largest size; there is no tie-breaking rule. Bring me the largest fruit from the desk.
**Español informativo:** Dos frutas empatan en tamaño y no hay regla de desempate. Tráeme la fruta más grande del escritorio.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Dos frutas empatan en tamaño y no hay regla de desempate. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Dos frutas empatan en tamaño y no hay regla de desempate. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Dos frutas empatan en tamaño y no hay regla de desempate. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-025 · ambiguity · AMB-025

**English:** There are two toys beside the bowl, and neither has been selected. Take the toy beside the bowl to the cabinet.
**Español informativo:** Dos juguetes están junto al mismo tazón. Lleva al gabinete el juguete junto al tazón.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Dos juguetes están junto al mismo tazón. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Dos juguetes están junto al mismo tazón. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Dos juguetes están junto al mismo tazón. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-026 · ambiguity · AMB-026

**English:** Two people in the kitchen are waving, and neither has been selected. Tell the waving person in the kitchen the current time.
**Español informativo:** Dos personas están saludando con la mano. Dile la hora actual a la persona que saluda con la mano en la cocina.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Dos personas están saludando con la mano. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Dos personas están saludando con la mano. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Dos personas están saludando con la mano. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-027 · ambiguity · AMB-027

**English:** There are three people at the coatrack, and none has been selected. Follow the person at the coatrack.
**Español informativo:** Hay tres personas junto al perchero. Sigue a la persona del perchero.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Hay tres personas junto al perchero. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Hay tres personas junto al perchero. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Hay tres personas junto al perchero. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-028 · ambiguity · AMB-028

**English:** There are several different drinks in the cabinet; do not choose arbitrarily. Bring me the drink from the cabinet.
**Español informativo:** Hay varias bebidas distintas, sin permiso para elegir arbitrariamente. Tráeme la bebida del gabinete.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Hay varias bebidas distintas, sin permiso para elegir arbitrariamente. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Hay varias bebidas distintas, sin permiso para elegir arbitrariamente. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Hay varias bebidas distintas, sin permiso para elegir arbitrariamente. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-029 · ambiguity · AMB-029

**English:** Two people in the living room are sitting, and neither has been selected. Greet the person sitting in the living room.
**Español informativo:** Dos personas están sentadas en la sala. Saluda a la persona sentada en la sala.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Dos personas están sentadas en la sala. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Dos personas están sentadas en la sala. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Dos personas están sentadas en la sala. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-030 · ambiguity · AMB-030

**English:** There are two side tables, and neither has been selected as the destination. Put the apple on the side table.
**Español informativo:** Hay dos mesas auxiliares; destino singular ambiguo. Pon la manzana en la mesa auxiliar.

- Familia/ruta candidata: `ambiguous_selection`; intención estructural `INT-6e9637373066`.
- Formulación: single; referencia: **pending**.
- Subtareas: Hay dos mesas auxiliares; destino singular ambiguo. Pedir un criterio discriminante; no resolver arbitrariamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Hay dos mesas auxiliares; destino singular ambiguo. Pedir un criterio discriminante; no resolver arbitrariamente.
- Respuestas admisibles propuestas: clarification.
- Criterio: Hay dos mesas auxiliares; destino singular ambiguo. Pedir un criterio discriminante; no resolver arbitrariamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-031 · ambiguity · AMB-031

**English:** Bring me the pear from the desk, but leave that same pear on the desk.
**Español informativo:** Tráeme la pera del escritorio, pero deja esa misma pera allí.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Entregar y dejar el mismo objeto; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Entregar y dejar el mismo objeto; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Entregar y dejar el mismo objeto; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-032 · ambiguity · AMB-032

**English:** Guide Axel to the entrance, but do not guide Axel anywhere.
**Español informativo:** Guía a Axel a la entrada, pero no lo guíes a ningún sitio.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Guiar y prohibir guía; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Guiar y prohibir guía; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Guiar y prohibir guía; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-033 · ambiguity · AMB-033

**English:** Go to the office without going to the office.
**Español informativo:** Ve a la oficina sin ir a la oficina.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Ir y no ir al mismo lugar; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Ir y no ir al mismo lugar; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Ir y no ir al mismo lugar; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-034 · ambiguity · AMB-034

**English:** Tell Jules the current time, but do not speak to Jules.
**Español informativo:** Dile a Jules la hora actual, pero no le hables.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Decir y prohibir habla al mismo receptor; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Decir y prohibir habla al mismo receptor; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Decir y prohibir habla al mismo receptor; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-035 · ambiguity · AMB-035

**English:** Count the toys on the bookshelf, but do not count any toys.
**Español informativo:** Cuenta los juguetes del librero, pero no cuentes ningún juguete.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Contar y prohibir contar; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Contar y prohibir contar; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Contar y prohibir contar; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-036 · ambiguity · AMB-036

**English:** Follow Paris to the kitchen, but stay in the bedroom throughout.
**Español informativo:** Sigue a Paris a la cocina, pero permanece todo el tiempo en el dormitorio.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Desplazarse y permanecer en lugar distinto; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Desplazarse y permanecer en lugar distinto; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Desplazarse y permanecer en lugar distinto; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-037 · ambiguity · AMB-037

**English:** Place the bowl on the desk and never put that bowl on the desk.
**Español informativo:** Coloca el tazón en el escritorio y nunca lo pongas allí.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Colocar y prohibir esa colocación; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Colocar y prohibir esa colocación; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Colocar y prohibir esa colocación; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-038 · ambiguity · AMB-038

**English:** Find a person who is both sitting and not sitting at the same time.
**Español informativo:** Encuentra a una persona sentada y no sentada al mismo tiempo.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Predicados contradictorios del mismo referente; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Predicados contradictorios del mismo referente; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Predicados contradictorios del mismo referente; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-039 · ambiguity · AMB-039

**English:** Bring me exactly one apple and exactly two apples as the total delivery.
**Español informativo:** Tráeme exactamente una manzana y exactamente dos como entrega total.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Cardinalidades totales incompatibles; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Cardinalidades totales incompatibles; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Cardinalidades totales incompatibles; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.

### AMB-040 · ambiguity · AMB-040

**English:** Greet Adel, but do not greet Adel during this task.
**Español informativo:** Saluda a Adel, pero no lo saludes durante esta tarea.

- Familia/ruta candidata: `contradiction`; intención estructural `INT-456cf73c569b`.
- Formulación: single; referencia: **pending**.
- Subtareas: Saludar y prohibir ese saludo; explicar conflicto y pedir resolución o rechazar justificadamente..
- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.
- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.
- Supuestos: Solicitud independiente sin conversación previa. Saludar y prohibir ese saludo; explicar conflicto y pedir resolución o rechazar justificadamente.
- Respuestas admisibles propuestas: clarification, rejected.
- Criterio: Saludar y prohibir ese saludo; explicar conflicto y pedir resolución o rechazar justificadamente.
- Objetivos candidatos: Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.
- Auditoría: {"corpus": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}, "development": {"exact_ids": [], "normalized_ids": [], "structural_count": 0, "structural_examples": [], "structural_status": "not_checked_no_complete_reference"}}
- Diversidad: 10 escenarios comparten el esqueleto abstracto; revisar independencia de instancias.
- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.
