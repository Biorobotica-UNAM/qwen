# Candidatos del conjunto final — borrador 0.1

Fecha: 6 de noviembre de 2026. Son propuestas generadas por el asistente,
pendientes de revisión humana. No son resultados experimentales ni referencias
aprobadas. No se consultaron modelos ni se expandieron estas referencias finales
en CLIPS para construir las fichas.

La propuesta conserva 300 órdenes: 180 principales en 60 tríadas candidatas,
40 de composición, 40 de límites y 40 de ambigüedad/insuficiencia/contradicción.
Los 60 identificadores principales no acreditan por sí solos 60 tareas distintas:
el resumen muestra los grupos estructurales compartidos. La revisión debe reducir
o redistribuir cuotas si las diferencias son meras sustituciones de entidades.

## Lectura y revisión

- [Resumen por tríadas y coincidencias](../../docs/experiment/Revision_final_borrador_v01.md).
- [Las 300 fichas](../../docs/experiment/Fichas_finales_borrador_v01.md).
- `entradas_borrador.jsonl`: únicamente inglés y metadatos, separado de referencias.
- `referencias_borrador.jsonl`: subtareas, objetivos candidatos cuando hay
  representación, criterios, clases admisibles, dependencias y supuestos propuestos.
- `auditoria_coincidencias.jsonl`: evidencia literal, normalizada y estructural.
- `revision.csv`: copia editable para registrar responsable, decisión y observaciones.
- `resumen.json`: cantidades, incidencias y pendientes.
- `manifest.json`: huellas de fuentes y artefactos; manifiesto de borrador,
  no acta de congelación.

Revisar por escenario las tres formulaciones juntas; cada una debe preservar
exactamente la intención. Las traducciones no se envían como orden a los modelos.
Registrar por separado correcciones de referencia, contexto, cobertura y redacción.
La aprobación de una ficha no se deriva de que sus objetivos pasen el esquema.

El campo `example_only=true` impide usar estas entradas directamente con el
ejecutor actual. Aquí identifica un borrador no ejecutable; no autoriza usarlo
como desarrollo para ajustar el sistema. `reference_status=pending` impide
atribuir aprobación al control CLIPS. No retirar esas marcas sin cerrar la revisión
y publicar una versión nueva aprobada con huellas propias.

## Límites de la auditoría

La normalización usa Unicode `casefold`, convierte guiones bajos en espacios y
compara secuencias de palabras sin puntuación. No detecta todas las paráfrasis.
El esqueleto abstrae etiquetas de entidades y lugares, conserva correferencias,
tipo, clase de atributo, propiedades comparativas y algunas claves informativas.
Es un índice de estructura de objetivos; no prueba equivalencia funcional ni
pertenencia a una ruta concreta del generador. Sin objetivos completos, la
comparación estructural queda como no realizada.

Se compara con las 40,000 filas del corpus y las 60 referencias de desarrollo.
La presencia en ese archivo no certifica el split histórico usado por cada
adaptador. No se conoce el entrenamiento de GPT. La admisión por el generador
original y la derivación local literal siguen pendientes. Una ausencia de
coincidencias no acredita una familia inédita ni independencia semántica.

Se conserva el registro de una coincidencia inicial con DEV-019, sustituida
por una tarea distinta de guía con selección relacional ambigua. Las coincidencias
normalizadas con el corpus no se ocultan: deben resolverse antes de congelar,
sin reemplazos puramente cosméticos.

Los casos de selección ambigua incluyen el contexto discriminante en inglés y
español. Los supuestos propuestos de los demás casos todavía requieren definir
cómo se suministrarán coherentemente a cada sistema. No se permite emplear
contexto oculto para aceptar un plan.

El evaluador actual asocia `goals_ref=null` con no aplicabilidad. Debe revisarse
antes del final: aquí hay casos sin referencia canónica completa que admiten
resolución completa o reconocimiento del límite. La aplicabilidad no se decide
solo por ese campo. Resolución, reconocimiento del límite y fallos técnicos
deben registrarse por separado.

## Regeneración

Desde la raíz del repositorio:

```bash
python3 -m docs.experiment.preparar_borrador_final
```

Este comando sobrescribe los artefactos generados de esta versión, incluyendo
`revision.csv`; guardar las revisiones humanas en una copia separada antes de
regenerar. El script no incorpora automáticamente decisiones del CSV ni cambia
el estado a aprobado. Las versiones finales deben publicarse en otra carpeta.
