# Enmienda operativa: lotes GPT de 500 intentos

Fecha: 9 de noviembre de 2026, hora de México. Sergio solicitó ejecutar GPT en
lotes de 500 pruebas para revisar recursos y añadir saldo si hace falta.

Se cambia únicamente el tamaño máximo de cada lote, de 50 a 500 intentos nuevos.
Las 1,500 consultas principales siguen en
`reports/experiments/final_tesis_v2_20261108/`, condición `gpt_direct`. No se
crean tres conjuntos independientes ni es necesario concatenar resultados:
`run` conserva los registros y continúa con los pendientes de la misma campaña.

Se realizará una comprobación DEV-004 separada y el primer lote de hasta 500.
Al finalizar se revisarán cobertura, errores, tokens y gasto atribuible en Usage
antes de continuar. La solicitud permite gestionar saldo por lotes; no fija un
nuevo límite monetario mayor a los US$15 anteriores. Cualquier ampliación se
registrará cuando Sergio indique el importe. El programa registra uso de tokens,
pero no consulta ni aplica automáticamente el límite de facturación en dólares.

No cambian modelo, prompt v1.7, esquema, órdenes, repeticiones, semilla, pausa
GPT de dos segundos, límites temporales ni política de reintentos. No se usa
`--retry-failed`; los errores del primer intento permanecen en el denominador.
Un lote puede terminar antes de 500 si se interrumpe o se agota una cuota. En ese
caso se registra su tamaño real, sin sustituir errores ni afirmar que completó.

Los límites de lotes son puntos operativos de revisión, no bloques estadísticos.
La comparación continúa emparejada por orden y repetición según el acta v2.
Los cierres v1/v2 conservan su texto; esta enmienda sustituye exclusivamente la
regla operativa de un máximo de 50 consultas GPT por lote.

## Revisión del primer lote y autorización de continuación

Sergio informó US$2.60 de gasto del primer lote, según su consulta de Usage, y
pidió continuar con los otros 1,000 intentos. Se registran como dos lotes de
500, verificando integridad y errores entre ambos. Esta autorización permite
iniciar el tercer lote tras verificar el segundo, sin volver a pedir permiso,
salvo una incidencia que impida continuar.

Dentro del presupuesto principal de US$15 quedarían US$12.40 según ese gasto
reportado. Al mismo coste observado, los 1,000 adicionales se estiman en US$5.20;
la estimación no sustituye el gasto real de Usage ni amplía el límite monetario.
