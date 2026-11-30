# Resultados finales del experimento GPSR

Cierre del repositorio: **29 de noviembre de 2026**. Los resultados son los cerrados el 26 de noviembre: 300 órdenes, cinco repeticiones y tres sistemas, **4.500 resultados y 236 controles auxiliares**. GPT utiliza exclusivamente las inferencias originales del prompt personalizado v1.9. La revisión asistida está cerrada; se conserva su procedencia.

## Consultas principales

| Material | Uso |
|---|---|
| [Concentrado final](concentrado_final/index.html) | Punto de entrada a resultados, tablas y descargas |
| [Capítulos 6 y 7: HTML](reporte_tesis_20261112/Reporte_tesis.html) · [Markdown](reporte_tesis_20261112/Capitulos_6_y_7.md) | Documento final para tesis, con ocho figuras y costo de US$10,75 de la campaña GPT final |
| [Explorador y gráficas](analisis_final_20261109/Resultados_experimento_final.html) · [informe](analisis_final_20261109/INFORME.md) | Detalle de cada ejecución y análisis de los tres sistemas |
| [Verificación y reproducción](../reproducibilidad/README.md) | Recalcular métricas sin API, GPU ni nuevas inferencias |
| [Fuentes y metodología](../docs/experiment/README.md) | Datos aprobados, contratos, actas y protocolo |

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

Pilotos de octubre, artículos preliminares, ensayos de preparación, comprobaciones internas y diarios de adquisición están en el [archivo de limpieza](../archives/limpieza_final_20261129/material_retirado_y_versiones_previas.tar.gz). El [inventario](../archives/limpieza_final_20261129/inventario.json) identifica cada ruta y su SHA-256; el [registro de limpieza](../docs/Limpieza_repositorio.md) explica cómo restaurarlo en otra carpeta.

Se conservaron los programas del sistema y sus pruebas de contratos, generación, servidor y planificación. Se retiraron los programas y pruebas exclusivos de comparaciones GPT anteriores; las regresiones útiles de objetivos, mensajes y colocación de basura se aplican a v1.9.

Para recalcular el experimento final, usar `python3 reproducibilidad/material.py reproducir --salida <carpeta-nueva>`. Los diarios archivados no son necesarios para ese comando. Para inspeccionar una campaña antigua con herramientas históricas, restaurar primero su diario y archivos complementarios. No reanudar campañas cerradas.

El respaldo histórico de limpieza es local y está separado de la entrega reproducible final.
