# Registro de aprobación de las fichas finales

Fecha de incorporación: 8 de noviembre de 2026. Versión de datos: `final-data-1.0`.
Responsable de la revisión humana: **Sergio**.

Actualización técnica posterior: el evaluador 2.0 separa la evaluación de tareas
y la aplicabilidad del control. Véase el
[registro de corrección](../Limpieza_repositorio.md#cierre-final-20261129).
Los pendientes listados al final reflejan el estado al incorporar los datos;
este cambio resuelve el defecto de aplicabilidad sin modificar la entrega aprobada.

## Evidencia de aprobación

El archivo [revision_comandos_2026-11-08.json](revision_comandos_2026-11-08.json)
contiene 300 decisiones `approved`, todas con las cinco comprobaciones en `true`,
responsable y fecha. No contiene observaciones ni cambios propuestos pendientes,
incluidas las observaciones compartidas de escenario. El último evento de cada
ficha es una decisión explícita de revisión de escenario. Las aprobaciones de
referencias migradas son posteriores a su invalidación por cambio.

Su huella de referencias coincide con la versión revisada:
`6fc17fae801cbabe8d7030f0bbbeb1a34d95a8387d1c899c71d3c7b2fde94eba`.
La revisión fue exportada el `2026-11-08T23:11:47.087Z`; las fechas originales de
cada decisión se conservan en UTC.

Se publica una entrega separada en
[data/final_v1_20261108](../../data/final_v1_20261108/README.md), sin sobrescribir
el borrador ni el archivo humano. Se añade procedencia de aprobación a cada
referencia y se conserva una copia byte por byte de la revisión original.
No se modificaron entradas inglesas, traducciones, objetivos, supuestos,
restricciones, dependencias, clases de respuesta ni criterios aprobados.

| Bloque | Órdenes aprobadas |
| --- | ---: |
| Principal | 180 |
| Composición | 40 |
| Límites | 40 |
| Ambigüedad, información insuficiente y contradicción | 40 |
| **Total** | **300** |

El principal conserva 60 escenarios candidatos con tres formulaciones y 29
grupos de esqueleto de objetivos. No se presentan esos 60 identificadores como
60 intenciones independientes. Las coincidencias con entrenamiento y las
limitaciones de la auditoría permanecen en las fichas; la aprobación humana no
convierte estados técnicos no verificados en evidencia nueva del generador.

## Artefactos de la entrega

- [Entradas](../../data/final_v1_20261108/entradas.jsonl): inglés y metadatos, sin rúbricas.
- [Referencias aprobadas](../../data/final_v1_20261108/referencias.jsonl).
- [Índice de casos](../../data/final_v1_20261108/indice_casos.jsonl): escenario, intención,
  familia, bloque y formulación, para unirlos al análisis.
- [Aplicabilidad de controles](../../data/final_v1_20261108/controles_aplicables.jsonl).
- [Resumen](../../data/final_v1_20261108/resumen.json).
- [Manifiesto](../../data/final_v1_20261108/manifest.json): huellas de esta entrega
  de datos y sus fuentes, incluida la revisión humana original.
- [Verificación de incorporación](../Limpieza_repositorio.md#cierre-final-20261129).

La incorporación comprueba cobertura de IDs, texto original, huella, decisiones,
checklist, responsable, fechas, historial y validez canónica de objetivos cuando
existen. Se probaron rechazos de huella incorrecta, caso ausente, aprobación
incompleta, texto distinto, propuesta no integrada y sobrescritura de versión.

## Alcance y preparación restante

Este registro acredita la aprobación de las fichas. **No es el acta completa de
congelación experimental de la sección 12 del protocolo.** No se crearon campañas
ni se consultaron sistemas. La marca `execution_authorized=false` es documental;
el ejecutor actual no la aplica como bloqueo técnico.

Hay 236 órdenes con referencia canónica completa para el control y 64 sin ella.
La ausencia de referencia decide si puede hacerse ese control, no si la tarea
del modelo es evaluable. En concreto, LIM-011–018 y LIM-033–040 admiten un plan
o reconocimiento del límite, aunque `goals_ref` sea nulo: el evaluador actual
las convertiría en `not_applicable` automáticamente. Esto debe corregirse antes
de la evaluación final. Hay 42 fichas con varias clases admisibles; no deben
forzarse a una única clase para calcular una matriz de confusión.

El siguiente paso técnico es ajustar y probar esa separación con evidencia
simulada y de desarrollo, sin generar respuestas finales. Después corresponde
el ensayo operativo con desarrollo y servidores reales, y cerrar:

- Contexto común visible para cada sistema, contrato efectivo y evidencia de cobertura.
- Modelos/checkpoints, prompt, parámetros, dependencias y hardware efectivos.
- Cinco repeticiones propuestas, semillas, orden, calentamiento, pausas y timeouts.
- Recuperación, análisis agrupado, revisión posterior y segunda revisión si se dispone.
- Presupuesto y calendario efectivos.

Solo la congelación completa fijará la autorización y los valores efectivos de
la campaña. Con 300 órdenes, cinco repeticiones y tres sistemas se prevén 4,500
primeros intentos; controles y recuperaciones se registrarán aparte.
