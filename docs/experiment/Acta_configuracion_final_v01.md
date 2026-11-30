# Acta de configuración final v1.0

Fecha de cierre: 8 de noviembre de 2026. Responsable del experimento y revisión:
Sergio. Alcance: cierre técnico solicitado en la conversación, datos previamente
aprobados y configuración preparada. **La campaña principal no se ha ejecutado;
este cierre no inicia consultas ni acciones físicas.**

El protocolo v0.1 se complementa con las decisiones concretas de esta acta y el
[contexto y contrato](Contexto_y_contrato_final_v01.md). Las fuentes históricas
no se reescriben. Las huellas y configuraciones efectivas se conservan en
[configuracion_congelada.json](../../reports/preparacion_final/cierre_configuracion_20261108/configuracion_congelada.json)
y en los manifiestos de las campañas preparadas.

## Diseño fijado

| Parámetro | Valor |
| --- | --- |
| Datos | `final-data-1.0`; 300 órdenes aprobadas, sin modificaciones |
| Bloques | Principal 180, composición 40, límites 40, ambigüedad 40 |
| Sistemas | Qwen2.5-3B–CLIPS, Qwen2.5-7B–CLIPS y GPT directo |
| Repeticiones | Cinco por orden y sistema: 4,500 primeros intentos |
| Controles | Una ejecución de cada una de las 236 referencias aplicables; campaña separada |
| Estado | Ubicación desconocida, manos vacías, focus apagado, manipulación habilitada |
| Concurrencia y recuperación | Una solicitud; sin reintentos automáticos; recuperaciones explícitas aparte |
| Semilla de orden | 20261108 |
| Petición / CLIPS / total | 90 / 10 / 105 segundos |
| Comprobación previa | DEV-004 una vez antes de cada fase/modelo cargado; fuera del análisis principal |
| Orden de fases | Control, 3B, 7B y GPT; modelos Qwen separados en la misma GPU |
| Presupuesto API | US$15 para las 1,500 consultas GPT principales, confirmado por Sergio |
| Revisión humana | Sergio; sin segunda persona ni medida de acuerdo entre revisores |
| Inicio | Tras el cierre, comprobación de disponibilidad y una instrucción explícita de inicio |

Los sistemas reciben las mismas órdenes. Se aleatorizan reproduciblemente los
bloques orden–repetición dentro de cada fase. Las fases no están intercaladas;
la hora de ejecución y la disponibilidad del proveedor pueden afectar latencias.
El emparejamiento estadístico se conserva por orden y escenario, sin afirmar
balance temporal entre sistemas.

## Sistemas y contrato fijados

Qwen utiliza los adaptadores `models/nl2cd_qwen3b` y `models/nl2cd_qwen7b`, con
sus inventarios y bases verificados por `/metadata`. Ambos usan
`do_sample=false`, `max_new_tokens=128`, `repetition_penalty=1.05`, `cuda:0`,
sin offload, 16 hilos CPU y TF32 habilitado. Se observó una NVIDIA GeForce
RTX 4070 SUPER; el muestreo de memoria del asignador no mide energía ni memoria
total de GPU. No se afirma determinismo bit a bit ni semilla interna no registrada.

GPT utiliza el modelo solicitado y devuelto `gpt-5.6-terra`, prompt v1.6,
Structured Outputs y el esquema inventariado, `max_output_tokens=8192`,
`store=false` y pausa mínima de dos segundos entre peticiones de su fase.
Temperatura y razonamiento se omiten, conservando los valores del proveedor.
El identificador es el observado; no se presenta como un snapshot inmutable.

Las reglas CLIPS y el adaptador permanecen iguales a los comprobados en 57
casos frente a Justina. No se corrigen los fallos de interpretación observados
para convertirlos en éxitos antes de la campaña. El contexto común, los límites
y las diferencias de información por arquitectura se fijan en el documento
compañero; no se envían fichas ni referencias a los modelos.

Por decisión expresa de Sergio, `Water` y `water` identifican el mismo objeto
cuando su tipo es objeto. Evaluador 2.1 y esquema 1.2 conservan coincidencia
literal y añaden comparación canónica de objetos sin distinguir mayúsculas.
No se normalizan personas, destinos, atributos o claves de protocolo mediante
esta excepción. Los datos y salidas crudas se conservan. El dictamen de
cumplimiento sigue requiriendo revisar el plan completo.

Las desconexiones al escribir se registran una sola vez, sin enviar un segundo
HTTP 500 por el mismo socket. El estado de actividad se libera aunque el cliente
se desconecte. Un timeout local no acredita cancelación remota: antes de seguir
se exige solicitud terminada, servidor libre y configuración coincidente.

## Evidencia de cierre y límites aceptados

La suite local completa aprobó 111 pruebas. Incluye desconexión durante cabeceras
y cuerpo, registro único, liberación de actividad y diagnóstico del presupuesto
de generación. Se comprobaron las huellas de las tres fuentes actualizadas en
ambos servidores. La equivalencia con Justina pasó en 57 conjuntos de objetivos.

Las tres órdenes largas de desarrollo tienen seis, ocho y nueve objetivos.
GPT y los controles completaron tres recorridos cada uno. Con las fuentes
actualizadas, 3B completó tres recorridos y 7B completó dos, con un error JSON.
Todos terminaron antes de agotar 128 tokens. El error de 7B cerró con EOS a los
73 tokens: no fue agotamiento de salida ni timeout. 3B cambió una entrega por
colocación en DEV-053; terminar técnicamente no acredita fidelidad a la orden.

La referencia final más larga ocupa 69 tokens incluyendo un EOS, según ambos
tokenizadores locales. Esta comprobación estática no garantiza longitud o
corrección de una salida generada. Las pruebas reales de desarrollo fundamentan
conservar 128, y la telemetría nueva registra tokens generados, llegada al límite
y EOS para distinguir casos durante la campaña.

Los fallos JSON, la invención de referentes y la sustitución de capacidades
observados en desarrollo se preservan como limitaciones de los sistemas.
No se afirman capacidades nuevas por ampliar el timeout. No se aprobaron
semánticamente en bloque los resultados de desarrollo ni se alteraron los
resultados del piloto. El aviso de memoria nativa de cierre CLIPS persiste.

Se acepta como limitación metodológica la revisión por una sola persona, según
la decisión expresa de Sergio. No se ejecutará la muestra de segunda revisión
ni se estimará acuerdo entre revisores. Las propuestas automáticas se marcarán
como tales y los dictámenes principales requerirán aprobación humana posterior.

La admisión de cada redacción por el Command Generator original no está
certificada. Las coincidencias y familias se informarán con el alcance realmente
comprobado, sin afirmar novedad de familias a partir de ausencia de igualdad
literal. Los 60 escenarios principales no son 60 intenciones independientes.

## Análisis fijado

El resultado principal se obtiene del primer intento de cada repetición en el
bloque principal: 900 por sistema cuando la ejecución esté completa. Errores,
timeouts e interrupciones permanecen en sus denominadores; órdenes no iniciadas
se informan como pendientes. Se separan composición, límites y ambigüedad,
resolución de tarea y reconocimiento de límites. No habrá una tasa global que
mezcle esos resultados ni una puntuación única que combine coste y cumplimiento.

Se informarán cumplimiento 5/5, robustez de tríadas, consistencia literal y de
proyección operativa, contrato, latencia y recursos observables. La proyección
conserva la definición del piloto, sin tomarla como equivalencia funcional.
Los intervalos del 95 % y diferencias emparejadas usarán 10,000 remuestreos
agrupados por escenario, semilla 20261109; se incluirá sensibilidad al agrupar
por intención y resultados por familia. Formulaciones y repeticiones permanecen
juntas. Los programas de análisis posteriores deberán respetar estas decisiones.

La latencia separará completados, errores y timeouts; no se interpretará el
límite como tiempo real de finalización. Los recursos GPT internos se indicarán
no disponibles. Tokens cacheados y de razonamiento son subcategorías y no se
sumarán de nuevo. El gasto real consultado en Usage se distinguirá de estimaciones.

## Campañas preparadas y condiciones de inicio

- `reports/experiments/final_tesis_v1_20261108/`: las tres condiciones, 300 órdenes
  y cinco repeticiones, sin resultados ni consultas finales iniciadas.
- `reports/experiments/final_control_v1_20261108/`: 236 controles, una repetición,
  sin ejecución iniciada.

La preparación usa los metadatos capturados; cada fase Qwen verificará otra vez
su configuración antes de traducir. Conservar estas carpetas: están excluidas
de Git. No cambiar fuentes, paquetes, prompt o modelos entre fases. Un cambio
requiere otra versión, sin sobrescribir los intentos o manifiestos existentes.

El presupuesto de US$15 es un límite de trabajo, no una tarifa garantizada ni
un límite de facturación aplicado automáticamente por el programa. GPT se
operará en lotes de hasta 50 intentos nuevos, revisando el gasto atribuible en
Usage antes de continuar y deteniéndose si no hay margen. El desarrollo y las
recuperaciones se contabilizan aparte; verificar el saldo real antes del inicio.
Si el presupuesto impide completar, se documentará la campaña incompleta y se
resolverá antes de seguir; no se reducirá silenciosamente el denominador.

Las órdenes finales no se usaron para inferencia durante el cierre. Los
campos `execution_authorized=false` del paquete de datos aprobado permanecen
intactos: esta acta fija configuraciones y prepara la siguiente etapa, pero no
registra una autorización inexistente de lanzamiento.
