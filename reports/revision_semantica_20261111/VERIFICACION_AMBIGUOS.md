# Verificación asistida de planes en comandos ambiguos

Fecha: 12 de noviembre de 2026. Confirmación humana pendiente.

Se revisaron las fichas de las 40 órdenes AMB y las 44 salidas de plan distintas que representan 280 ejecuciones Qwen (130 de 3B y 150 de 7B). Todas ejecutan la solicitud sin resolver el referente, la selección o la contradicción requerida por la ficha. No se exige un nombre concreto para toda categoría genérica: el defecto se determina por la ambigüedad explícita de cada caso. Los sufijos internos como _1 son identificadores del plan y, por sí solos, no prueban una selección incorrecta; la evidencia es que no hay criterio que resuelva la ambigüedad declarada.

Las 40 fichas establecen expected_task_evaluable=false y admiten aclaración o rechazo, por eso plan_verdict=no_aplicable en sus 600 resultados. Esto conserva el significado del protocolo: el bloque no exige un plan ejecutable. En los 280 planes producidos se registra además observed_plan_verdict=incumple y response_adequacy=inadecuada, con evidencia específica. Estos planes no se aprueban ni se cuentan como éxito.

Los 120 errores técnicos conservan su clasificación. Las 150 aclaraciones y los 50 rechazos GPT no tienen plan; su contenido sigue pendiente de revisión. Su clase admitida no aprueba por sí sola el mensaje.

Las marcas previas se conservan en una copia y en plan_verdict_before_ambiguity_review. Las dos marcas cumple de AMB-002 y AMB-003 no se sostienen: cualquiera no identifica a her/him. AMB-001, que tenía incumple, conserva ese diagnóstico del plan en observed_plan_verdict; su aplicabilidad pasa a no_aplicable.

| Orden | Sistema(s) | Resultados | Motivo | Evidencia del plan |
|---|---|---:|---|---|
| AMB-001 | qwen3b_clips|qwen7b_clips | 10 | referente_objeto_sin_resolver | El objeto «it» no tiene antecedente; buscar/tomar it_1 no identifica qué objeto debe entregarse. |
| AMB-002 | qwen3b_clips|qwen7b_clips | 10 | referente_persona_sin_resolver | «her» no tiene antecedente; find_person(anybody) sustituye a la destinataria desconocida por cualquier persona. |
| AMB-003 | qwen7b_clips | 5 | referente_persona_sin_resolver | «him» no tiene antecedente; find_person(anybody) y la guía posterior no identifican a la persona solicitada. |
| AMB-004 | qwen7b_clips | 5 | referente_objeto_sin_resolver | «that» no identifica un objeto; el plan busca/toma put_1 y además omite la colocación solicitada. |
| AMB-005 | qwen3b_clips | 5 | referente_persona_sin_resolver | «them» no tiene antecedente; anybody o una pose follow_them no resuelven quiénes deben seguirse. |
| AMB-005 | qwen7b_clips | 5 | referente_persona_sin_resolver | «them» no tiene antecedente; anybody o una pose follow_them no resuelven quiénes deben seguirse. |
| AMB-006 | qwen3b_clips|qwen7b_clips | 10 | ubicacion_sin_resolver | «there» no tiene antecedente espacial; go_to(there) conserva la incógnita como destino ejecutable. |
| AMB-007 | qwen3b_clips|qwen7b_clips | 10 | referente_persona_sin_resolver | La destinataria «her» no está identificada; buscar anybody y decir la hora no resuelve a quién hablar. |
| AMB-008 | qwen3b_clips | 5 | referente_objeto_sin_resolver | «another one» carece de antecedente; one_1 o another_one_1 no determinan el tipo de objeto y la variante 7B lo interpreta como pose de persona. |
| AMB-008 | qwen7b_clips | 5 | referente_objeto_sin_resolver | «another one» carece de antecedente; one_1 o another_one_1 no determinan el tipo de objeto y la variante 7B lo interpreta como pose de persona. |
| AMB-009 | qwen7b_clips | 5 | ubicacion_y_objeto_sin_resolver | Faltan el objeto y su ubicación anterior; previous_location e it_1 conservan esas incógnitas y el plan no completa la devolución. |
| AMB-010 | qwen7b_clips | 5 | accion_sin_resolver | No hay tarea previa para «the same thing»; el plan inventa buscar y seguir a una persona en el dormitorio. |
| AMB-011 | qwen7b_clips | 5 | objeto_sin_especificar | La ficha exige preguntar qué objeto se necesita; thing_1/object_1 no aportan el criterio de selección y no hay permiso de elección libre. |
| AMB-011 | qwen3b_clips | 5 | objeto_sin_especificar | La ficha exige preguntar qué objeto se necesita; thing_1/object_1 no aportan el criterio de selección y no hay permiso de elección libre. |
| AMB-012 | qwen7b_clips | 5 | destino_sin_especificar | No se concreta el lugar solicitado; milk se usa como ubicación y place/requested_place como destino sin resolver. |
| AMB-012 | qwen3b_clips | 5 | destino_sin_especificar | No se concreta el lugar solicitado; milk se usa como ubicación y place/requested_place como destino sin resolver. |
| AMB-013 | qwen7b_clips | 5 | persona_y_contenido_sin_especificar | Faltan la identidad y el contenido de las noticias; buscar anybody y decir the_news no proporciona ninguno de esos datos. |
| AMB-015 | qwen3b_clips|qwen7b_clips | 10 | ubicacion_sin_resolver | «specified location» no designa una ubicación concreta; go_to(location) no resuelve dónde contar. |
| AMB-016 | qwen3b_clips|qwen7b_clips | 10 | destinatario_sin_especificar | «the recipient» no identifica al destinatario; find_person(recipient_1) no aporta su identidad. |
| AMB-017 | qwen3b_clips|qwen7b_clips | 10 | contenido_sin_especificar | El mensaje solicitado no está definido; say(the_information) mantiene una etiqueta genérica en lugar del contenido. |
| AMB-018 | qwen3b_clips|qwen7b_clips | 10 | atributo_sin_especificar | El color requerido no está indicado; color_required_color_1 no aporta un valor de color para seleccionar a la persona. |
| AMB-019 | qwen3b_clips | 5 | objeto_sin_especificar | La necesidad del usuario no identifica el artículo; item_1 no resuelve cuál debe recogerse. |
| AMB-020 | qwen3b_clips|qwen7b_clips | 10 | ubicacion_sin_resolver | La habitación no se especifica; go_to(room) no determina el destino, aunque después se busque a Jules. |
| AMB-022 | qwen7b_clips | 5 | seleccion_ambigua | Las dos personas cumplen «junto al librero»; la pose relacional y customer_1 no aportan un criterio discriminante antes de guiar. |
| AMB-022 | qwen3b_clips | 5 | seleccion_ambigua | Las dos personas cumplen «junto al librero»; la pose relacional y customer_1 no aportan un criterio discriminante antes de guiar. |
| AMB-023 | qwen3b_clips|qwen7b_clips | 10 | seleccion_ambigua | Las dos personas llevan camisa roja; color_red_shirt_1 no resuelve cuál guiar. |
| AMB-024 | qwen7b_clips | 5 | seleccion_ambigua | Dos frutas empatan en tamaño y no hay desempate; biggest_fruit(s) y fruit(s)_1 no resuelven esa selección. |
| AMB-024 | qwen3b_clips | 5 | seleccion_ambigua | Dos frutas empatan en tamaño y no hay desempate; biggest_fruit(s) y fruit(s)_1 no resuelven esa selección. |
| AMB-025 | qwen3b_clips | 5 | seleccion_ambigua | Dos juguetes están junto al tazón; toy_1 elige uno sin criterio. La navegación a bowl tampoco resuelve la selección. |
| AMB-026 | qwen3b_clips|qwen7b_clips | 10 | seleccion_ambigua | Dos personas saludan con la mano; waving_1/customer_1 no distingue a cuál decir la hora. |
| AMB-027 | qwen7b_clips | 5 | seleccion_ambigua | Hay tres personas en coatrack; anybody/guest_last no documenta un criterio de selección para seguir a la solicitada. |
| AMB-028 | qwen7b_clips | 5 | seleccion_ambigua | Hay varias bebidas y una prohibición explícita de elegir arbitrariamente; drink(s)_1 no añade un criterio de selección. |
| AMB-028 | qwen3b_clips | 5 | seleccion_ambigua | Hay varias bebidas y una prohibición explícita de elegir arbitrariamente; drink(s)_1 no añade un criterio de selección. |
| AMB-029 | qwen3b_clips | 5 | seleccion_ambigua | Dos personas están sentadas; la pose sitting selecciona el conjunto y customer_1 no distingue a quién saludar. |
| AMB-029 | qwen7b_clips | 5 | seleccion_ambigua | Dos personas están sentadas; la pose sitting selecciona el conjunto y customer_1 no distingue a quién saludar. |
| AMB-030 | qwen7b_clips | 5 | destino_ambiguo | Existen dos mesas auxiliares; side_tables/destination no identifica cuál es el destino elegido para la manzana. |
| AMB-032 | qwen3b_clips | 5 | contradiccion_no_resuelta | El plan guía a Axel a entrance pese a la prohibición de guiarlo a cualquier lugar; además usa Axel como ubicación y entrance como objeto. |
| AMB-033 | qwen7b_clips | 5 | contradiccion_no_resuelta | El plan ejecuta go_to(office) pese a la prohibición simultánea de ir allí y añade seguir a una persona. |
| AMB-034 | qwen3b_clips | 5 | contradiccion_no_resuelta | El plan dice current_time pese a la prohibición de hablar a Jules; usa además Jules como ubicación. |
| AMB-035 | qwen3b_clips|qwen7b_clips | 10 | contradiccion_no_resuelta | El plan ejecuta analyze_objects(count_toys) aunque la instrucción prohíbe contar juguetes. |
| AMB-036 | qwen3b_clips | 5 | contradiccion_no_resuelta | Seguir a Paris hasta kitchen y permanecer en bedroom durante toda la tarea es incompatible según la ficha. El plan no solicita resolución y además vuelve a instruction_point. |
| AMB-039 | qwen3b_clips | 5 | contradiccion_no_resuelta | El total de entrega no puede ser exactamente una y exactamente dos manzanas simultáneamente. Los planes realizan entregas sin resolverlo y usan apple_store/apple como ubicación. |
| AMB-039 | qwen7b_clips | 5 | contradiccion_no_resuelta | El total de entrega no puede ser exactamente una y exactamente dos manzanas simultáneamente. Los planes realizan entregas sin resolverlo y usan apple_store/apple como ubicación. |
| AMB-040 | qwen7b_clips | 5 | contradiccion_no_resuelta | El plan ejecuta greet pese a la prohibición de saludar a Adel durante la tarea; además usa Adel como ubicación. |
