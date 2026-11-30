# Concentrado final del experimento GPSR

Actualizado el 26 de noviembre de 2026. Punto de entrada para analizar la campaña consolidada: **300 órdenes, cinco repeticiones y tres sistemas; 4.500 resultados seleccionados y 236 controles CLIPS**.

## Consultas principales

- [Reporte de tesis: capítulos 6 y 7, HTML](../reporte_tesis_20261112/Reporte_tesis.html) · [Markdown editable](../reporte_tesis_20261112/Capitulos_6_y_7.md).
- [Explorador de resultados y gráficas](../analisis_final_20261109/Resultados_experimento_final.html).
- [Informe técnico y auditorías](../analisis_final_20261109/INFORME.md).

## Cumplimiento según dictámenes finales

| Bloque | Qwen 3B + CLIPS | Qwen 7B + CLIPS | GPT |
|---|---|---|---|
| Principal | 845/900 (93.89 %) | 900/900 (100.00 %) | 888/900 (98.67 %) |
| Composición | 150/200 (75.00 %) | 140/200 (70.00 %) | 198/200 (99.00 %) |
| Límites | 5/160 (3.12 %) | 5/160 (3.12 %) | 2/160 (1.25 %) |

Las tasas incluyen errores, rechazos y aclaraciones de tareas evaluables en el denominador. Ambigüedad se analiza por tipo de respuesta y adecuación; no se mezcla con cumplimiento de planes. Las tasas describen los dictámenes consolidados y su procedencia mixta.

## Tipos de respuesta observados

| Sistema | Planes | Aclaraciones | Rechazos | Errores |
|---|---|---|---|---|
| Qwen 3B + CLIPS | 1295 | 0 | 0 | 205 |
| Qwen 7B + CLIPS | 1370 | 0 | 0 | 130 |
| GPT | 1207 | 155 | 138 | 0 |

## Tablas para análisis

| Archivo | Contenido |
|---|---|
| [Resultados por intento (4.500 filas)](../analisis_final_20261109/resultados_semanticos_por_intento.csv) | Base para filtrar por modelo, bloque, caso y dictamen. |
| [Métricas semánticas por bloque](../analisis_final_20261109/metricas_semanticas_por_bloque.csv) | Numeradores, denominadores y tasas. |
| [Diferencias e intervalos](../analisis_final_20261109/diferencias_semanticas_emparejadas.csv) | Bootstrap emparejado por escenario y sensibilidad. |
| [Errores Qwen por intento](../analisis_final_20261109/fallos_qwen_por_intento.csv) | Diagnóstico técnico por causa general. |
| [Aclaraciones y rechazos GPT](../analisis_final_20261109/gpt_no_plan_por_intento.csv) | Mensajes y clasificación. |
| [Latencias](../analisis_final_20261109/latencias.csv) | Medianas y percentiles por condición. |
| [Recursos](../analisis_final_20261109/recursos.csv) | Cliente y proceso local separados. |
| [Consistencia](../analisis_final_20261109/consistencia_por_orden.csv) | Variación entre cinco repeticiones. |
| [Procedencia de dictámenes](../analisis_final_20261109/procedencia_dictamenes.csv) | Origen de las decisiones semánticas. |
| [Revisión agrupada](../revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv) | 979 grupos vigentes; revisión asistida cerrada. |
| [Tokens GPT](../analisis_final_20261109/gpt_perfil_por_respuesta.csv) | Uso observado por tipo de respuesta. |

Los CSV se enlazan a su ubicación canónica para evitar copias divergentes. El archivo `catalogo.csv` reúne sus rutas, tamaños y huellas SHA-256; `resumen.json` contiene los indicadores de este concentrado.

## Interpretación y procedencia

La campaña GPT vigente contiene **1.500 inferencias originales del prompt 1.9**, sin modificaciones manuales, errores técnicos ni reintentos. Sustituye la cohorte v1.8 editada. El panel y sus gráficas usan la nueva campaña. La revisión asistida de las 285 variantes nuevas está cerrada: **205 planes cumplen, 20 incumplen, 56 rechazos son adecuados y cuatro inadecuados**. No quedan dictámenes pendientes. La coincidencia literal no se utiliza como aprobación automática. Las aclaraciones siguen fuera del análisis del diálogo.

El costo declarado de esta campaña es **US$10,75**. Las campañas anteriores costaron US$8,20 y US$10,45: **US$29,40** entre las tres, sin incluir pruebas internas de costo no comunicado. Los capítulos 6 y 7 y su HTML están sincronizados al 26 de noviembre con los dictámenes finales de v1.9, las ocho figuras del documento y el costo declarado de la campaña.

## Organización y recuperación

El árbol activo conserva el análisis final, los capítulos de tesis, los dictámenes, las tres campañas fuente de Qwen y controles, y la campaña GPT v1.9. Las fechas de las carpetas originales se mantienen para preservar sus referencias.

Los pilotos, artículos preliminares, ensayos concluidos, programas exclusivos de campañas anteriores y diarios extensos se retiraron del árbol activo. Se pueden recuperar desde el [respaldo verificado](../../archives/limpieza_final_20261129/material_retirado_y_versiones_previas.tar.gz), siguiendo el [registro de limpieza](../../docs/Limpieza_repositorio.md#cierre-final-20261129).

Las inferencias, dictámenes y referencias aprobadas se conservaron. La [verificación y reproducción final](../../reproducibilidad/README.md) utiliza resultados guardados y no requiere diarios completos, nuevas consultas ni cargar modelos.
