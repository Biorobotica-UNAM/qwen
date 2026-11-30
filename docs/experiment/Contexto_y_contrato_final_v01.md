# Contexto y contrato del experimento final v1.0

Estado: especificación fijada en el cierre técnico previo a la campaña principal.
Complementa el protocolo y las fichas aprobadas; no modifica sus textos ni
constituye autorización de ejecución. Las decisiones y huellas de configuración
se registran en el acta de configuración.

## Contexto de cada solicitud

Cada orden es independiente, sin conversación previa ni memoria entre órdenes.
El estado inicial es ubicación desconocida, manos vacías, focus desactivado y
manipulación habilitada. Las entidades y lugares mencionados se consideran
existentes y accesibles, salvo que la orden declare una ambigüedad o limitación.
Se evalúa la planificación computacional; no se ejecuta el robot.

Una referencia definida identifica la entidad indicada por su nombre o descriptor,
salvo multiplicidad, empate o falta de referente explícitos en la orden. No se
infiere que una persona cualquiera satisface un nombre, gesto o vestimenta.
Las situaciones de multiplicidad de AMB-021–030 ya están escritas en inglés en
la entrada: el modelo no necesita consultar la ficha para conocerlas. Los
pronombres sin antecedente no se resuelven usando órdenes anteriores.

Se deben cumplir todas las subtareas y sus precedencias. Un retorno adicional
a `instruction_point` es admisible si no contradice una instrucción; no sustituye
subtareas ni anula un destino final explícito. `inspection point` es un lugar
distinto de `instruction_point`.

## Información que recibe cada arquitectura

Las tres condiciones reciben exactamente la misma orden inglesa, sin traducción,
objetivos de referencia, clase esperada, notas del revisor ni criterio por caso.
No se concatenan las fichas a las solicitudes.

Qwen recibe una conversación nueva con un único mensaje de usuario, procesado
por el normalizador y la plantilla de chat de su adaptación. El conocimiento de
dominio está en el entrenamiento y los catálogos del normalizador; CLIPS aplica
su estado inicial y contrato al expandir objetivos. GPT recibe además el prompt
sistemático v1.6 y el esquema de respuesta, que describen dominio, estado y
expansión. Estas diferencias de representación son parte de las arquitecturas;
no se afirma igualdad de prompts ni de conocimiento interno.

Las convenciones del escenario son comunes para el dictamen. Se conserva la
entrada original y la normalizada de Qwen. Cualquier modificación posterior del
prompt, normalizador, adaptador, reglas o contexto requiere otra versión y otra
campaña. El campo histórico `pending_common_context_definition` de las fichas
aprobadas se resuelve documentalmente mediante este archivo y el acta; no se
reescriben las fichas para cambiar su huella.

## Identidad de entidades y contrato de salida

Los objetivos válidos son `go`, `find`, `take`, `deliver`, `place`, `guide`,
`follow`, `count`, `tell`, `save`, `answer_question` y `greet`. `find/count`
requieren `kind=person|object`; un tipo explícito prevalece sobre capitalización
y heurísticas de nombre. Los objetivos retirados `drop/talk` no se admiten;
la acción ejecutora `drop`, usada al expandir colocación, sí forma parte del
contrato. La fuente de acciones y parámetros es
`chatgpt_planner/response_schema.json`, más las reglas y prompt inventariados.

Por instrucción de Sergio, **los identificadores de objeto no distinguen
mayúsculas y minúsculas**: `Water` y `water` son el mismo objeto con
`kind=object`. Esta equivalencia se mantiene al seguir ese objeto en adquisición,
entrega, colocación y reporte. No cambia su tipo ni hace equivalentes dos
objetos distintos. No se extiende a nombres de personas, ubicaciones, destinos,
atributos, claves de memoria ni protocolos de interacción.

El evaluador 2.1 conserva `goals_exact_match` literal y añade
`goals_object_case_match`, comparación canónica que ignora mayúsculas solo en
identificadores de objeto tipados y sus referencias inequívocas. Las salidas
crudas, los hechos y los planes mantienen su grafía original. La coincidencia
es diagnóstica; no otorga cumplimiento semántico automático. Los planes se
revisan con esa misma regla de identidad del objeto.

`gesture='waving person'` es el atributo canónico de objetivos; los identificadores
operativos de percepción se comprueban contra las reglas. No se equiparan
atributos solo por parecido textual. Cada paso requiere una acción admitida y
un parámetro no vacío, numeración y cierre compatibles con el esquema y validador.
El único `say task completed` debe ser la última operación. Un plan completo
además debe preservar referentes, origen de memoria, focus y precedencias.

## Límites y evaluación

JSON inválido, timeout, error de transporte o plan incompleto nunca constituyen
un rechazo adecuado. Un objeto etiquetado correctamente no hace correcto un
plan que omite una tarea o inventa un referente. Aclaraciones y rechazos se
admiten únicamente conforme a las clases y condiciones de cada ficha.

La ausencia de objetivos canónicos no hace que una tarea deje de ser evaluable.
Los controles solo se aplican a las 236 órdenes con referencia canónica aprobada
y aplicable. Resolución de tarea y reconocimiento correcto de un límite se
informan por separado. No se añade soporte de vuelo, inspección, conteo filtrado
por ropa, peso real ni otras capacidades solo para hacer pasar las pruebas.

Sergio será el único revisor humano, según su confirmación. No habrá segunda
revisión independiente ni estimación de acuerdo entre revisores. Los dictámenes
asistidos por software se distinguirán de las decisiones humanas. Esta es una
desviación explícita de la propuesta de doble revisión del protocolo v0.1.
