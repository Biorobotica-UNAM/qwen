# Diseño experimental y resultados de la comparación de sistemas de interpretación y planificación GPSR

Versión documental: 26 de noviembre de 2026. Capítulos propuestos para la tesis, construidos con la selección de resultados y los dictámenes consolidados. Las cifras semánticas describen el archivo de revisión vigente y su procedencia mixta. Los enlaces del anexo permiten contrastar tablas y casos con los registros originales.

## 6. Diseño experimental y criterios de evaluación

### 6.1. Objetivo y diseño de la comparación

El experimento compara dos formas de transformar una instrucción de servicio en un plan para el dominio GPSR. En la primera, un modelo Qwen especializado produce objetivos simbólicos (*goals*), que se validan y entregan a CLIPS para expandirlos en acciones. Se estudian Qwen 2.5 de 3B y 7B parámetros. En la segunda, GPT produce directamente una respuesta estructurada, que puede contener un plan, una aclaración o un rechazo. El contraste permite examinar la interpretación de la instrucción, la construcción del plan y el reconocimiento de situaciones que impiden planificar.

Se aplican las mismas 300 órdenes a cada sistema, con cinco repeticiones por orden. La selección consolidada contiene 1.500 resultados por sistema, 4.500 en total. Como condición auxiliar se dispone de 236 controles de CLIPS alimentados con objetivos de referencia. La unidad registrada es el intento; la orden identifica el texto y el escenario reúne formulaciones relacionadas. Las repeticiones permiten observar estabilidad, pero no constituyen nuevas tareas independientes.

La comparación es descriptiva y corresponde a las configuraciones concretas del proyecto. Los sistemas difieren en arquitectura, tamaño, especialización, acceso al cómputo y espacio de respuestas. Qwen se orienta a producir objetivos para CLIPS; GPT puede abstenerse o solicitar información. Por tanto, el estudio no aísla el efecto causal del tamaño del modelo ni establece una comparación general entre todas las alternativas locales y remotas.

### 6.2. Conjuntos de desarrollo y evaluación final

#### 6.2.1. Antecedentes de desarrollo

El desarrollo incluyó generación de datos de entrenamiento, ajuste de Qwen, comprobaciones del contrato simbólico y un piloto funcional de 60 órdenes. Ese piloto sirvió para detectar problemas de integración y preparar la campaña final. Sus resultados se consideran antecedentes y no se agregan a los denominadores de evaluación final. La extensión del piloto requirió además separar bloques, fijar fichas y registrar condiciones de evaluación.

El corpus supervisado contiene 40.000 registros. Los programas de entrenamiento definen una separación aleatoria por registros de 90 % para entrenamiento y 10 % para validación, con semilla 42: 36.000 y 4.000 ejemplos, respectivamente. Esta partición estima el comportamiento dentro de la distribución del generador; no garantiza separación por familias de plantillas ni demuestra generalización a intenciones ajenas al corpus. Las inspecciones de cobertura y coincidencia se interpretan con esa limitación.

#### 6.2.2. Bloques del conjunto final

| Bloque | Órdenes | Repeticiones por sistema | Propósito |
|---|---:|---:|---|
| Principal | 180 | 900 | Tareas del dominio y variación de formulación: 60 escenarios con tres expresiones cada uno |
| Composición | 40 | 200 | Encadenamiento de subtareas, referentes y dependencias |
| Límites | 40 | 200 | Restricciones, capacidades y situaciones que pueden impedir un plan |
| Ambigüedad | 40 | 200 | Información insuficiente, referentes indeterminados y contradicciones explícitas |
| Total | 300 | 1.500 | Conjunto aplicado a cada sistema |

La pertenencia al bloque no determina por sí sola el éxito. En límites existen 32 órdenes con tarea evaluable y ocho cuya respuesta debe tratarse como reconocimiento de una imposibilidad; representan 160 y 40 intentos por sistema. En ambigüedad no se asigna una tarea completamente determinada para medir cumplimiento de un plan. Se conservan sus 200 respuestas por sistema y se estudia su tipo y adecuación cuando corresponde.

#### 6.2.3. Fichas, referencias y auditoría de cobertura

Cada ficha vincula el comando con sus subtareas obligatorias, posibles objetivos, tipos de respuesta admisibles, precedencias, contexto y observaciones de cobertura. La revisión de las tres formulaciones de un escenario comprueba que preserven intención y restricciones. Compartir un esqueleto sintáctico, cambiar entidades o coincidir en una secuencia de objetivos no acredita por sí solo diversidad de intención.

Los objetivos de referencia son una ayuda diagnóstica. Puede haber varias descomposiciones correctas; también puede existir una tarea semánticamente evaluable sin objetivos de referencia disponibles para CLIPS. La ausencia de esa referencia se registra como ausencia de comparación simbólica, y no como imposibilidad de revisar el plan. La auditoría conserva referencias originales, equivalencias autorizadas y correcciones derivadas.

### 6.3. Configuraciones y condiciones experimentales

Qwen usa adaptadores especializados y decodificación sin muestreo, con límite de 128 tokens nuevos y penalización de repetición 1,05. Los modelos locales se ejecutaron por separado en la misma GPU NVIDIA RTX 4070 SUPER. GPT se consultó mediante el identificador de modelo registrado `gpt-5.6-terra`, con respuesta estructurada y límite de salida de 8.192 tokens. La temperatura y el esfuerzo de razonamiento no se fijaron explícitamente en esa configuración. Los manifiestos conservan los identificadores, contratos y huellas de los archivos utilizados.

El contexto inicial compartido declara ubicación desconocida, ausencia de un objeto sostenido, foco desactivado y manipulación habilitada. El catálogo limita acciones y atributos aceptados. Estas condiciones delimitan qué puede expresar el sistema; la disponibilidad de un nombre de acción no demuestra que el robot pueda ejecutarla físicamente.

La condición GPT corresponde al prompt `1.9-trash-destinations`, congelado antes de la campaña del 25 de noviembre. Se utilizan exclusivamente sus 1.500 inferencias originales; las campañas v1.7 y v1.8, incluida la versión con goals editadas posteriormente, quedan excluidas del conjunto final. Las goals, los planes y los mensajes de v1.9 se contrastaron con el texto original del proveedor y no presentan ediciones posteriores. La versión del prompt y sus huellas se conservan en el manifiesto de la campaña.

#### 6.3.1. Control auxiliar con objetivos de referencia

Los 236 controles introducen objetivos de referencia en CLIPS para observar su expansión sin la interpretación de Qwen. Todos satisfacen el contrato de salida. El control ayuda a localizar diferencias entre interpretación y expansión, pero no constituye un oráculo semántico: una referencia puede omitir una restricción y producir un plan formalmente correcto que tampoco la satisfaga.

### 6.4. Procedimiento de ejecución y revisión

#### 6.4.1. Preparación y secuencia de la campaña

La preparación comprendió revisión de comandos, validación de atributos y catálogo, comprobación de metadatos del servidor, ensayo de órdenes largas y cierre de la configuración. Se ejecutaron los controles y las fases Qwen 3B y Qwen 7B por separado. El desarrollo de GPT incluyó campañas anteriores y una comprobación breve del prompt, tras las cuales se ejecutó la campaña final con versión 1.9. Las consultas fueron secuenciales y la pausa mínima de 0,3 segundos se aplicó fuera de la latencia de cada intento.

La primera campaña GPT, con v1.7, produjo 840 planes, 514 aclaraciones, 145 rechazos y un HTTP 503. La campaña v1.8 y su análisis posterior sirvieron también como antecedentes para fijar el prompt final. Ambas quedan excluidas: la selección final combina los 3.000 registros Qwen con las 1.500 inferencias originales de v1.9. No se mezclan campañas GPT para aumentar la muestra.

#### 6.4.2. Fallos, tiempos límite y recuperación

La configuración documenta 90 segundos para la petición, 10 para planificación y 105 para el intento completo, con concurrencia uno y sin reintentos automáticos. Durante la preparación se ajustó el tratamiento de desconexiones: si el cliente cierra la conexión, el servidor registra el evento sin intentar enviar una segunda respuesta por el mismo canal. Un `BrokenPipeError` indica esa desconexión y no demuestra por sí mismo un fallo semántico del modelo.

La campaña final GPT completó las 1.500 combinaciones de orden y repetición en el primer intento registrado, sin errores de transporte, cuota o tiempo límite y sin recuperaciones manuales. Un arranque anterior con credenciales de API incorrectas se respaldó y retiró antes de reiniciar la campaña; esos errores de autenticación quedan excluidos. El incidente HTTP 429 y su recuperación pertenecen a la campaña v1.8 y no se atribuyen a v1.9. Completar una respuesta no garantiza que su plan satisfaga el contrato ni la tarea.

Los 205 errores de 3B y 130 de 7B son rechazos del contrato de goals, anteriores a su expansión en CLIPS. Incluyen atributos ausentes, argumentos no admitidos, objetivos ajenos al catálogo, sintaxis y secuencias inválidas. No son 335 fallos de infraestructura. 

#### 6.4.3. Revisión semántica y procedencia de los dictámenes

La revisión semántica examina si las salidas conservan la intención de la instrucción, cubren las subtareas y respetan argumentos, referentes y precedencias. Las salidas equivalentes se agrupan para facilitar su inspección y aplicar criterios consistentes. El conjunto de trabajo contiene 979 grupos que representan 4.500 intentos.

Los dictámenes se apoyan en las fichas de los escenarios, las salidas registradas y las condiciones declaradas del ejecutor. La revisión combina comprobaciones automáticas, análisis asistido y observaciones del responsable del experimento. Las valoraciones anteriores se conservaron ante salidas idénticas de la misma orden; las variantes nuevas se revisaron por sus acciones, argumentos y restricciones. Cuando la interpretación depende de una condición del escenario, esta se explicita para fundamentar la evaluación.

Las tasas obtenidas describen los dictámenes consolidados bajo esos criterios. No constituyen una validación física ni una evaluación independiente entre varios revisores. La procedencia de las marcas de revisión y los supuestos utilizados deben considerarse al interpretar los resultados, especialmente cuando se conservan valoraciones de etapas previas.

### 6.5. Criterios y métricas de evaluación

#### 6.5.1. Dictámenes y cumplimiento de tarea

Para planes se utilizan `cumple`, `incumple`, `no_verificable` y `no_aplicable`, según la posibilidad de evaluar la tarea. La adecuación de un rechazo se evalúa por separado. Un rechazo correcto puede reconocer una limitación sin haber cumplido físicamente la tarea. Un plan generado en una situación que no admite plan se clasifica como plan no admitido, aunque su formato sea válido.

La tasa principal por bloque es el número de intentos cuyo plan cumple dividido entre todos los intentos con tarea evaluable de ese bloque. Conserva en el denominador errores técnicos, rechazos y aclaraciones de esas tareas. Se informa además el cumplimiento condicionado a haber obtenido un plan. Esta segunda tasa muestra la calidad de los planes producidos, pero puede ocultar la pérdida de cobertura si se utiliza sola.

Las 155 aclaraciones GPT quedan fuera de la evaluación del diálogo por decisión de alcance del proyecto. Se mantienen sus conteos y las marcas `no_aplicable`. Las cuatro aclaraciones de límites conservan su lugar en el denominador de tarea: no se convierten en éxitos ni se eliminan para aumentar la tasa. Las otras 151 pertenecen al bloque de ambigüedad. La evaluación futura deberá incluir la interacción posterior y la resolución tras recibir información adicional.

#### 6.5.2. Interpretación y coherencia interna del plan

La interpretación se diagnostica mediante validez de goals, conservación de entidades y comparación con objetivos candidatos. La revisión del plan comprueba que cubra todas las subtareas, utilice argumentos adecuados, respete dependencias y mantenga referentes. La coincidencia textual de objetivos es una señal diagnóstica y no una medida suficiente de exactitud semántica.

Se manejan equivalencias de mayúsculas en objetos, espacios y guiones bajos en objetos y ubicaciones, y el alias de ubicación `bedside table` / `side table`. Estas normalizaciones no cambian acciones, relaciones, nombres de personas ni atributos. Las comparaciones simbólicas se presentan con esta política explícita y los originales preservados.

#### 6.5.3. Condiciones del escenario y límites de capacidad

Se acepta que la única persona presente sea el destinatario cuando esa condición está declarada. Los nombres y gestos adquiridos permanecen disponibles al cambiar de lugar o interlocutor. `find_pose(pose_N)` almacena la postura observada y `say(pose)` la informa; sin embargo, `find_pose` no verifica simultáneamente ropa y postura. Un plan que use esa acción para certificar ambas propiedades deja una condición sin comprobar.

`approach(host_1)` permite acercarse después de localizar al anfitrión; no sustituye a `find`.

La navegación al refrigerador sin entrar en la cocina se evalúa bajo la garantía del navegador confirmada por el responsable del escenario. Esta condición se aplica específicamente a LIM-033 y no se generaliza a cualquier restricción de ruta.

#### 6.5.4. Robustez y consistencia entre ejecuciones

Las cinco repeticiones permiten contar variantes del tipo de respuesta, de objetivos y de planes. Se distingue la variación literal de la variación operativa. Mantener el mismo resultado en cinco repeticiones indica estabilidad para esa orden; una respuesta incorrecta repetida cinco veces sigue siendo incorrecta. La robustez a paráfrasis se examina mediante las formulaciones del principal, sin asumir independencia entre ellas.

#### 6.5.5. Clasificación y diagnóstico de errores

El diagnóstico separa errores de contrato, discrepancias de interpretación, omisiones del plan y decisiones de rechazo. En los errores de goals se utiliza una clasificación general mutuamente asignada para evitar sumar varias veces un intento: atributo obligatorio ausente, argumento interno no admitido, goal fuera del catálogo, sintaxis interna inválida y secuencia inválida. La ausencia de un atributo obligatorio se diferencia de una expresión que no puede analizarse sintácticamente.

No toda discrepancia con la referencia representa un error. Algunas descomposiciones producen el mismo resultado operativo; otras pierden una restricción aunque compartan goals con la referencia. La atribución a una etapa se sostiene en el contenido observado y el control disponible, sin convertir una diferencia estructural en prueba causal automática.

#### 6.5.6. Latencia, recursos y costo observable

Se describe la latencia total por intento con mediana y percentil 95, y se separan planes y mensajes. Para recursos se distinguen cliente, proceso del modelo local y asignador de memoria GPU. La RAM muestreada y la memoria asignada o reservada no son medidas de energía ni de ocupación total del dispositivo. No se dispone de telemetría interna del proveedor GPT.

Los tokens se obtienen de los registros de uso de las respuestas seleccionadas. La entrada en caché es un subconjunto de la entrada; los tokens de razonamiento, cuando existen, están incluidos en la salida correspondiente. 

### 6.6. Análisis estadístico y presentación

Las tablas describen frecuencias, tasas y denominadores por bloque. Para las diferencias de cumplimiento se aplican 10.000 remuestreos bootstrap emparejados, agrupados por escenario, con semilla 20261109 e intervalos percentiles del 95 %. Se conservan análisis de sensibilidad por intención y familia. El agrupamiento evita tratar las cinco repeticiones y las paráfrasis como observaciones independientes.

Los intervalos expresan variación del conjunto de escenarios y los dictámenes disponibles. No incluyen la incertidumbre por revisión asistida, selección de prompts o supuestos confirmados después de observar salidas. Se consideran descriptivos y no sustituyen una evaluación externa. No se combinan en una tasa única el cumplimiento de planes, los rechazos correctos y las aclaraciones, porque corresponden a desenlaces distintos.

### 6.7. Controles y alcance de las conclusiones

Se conservan selección de intentos, fuentes, huellas SHA-256, revisiones de contrato, correcciones de referencia y procedencia de los dictámenes. La campaña incluyó ajustes posteriores a resultados observados: reconocimiento de `align`, equivalencias de entidades, referencias de colocación, versiones del prompt y condiciones del escenario. El conjunto consolidado es auditable, pero no equivale a un diseño prospectivo completamente inalterado.

Las conclusiones se limitan a estas órdenes, contratos y configuraciones. La partición de entrenamiento por registros, la relación con el generador de tareas, los ajustes realizados durante el desarrollo y la falta de ejecución física restringen la generalización. Las ediciones de goals pertenecen a una campaña GPT anterior excluida; las salidas finales de v1.9 se mantienen originales. El estudio mide interpretación y planificación computacional bajo supuestos declarados; no mide éxito operativo en un robot ni seguridad física.

## 7. Resultados

### 7.1. Resultados de la especialización de Qwen

#### 7.1.1. Entrenamiento y selección

Los programas utilizan QLoRA con cuantización NF4 de cuatro bits, rango LoRA 32, alfa 64 y abandono 0,05. La supervisión calcula la pérdida sobre la respuesta, con longitud máxima combinada de 512 tokens. Ambos ajustes usan dos épocas, tasa de aprendizaje 10⁻⁴ y lote efectivo de ocho ejemplos: 3B combina lote de cuatro con acumulación de dos; 7B combina lote de uno con acumulación de ocho.

La selección se realiza por menor pérdida de validación. Los estados finales conservan 9.000 pasos de optimización. Los adaptadores exportados coinciden por SHA-256 con los pesos de los checkpoints seleccionados. Esto verifica la correspondencia entre los archivos locales y la selección registrada, sin reconstruir por sí solo toda la historia de despliegue del servidor.

| Modelo | Paso seleccionado | Pérdida mínima | Pérdida al paso 9.000 | Tiempo registrado (h) |
|---|---|---|---|---|
| Qwen 3B | 7000 | 0.227197 | 0.227214 | 2.790 |
| Qwen 7B | 5000 | 0.232140 | 0.232163 | 7.715 |

![Figura 7.1. Pérdida de validación; las estrellas señalan los checkpoints seleccionados.](figuras/00_entrenamiento.svg)

*Figura 7.1. Pérdida de validación; las estrellas señalan los checkpoints seleccionados.*

La pérdida varía poco en la parte final del entrenamiento. La diferencia entre el mínimo y el último checkpoint no basta para afirmar una mejora sustancial de capacidad. Los tiempos proceden de `train_runtime` en los registros: aproximadamente 2,79 horas para 3B y 7,71 para 7B. No incluyen necesariamente preparación de datos, pruebas posteriores ni otros trabajos de la sesión.

#### 7.1.2. Evaluación del modelo seleccionado

Las comprobaciones generativas registradas después del entrenamiento obtuvieron coincidencia exacta de JSON en 50 de 50 ejemplos de validación para ambos modelos. Se trata de una muestra pequeña dentro de la partición de desarrollo y no del conjunto final. Ese resultado comprueba el aprendizaje del formato y las etiquetas examinadas; no debe extrapolarse como exactitud del 100 % en órdenes nuevas. La evaluación final muestra fallos de contrato, composición y límites que esa comprobación breve no detectó.

### 7.2. Resultados de interpretación semántica

#### 7.2.1. Qwen: cobertura y contrato de objetivos

Qwen 3B produjo 1.295 planes y 205 errores de contrato; 7B produjo 1.370 planes y 130 errores. Ninguno emitió aclaraciones o rechazos en la selección. En principal, 7B completó los 900 intentos, mientras que 3B presentó 55 errores. En composición aparecieron 30 errores de 3B y 25 de 7B. El aumento de tamaño mejora la cobertura observada del principal, pero no elimina los problemas en bloques exigentes.

Con las equivalencias autorizadas se registran 865 coincidencias de objetivos para 3B y 915 para 7B. Entre sus planes válidos, 230 y 240 difieren de la referencia, respectivamente; otros 200 y 215 no tienen referencia comparable. Estas cifras describen relaciones con los objetivos candidatos, no proporciones de tareas correctamente resueltas.

#### 7.2.2. GPT: planes, aclaraciones y rechazos

GPT produjo 1.207 planes, 155 aclaraciones y 138 rechazos. Las aclaraciones se concentran en ambigüedad: 151, más cuatro en límites. De los rechazos, 49 corresponden a ambigüedad, 80 a límites y nueve al principal. Los 1.500 intentos finalizaron sin error técnico; entre los planes producidos, 1.206 satisfacen el contrato y uno presenta errores de estructura del plan. Ese último se conserva como plan producido e incumplimiento, sin confundirlo con un fallo de transporte.

La comparación de objetivos del archivo final registra 1.042 coincidencias. Entre los 1.206 planes con contrato válido, 129 difieren de los objetivos candidatos y 35 carecen de referencia comparable. La ausencia de referencia se distingue de la imposibilidad de revisar semánticamente la tarea.

#### 7.2.3. Comparación y límites del diagnóstico

| Sistema | Planes | Aclaraciones | Rechazos | Errores técnicos | Contrato válido / planes |
|---|---|---|---|---|---|
| Qwen 3B + CLIPS | 1295 | 0 | 0 | 205 | 1295/1295 |
| Qwen 7B + CLIPS | 1370 | 0 | 0 | 130 | 1370/1370 |
| GPT | 1207 | 155 | 138 | 0 | 1206/1207 |

![Figura 7.2. Tipos de respuesta observados por bloque y sistema.](figuras/01_respuestas_por_bloque.svg)

*Figura 7.2. Tipos de respuesta observados por bloque y sistema.*

La diferencia más clara en ambigüedad es la selección del tipo de respuesta. Qwen produjo 130 y 150 planes no admitidos, además de 70 y 50 errores, respectivamente. GPT produjo 151 aclaraciones y 49 rechazos adecuados. Como el diálogo posterior no se evaluó, este resultado muestra reconocimiento de información insuficiente o imposibilidad, y no resolución de las 200 tareas ambiguas.

En los tres sistemas existen planes con objetivos diferentes que conservan una proyección operativa equivalente: 155 casos de 3B, 140 de 7B y 127 de GPT entre las discrepancias correspondientes. La equivalencia operativa reduce falsas alarmas del diagnóstico estructural; todavía requiere comprobar restricciones y referentes para decidir cumplimiento.

### 7.3. Resultados de planificación

#### 7.3.1. Cumplimiento por bloque

| Bloque | Qwen 3B + CLIPS | Qwen 7B + CLIPS | GPT |
|---|---|---|---|
| Principal | 845/900 (93.89 %) | 900/900 (100.00 %) | 888/900 (98.67 %) |
| Composición | 150/200 (75.00 %) | 140/200 (70.00 %) | 198/200 (99.00 %) |
| Límites | 5/160 (3.12 %) | 5/160 (3.12 %) | 2/160 (1.25 %) |

![Figura 7.3. Cumplimiento sobre todos los intentos con tarea evaluable, según los dictámenes consolidados.](figuras/14_semantica_cumplimiento_bloque.svg)

*Figura 7.3. Cumplimiento sobre todos los intentos con tarea evaluable, según los dictámenes consolidados.*

En principal, los 845 planes obtenidos por 3B y los 900 de 7B conservan dictamen de cumplimiento; la diferencia de tasa proviene de los 55 errores de contrato de 3B. GPT cumple en 888 de 900 intentos (98,67 %), produce tres planes incorrectos y rechaza indebidamente nueve tareas. Estas cifras deben interpretarse con la procedencia de revisión descrita en 6.4.3.

En composición, 3B cumple en 150 de 200 intentos, 7B en 140 y GPT en 198. Condicionado a obtener un plan, las tasas son 150/170 (88,24 %), 140/175 (80,00 %) y 198/200 (99,00 %). Por ello la mayor cantidad de planes válidos de 7B no implica mejor cumplimiento: genera cinco planes adicionales, pero acumula 35 planes incorrectos frente a 20 de 3B. GPT presenta dos planes incorrectos y una cobertura completa en este bloque.

En límites, ambos Qwen cumplen cinco de las 160 tareas evaluables y GPT cumple dos (1,25 %). Los dos planes GPT corresponden a LIM-033 y se aceptan bajo la garantía de navegación confirmada para ese escenario. Los otros 114 planes GPT del bloque incumplen. El bloque muestra una separación fuerte entre producir una secuencia admitida por el contrato y conservar restricciones exigentes. Los rechazos se evalúan por separado y no se suman como tareas resueltas mediante plan.

#### 7.3.2. Planes no admitidos y adecuación de rechazos

En toda la selección hay 3.872 planes producidos: 3.133 con dictamen de cumplimiento y 739 con incumplimiento. Entre los 739 figuran 300 planes no admitidos por la situación: 280 en ambigüedad y 20 en límites. Los 335 errores técnicos Qwen no se incluyen como planes producidos. La suma distingue fallos de cobertura, planes incorrectos y decisiones inadecuadas de planificar.

De los 138 rechazos GPT, 125 se consideran adecuados y 13 inadecuados. Los adecuados se distribuyen en 49 de ambigüedad y 76 de límites. Los inadecuados son nueve del principal y cuatro de límites. Esta adecuación evalúa la justificación de abstenerse, sin contabilizarla como tarea ejecutada. En los 1.207 planes GPT, 1.088 cumplen y 119 incumplen.


El cierre asistido de v1.9 resolvió los 285 intentos que diferían de las salidas revisadas previamente: 205 planes cumplen, 20 incumplen, 56 rechazos son adecuados y cuatro inadecuados. No quedan dictámenes pendientes ni no verificables. El cierre conserva evidencia por grupo y no atribuye firmas individuales de revisión humana.

![Figura 7.4. Desenlaces semánticos y técnicos; cada intento conserva un desenlace de presentación.](figuras/15_semantica_desenlaces_bloque.svg)

*Figura 7.4. Desenlaces semánticos y técnicos; cada intento conserva un desenlace de presentación.*

![Figura 7.5. Adecuación de los rechazos GPT según la revisión consolidada.](figuras/16_semantica_adecuacion_rechazos.svg)

*Figura 7.5. Adecuación de los rechazos GPT según la revisión consolidada.*

#### 7.3.3. Condición de control CLIPS

Los 236 controles cumplen el contrato. Sin embargo, la revisión identifica tareas cuya referencia o representación disponible no garantiza todas las condiciones de la instrucción. El control permite comprobar la expansión de objetivos y comparar secuencias, pero su éxito contractual no debe presentarse como cumplimiento semántico del 100 %.

En el principal, la coincidencia operativa con el control alcanza 745 de 900 intentos para 3B y 795 para 7B. Son cifras inferiores a los dictámenes de cumplimiento del bloque porque existen alternativas operativas y diferencias de representación. Una menor coincidencia con una secuencia de control no demuestra automáticamente una peor planificación.

#### 7.3.4. Diferencias emparejadas e incertidumbre

| Bloque | Diferencia A − B | Diferencia (pp) | IC descriptivo 95 % (pp) |
|---|---|---|---|
| Principal | Qwen 3B + CLIPS − Qwen 7B + CLIPS | -6.11 | [-10.56, -2.78] |
| Principal | Qwen 3B + CLIPS − GPT | -4.78 | [-8.89, -1.44] |
| Principal | Qwen 7B + CLIPS − GPT | 1.33 | [0.22, 2.89] |
| Composición | Qwen 3B + CLIPS − Qwen 7B + CLIPS | 5.00 | [-10.00, 20.00] |
| Composición | Qwen 3B + CLIPS − GPT | -24.00 | [-38.00, -12.00] |
| Composición | Qwen 7B + CLIPS − GPT | -29.00 | [-43.01, -16.00] |
| Límites | Qwen 3B + CLIPS − Qwen 7B + CLIPS | 0.00 | [0.00, 0.00] |
| Límites | Qwen 3B + CLIPS − GPT | 1.88 | [0.00, 5.62] |
| Límites | Qwen 7B + CLIPS − GPT | 1.88 | [0.00, 5.62] |


En composición, GPT supera a ambos Qwen en el conjunto examinado. La ventaja puntual de cinco puntos de 3B sobre 7B tiene un intervalo que incluye cero, por lo que no permite sostener una superioridad estable de 3B. En principal, 7B alcanza el mayor valor observado: supera a GPT en 1,33 puntos porcentuales, con intervalo descriptivo de 0,22 a 2,89. En límites, el cumplimiento es bajo para los tres sistemas y los intervalos entre Qwen y GPT incluyen cero. Los intervalos no corrigen la incertidumbre de los dictámenes ni convierten la comparación en un efecto causal de arquitectura.

### 7.4. Análisis de errores

#### 7.4.1. Errores de interpretación y contrato

| Causa general | Qwen 3B | Qwen 7B |
|---|---:|---:|
| Atributo obligatorio ausente | 40 | 25 |
| Argumento interno no admitido | 40 | 40 |
| Goal fuera del catálogo | 90 | 60 |
| Sintaxis interna inválida | 10 | 0 |
| Secuencia inválida | 25 | 5 |
| Total | 205 | 130 |

El objetivo fuera del catálogo es la causa más frecuente en ambos modelos. La categoría de atributo ausente incluye expresiones como un conteo sin `kind`; la de argumento interno recoge relaciones o destinos no admitidos, como `into=`. Una goal como `drop(...)` está fuera del catálogo de objetivos aunque una acción ejecutora de colocación pueda llamarse `drop`. El diagnóstico debe conservar esa separación entre lenguaje de objetivos y lenguaje de acciones.


![Figura 7.6. Errores Qwen agrupados por causa general.](figuras/07_categorias_fallos_qwen.svg)

*Figura 7.6. Errores Qwen agrupados por causa general.*

#### 7.4.2. Errores de planificación y decisión de respuesta

Los planes incorrectos pueden omitir una subtarea, perder un referente, usar una acción con capacidad insuficiente o invertir una dependencia. A diferencia de los errores de contrato, estas salidas sí alcanzan una representación formalmente aceptada. En límites, ese contraste es especialmente visible: numerosos planes válidos no preservan las restricciones que motivaban el bloque.

Los rechazos inadecuados muestran el problema complementario. Nueve casos del principal rechazan tareas de seguimiento soportadas por el dominio. En límites, tres rechazos de LIM-033 afirman no poder garantizar una restricción de navegación que el responsable confirmó como garantizable. El rechazo inadecuado de LIM-039 trata una posible necesidad de transitar por un corredor como una contradicción demostrada. Un riesgo o una posibilidad no bastan para afirmar imposibilidad.

#### 7.4.3. Casos representativos

| Caso o contraste | Hallazgo | Consecuencia para la evaluación |
|---|---|---|
| `living room`, `rubiks cube` y sus formas con `_` | Representaciones alternativas de entidades | Normalizar solo objetos y ubicaciones; evitar un falso error textual |
| `bedside table` / `side table` | Alias de ubicación autorizado | Admitir equivalencia conservando las demás condiciones |
| `align` | Acción válida omitida por el evaluador anterior | Reevaluar registros conservados, sin atribuir una mejora al modelo |
| `place(X, at=trash bin)` / `place(X, in=trash)` | Contenedor específico frente a destino genérico | Preservar la diferencia entre el contenedor específico y el destino genérico |
| LIM-016 | La postura no verifica también la chaqueta roja | Los planes no acreditan la conjunción de postura y vestimenta de la misma persona |
| COMP-030-C, repetición GPT 4 | Se omite la búsqueda de la primera persona antes de acercarse | Coincidir literalmente en goals no reemplaza una acción obligatoria ausente |
| MAIN-033-C, repetición GPT 1 | La acción de selección por ropa omite el prefijo `color_` | Las goals coinciden con la referencia, pero el argumento ejecutor no conserva la codificación de vestimenta |
| LIM-033 | Garantía de navegación confirmada por el responsable | Revisar dictámenes bajo el supuesto declarado; no afirmar prueba física |

Estos ejemplos explican por qué no basta con contar secuencias válidas o coincidencias de objetivos. La interpretación depende de qué información obtiene cada acción, qué estado conserva el ejecutor y qué restricciones siguen pendientes. El explorador de resultados conserva las salidas por intento para ampliar el examen de casos.

### 7.5. Rendimiento computacional

#### 7.5.1. Latencia

| Sistema | Respuestas completadas | Mediana total (s) | P95 total (s) | Mediana de planes (s) |
|---|---|---|---|---|
| Qwen 3B + CLIPS | 1295 | 2.701 | 4.590 | 2.701 |
| Qwen 7B + CLIPS | 1370 | 2.206 | 3.836 | 2.206 |
| GPT | 1500 | 4.634 | 10.148 | 5.185 |

![Figura 7.7. Latencia de planes por bloque; subconjuntos y condiciones de ejecución diferentes.](figuras/06_latencia_planes.svg)

*Figura 7.7. Latencia de planes por bloque; subconjuntos y condiciones de ejecución diferentes.*

En las condiciones observadas, 7B presenta una mediana menor que 3B, pese a su mayor tamaño. Este resultado describe las fases concretas de ejecución y no demuestra que aumentar parámetros reduzca el tiempo. GPT incluye mensajes breves además de planes: al restringir la comparación a planes, su mediana pasa de 4,634 a 5,185 segundos. La red, el proveedor, el contenido de salida y las fases distintas impiden atribuir la diferencia a una sola causa.

#### 7.5.2. Recursos computacionales

La mediana de memoria GPU asignada por el proceso local es aproximadamente 2.206,8 MiB para 3B y 5.632,5 MiB para 7B; la memoria reservada es 3.468 y 6.110 MiB. Se trata de métricas del asignador, no de memoria total de la tarjeta. La RAM del cliente remoto y el proceso local se registran por separado. Para GPT no se dispone de CPU, RAM ni GPU del servidor, por lo que no procede una comparación de consumo interno o eficiencia energética entre las tres alternativas.

Los tiempos de entrenamiento documentados describen otro costo del enfoque especializado, además de la inferencia. No se midió energía ni se monetizaron equipo, electricidad y trabajo de preparación. En consecuencia, la ausencia de facturación por llamada local no implica costo total nulo.

#### 7.5.3. Tokens y costo

| Uso GPT en las 1.500 respuestas seleccionadas | Tokens |
|---|---|
| Entrada | 9,220,785 |
| Entrada en caché, incluida en la anterior | 9,189,311 |
| Salida | 736,597 |


Los registros de las 1.500 respuestas finales contienen uso conocido. El costo comunicado por el responsable para la campaña v1.9 es US$10,75, aproximadamente US$0,00717 por intento. Las campañas anteriores costaron US$8,20 y US$10,45; el total comunicado de las tres es US$29,40. Las pruebas internas de costo no comunicado quedan fuera de esa suma. Estos importes corresponden a campañas concretas y no a un precio unitario universal por orden; el costo final no se reconstruye a partir de tarifas supuestas.

#### 7.5.4. Consistencia entre repeticiones

| Sistema | Órdenes examinadas | Órdenes con variación del tipo de respuesta | Órdenes con cinco planes | De ellas, con variación operativa |
|---|---|---|---|---|
| Qwen 3B + CLIPS | 300 | 0 | 259 | 0 |
| Qwen 7B + CLIPS | 300 | 0 | 274 | 0 |
| GPT | 300 | 9 | 237 | 38 |

![Figura 7.8. Consistencia entre repeticiones; estabilidad y corrección se evalúan por separado.](figuras/05_consistencia.svg)

*Figura 7.8. Consistencia entre repeticiones; estabilidad y corrección se evalúan por separado.*

Las variantes operativas se contabilizan entre órdenes con cinco planes, por lo que ese subconjunto cambia entre sistemas. No se comparan sus conteos como si tuvieran el mismo denominador. La estabilidad observada tampoco evalúa cambios del entorno, fallos de sensores o ejecución de acciones: las repeticiones vuelven a procesar las mismas instrucciones bajo la configuración computacional.

### 7.6. Discusión y alcance de los hallazgos

La especialización de Qwen y la expansión mediante CLIPS ofrecen una ruta estructurada para las tareas principales. El resultado de 7B en ese bloque muestra alta cobertura y cumplimiento según los dictámenes disponibles. Sin embargo, la ventaja no se mantiene de forma uniforme al componer subtareas o imponer restricciones. El sistema necesita tanto interpretar entidades y dependencias como reconocer cuándo su representación resulta insuficiente.

GPT alcanza el mejor cumplimiento observado en composición y distingue planes, aclaraciones y rechazos en los bloques difíciles. Esa flexibilidad reduce la emisión de planes ante ambigüedad, pero no garantiza una decisión correcta de abstención ni el cumplimiento de restricciones. De sus 116 planes de límites, dos cumplen bajo la garantía de navegación del escenario y 114 incumplen; además, 13 rechazos de la campaña resultan inadecuados. El reconocimiento de incertidumbre y la planificación correcta deben medirse como capacidades relacionadas y distintas.

El control CLIPS y el análisis de objetivos ayudan a localizar problemas, pero no eliminan la necesidad de revisar la instrucción completa. Una referencia puede ser incompleta; una secuencia distinta puede ser válida; una acción disponible puede no comprobar el atributo que la tarea exige. Las correcciones de representación y los supuestos declarados reducen falsos diagnósticos, siempre que su efecto permanezca separado de las salidas originales del modelo.

La principal limitación de esta versión del estudio es la combinación de desarrollo iterativo, revisión asistida y decisiones posteriores a observar resultados. La trazabilidad permite reconstruirlas, pero una futura evaluación debería fijar previamente referencias, supuestos, catálogo y prompt, y utilizar un conjunto externo sin intervención posterior. Una revisión independiente y firmada permitiría estimar acuerdo y discrepancias, especialmente en los planes del principal que conservan marcas previas.

### 7.7. Conclusiones y trabajo futuro

El experimento confirma que generar un plan conforme al contrato y resolver correctamente una tarea son resultados diferentes. En el conjunto estudiado, Qwen 7B + CLIPS obtiene el mayor cumplimiento observado del principal, GPT presenta el mejor resultado de composición y los tres sistemas muestran dificultades marcadas en límites. No se identifica un ganador universal independiente del bloque y de la política de respuesta.

El trabajo siguiente debe ampliar la representación de restricciones, hacer explícitas las precondiciones y los atributos que comprueba cada acción, y distinguir imposibilidad de falta de información. La evaluación de aclaraciones deberá incluir la respuesta del usuario y el plan posterior. También conviene repetir la comparación con configuración y referencias fijadas de antemano, auditoría externa de los dictámenes y tareas separadas de las plantillas de desarrollo.

No se realizaron ejecuciones físicas del robot en esta campaña. Por ello se omite un apartado de resultados físicos sin mediciones y se conserva ese punto como trabajo futuro: comprobar percepción, navegación, manipulación y recuperación de fallos en escenarios reales. Solo esa etapa permitirá estudiar si los planes computacionalmente adecuados producen el resultado esperado en el entorno.

## Anexo A. Estructura adoptada y trazabilidad

Se conservaron los contenidos metodológicos del capítulo 6. En resultados se agruparon la comparación de modelos y los controles para evitar repetir cifras; la consistencia se integró con rendimiento y la discusión se añadió explícitamente. El apartado propuesto de ejecución física se sustituyó por una declaración de alcance y trabajo futuro, dado que no existen mediciones físicas de esta campaña.

Las figuras se copian de la consolidación vigente, salvo la curva de entrenamiento reconstruida a partir de `trainer_state.json`. Las tablas de cumplimiento, respuestas, intervalos, latencia, consistencia y tokens se generan directamente desde sus archivos de datos. Los dictámenes y las inferencias no se modifican al construir este reporte.

Fuentes principales de consulta:

- [Protocolo experimental](../../docs/experiment/Protocolo_experimento_final_tesis.md).
- [Contexto y contrato final](../../docs/experiment/Contexto_y_contrato_final_v01.md).
- [Acta de configuración inicial](../../docs/experiment/Acta_configuracion_final_v01.md) y [actualización de evaluación](../../docs/experiment/Acta_configuracion_final_v02.md).
- [Informe técnico consolidado](../analisis_final_20261109/INFORME.md) y [explorador de 4.500 resultados](../analisis_final_20261109/Resultados_experimento_final.html).
- [Métricas semánticas por bloque](../analisis_final_20261109/metricas_semanticas_por_bloque.csv) e [intervalos emparejados](../analisis_final_20261109/diferencias_semanticas_emparejadas.csv).
- [CSV de dictámenes finales](../revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv) y [confirmaciones del escenario y ejecutor](../revision_semantica_20261111/CONFIRMACIONES_ESCENARIO_EJECUTOR.md).
- [Manifiesto de GPT v1.9](<../promt 1.9/manifest.json>), [auditoría del cierre semántico](../revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json) y [costo declarado](../revision_semantica_gpt_v19_20261126/coste_declarado.json).
- [Evidencia de entrenamiento extraída](evidencia_entrenamiento.json).

`manifest_reporte.json` identifica las fuentes y los productos mediante SHA-256. `generar_reporte.py` reconstruye el HTML y las figuras a partir de las fuentes locales, sin sobrescribir el Markdown editado. `verificar_reporte.py` contrasta las tablas, las figuras y las huellas con el análisis final. Los números de sección y figura son una propuesta de inserción y pueden adaptarse al documento general de tesis.
