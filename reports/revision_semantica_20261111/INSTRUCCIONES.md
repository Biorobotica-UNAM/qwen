# Revisión semántica — resultados estabilizados el 11 de noviembre de 2026

## Alcance vigente: aclaraciones como trabajo futuro — 12 de noviembre de 2026

Por decisión de Sergio, la revisión actual se centra en planes y rechazos. Las 155 aclaraciones (55 grupos) tienen plan_verdict=no_aplicable y response_adequacy=no_aplicable, con review_status=out_of_scope_clarification y clarification_review_scope=trabajo_futuro. Las instrucciones anteriores de revisar su adecuación quedan diferidas. Los valores anteriores se conservan en las columnas *_before_clarification_scope y en la copia previa.

Esta etiqueta no aprueba la respuesta ni modifica la evaluabilidad de la tarea. Las cinco aclaraciones LIM-036 siguen teniendo clase no admitida según su ficha y no resuelven una tarea que exige plan o rechazo. Las 150 AMB mantienen su clase admitida histórica. Las diferencias continúan visibles en los diagnósticos congelados; no se eliminan las aclaraciones de los recuentos ni las tareas evaluables de sus denominadores.

Los planes con no_verificable conservan su dictamen: requieren evidencia sobre el contrato y no son respuestas de aclaración. El trabajo futuro incluirá formular preguntas, recibir respuestas, resolver referentes y evaluar el plan posterior. Consultar alcance_aclaraciones_20261112.json.

Revisor: Sergio. Se revisan las 300 órdenes, sus tres sistemas y cinco repeticiones: 4,500 resultados. Los 979 grupos de salidas idénticas facilitan la revisión; no constituyen 979 tareas independientes ni aprobaciones automáticas. No habrá segundo revisor y no se calculará acuerdo entre revisores.

## Material y estabilidad

Usar ../analisis_final_20261109/Resultados_experimento_final.html para abrir cada orden, su ficha, goals, plan completo o mensaje y repeticiones. Registrar decisiones en dictamenes_sergio.csv, copia de trabajo independiente que el generador de gráficas no sobrescribe. group_id y run_ids vinculan cada decisión a su evidencia. No editar las salidas, el prompt ni la referencia para acomodar un fallo observado. Si aparece un problema en la referencia, anotarlo y resolverlo de forma documentada para todos los sistemas antes de publicar tasas semánticas.

La cohorte conserva 45 registros GPT con goals corregidas manualmente. Al revisarlos, consultar también las goals originales en el detalle. Evaluar el plan realmente generado; la edición de goals no demuestra que el modelo haya producido esa interpretación ni corrige retrospectivamente su plan. Registrar en notes cualquier diferencia entre dictamen de goals originales y editadas.

## Procedimiento por grupo

1. Leer primero la instrucción y la ficha aprobada: subtareas, objetos/personas, destinos, atributos, restricciones, dependencias y respuestas admisibles.
2. Leer las goals y marcar goals_verdict: cumple, incumple, no_verificable o no_aplicable. Comparar intención, no coincidencia literal.
3. Leer TODO el plan y marcar plan_verdict con esos mismos valores. Comprobar cada subtarea, referente, destino, restricción y precedencia; admitir planes alternativos completos. Goals correctas no garantizan un plan correcto.
4. Para aclaraciones y rechazos, marcar response_adequacy: adecuada, inadecuada o no_verificable. Debe abordar una ambigüedad, contradicción o límite real según la ficha. Que la clase sea admisible no basta. Un plan parcial no es un rechazo adecuado.
5. Ante un error técnico, conservarlo como tal: failure_stage=tecnico. Si la tarea exige plan y no hay respuesta válida, plan_verdict=incumple; no convertirlo en no_aplicable. No atribuirle una interpretación semántica que no se pudo observar.
6. Escribir evidence con el requisito y el paso o fragmento que justifica la decisión. Un defecto observable implica incumplimiento, aunque otro aspecto sea no verificable. no_verificable significa evidencia insuficiente; no_aplicable depende de lo exigido por la ficha, no del fallo del modelo.
7. Antes de extender una decisión al grupo, confirmar misma instrucción, contexto, criterios y salida relevante para todos los run_ids. Si no comparten dictamen, dejar review_status=needs_split y detallar qué run_ids difieren; no aprobar el grupo completo.
8. Completar reviewer=Sergio, reviewed_at en ISO 8601 y review_status=completed al cerrar todos los dictámenes aplicables. En casos pendientes usar pending; para dudas usar needs_resolution.

failure_stage puede ser tecnico, goals, plan, aclaracion_rechazo, referencia o ninguno. Se pueden anotar varias causas en notes. Para planes, response_adequacy puede quedar no_aplicable; para mensajes sin plan, la aplicabilidad del plan la determina la ficha. No rellenar dictámenes humanos automáticamente desde los diagnósticos técnicos.

## Inicio recomendado

Comenzar con 10 órdenes como calibración del criterio, incluyendo principal, composición, límites y ambigüedad/contradicción. Revisar los tres sistemas y todas sus variantes. Estas órdenes siguen perteneciendo a la revisión completa; no se publicará ese subconjunto como tasa final. Resolver dudas antes de continuar con las restantes 290 órdenes.

La cola tiene orden por identificador, no por prioridad. Buscar case_id en el HTML y en el CSV permite trabajar por orden. Registrar también observaciones positivas concretas; la revisión abarca éxitos aparentes y fallos, no solo casos discrepantes.

## Ejemplo

Instrucción: llevar la manzana al cubo de basura. Si las goals expresan correctamente tomar la manzana y colocarla at=trash bin, pero el plan la coloca en una mesa, goals_verdict=cumple y plan_verdict=incumple. En evidence: «El destino solicitado es trash bin; el paso de colocación usa la mesa». No corregir el plan guardado.

## Cierre

Publicar por separado cumplimiento del plan, interpretación de goals y adecuación de aclaraciones/rechazos, por sistema y bloque. Mantener errores técnicos, no verificables y pendientes visibles en sus denominadores. No combinar todos los bloques en una única tasa que equipare cumplir un plan con rechazar correctamente. No presentar estos dictámenes como ejecución física del robot.

## Verificación asistida de AMB — 12 de noviembre de 2026

Consultar VERIFICACION_AMBIGUOS.md y auditoria_ambiguos_20261112.json. Las fichas AMB no exigen plan ejecutable: plan_verdict=no_aplicable refleja esa aplicabilidad, incluso si el sistema responde indebidamente con un plan. La columna observed_plan_verdict registra la evaluación de ese plan efectivamente producido; incumple significa que deja sin resolver la ambigüedad o contradicción de la ficha. response_adequacy=inadecuada registra el fallo de responder ejecutando la solicitud. Ninguna de esas marcas se convierte en aprobación humana: decision_origin y review_status identifican la revisión asistida pendiente de confirmación. Los valores previos están en plan_verdict_before_ambiguity_review y en la copia del CSV anterior.

Los 280 planes AMB fallan por la condición explícita de sus fichas, no por usar cualquier categoría genérica ni por carecer de goals de referencia. Un identificador interno como cup_1 no es incorrecto por sí mismo. En AMB-021, por ejemplo, el problema sería escoger una de las dos tazas sin preguntar cuál.

## Composición y límites — 12 de noviembre de 2026

VERIFICACION_COMPOSICIONES_LIMITES.md reúne las propuestas para los 956 planes completados de ambos bloques. revision_composiciones_limites_por_grupo.csv permite filtrar solo esos 230 grupos; auditoria_composiciones_limites_20261112.json conserva los pasos que sustentan cada comprobación. Los campos plan_verdict y observed_plan_verdict contienen propuestas asistidas pendientes de confirmación humana. argument_verdict indica coherentes, incorrectos o no_verificable; argument_findings enumera las razones.

Un incumplimiento observable prevalece sobre aspectos inciertos. La falta de un contrato verificable de identidad, memoria o rutas se mantiene como no_verificable cuando no hay otro defecto concluyente. En los 20 planes de LIM-025/028/031, la ficha exige rechazo: plan_verdict=no_aplicable y observed_plan_verdict=incumple registran respectivamente aplicabilidad y defecto de la respuesta generada.

Para confirmar, leer la ficha y los pasos indicados, ajustar el dictamen si procede, completar reviewer=Sergio y reviewed_at, y cambiar review_status a completed. Conservar decision_origin como antecedente de la propuesta asistida y anotar la confirmación humana en notes. No trasladar los recuentos de propuestas a las tasas finales hasta cerrar la revisión.

## Rechazos sin plan: criterio uniforme — 12 de noviembre de 2026

Toda respuesta de tipo rejected que no contiene plan tiene plan_verdict=no_aplicable. La pertinencia del rechazo se registra en response_adequacy. Así, el rechazo de LIM-011 tiene plan_verdict=no_aplicable aunque su rechazo pueda ser adecuado. Los 137 rechazos (96 grupos) siguen esta regla.

Las marcas previas cumple/incumple/no_verificable que estaban en plan_verdict se trasladaron, cuando response_adequacy estaba vacío, a adecuada/inadecuada/no_verificable en response_adequacy. Se conservaron los campos de revisor y estado de revisión, sin certificar una nueva revisión humana. La copia anterior y regla_rechazos_sin_plan_20261112.json documentan el cambio.

LIM-028 tiene dos situaciones distintas: un rechazo sin plan se evalúa por su adecuación; un plan Qwen generado para una acción no soportada conserva su defecto en observed_plan_verdict. La ficha exige rechazo y no una resolución mediante plan, por lo que ese plan tiene aplicabilidad de tarea no_aplicable.

## Cierre autónomo asistido — 12 de noviembre de 2026

Sergio autorizó analizar autónomamente los rechazos y casos no verificables. REVISION_AUTONOMA.md y auditoria_revision_autonoma_20261112.json documentan 400 resultados en 162 grupos. assisted_completed identifica una decisión cerrada por IA; assisted_closed_unverifiable identifica una dependencia examinada que sigue sin evidencia concluyente. assistant_reviewer=IA y decision_origin distinguen la procedencia. El campo reviewer de Sergio y sus notas no se rellenan ni se sustituyen por la revisión asistida.

Se analizaron todos los 137 rechazos: 126 adecuados, nueve inadecuados y dos no verificables. Las ocho respuestas MAIN de seguimiento antes marcadas adecuadas se corrigieron con evidencia. Los 263 planes antes no verificables permanecen con ese dictamen y ahora tienen identificado el contrato o dato que falta. Estos dictámenes no implican ejecución física del robot ni una tasa global de éxito semántico.

## Condiciones confirmadas por Sergio — 12 de noviembre de 2026

La confirmación posterior del escenario y el ejecutor resuelve los 263 planes y dos rechazos antes no verificables. Los dictámenes actuales están en CONFIRMACIONES_ESCENARIO_EJECUTOR.md y confirmaciones_escenario_ejecutor_20261112.json. Los planes quedan en 260 cumple y tres incumple; los rechazos del análisis quedan en 126 adecuados y 11 inadecuados. No quedan no verificables en la cola. Las auditorías anteriores son instantáneas históricas.

La unicidad del destinatario se aplica a los casos COMP confirmados, sin anular la multiplicidad explícita de AMB. La persistencia de nombre/gesto y el reporte dinámico de postura se aceptan por confirmación del responsable del escenario. find_pose no conserva simultáneamente la ropa y la postura: los dos LIM-016 pendientes incumplen. approach requiere localizar primero al destinatario: el COMP-016 que entrega desde desk sin localizar host_1 ni volver al punto del operador incumple. Para LIM-033 se registra la garantía declarada de acceso bajo la restricción; no se deduce de conocer por sí solo las coordenadas.

scenario_confirmation_by=Sergio registra quién confirmó las condiciones; el dictamen de plan continúa identificado como aplicación asistida por IA. Las notas previas y reviewer se conservan. Se declara que estas condiciones fueron confirmadas después de observar los resultados y que Sergio las describe como previas.

## Consolidación de métricas — 12 de noviembre de 2026

El generador de reports/analisis_final_20261109 une esta hoja por run_id y publica 4,500 resultados semánticos, métricas por bloque, desenlaces, procedencia e intervalos descriptivos emparejados. La fuente de dictámenes sigue siendo dictamenes_sergio.csv; el generador solo la lee y comprueba su huella.

La resolución se calcula sobre las tareas que la ficha declara evaluables: 900 de principal, 200 de composición y 160 de límites por sistema, incluyendo errores y respuestas sin plan. Las 200 de AMB por sistema se describen por tipo y adecuación de respuesta. El cumplimiento entre planes producidos se informa con otro denominador. Un rechazo adecuado no se convierte en plan cumplido. Las 155 aclaraciones conservan su clasificación y las cinco de LIM-036 no se retiran del denominador.

El reporte identifica marcas previas sin firma, reglas automáticas, revisión IA y condiciones confirmadas por Sergio. No modifica reviewer ni review_status y no convierte metadatos incompletos en firmas humanas. Para consultar los dictámenes actuales por ejecución, usar resultados_semanticos_por_intento.csv o el filtro semántico del HTML.
