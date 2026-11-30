# Resultados finales del experimento GPSR

[Volver al README principal](../README.md) · [Metodología y capítulos de tesis](reporte_tesis_20261112/Capitulos_6_y_7.md) · [Verificación y reproducción](../reproducibilidad/README.md)

Resultados cerrados el **26 de noviembre de 2026** y documentación de cierre del 29 de noviembre. Se compararon **300 órdenes, cinco repeticiones y tres sistemas: 4 500 intentos seleccionados**, con 236 controles CLIPS analizados por separado. GPT utiliza exclusivamente las **1 500 inferencias originales del prompt personalizado v1.9**, sin edición manual. Los otros 3 000 intentos corresponden a Qwen 3B–CLIPS y Qwen 7B–CLIPS.

Esta página muestra las tablas y las 14 gráficas del análisis final directamente en GitHub. Las imágenes son los archivos finales existentes; no se recalcularon inferencias ni dictámenes para publicarlas.

## Descargar los HTML interactivos

**[Descargar resultados HTML y recursos (ZIP)](descargas/resultados_finales_html.zip?raw=true)**. Descomprimir el archivo completo y abrir `reports/concentrado_final/index.html` en el navegador. Desde allí se accede al explorador con filtros y al reporte de tesis. Las carpetas deben mantenerse juntas para conservar imágenes y enlaces.

GitHub presenta el código de los HTML al abrirlos desde el repositorio. El ZIP es para consulta local y contiene los tres HTML, sus imágenes y archivos enlazados; para reproducir el análisis completo, utilizar la [guía de entrega](../reproducibilidad/README.md). Las referencias documentales adicionales se consultan en este repositorio.

## Cumplimiento semántico

Cada celda expresa **tareas cumplidas / intentos evaluables**. Los errores técnicos, rechazos y aclaraciones de tareas evaluables permanecen en el denominador. Generar un plan o coincidir con los objetivos de referencia no basta para cumplir la tarea.

| Bloque | Qwen 3B + CLIPS | Qwen 7B + CLIPS | GPT v1.9 |
|---|---:|---:|---:|
| Principal | 845/900 (93,89 %) | 900/900 (100,00 %) | 888/900 (98,67 %) |
| Composición | 150/200 (75,00 %) | 140/200 (70,00 %) | 198/200 (99,00 %) |
| Límites: tareas evaluables | 5/160 (3,12 %) | 5/160 (3,12 %) | 2/160 (1,25 %) |

El bloque de límites contiene 200 intentos por sistema; 160 tienen una tarea evaluable. La ambigüedad comprende otros 200 intentos por sistema y se analiza por tipo y adecuación de respuesta. No se mezcla con cumplimiento de planes. Qwen 7B–CLIPS obtuvo el mayor cumplimiento observado en el bloque principal y GPT en composición; los tres sistemas tuvieron bajo cumplimiento en límites.

![Cumplimiento semántico por bloque y sistema](analisis_final_20261109/figuras/14_semantica_cumplimiento_bloque.png)

Los desenlaces distinguen incumplimientos, errores y respuestas sin plan, incluidos los casos en que la tarea no resulta aplicable.

![Desenlaces semánticos por bloque](analisis_final_20261109/figuras/15_semantica_desenlaces_bloque.png)

## Tipos de respuesta y adecuación de rechazos

| Sistema | Planes | Aclaraciones | Rechazos | Errores técnicos |
|---|---:|---:|---:|---:|
| Qwen 3B + CLIPS | 1295 | 0 | 0 | 205 |
| Qwen 7B + CLIPS | 1370 | 0 | 0 | 130 |
| GPT v1.9 | 1207 | 155 | 138 | 0 |

Las 1 207 salidas GPT de tipo plan incluyen 1 206 con contrato válido y una con contrato inválido. Estas cifras describen el tipo de salida, no el cumplimiento semántico.

![Tipos de respuesta observados](analisis_final_20261109/figuras/01_respuestas_por_bloque.png)

GPT produjo 155 aclaraciones y 138 rechazos. De estos últimos, los dictámenes finales clasifican 125 como adecuados y 13 como inadecuados. En ambigüedad emitió 151 aclaraciones y 49 rechazos adecuados. Las aclaraciones se conservaron como respuestas observadas; no se evaluó su resolución mediante diálogo.

![Adecuación semántica de los rechazos](analisis_final_20261109/figuras/16_semantica_adecuacion_rechazos.png)

## Diagnóstico de errores

Las causas generales agrupan fallos Qwen como atributos obligatorios ausentes, argumentos internos no admitidos, sintaxis inválida y objetivos fuera del catálogo. La clasificación técnica permite diagnosticar los errores, sin sustituir el dictamen semántico.

![Causas generales de los errores Qwen](analisis_final_20261109/figuras/07_categorias_fallos_qwen.png)

![Errores Qwen por bloque](analisis_final_20261109/figuras/08_fallos_qwen_por_bloque.png)

Los motivos de aclaraciones y rechazos GPT describen referentes, información faltante, selección de candidatos, contradicciones y límites de capacidad. Reconocer un motivo no acredita por sí mismo que la respuesta sea adecuada.

![Motivos de aclaraciones y rechazos GPT](analisis_final_20261109/figuras/09_motivos_aclaraciones_rechazos_gpt.png)

## Objetivos de referencia y coherencia del plan

La coincidencia de objetivos es un diagnóstico de interpretación. Una diferencia puede ser compatible con un plan válido y una coincidencia literal puede coexistir con incumplimiento. Se conservan las equivalencias autorizadas de entidades y la distinción entre `trash` y `trash bin`.

![Diagnóstico de coincidencia de objetivos](analisis_final_20261109/figuras/03_objetivos_diagnostico.png)

Las siguientes gráficas restringen la comparación a planes con contrato válido y detallan por qué difieren los objetivos.

![Objetivos de los planes con contrato válido](analisis_final_20261109/figuras/12_objetivos_planes_validos.png)

![Causas de diferencias entre objetivos](analisis_final_20261109/figuras/13_causas_objetivos_diferentes.png)

## Robustez y consistencia

Las cinco repeticiones permiten observar variación por orden. No equivalen a cinco órdenes independientes. El mapa del principal y la consistencia complementan el cumplimiento semántico; no lo sustituyen.

![Mapa de resultados del bloque principal](analisis_final_20261109/figuras/04_mapa_principal.png)

![Consistencia entre repeticiones](analisis_final_20261109/figuras/05_consistencia.png)

## Latencia y costo observable

| Sistema | Respuestas completadas incluidas | Mediana (s) | P95 (s) |
|---|---:|---:|---:|
| Qwen 3B + CLIPS | 1295 | 2.701 | 4.590 |
| Qwen 7B + CLIPS | 1370 | 2.206 | 3.836 |
| GPT v1.9 | 1500 | 4.634 | 10.148 |

Los subconjuntos difieren: Qwen incluye sus respuestas completadas de tipo plan y GPT incluye también aclaraciones y rechazos completados. La comparación restringida a planes se presenta por separado. Estas mediciones no identifican un efecto causal de arquitectura. La pausa de 0,3 s entre consultas GPT queda fuera de la latencia individual.

![Latencia por estado de respuesta](analisis_final_20261109/figuras/02_latencia_por_estado.png)

![Latencia de respuestas de tipo plan](analisis_final_20261109/figuras/06_latencia_planes.png)

El costo declarado de la campaña GPT v1.9 fue **US$10,75** por 1 500 intentos, aproximadamente US$0,00717 por intento. Las campañas previas costaron US$8,20 y US$10,45; el total comunicado de las tres fue US$29,40, sin pruebas internas de costo no comunicado. Los resultados de campañas previas no se incluyen en las tablas ni gráficas finales.

## Tablas descargables y evidencia

| Archivo | Contenido |
|---|---|
| [Resultados por intento](analisis_final_20261109/resultados_semanticos_por_intento.csv) | 4 500 filas con selección y dictámenes finales |
| [Métricas por bloque](analisis_final_20261109/metricas_semanticas_por_bloque.csv) | Numeradores, denominadores y tasas |
| [Diferencias e intervalos](analisis_final_20261109/diferencias_semanticas_emparejadas.csv) | Bootstrap emparejado y sensibilidad |
| [Fallos técnicos Qwen](analisis_final_20261109/fallos_qwen_por_intento.csv) | Diagnóstico por intento |
| [Aclaraciones y rechazos GPT](analisis_final_20261109/gpt_no_plan_por_intento.csv) | Mensajes y clasificación |
| [Dictámenes vigentes](revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv) | 979 grupos, sin pendientes |
| [Procedencia de dictámenes](analisis_final_20261109/procedencia_dictamenes.csv) | Origen de las decisiones |
| [Control CLIPS](analisis_final_20261109/diagnostico_control.csv) | Comparación estructural auxiliar; no acredita semántica |
| [Latencias](analisis_final_20261109/latencias.csv) · [recursos](analisis_final_20261109/recursos.csv) · [tokens](analisis_final_20261109/gpt_perfil_por_respuesta.csv) | Rendimiento computacional y uso observado |
| [Informe técnico](analisis_final_20261109/INFORME.md) · [capítulos 6 y 7](reporte_tesis_20261112/Capitulos_6_y_7.md) | Interpretación detallada y metodología |

## Alcance de las conclusiones

La evaluación fue computacional, sin ejecución física en el robot. Se conservaron inferencias originales y la procedencia de los dictámenes. La revisión semántica asistida está cerrada, sin segunda revisión humana independiente ni estimación de acuerdo entre revisores. El desarrollo iterativo y las condiciones declaradas del escenario limitan la independencia y generalización de la evaluación. Los intervalos describen estos dictámenes, no un efecto causal de arquitectura. El trabajo futuro contempla diálogo de aclaración y validación física.

## Carpetas conservadas

- `analisis_final_20261109/`: métricas, CSV, 14 gráficas, explorador y pruebas del análisis final.
- `reporte_tesis_20261112/`: texto canónico editable, HTML, figuras y verificador documental.
- `concentrado_final/`: índice de consulta y catálogo de tablas.
- `promt 1.9/`: las 1.500 inferencias originales GPT, sus evaluaciones y configuración congelada.
- `experiments/`: tres campañas fuente requeridas para los Qwen y controles. Sus archivos se conservan íntegros; cualquier GPT antiguo que comparta archivo queda excluido de la selección.
- `experimento_final_v2_20261108/`: índice de fuentes, configuración y reevaluaciones que forman parte de la trazabilidad final.
- `revision_semantica_gpt_v19_20261126/`: dictámenes, cierre asistido y costo declarado.
- `revision_semantica_20261111/`: dictámenes y auditorías previas que sustentan la revisión actual; las herramientas de modificación y pruebas históricas se archivaron.
- `experimento_complementario_gpt_20261110/`: solo el archivo de resultados anterior necesario para auditar la transferencia de dictámenes; no es una cohorte final.
- `training/`, `evaluation/`, `figures/` y `auditoria_cobertura_20261018/`: evidencia de entrenamiento, evaluación y procedencia del corpus.
- `preparacion_final/`: únicamente la configuración a la que enlaza el acta congelada.

Los nombres de carpeta conservan las fechas originales para no romper la trazabilidad. No indican que se hayan sumado resultados anteriores a los finales. Las 1.207 salidas GPT de tipo plan incluyen 1.206 con contrato válido y una con contrato inválido; los dictámenes finales las distinguen del cumplimiento semántico.

## Material retirado y recuperación

Pilotos de octubre, artículos preliminares, ensayos de preparación, comprobaciones internas y diarios de adquisición se conservan en el respaldo local `archives/limpieza_final_20261129/`, excluido de la descarga pública. Su inventario identifica cada ruta y su SHA-256; el [registro de limpieza](../docs/Limpieza_repositorio.md) explica cómo restaurarlo en otra carpeta.

Se conservaron los programas del sistema y sus pruebas de contratos, generación, servidor y planificación. Se retiraron los programas y pruebas exclusivos de comparaciones GPT anteriores; las regresiones útiles de objetivos, mensajes y colocación de basura se aplican a v1.9.

Para recalcular el experimento final, usar `python3 reproducibilidad/material.py reproducir --salida <carpeta-nueva>`. Los diarios archivados no son necesarios para ese comando. Para inspeccionar una campaña antigua con herramientas históricas, restaurar primero su diario y archivos complementarios. No reanudar campañas cerradas.

El respaldo histórico de limpieza es local y está separado de la entrega reproducible final.

Para regenerar la descarga pública después de actualizar los HTML o sus recursos: `python3 reports/preparar_descarga_html.py`.
