# Acta de configuración final v2.0 — corrección de align

Fecha: 8 de noviembre de 2026, hora de México. Cambio autorizado por Sergio en
la conversación: «Ok vamos a corregir align». Esta acta complementa y sustituye
para las fases pendientes el cierre técnico v1; conserva íntegros los datos,
inferencias, validaciones y manifiestos de las campañas v1.

## Motivo y alcance del cambio

Después de los 1,500 intentos finales del 3B se detectó que el esquema de acciones
omitía `align`, aunque la regla `process-find-object` de CLIPS ya la emitía y el
supervisor de Justina ya la implementaba. La omisión produjo cuarenta rechazos
de formato en planes 3B y diez en controles. La evidencia original está en
`reports/experimento_final_v1_20261108/incidencia_align.json`.

La corrección es posterior a observar salidas finales 3B. Se declara como
corrección de instrumentación, no como una decisión íntegramente previa a las
salidas ni como evidencia de mejora del modelo. El informe final debe distinguir
el contrato original y su reevaluación; no debe esconder esta modificación.

## Cambios fijados

- `chatgpt_planner/response_schema.json`: agrega únicamente `align` al enum de
  acciones ejecutoras. No agrega `align(...)` a los objetivos semánticos válidos.
- Prompt GPT v1.7: tras el anuncio de búsqueda de objeto y antes de percepción,
  emite `align table` si la ubicación actual contiene `table` o `mesa`, sin
  distinguir mayúsculas. Se aplica también a búsqueda por propiedad; no a
  personas. Reproduce la regla CLIPS existente, que no fue modificada.
- Evaluador 2.2: aplica el contrato corregido. Conserva esquema de evaluación
  1.2, diagnóstico de identidad de objetos y revisión semántica humana pendiente.
- Reevaluación histórica mediante `reevaluate-align`: verifica manifiesto y
  artefactos originales, admite únicamente la adición de `align` al esquema
  original y publica dictámenes en otra carpeta. No permite ejecutar campañas
  antiguas con código nuevo ni mezcla resultados de GPT histórico.

Los controles y planes originales se reutilizan para evaluación, sin repetir
la inferencia ni regenerar planes. La rama de ejecución mantiene su comprobación
estricta de código, contrato y entorno; la lectura histórica solo permite
reevaluar y resumir artefactos verificados. No se reescriben los campos de
validación guardados ni las evaluaciones `final-2.1`.

## Resultados de la reevaluación

| Fuente guardada | Planes válidos con contrato v1 | Planes válidos con contrato corregido | Errores JSON conservados |
| --- | ---: | ---: | ---: |
| Qwen3B, 1,500 primeros intentos | 1,255 | 1,295 | 205 |
| Control, 236 ejecuciones | 226 | 236 | 0 |

Los cuarenta y diez rechazos corregidos vuelven a estado semántico pendiente,
no a cumplimiento aprobado. Ningún error JSON se convierte en éxito. Se
conservan `run_id`, objetivos, plan, tiempos, recursos y evidencia cruda.

Las evaluaciones nuevas están en
`reports/experimento_final_v2_20261108/reevaluacion_3b/` y
`reports/experimento_final_v2_20261108/reevaluacion_control/`, versión
`final-2.2`, con manifiestos, huellas de fuentes y copia del contrato corregido.
Los resúmenes distinguen los contadores originales de validación de las nuevas
evaluaciones; los primeros siguen mostrando los rechazos históricos.

## Verificación y limitaciones

La suite completa pasó 118 pruebas. Incluye la emisión de alineación antes de
buscar o analizar objetos en mesas, su ausencia para personas y otros lugares,
aceptación de la acción y rechazo del objetivo `align(...)`, preservación de
fuentes, detección de alteraciones, aislamiento de la reevaluación y conservación
de errores técnicos. La reevaluación no hace consultas a modelos.

Una orden nueva de desarrollo, «Go to the side tables and find a peach.», se
probó con el control CLIPS y GPT v1.7. Ambas respuestas completaron el formato;
CLIPS emitió `align table` y GPT lo omitió pese a la instrucción. Se conserva
como desviación observada, sin aprobación semántica ni reparación de la salida.
Esta comprobación usó una solicitud GPT de desarrollo, separada de las 1,500
consultas principales y sin repetir órdenes finales.

No cambiaron los pesos Qwen, su prompt de inferencia, normalizador, adaptador,
reglas CLIPS, parámetros de generación, datos, semillas, presupuesto, unidades
de análisis ni política de reintentos. Las versiones del cliente y contrato sí
cambiaron y deben identificarse al comparar latencias y resultados entre fases.
Se mantienen el único revisor Sergio, presupuesto principal US$15, límites
90/10/105 s, 128 tokens Qwen, cinco repeticiones y las decisiones estadísticas
registradas en v1. Las convenciones del contexto v1 siguen vigentes.

## Continuación y agregación

`reports/experiments/final_tesis_v2_20261108/` prepara exclusivamente las fases
pendientes: Qwen7B y GPT, con 300 órdenes y cinco repeticiones por condición,
3,000 intentos previstos y cero iniciados al preparar esta acta.

El conjunto comparativo se compone de 1,500 intentos 3B originales v1 reevaluados
bajo el contrato corregido, más 1,500 intentos 7B y 1,500 GPT de v2. Los controles
son los 236 originales reevaluados. No se contabiliza la reevaluación como nuevas
ejecuciones ni se duplican las órdenes o costes de inferencia 3B.

No continuar 7B o GPT en la campaña v1: `check`/`run` rechazan sus fuentes
antiguas. La continuación requiere el manifiesto v2 y comprobar que el servidor
cargado coincide con los metadatos 7B congelados. No hace falta actualizar el
servidor Qwen por esta corrección del cliente; sí cargar 7B en la GPU y realizar
una comprobación previa de desarrollo separada. GPT mantiene lotes de hasta 50
intentos con revisión de gasto atribuible en Usage.

Los manifiestos, la selección de fuentes y las huellas de esta versión están en
`reports/experimento_final_v2_20261108/configuracion_v2.json` y su informe de
avance. Las campañas y revisiones históricas se conservan como tales.
