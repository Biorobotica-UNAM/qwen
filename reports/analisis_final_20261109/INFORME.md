# Resultados vigentes: GPT prompt 1.9

Actualización: 26 de noviembre de 2026. Se utilizan las 1.500 inferencias originales de GPT prompt 1.9, sin edición manual, junto con los 3.000 resultados Qwen. La revisión semántica asistida está cerrada; los dictámenes, criterios y cambios se conservan en la auditoría de cierre.

**Cierre semántico:** cero dictámenes pendientes. Se revisaron las 285 variantes nuevas: 205 planes cumplen, 20 incumplen, 56 rechazos son adecuados y cuatro inadecuados. La aprobación usa subtareas, acciones, referentes y restricciones, no coincidencia literal. No se imputan firmas humanas ni ejecución física.

## Tipos de respuesta

| Sistema | Planes | Aclaraciones | Rechazos | Errores |
|---|---:|---:|---:|---:|
| Qwen 3B + CLIPS | 1295 | 0 | 0 | 205 |
| Qwen 7B + CLIPS | 1370 | 0 | 0 | 130 |
| GPT | 1207 | 155 | 138 | 0 |

## Cumplimiento según dictámenes finales

| Bloque | Sistema | Cumplen / tareas evaluables | Pendientes en tareas |
|---|---|---:|---:|
| principal | Qwen 3B + CLIPS | 845/900 | 0 |
| composition | Qwen 3B + CLIPS | 150/200 | 0 |
| limits | Qwen 3B + CLIPS | 5/160 | 0 |
| principal | Qwen 7B + CLIPS | 900/900 | 0 |
| composition | Qwen 7B + CLIPS | 140/200 | 0 |
| limits | Qwen 7B + CLIPS | 5/160 | 0 |
| principal | GPT | 888/900 | 0 |
| composition | GPT | 198/200 | 0 |
| limits | GPT | 2/160 | 0 |

## Latencia

| Sistema | Respuestas | Mediana (s) | P95 (s) |
|---|---:|---:|---:|
| Qwen 3B + CLIPS | 1295 | 2.701 | 4.590 |
| Qwen 7B + CLIPS | 1370 | 2.206 | 3.836 |
| GPT | 1500 | 4.634 | 10.148 |

## Procedencia y límites

Campaña nueva: 300 órdenes × cinco repeticiones, todos primeros intentos completados. Prompt `1.9-trash-destinations` congelado y verificado. La pausa sigue siendo 0,3 s y queda fuera de la latencia individual. El costo de esta campaña, comunicado por Sergio el 26 de noviembre de 2026, es US$10,75 por 1.500 intentos (US$0,00717 por intento en promedio). Las campañas anteriores costaron US$8,20 y US$10,45; el total comunicado de las tres es US$29,40, sin incluir pruebas internas de costo no comunicado.

Se conservan las equivalencias autorizadas de entidades, la distinción trash/trash bin y la corrección de align. Las referencias derivadas y controles no modifican predicciones. Las aclaraciones siguen fuera de la evaluación del diálogo. No hubo ejecución física ni se infiere acuerdo entre revisores.

Se presentan diferencias e intervalos semánticos agrupados por escenario; describen los dictámenes finales y no un efecto causal de arquitectura. Las coincidencias de objetivos siguen siendo diagnóstico, no aprobación semántica.

Archivos: seleccion_resultados_vigentes.json; metricas.json; resultados_semanticos_por_intento.csv; metricas_semanticas_por_bloque.csv; ../revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv y auditoria_transferencia.json. Reproducción: python3 reports/analisis_final_20261109/generar_analisis.py.

Auditoría del cierre: ../revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json. Los dictámenes anteriores, los 285 cambios y la evidencia por grupo permanecen disponibles. El cierre corresponde a una evaluación computacional asistida, sin acuerdo entre revisores ni validación física.
