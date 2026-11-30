# Qwen–CLIPS para instrucciones GPSR

Interpretación de órdenes con Qwen2.5-3B y Qwen2.5-7B, y comparación con el planificador GPT.
Qwen devuelve objetivos canónicos por HTTP; los nodos de Justina convierten
esos objetivos a hechos CLIPS y construyen el plan en su propio workspace.

Este README reúne el flujo completo: construcción y validación del dataset,
entrenamiento QLoRA, evaluación, inferencia HTTP e integración con Justina.
Los comandos se ejecutan desde la raíz del repositorio salvo indicación expresa.

**Resultados visibles en GitHub:** [tablas y todas las gráficas](reports/README.md) · [descargar HTML y recursos](reports/descargas/resultados_finales_html.zip?raw=true). Descomprimir y abrir `reports/concentrado_final/index.html` para usar los filtros y consultar los HTML localmente.

**Experimento final cerrado:** [concentrado](reports/concentrado_final/index.html) · [reproducir y verificar](reproducibilidad/README.md) · [limpieza y archivo](docs/Limpieza_repositorio.md).

**Entrega de tesis actualizada al 29 de noviembre de 2026:** [reproducir y verificar el material](reproducibilidad/README.md) · [capítulos y tablas finales](reports/reporte_tesis_20261112/Reporte_tesis.html) · [explorador de resultados](reports/analisis_final_20261109/Resultados_experimento_final.html). La selección reúne 3 000 primeros intentos Qwen y 1 500 inferencias originales GPT con prompt personalizado v1.9. La revisión asistida está cerrada; conserva su procedencia y no se presenta como una segunda revisión humana independiente.

## Contenido

- [Resultados del experimento final](#resultados-del-experimento-final)
- [Material reproducible de entrega](#material-reproducible-de-entrega)
- [Descarga de adaptadores 3B y 7B](#descarga-de-adaptadores-3b-y-7b)
- [Arquitecturas y estado experimental](#arquitecturas-y-estado-experimental)
- [Organización](#organización)
- [Comandos principales](#comandos-principales)
- [Programas experimentales](#programas-experimentales)
- [1. Archivos involucrados](#seccion-1)
- [2. Fuentes de conocimiento](#seccion-2)
- [3. Configuración principal](#seccion-3)
- [4. Esquema canónico de goals](#seccion-4)
- [5. Correcciones semánticas incorporadas](#seccion-5)
- [6. Construcción de una muestra](#seccion-6)
- [7. Deduplicación, balanceo y reintentos](#seccion-7)
- [8. Validación con CLIPS](#seccion-8)
- [9. Cómo generar el dataset](#seccion-9)
- [10. Auditar un dataset sin entrenar](#seccion-10)
- [11. Métricas utilizadas durante el entrenamiento](#seccion-11)
- [12. Preparación para entrenar con qwen_gpsr/training/train.py](#seccion-12)
- [13. Pruebas automatizadas](#seccion-13)
- [14. Inferencia remota con server.py](#seccion-14)
- [15. Entrenamientos de 7B y 3B con 40,000 muestras](#seccion-15)
- [15.1 Qwen2.5-7B](#entrenamiento-qwen7b)
- [15.2 Qwen2.5-3B para la comparación experimental](#entrenamiento-qwen3b)
- [Documentación complementaria](#documentación-complementaria)

## Resultados del experimento final

Se evaluaron **300 órdenes con cinco repeticiones por sistema**: 4 500 intentos entre Qwen 3B–CLIPS, Qwen 7B–CLIPS y GPT directo con prompt personalizado v1.9. Los 236 controles CLIPS se analizaron por separado. El cumplimiento se determinó mediante los dictámenes semánticos finales; producir un plan o coincidir literalmente con los objetivos de referencia no basta para cumplir la tarea.

| Bloque | Qwen 3B + CLIPS | Qwen 7B + CLIPS | GPT v1.9 |
|---|---:|---:|---:|
| Principal | 845/900 (93,89 %) | 900/900 (100,00 %) | 888/900 (98,67 %) |
| Composición | 150/200 (75,00 %) | 140/200 (70,00 %) | 198/200 (99,00 %) |
| Límites: tareas evaluables | 5/160 (3,12 %) | 5/160 (3,12 %) | 2/160 (1,25 %) |

Cada celda expresa **tareas cumplidas / intentos evaluables**. Los errores técnicos, rechazos y aclaraciones de esas tareas permanecen en el denominador. El bloque de límites contiene 200 intentos por sistema, de los cuales 160 tienen una tarea evaluable. La ambigüedad se analiza mediante el tipo y la adecuación de la respuesta, sin sumarla al cumplimiento de planes.

Qwen 7B–CLIPS obtuvo el mayor cumplimiento observado en el bloque principal; GPT, en composición. Los tres sistemas tuvieron bajo cumplimiento en las tareas evaluables de límites. GPT emitió 1 207 planes, 155 aclaraciones y 138 rechazos, sin errores técnicos; Qwen 3B y 7B registraron 205 y 130 errores técnicos, respectivamente. El costo declarado de la campaña GPT v1.9 fue **US$10,75**.

La evaluación fue computacional, sin ejecución física en el robot. Las repeticiones no equivalen a nuevas órdenes independientes; la revisión asistida y el desarrollo iterativo limitan el alcance de las conclusiones. Las aclaraciones no se evaluaron como un diálogo resuelto. El [reporte de tesis](reports/reporte_tesis_20261112/Reporte_tesis.html) documenta criterios, procedencia de los dictámenes, intervalos y limitaciones. Los [resultados completos en GitHub](reports/README.md) reúnen tablas y gráficas. La [descarga de HTML y recursos](reports/descargas/resultados_finales_html.zip?raw=true) permite abrir el concentrado y el explorador con filtros en el navegador local.

## Material reproducible de entrega

La [guía de entrega](reproducibilidad/README.md) distingue la reproducción del análisis sobre registros guardados de una nueva ejecución de modelos. Las tablas finales se apoyan en 300 órdenes, cinco repeticiones por sistema, 4 500 intentos y 236 controles auxiliares. GPT utiliza exclusivamente el **prompt personalizado v1.9** (`1.9-trash-destinations` en el manifiesto); las campañas v1.7/v1.8 y sus ediciones o recuperaciones quedan excluidas.

Para comprobar archivos, inferencias originales y su vínculo con las evaluaciones, sin GPU, API ni pesos:

```bash
python3 reproducibilidad/material.py verificar
```

Para recalcular cumplimiento, intervalos, robustez, consistencia, latencia y tokens desde las inferencias y los dictámenes conservados, escribiendo en una carpeta nueva:

```bash
python3 -m venv .venv-analisis
source .venv-analisis/bin/activate
python3 -m pip install -r reproducibilidad/requirements-analisis.txt
python3 reproducibilidad/material.py reproducir --salida reproducibilidad/salidas/analisis_01
```

El programa contrasta las métricas recalculadas con las fuentes finales y genera CSV, resumen JSON y una gráfica de cumplimiento. No consulta modelos ni modifica inferencias, referencias o dictámenes. Las figuras originales del reporte también forman parte de la entrega.

Para preparar un archivo transportable, incluidos los registros necesarios que Git ignora, y su SHA-256:

```bash
python3 reproducibilidad/material.py empaquetar --salida reproducibilidad/entrega/qwen-clips-tesis-v19.tar.gz
```

Una clonación del repositorio puede carecer de campañas locales o estados de entrenamiento pequeños almacenados bajo rutas ignoradas por Git. El paquete de entrega incluye las fuentes inventariadas; los pesos grandes se descargan por separado. El [inventario](reproducibilidad/manifest_entrega.json) identifica cada archivo entregado. La [guía](reproducibilidad/README.md) explica instalación, comprobaciones y límites.

## Descarga de adaptadores 3B y 7B

Los enlaces corresponden a los adaptadores especializados; la inferencia también requiere el modelo base indicado en la configuración.

| Variante | Descarga | Directorio esperado | Modelo base |
|---|---|---|---|
| Qwen2.5-3B | [MEGA: adaptador 3B](https://mega.nz/file/KkQ0FZTa#oiXJRGEYMkFXcPazJ0XPq60R9l-j4iBLms83vv_lyhw) | `models/nl2cd_qwen3b/` | `Qwen/Qwen2.5-3B` |
| Qwen2.5-7B | [MEGA: adaptador 7B](https://mega.nz/file/jxAHxBIB#CskENnEcBXkA56ifCHOi_ej1x5nLOSYUJCEok6Ott6A) | `models/nl2cd_qwen7b/` | `Qwen/Qwen2.5-7B` |

Tras descargar, extraer si corresponde y colocar `adapter_model.safetensors` en el directorio de su variante. Conservar la configuración y el tokenizer incluidos en el material; evitar duplicar directorios al extraer. Los checkpoints intermedios y estados del optimizador no son necesarios para inferencia.

```bash
python3 reproducibilidad/material.py verificar --modelos
```

Las huellas y tamaños de los pesos locales seleccionados están en [modelos.json](reproducibilidad/modelos.json). Los archivos pesan aproximadamente 239,5 MB para 3B y 323,0 MB para 7B; el tamaño de una descarga con checkpoints puede ser mayor. Los enlaces remotos no se descargaron durante la preparación: la comprobación SHA-256 valida los archivos una vez descargados.

Para una **nueva** campaña GPT se utilizó esta selección de modelo:

```bash
export OPENAI_MODEL='gpt-5.6-terra'
```

Las 1 500 respuestas originales de v1.9 registran `gpt-5.6-terra` tanto en `gpt.requested_model` como en `gpt.returned_model` y `gpt.provider_response.model`. Esto identifica lo solicitado e informado por el servicio, sin acreditar un snapshot inmutable ni una equivalencia con otro nombre comercial. La clave `OPENAI_API_KEY` se configura aparte, fuera de los archivos de entrega. Las instrucciones de [campañas nuevas](experiments/README.md) requieren especificar el modelo y congelar el prompt; no reanudar las campañas históricas con fuentes modificadas.

## Arquitecturas y estado experimental

La base documental histórica se organizó el **4 de noviembre de 2026**. Véanse el
[estado estable y los pendientes](docs/Estado_estable_20261104.md) y el
[índice de reportes vigentes](reports/README.md).

Se comparan tres condiciones de dos arquitecturas: Qwen2.5-3B–CLIPS,
Qwen2.5-7B–CLIPS y GPT directo. La evaluación es computacional: se producen y
revisan planes simbólicos, sin ejecutar tareas físicas en Justina.

| Arquitectura | Recorrido de una orden | Responsabilidad del modelo |
|---|---|---|
| Qwen–CLIPS (3B o 7B) | Orden → normalización y Qwen con QLoRA por HTTP → objetivos canónicos → adaptador → hechos CLIPS → reglas → plan → validación | Interpretar la orden; CLIPS construye el plan |
| GPT directo | Orden y prompt fijo → API con esquema JSON → objetivos y plan, aclaración o rechazo → validación local | Interpretar y planificar en la misma respuesta; no pasa por CLIPS |
| Control auxiliar `reference_clips` | Objetivos aprobados y aplicables → mismo adaptador y CLIPS → plan | No utiliza un modelo; diagnostica adaptación y expansión |

El recorrido experimental está en `experiments/backends.py` y
`experiments/symbolic.py`; utiliza las reglas y el adaptador versionados en
`experiments/vendor/`. La integración ROS utiliza los nodos del workspace externo
Justina. La equivalencia debe comprobarse con `python3 -m experiments
verify-justina --workspace /home/sergio/Justina` antes de atribuir resultados al
sistema del robot. Ni un formato válido ni la terminación de CLIPS prueban
cumplimiento semántico.

**Piloto realizado:** 60 órdenes en inglés, 28 intenciones, cinco repeticiones y
las tres condiciones: 900 primeros intentos. Es desarrollo; repetir las órdenes
no aumenta su diversidad. La fuente consolidada es el
[informe del 24 de octubre](docs/Limpieza_repositorio.md#cierre-final-20261129),
que conserva los supuestos del escenario, las excepciones y la procedencia de
los dictámenes. Las versiones actuales del prompt y las reglas pueden diferir
de las copias congeladas de esas campañas; no se atribuyen al piloto cambios
posteriores.

**Experimento final realizado:** el
[protocolo de tesis](docs/experiment/Protocolo_experimento_final_tesis.md)
describe 300 órdenes y cinco repeticiones por
condición (4,500 ejecuciones principales), con controles y reintentos aparte.
Las 300 fichas y sus cuotas fueron aprobadas por Sergio el 8 de noviembre;
la entrega es `data/final_v1_20261108/`. El [acta de configuración](docs/experiment/Acta_configuracion_final_v01.md)
documenta el cierre técnico original. La [corrección v2](docs/Limpieza_repositorio.md#cierre-final-20261129)
incorpora `align` y conserva los resultados 3B. La selección final actual combina
los 3 000 primeros intentos Qwen con las 1 500 inferencias originales GPT de la
campaña del 25 de noviembre, con prompt personalizado v1.9. Los 236 controles se
cuentan aparte. El cierre semántico asistido del 26 de noviembre resolvió las
285 variantes nuevas, sin dictámenes pendientes. No se reutilizan las 60 órdenes
de desarrollo como prueba final. El desarrollo iterativo y la revisión asistida
limitan la independencia de la evaluación; se documentan en el reporte.

La [guía experimental](docs/experiment/Guia_del_experimento.md) distingue las
etapas históricas y los pendientes. Los [comandos de campañas](experiments/README.md)
describen el instrumento actual. El [registro de limpieza](docs/Limpieza_repositorio.md)
explica qué se conserva y qué se retiró.

## Organización

```text
qwen_gpsr/                  Código Python del sistema Qwen
├── domain/                 Catálogos, normalizador y contrato de goals
├── generation/             Plantillas y generación del dataset
├── training/               Entrenamiento QLoRA y curvas de pérdida
├── runtime/                Inferencia y servidor HTTP
├── evaluation/             Métricas, evaluación y auditoría de coincidencias
├── tools/                  Cliente de comprobación HTTP
└── paths.py                Rutas de datos, modelos y resultados
chatgpt_planner/            Planificador GPT, prompt, esquema y ejemplos
experiments/               Campañas GPT y Qwen–CLIPS, registros y evaluación
data/
├── CompetitionTemplate/    Catálogos originales del dominio
├── datasets/               Dataset de entrenamiento y variantes
├── benchmarks/             Benchmark del modelo
└── development/            Entradas y referencias del piloto de 60 casos
tests/                     Pruebas automatizadas
docs/
└── experiment/            Guía y cuaderno del experimento
reports/                   Índice y fuentes vigentes en reports/README.md
├── evaluation/            Resultados de evaluación y auditorías
├── figures/               Gráficas
└── training/              Registros de entrenamiento
models/                    Adaptadores y checkpoints locales (ignorados por Git)
archives/                  Respaldos ZIP locales (ignorados por Git)
server.py                  Entrada del servidor HTTP
```

`server.py`, en la raíz, es la entrada del servidor. Su implementación está en
`qwen_gpsr/runtime/server.py`. El adaptador, tokenizer y checkpoints se almacenan
en `models/nl2cd_qwen7b/`.

Las importaciones usan el nombre completo del paquete:

```python
from qwen_gpsr.domain.goal_schema import parse_goal
```

Los módulos se ejecutan con `python3 -m` desde la raíz del repositorio, usando
el entorno Python que contiene las dependencias del proyecto. Desde otra
carpeta se proporciona la ruta del repositorio mediante `PYTHONPATH`, o se
utiliza la ruta absoluta de la entrada del servidor:

```bash
PYTHONPATH=/home/sergio/Qwen2.5-7B python3 -m qwen_gpsr.evaluation.evaluate_dataset
python3 /home/sergio/Qwen2.5-7B/server.py --help
```

Las rutas relativas suministradas como argumentos se resuelven desde el
directorio de trabajo. Las rutas predeterminadas se definen en
`qwen_gpsr/paths.py` respecto de la raíz del repositorio.

## Comandos principales

Instalar las dependencias del servidor en Linux:

```bash
bash install_server.sh
source .venv-server/bin/activate
USE_TORCH=1 USE_TF=0 python3 server.py --host 127.0.0.1 --port 8008
```

El instalador crea `.venv-server`, instala las dependencias de
`requirements-server.txt` y verifica importaciones y disponibilidad de CUDA sin
cargar el modelo. En Ubuntu/Debian, si falta el soporte de entornos virtuales,
instala `sudo apt install python3-venv`. Para usar la GPU se necesita un
controlador NVIDIA compatible.

Si el Python seleccionado no existe o es anterior a 3.10 (por ejemplo, el Python
3.8 de Ubuntu 20.04), el script instala Python 3.11 mediante `uv`, descargando
su [instalador oficial](https://docs.astral.sh/uv/getting-started/installation/)
si hace falta. Este paso requiere `curl` y conserva el Python del sistema y de
ROS. Con un driver NVIDIA de la rama 535, como `535.138.01`, selecciona
automáticamente PyTorch con CUDA 11.8.

Se puede seleccionar otra variante de PyTorch
con `TORCH_INDEX_URL`, usando el índice indicado por el
[selector oficial de PyTorch](https://pytorch.org/get-started/locally/):
`TORCH_INDEX_URL=https://download.pytorch.org/whl/cu126 bash install_server.sh`.
También se pueden definir `PYTHON_BIN` y `VENV_DIR`; consulta
`bash install_server.sh --help`.

El script no descarga el adaptador: debe estar en `models/nl2cd_qwen7b`.
El modelo base se descarga de Hugging Face durante el primer arranque y requiere
acceso a Internet y espacio en disco. Las dependencias de cuantización siguen la
[documentación de bitsandbytes en Transformers](https://huggingface.co/docs/transformers/v4.51.1/quantization/bitsandbytes).

Iniciar el servidor:

```bash
python3 server.py --host 127.0.0.1 --port 8008
# Entrada equivalente:
python3 -m qwen_gpsr.runtime.server --host 127.0.0.1 --port 8008
```

El adaptador predeterminado es `models/nl2cd_qwen7b`. El servidor ofrece
los endpoints HTTP `/health` y `/translate` para los clientes ROS.

```bash
# Inferencia local
python3 -m qwen_gpsr.runtime.inference

# Cliente HTTP
python3 -m qwen_gpsr.tools.check_server \
  "go to the kitchen and find Robin" --url http://127.0.0.1:8008

# Auditar el dataset existente
python3 -m qwen_gpsr.evaluation.evaluate_dataset

# Evaluar el modelo
python3 -m qwen_gpsr.evaluation.evaluate_model

# Validar el planificador GPT sin llamadas a la API
python3 chatgpt_planner/planner_test_node.py --validate-local

# Pruebas automáticas
python3 -m unittest discover -s tests -v
```

Generación y entrenamiento escriben el dataset y adaptador configurados:

```bash
python3 -m qwen_gpsr.generation.generate_dataset
python3 -m qwen_gpsr.training.train
```

Auditoría de las entradas del piloto; se elige un nombre de salida nuevo para
conservar los informes históricos:

```bash
python3 -m qwen_gpsr.evaluation.auditar_coincidencias \
  data/development/desarrollo_60_entradas.jsonl \
  data/datasets/dataset_gpsr.jsonl \
  --normalizador qwen_gpsr.domain.command_normalizer:normalize_command \
  --salida reports/evaluation/auditoria_desarrollo_actual.json
```

Las reglas CLIPS se buscan en `$JUSTINA_WS` o, si no está definido, en
`~/Justina`. Los nodos ROS y las reglas de planificación residen en ese workspace.

## Programas experimentales

El paquete `experiments` permite ejecutar el experimento sin iniciar ROS ni
conectar el robot. GPT directo recibe la orden y devuelve objetivos y plan;
Qwen–CLIPS consulta `server.py` por HTTP y expande los objetivos con CLIPS local.
Incluye el control de objetivos de referencia, campañas con repeticiones,
registros JSONL, límites de tiempo, reanudación y evaluación posterior. Admite
Qwen2.5-3B–CLIPS y Qwen2.5-7B–CLIPS como condiciones separadas junto a GPT directo.
Mide CPU, RAM y memoria GPU de Qwen con alcance explícito; los recursos internos
de GPT aparecen como «no disponibles», separados del consumo del cliente.

```bash
python3 -m experiments.run_gpt --help
python3 -m experiments.run_qwen_clips --help
python3 -m experiments --help
```

La [guía de los programas experimentales](experiments/README.md) explica cómo
preparar las campañas, configurar las claves y el modelo GPT, ejecutar las
condiciones y revisar los resultados. Qwen expone `/metadata` para comprobar la
configuración efectiva que atendió las consultas. Tras un timeout, `/status` debe
confirmar que la solicitud terminó y el servidor está libre; de lo contrario la
campaña se detiene y vuelve a comprobarlo al reanudar. El resumen principal usa
el primer intento de cada repetición y presenta los reintentos por separado.
Los controles sin referencia aprobada o aplicable se cuentan como no sometidos.
La validez del formato y la terminación del plan se registran separadas de la
corrección semántica.

## Funcionamiento del sistema

Este documento describe el funcionamiento actual de `qwen_gpsr/generation/generate_dataset.py`, el
contrato de sus etiquetas, las validaciones que se ejecutan antes de escribir
el dataset y los pasos necesarios para entrenar con `qwen_gpsr/training/train.py` "Natural language - CLIPS".

La arquitectura está diseñada para que una orden en lenguaje natural termine
en una secuencia ejecutable por Justina:

```text
CompetitionTemplate
        ↓
CommandGenerator
        ↓
{input, goals, meta}
        ↓
validación del esquema y catálogos
        ↓
deduplicación, balanceo y reintentos
        ↓
validación con goals_planning.clp
        ↓
data/datasets/dataset_gpsr.jsonl
        ↓
qwen_gpsr/training/train.py → adaptador QLoRA
        ↓
qwen_gpsr/runtime/inference.py / server.py
        ↓
qwen_semantic_node.py
        ↓
goals_to_clips_node.py → goals_planning.clp → plan de Justina
```

<a id="seccion-1"></a>

## 1. Archivos involucrados

### Generación

- `qwen_gpsr/generation/generate_dataset.py`: coordina balanceo, deduplicación, reintentos,
  validación y escritura del JSONL.
- `qwen_gpsr/generation/gpsr_commands.py`: selecciona una familia de comando, resuelve plantillas y
  conserva el contexto de entidades.
- `qwen_gpsr/domain/command_constants.py`: contiene tres realizaciones superficiales por
  familia, verbos, preposiciones, restricciones de slots y catálogos de
  familias de personas y objetos.
- `qwen_gpsr/generation/command_utils.py`: sustituye placeholders, elige follow-ups y propaga el
  contexto entre acciones relacionadas.
- `qwen_gpsr/generation/command_goals.py`: convierte el contexto de una frase en la etiqueta
  semántica `goals`.
- `qwen_gpsr/domain/knowledge.py`: carga nombres, objetos, categorías y ubicaciones desde
  `CompetitionTemplate`.

### Validación y evaluación

- `qwen_gpsr/domain/goal_schema.py`: define la gramática canónica de goals y valida tipos, slots
  y dependencias entre acciones.
- `qwen_gpsr/domain/catalog_validation.py`: detecta duplicados, colisiones y diferencias entre
  CompetitionTemplate y el catálogo de nombres de Justina.
- `qwen_gpsr/evaluation/dataset_evaluation.py`: calcula cobertura por familia, tipos y slots, y
  ejecuta las reglas CLIPS mediante `clipspy`.
- `qwen_gpsr/evaluation/evaluate_dataset.py`: permite auditar un JSONL ya generado sin entrenar.
- `qwen_gpsr/evaluation/evaluate_model.py`: ejecuta un benchmark fijo, mide exactitud semántica,
  planificabilidad y latencia, y crea gráficas y un CSV por caso.
- `data/benchmarks/model_evaluation_cases.jsonl`: benchmark curado que permite comparar
  entrenamientos sin depender de una muestra aleatoria.
- `tests/test_dataset_quality.py`: contiene pruebas unitarias del contrato y de una
  generación acotada.

### Entrenamiento e inferencia

- `qwen_gpsr/training/train.py`: carga el JSONL, valida cada fila y entrena el adaptador QLoRA.
- `qwen_gpsr/runtime/inference.py`: carga el adaptador y rechaza predicciones que no cumplan el
  esquema canónico.
- `server.py`: mantiene el modelo cargado y expone la inferencia mediante HTTP
  para ejecutarla en otra computadora.
- `qwen_gpsr/tools/check_server.py`: verifica `/health` y `/translate` sin depender de ROS.

<a id="seccion-2"></a>

## 2. Fuentes de conocimiento

`knowledge.parse_data()` carga los siguientes archivos:

```text
data/CompetitionTemplate/names/names.md
data/CompetitionTemplate/maps/location_names.md
data/CompetitionTemplate/maps/room_names.md
data/CompetitionTemplate/objects/objects.md
```

De ellos se obtienen:

- nombres de personas;
- objetos concretos;
- categorías de objetos en singular y plural;
- habitaciones;
- ubicaciones y superficies válidas para colocar objetos.

La generación usa CompetitionTemplate como fuente principal. Como protección
contra deriva entre repositorios, `qwen_gpsr/domain/catalog_validation.py` compara también los
nombres con:

```text
$JUSTINA_WS/src/Knowledge/knowledge_bank/dictionaries/names.yaml
```

Si `JUSTINA_WS` no está definido, se usa `~/Justina`.

Ejemplo de configuración:

```bash
export JUSTINA_WS=/home/$USER/Justina
```

### Advertencias y errores de catálogo

Las advertencias se muestran, pero no detienen la generación. Algunos ejemplos
son objetos repetidos, capitalización inesperada o nombres que existen solo en
uno de los dos repositorios.

Los errores sí detienen la generación. Actualmente se consideran errores:

- un catálogo esencial vacío;
- una entidad que aparece simultáneamente como persona y objeto.

La capitalización nunca debe usarse para decidir el tipo de una entidad. Por
ejemplo, `Water` es un objeto aunque empiece con mayúscula.

<a id="seccion-3"></a>

## 3. Configuración principal

Las constantes al inicio de `qwen_gpsr/generation/generate_dataset.py` controlan la ejecución:

```python
DATA_DIR = str(CATALOG_DIR)
NUM_SAMPLES = 40000
PERSON_RATIO = 0.5
RANDOM_SEED = 42
OUTPUT_FILE = "data/datasets/dataset_gpsr.jsonl"
DEDUPLICATE = True
MAX_ATTEMPTS_PER_SAMPLE = 50
CLIPS_VALIDATION_SAMPLES = 200
```

- `NUM_SAMPLES`: cardinalidad final exacta solicitada.
- `PERSON_RATIO`: proporción reservada para familias de persona. Con `0.5` y
  40,000 muestras se producen exactamente 20,000 de persona y 20,000 de objeto.
- `RANDOM_SEED`: permite repetir la misma generación.
- `DEDUPLICATE`: evita inputs exactos repetidos.
- `MAX_ATTEMPTS_PER_SAMPLE`: controla cuándo una familia se considera saturada.
- `CLIPS_VALIDATION_SAMPLES`: cantidad de secuencias que se ejecutan contra
  CLIPS antes de guardar. El valor `0` valida todas.

<a id="seccion-4"></a>

## 4. Esquema canónico de goals

El formato de cada etiqueta continúa siendo una lista de strings:

```json
{
  "goals": [
    "go(living room)",
    "find(Robin, kind=person)",
    "follow(Robin, to=kitchen)"
  ]
}
```

### Uso obligatorio de `kind`

`find` y `count` son ambiguos porque pueden operar sobre personas u objetos.
Por eso deben declarar uno de estos valores:

```text
kind=person
kind=object
```

Ejemplos válidos:

```text
find(Adel, kind=person)
find(Water, kind=object)
find(person, kind=person, gesture='waving person')
find(drink, kind=object, property=largest)
count(person, kind=person, pose='standing person')
count(drinks, kind=object)
```

Ejemplos inválidos:

```text
find(Adel)
find(Water)
find(apple, kind=location)
count(person)
find(apple, kind=person, property=largest)
```

Los demás goals tienen un tipo implícito:

- `take`, `deliver` y `place`  operan sobre objetos;
- `guide`, `follow` y `greet` operan sobre personas;
- `go` opera sobre ubicaciones;
- `tell`, `save` y `answer_question` operan sobre información.

### Slots admitidos

| Goal | Slots principales |
|---|---|
| `find` | `kind`, `gesture`, `pose`, `wearing`, `property` |
| `count` | `kind`, `gesture`, `pose`, `wearing`, `property` |
| `deliver` | `to` |
| `place` | `at`, `on`, `in`, `to` |
| `guide`, `follow` | `to` |

`qwen_gpsr/domain/goal_schema.py` también valida dependencias. Por ejemplo, `place(apple, ...)`
o `deliver(apple, ...)` requieren un `take(apple)` anterior.

También rechaza navegación o transporte redundante, por ejemplo:

```text
go(entrance) -> go(entrance)
go(sofa) -> find(Robin) -> guide(Robin, to=sofa)
```

<a id="seccion-5"></a>

## 5. Correcciones semánticas incorporadas

### Información de una persona

Una orden como “tell me the pose of the person in the kitchen” produce:

```text
go(kitchen)
find(person, kind=person)
save(pose)
go(instruction_point)
tell(pose)
```

`save` activa la adquisición real de nombre, pose o gesto antes de intentar
reportar la información.

### Transporte entre ubicaciones

`bringObjFromTo` utiliza:

```text
go(source)
find(object, kind=object)
take(object)
place(object, at=destination)
```

La relación `at` evita afirmar que el objeto debe colocarse “encima” de una
ubicación como `entrance` o `coatrack`.

### Clasificación de `takeObjInRoom`

Esta familia pertenece únicamente a `OBJECT_CMD_LIST`. Ya no consume parte de
la cuota reservada a tareas de personas.

### Nuevas firmas simples y compuestas

Se añadieron familias completas para secuencias que antes solo aparecían como
fragmentos de órdenes más largas:

```text
findNameInRoom             -> go -> find(kind=person)
findObjectInRoomSimple     -> go -> find(kind=object)
greetNameInRoomSimple      -> go -> find(kind=person) -> greet
```

Esto distingue explícitamente una orden corta como “go to the living room and
find Robin” de `meetNameAtLocThenFindInRm`, cuya firma correcta es
`go -> find -> go -> find`.

### Superficie separada de la semántica

`TEMPLATE_VARIANTS` contiene tres estructuras sintácticas por familia. Los
generadores de `qwen_gpsr/generation/command_goals.py` continúan siendo la única fuente de la
semántica. `validate_template_variants()` comprueba al iniciar que todas las
paráfrasis de una familia conserven los mismos slots de contenido.

<a id="seccion-6"></a>

## 6. Construcción de una muestra

`qwen_gpsr/generation/generate_dataset.py` separa deliberadamente la coordinación de la generación
lingüística. Su flujo principal es:

```text
main
 ├─ parse_data                         carga CompetitionTemplate
 ├─ validate_catalogs                  compara y valida entidades
 ├─ generate_balanced_dataset
 │   ├─ discover_family_signatures     enumera firmas realmente alcanzables
 │   ├─ distribute_evenly              reparte cuotas sin sesgo por redondeo
 │   ├─ _try_add_unique_sample
 │   │   └─ CommandGenerator.generate_command_start
 │   │       ├─ _resolve_followups_with_context
 │   │       ├─ insert_all_placeholders_with_context
 │   │       └─ _generate_goals
 │   ├─ _enrich_sample                 añade metadatos de auditoría
 │   └─ fase de redistribución         rellena estratos saturados
 ├─ evaluate_dataset_rows              esquema, cobertura, slots y CLIPS
 └─ escritura JSONL                    persistencia final tras validar
```

La separación tiene dos ventajas prácticas:

- `qwen_gpsr/domain/command_constants.py` controla cómo puede sonar una intención;
- `qwen_gpsr/generation/command_goals.py` controla qué significa, independientemente de la variante
  superficial que se haya elegido.

Para cada estrato `(category, family, goal_signature)`, el generador:

1. fuerza temporalmente la selección de la familia solicitada;
2. resuelve follow-ups y placeholders;
3. genera el texto natural y sus goals;
4. valida los goals con `qwen_gpsr/domain/goal_schema.py`;
5. construye metadatos de auditoría;
6. normaliza el input para detectar duplicados;
7. acepta la muestra o vuelve a intentar.

Ejemplo de salida:

```json
{
  "input": "find Robin in the kitchen and follow them",
  "goals": [
    "go(kitchen)",
    "find(Robin, kind=person)",
    "follow(Robin)"
  ],
  "meta": {
    "family": "meetPrsAtBeac",
    "category": "people",
    "surface_template_id": "meetPrsAtBeac:v2",
    "goal_signature": ["go", "find", "follow"],
    "entity_kinds": ["person"],
    "slot_names": ["kind", "target"]
  }
}
```

Los metadatos sirven para medir el dataset y el modelo. `qwen_gpsr/training/train.py` no los
incluye en la respuesta aprendida; el target del modelo sigue siendo solamente:

```json
{"goals": ["..."]}
```

### Cómo añadir o modificar comandos

Para añadir solamente otra forma de decir una intención existente, se agrega
una plantilla a `TEMPLATE_VARIANTS` y se conserva el mismo conjunto de
placeholders semánticos. No se debe tocar `qwen_gpsr/generation/command_goals.py`.

Para crear una familia con semántica nueva se requiere:

1. declarar sus variantes superficiales en `qwen_gpsr/domain/command_constants.py`;
2. añadirla a `PERSON_CMD_LIST` u `OBJECT_CMD_LIST`;
3. implementar el método homónimo en `CommandGoalsMixin`;
4. registrarlo en `CommandGenerator.goal_generators`;
5. verificar su firma y dependencias con `qwen_gpsr/domain/goal_schema.py`;
6. añadir un caso estable a `data/benchmarks/model_evaluation_cases.jsonl`;
7. comprobar que la secuencia resulte planificable en `goals_planning.clp`.

El nombre de la familia conecta la plantilla con el método del parser. Un typo
o una familia registrada sin método debe fallar durante la validación, no
producir una etiqueta parcial.

<a id="seccion-7"></a>

## 7. Deduplicación, balanceo y reintentos

La clave de deduplicación es el input convertido a minúsculas, con espacios
normalizados. Esto evita que una frase exacta aparezca en entrenamiento y
evaluación.

Si el mismo input aparece con goals diferentes, se registra como
`label_conflict` y se rechaza.

La cuota se reparte jerárquicamente por categoría, familia y firma de goals.
Por ejemplo, las diferentes firmas alcanzables de `goToLoc` reciben cantidades
equivalentes en vez de quedar determinadas por selección aleatoria de
follow-ups.

Algunas familias tienen pocas combinaciones únicas. `simpleGoToLoc`, por
ejemplo, depende principalmente del número de ubicaciones, verbos y tres
superficies. Cuando una familia o firma acumula demasiados rechazos, se
considera saturada. Su déficit se redistribuye empezando por la familia menos
representada y después por su firma menos representada, siempre dentro de la
misma categoría.

La redistribución mantiene simultáneamente:

- la cardinalidad final solicitada;
- la ausencia de duplicados;
- la proporción `people/objects`.

Si no existe suficiente espacio de combinaciones únicas, la ejecución termina
con error en lugar de escribir silenciosamente un dataset incompleto.

<a id="seccion-8"></a>

## 8. Validación con CLIPS

Antes de escribir el JSONL, `dataset_evaluation.ClipsPlanValidator`:

1. carga `goals_planning.clp` mediante `clipspy`;
2. convierte cada goal en un hecho `(gpsr-goal ...)`;
3. agrega `(start (name action-planning))`;
4. ejecuta las reglas;
5. comprueba que no queden goals pendientes;
6. comprueba que no se active la regla de goal no soportado;
7. exige que se produzca `GPSR_DONE`.

La ruta de reglas se obtiene de:

```text
$JUSTINA_WS/src/Planning/clips/clips_node/clips_rules/goals_planning.clp
```

Si `clipspy` o el archivo de reglas no están disponibles, se informa que la
validación CLIPS no pudo ejecutarse. Las demás validaciones siguen disponibles.

En algunos entornos `clipspy` imprime al cerrar Python:

```text
[ENVRNMNT8] Environment data not fully deallocated
```

Este mensaje procede del binding de CLIPS al destruir el entorno. No significa
que una secuencia haya fallado si el reporte indica `clips_planifiable` y
`GPSR_DONE`.

<a id="seccion-9"></a>

## 9. Cómo generar el dataset

Desde este directorio:

```bash
cd /home/$USER/Qwen2.5-7B
export JUSTINA_WS=/home/$USER/Justina
python3 -m qwen_gpsr.generation.generate_dataset
```

La secuencia es:

1. cargar CompetitionTemplate;
2. mostrar advertencias de catálogos;
3. generar y deduplicar;
4. validar esquema y CLIPS;
5. imprimir estadísticas;
6. escribir `data/datasets/dataset_gpsr.jsonl`.

El archivo se escribe solamente después de superar las validaciones.

<a id="seccion-10"></a>

## 10. Auditar un dataset sin entrenar

Para revisar todo el archivo y ejecutar CLIPS sobre 200 muestras:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_dataset data/datasets/dataset_gpsr.jsonl --clips-samples 200
```

Para una comprobación rápida de las primeras 500 filas:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_dataset data/datasets/dataset_gpsr.jsonl \
  --max-samples 500 \
  --clips-samples 100
```

Para revisar solo esquema, familias, tipos y slots:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_dataset data/datasets/dataset_gpsr.jsonl --no-clips
```

El comando termina con código distinto de cero si encuentra etiquetas inválidas
o secuencias que CLIPS no puede planificar.

<a id="seccion-11"></a>

## 11. Métricas utilizadas durante el entrenamiento

Después de entrenar, `qwen_gpsr/training/train.py` evalúa:

- exact match global;
- exact match por `family`;
- validez del esquema generado;
- accuracy de `kind=person` y `kind=object`;
- precisión, recall y F1 de targets y slots;
- planificabilidad CLIPS de las predicciones válidas.

El exact match sigue siendo útil, pero ya no es la única métrica. Una predicción
puede tener el verbo correcto y equivocarse en `kind`, origen, destino, pose o
propiedad; las métricas por slots muestran esas diferencias.

### Benchmark reproducible del adaptador

`qwen_gpsr/evaluation/evaluate_model.py` carga el adaptador y ejecuta los casos curados de
`data/benchmarks/model_evaluation_cases.jsonl`. El benchmark cubre las 29 familias, las nuevas
firmas `go -> find`, paráfrasis, pronombres, ruido ASR y un objeto con
mayúscula. A diferencia de la prueba aleatoria al final del entrenamiento, los
casos permanecen fijos y permiten comparar dos checkpoints justamente.

Evaluar el adaptador final y mostrar solamente errores:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model --output-json evaluation_final.json
```

La misma ejecución crea por defecto el directorio `evaluation_plots/`:

| Archivo | Contenido |
|---|---|
| `metrics_overview.png` | exact match, esquema, slots, CLIPS y accuracy de `kind` |
| `family_accuracy.png` | exact match estricto y canónico para cada familia |
| `outcomes_and_latency.png` | aciertos, diferencias solo de mayúsculas, errores y latencias |
| `case_results.csv` | entrada, salida esperada/predicha, familia, tiempos y estado por caso |

Las gráficas usan los resultados que ya están en memoria; no ejecutan el modelo
una segunda vez. Para cambiar el destino se usa `--plots-dir directorio`. Si se
necesita una evaluación sin archivos gráficos, se pasa `--no-plots`.

Mostrar todos los casos, incluidos los correctos:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model --show-all
```

Evaluar una familia específica:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model --family findNameInRoom --show-all
```

Comparar un checkpoint y guardar su reporte:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model \
  --adapter-path models/nl2cd_qwen7b/checkpoint-8500 \
  --output-json reports/evaluation/evaluation_checkpoint_8500.json
```

Las métricas incluyen exact match global y por familia, validez del esquema,
accuracy de `kind`, F1 de slots, planificabilidad CLIPS y tiempo de inferencia.
También se reportan `casefold_exact` y `casefold_slots`: conservan toda la
estructura del goal, pero consideran equivalentes diferencias exclusivas de
mayúsculas como `Water`/`water`. El exact match estricto permanece visible para
auditar la consistencia del catálogo.

`--require-perfect` usa por defecto la comparación canónica sin distinción de
mayúsculas. Para exigir también capitalización idéntica:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model --require-perfect --strict-case
```

Esto permite usar el benchmark como prueba de regresión sin penalizar la
normalización esperada de entidades.

La comparación sin mayúsculas no oculta errores de tipo: `find(Water,
kind=object)` y `find(water, kind=person)` continúan siendo diferentes. Solo
acepta que el normalizador convierta la superficie a minúsculas mientras
mantiene exactamente la estructura, el orden, los valores y los slots.

<a id="seccion-12"></a>

## 12. Preparación para entrenar con `qwen_gpsr/training/train.py`

### Estado del dataset actual

El `data/datasets/dataset_gpsr.jsonl` incluye las nuevas superficies y familias. Para el
entrenamiento debe generarse con el código actual.

### Checklist obligatorio

1. Respaldar el dataset anterior si se desea conservar.
2. Ejecutar `python3 -m qwen_gpsr.generation.generate_dataset`.
3. Confirmar que el reporte indique cero etiquetas inválidas.
4. Confirmar que las muestras CLIPS sean planificables.
5. Ejecutar opcionalmente `qwen_gpsr/evaluation/evaluate_dataset.py` sobre el archivo final.
6. Confirmar que el adaptador `models/nl2cd_qwen7b` anterior esté respaldado.
7. Iniciar `python3 -m qwen_gpsr.training.train` usando nuevamente `models/nl2cd_qwen7b`.

### Usando `models/nl2cd_qwen7b`

El entrenamiento anterior puede estar respaldado por ejemplo en un archivo ZIP separado, por lo
que la carpeta habitual puede usarse directamente para el adaptador vigente:

```python
OUTPUT_DIR = str(MODEL_DIR)
```

`qwen_gpsr/runtime/inference.py` carga exactamente esa misma carpeta:

```python
ADAPTER_PATH = str(MODEL_DIR)
```

`Trainer.train()` no reanuda automáticamente un checkpoint anterior mientras
no se pase `resume_from_checkpoint`. Al terminar, el adaptador y tokenizer
nuevos se guardan en `models/nl2cd_qwen7b`; el ZIP conserva los pesos anteriores si se
necesitan recuperar.

Hay que distinguir la carpeta raíz de los checkpoints de entrenamiento:

- `models/nl2cd_qwen7b/adapter_model.safetensors` es el adaptador seleccionado para
  inferencia. Como `load_best_model_at_end=True`, `Trainer` restaura primero el
  checkpoint con menor `eval_loss` y `trainer.save_model()` copia ese adaptador
  seleccionado a la raíz.
- `models/nl2cd_qwen7b/checkpoint-N/` contiene además el estado necesario para
  reanudar una corrida desde ese paso, como el optimizador, scheduler y estado
  de `Trainer`.
- El checkpoint de mayor número representa el último paso ejecutado, pero no
  necesariamente el mejor modelo.

Por tanto, `qwen_gpsr/runtime/inference.py` y `server.py` deben seguir cargando la raíz
`models/nl2cd_qwen7b`. Una ruta `checkpoint-N` solo debe indicarse explícitamente para
reanudar o comparar un checkpoint concreto.

### Inicio del entrenamiento

Después de completar el checklist:

```bash
python3 -m qwen_gpsr.training.train
```

El script:

1. valida cada fila;
2. crea el split de entrenamiento y evaluación;
3. aplica el mismo chat template que usa inferencia;
4. enmascara el prompt con `labels=-100`;
5. entrena QLoRA en 4 bits;
6. vuelve a cargar automáticamente el checkpoint con menor `eval_loss` y
   guarda ese adaptador junto con el tokenizer;
7. ejecuta exact match y las métricas semánticas nuevas.

### Qué aprende realmente `qwen_gpsr/training/train.py`

Cada fila se convierte a una conversación usando el chat template oficial del
tokenizer de Qwen:

```text
user:      go to the kitchen and find Robin
assistant: {"goals":["go(kitchen)","find(Robin, kind=person)"]}
```

El comando sí entra al modelo como contexto, pero sus posiciones en `labels`
se reemplazan por `-100`. PyTorch ignora esas posiciones en la pérdida. De este
modo el modelo aprende a generar la respuesta del asistente y no a repetir el
prompt. `CompletionOnlyCollator` agrega padding dinámico por lote y también usa
`-100` para que el padding no afecte la pérdida.

El modelo base se carga en 4 bits con NF4 y double quantization. QLoRA mantiene
congelados los pesos base e inserta matrices entrenables en:

```text
q_proj, k_proj, v_proj, o_proj,
gate_proj, up_proj, down_proj
```

Los parámetros principales del experimento actual son:

| Parámetro | Valor | Efecto |
|---|---:|---|
| `MAX_LENGTH` | 512 | máximo combinado de prompt y respuesta |
| batch por GPU | 1 | principal consumo instantáneo de memoria |
| acumulación | 8 | batch efectivo de 8 muestras |
| épocas | 2 | dos recorridos por las 36,000 filas de train |
| learning rate | `1e-4` | paso inicial de los adaptadores LoRA |
| LoRA `r / alpha / dropout` | `32 / 64 / 0.05` | capacidad y regularización |
| `eval_steps` | 250 | frecuencia de evaluación |
| `save_steps` | 250 | frecuencia de checkpoints |
| scheduler | cosine, warmup 150 | descenso gradual del learning rate |

Con 36,000 muestras de train, batch efectivo 8 y dos épocas se obtienen 9,000
pasos de optimización. Si se cambia el tamaño del dataset o la acumulación,
también cambian los pasos totales y la proporción que representan 150 pasos de
warmup.

La selección automática se configura con:

```python
load_best_model_at_end=True
metric_for_best_model="eval_loss"
greater_is_better=False
```

`eval_steps=250` y `save_steps=250` hacen que cada evaluación tenga un
checkpoint candidato asociado. `save_total_limit=2` limita el espacio ocupado;
en el entrenamiento vigente se conservaron el mejor checkpoint y el último.

Después de `trainer.train()`, el modelo en memoria ya contiene los pesos del
mejor checkpoint. `trainer.save_model()` guarda ese adaptador LoRA elegido en
la raíz y no duplica todos los pesos del Qwen base. El tokenizer también se
guarda en `models/nl2cd_qwen7b` para que entrenamiento, inferencia y servidor usen el
mismo vocabulario y chat template.

<a id="seccion-13"></a>

## 13. Pruebas automatizadas

Las pruebas del generador, el contrato y los artefactos gráficos se ejecutan
con:

```bash
python -m unittest -v tests/test_dataset_quality.py tests/test_evaluate_model.py
```

Cubren:

- obligatoriedad de `kind`;
- cardinalidad y deduplicación;
- proporción exacta de categorías;
- metadatos;
- tres superficies por familia y equivalencia de sus slots semánticos;
- balance por firma dentro de cada familia;
- rechazo de origen/destino o navegación redundantes;
- correcciones de `tellPrsInfoInLoc` y `bringObjFromTo`;
- clasificación de `takeObjInRoom`;
- advertencias de catálogo;
- una secuencia representativa de cada familia en CLIPS.

<a id="seccion-14"></a>

## 14. Inferencia remota con `server.py`

Cuando la computadora de Justina ya ejecuta visión, navegación, audio, CLIPS y
otros nodos ROS2, cargar además Qwen2.5-7B puede provocar presión de RAM/VRAM o
latencias inestables. `server.py` permite mantener el modelo en una computadora
con GPU y dejar en Justina únicamente el cliente HTTP.

```text
Computadora de Justina                         Computadora con GPU
──────────────────────                         ──────────────────
qwen_semantic_node.py
        │ POST /translate {command}
        ├─────────────────────────────────────> server.py
        │                                       ├─ normalización
        │                                       ├─ Qwen base + LoRA
        │                                       └─ validación de goals
        │ {normalized_input, prediction.goals}
        <──────────────────────────────────────┤
qwen_goal_adapter / goals_to_clips / CLIPS
```

El modelo y el tokenizer se cargan una sola vez al iniciar el servidor. Aunque
el servidor acepta conexiones en varios hilos, un lock ejecuta una generación
a la vez para evitar picos de VRAM en una única GPU.

### Iniciar el servidor en la computadora con GPU

```bash
cd /home/$USER/Qwen2.5-7B
export QWEN_API_KEY='clave'
python server.py \
  --host 0.0.0.0 \
  --port 8008 \
  --adapter-path models/nl2cd_qwen7b \
  --api-key "$QWEN_API_KEY"
```

Para restringir memoria o repartir capas también están disponibles
`--device-map`, `--max-memory` y `--cpu-offload`. `python server.py --help`
muestra todas las opciones.

Para reducir algunas notas de TensorFlow que aparecen en la terminal, se puede
indicar a Transformers que use PyTorch y no cargue TensorFlow anteponiendo
`USE_TORCH=1 USE_TF=0` al comando de inicio:

```bash
USE_TORCH=1 USE_TF=0 python3 server.py \
  --host 0.0.0.0 \
  --port 8008 \
  --adapter-path models/nl2cd_qwen7b \
  --api-key "$QWEN_API_KEY"
```

Comprobar el servidor desde la red antes de iniciar ROS:

```bash
curl http://IP_DE_LA_GPU:8008/health
python3 -m qwen_gpsr.tools.check_server \
  "go to the kitchen and find Robin" \
  --url http://IP_DE_LA_GPU:8008 \
  --api-key "$QWEN_API_KEY"
```

`GET /health` indica si el backend está listo, el adaptador cargado y el tiempo
activo. `POST /translate` recibe:

```json
{"command": "go to the kitchen and find Robin"}
```

y responde con `ok`, `elapsed_ms`, `normalized_input` y la predicción validada.
Los códigos más útiles son `400` para una petición inválida, `401` para una
clave incorrecta, `422` para una salida del modelo no válida y `500` para un
fallo interno.

### Conectar `qwen_semantic_node.py` desde Justina

El nodo de Justina ya usa este protocolo. Puede configurarse mediante los
argumentos del launch:

```bash
ros2 launch semantic_parser semantic_parser.launch.xml \
  qwen_url:=http://IP_DE_LA_GPU:8008 \
  qwen_api_key:="$QWEN_API_KEY" \
  qwen_timeout_sec:=30.0 \
  qwen_response_format:=goals
```

En esa terminal, `QWEN_API_KEY` debe contener la misma clave configurada en la
computadora con GPU.

O mediante variables de entorno antes de iniciar el nodo:

```bash
export QWEN_SERVER_URL=http://IP_DE_LA_GPU:8008
export QWEN_API_KEY='la-misma-clave-del-servidor'
export QWEN_TIMEOUT_SEC=30
export QWEN_RESPONSE_FORMAT=goals
```

Si servidor y ROS están en el mismo equipo, se recomienda `--host 127.0.0.1`.
Si se usa `0.0.0.0`, debe configurarse clave, firewall y una red confiable. El
servidor no implementa TLS por sí mismo; no debe exponerse directamente a
Internet. Dentro de Tailscale, el HTTP queda protegido por el túnel cifrado.

### Acceso México-Extranjero por Internet con Tailscale

Para operar el servidor desde otra ciudad o país se recomienda Tailscale. Solo
se transporta la petición HTTP del parser; ROS 2, DDS y los demás servicios de
Justina no se publican en Internet. Ambos equipos se conectan a la misma red
privada de Tailscale, llamada *tailnet*, aunque estén detrás de NAT o firewalls.

Tailscale asigna a cada equipo una dirección estable `100.x.y.z`. Con MagicDNS
también se puede usar el nombre del equipo, por ejemplo `qwen-mexico`. Las
conexiones directas y las retransmitidas permanecen cifradas de extremo a
extremo con WireGuard; la diferencia entre ellas es principalmente latencia.
El plan Personal actual es gratuito para uso personal y admite hasta seis
usuarios y dispositivos de usuario ilimitados.

Referencias oficiales:

- [instalación de Tailscale en Linux](https://tailscale.com/docs/install/linux);
- [quickstart y direcciones privadas](https://tailscale.com/kb/1017/install);
- [MagicDNS y nombres de equipo](https://tailscale.com/docs/features/magicdns);
- [tipos de conexión y cifrado](https://tailscale.com/docs/reference/connection-types);
- [precios y límites actuales](https://tailscale.com/pricing).

No se necesita configurar port forwarding en el router de México ni abrir
`8008` hacia la IP pública. Tampoco debe activarse Tailscale Funnel: el endpoint
de Qwen debe existir solamente dentro del tailnet.

#### 1. Preparar la computadora con GPU en México

Instalar Tailscale e iniciar sesión:

```bash
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
```

El segundo comando muestra una URL de autenticación. Se debe iniciar sesión en
el tailnet que también utilizará la computadora de Justina. Después se puede
asignar un nombre estable y comprobar la conexión:

```bash
sudo tailscale set --hostname=qwen-mexico
tailscale status
tailscale ip -4
```

`tailscale ip -4` devuelve una dirección similar a `100.95.12.34`. Se usa la
dirección real obtenida, no la del ejemplo.

Crear una API key larga y guardarla en un administrador de contraseñas:

```bash
python3 -c 'import secrets; print(secrets.token_urlsafe(32))'
export QWEN_API_KEY='clave'
```

Iniciar Qwen enlazado únicamente a la IP de Tailscale:

```bash
cd /home/$USER/Qwen2.5-7B
export QWEN_TAILSCALE_IP="$(tailscale ip -4)"
python3 server.py \
  --host "$QWEN_TAILSCALE_IP" \
  --port 8008 \
  --adapter-path models/nl2cd_qwen7b \
  --api-key "$QWEN_API_KEY"
```

La configuración normal de Tailscale permite tráfico del tailnet sin tocar el
firewall. Si UFW ya está activo y bloquea el puerto, se puede permitir solamente
la interfaz de Tailscale:

```bash
sudo ufw allow in on tailscale0 to any port 8008 proto tcp
sudo ufw status verbose
```

No se debe habilitar UFW ni cambiar su política por SSH sin revisar primero las
reglas existentes, porque podría perderse el acceso remoto. La guía oficial de
[Tailscale con UFW](https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw)
explica el bloqueo completo de tráfico público.

Para una computadora que debe permanecer disponible durante la competencia se
puede deshabilitar la suspensión. Esto afecta globalmente al equipo:

```bash
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
```

Para revertirlo:

```bash
sudo systemctl unmask sleep.target suspend.target hibernate.target hybrid-sleep.target
```

También debe comprobarse que la GPU esté disponible antes de dejar la máquina
sin supervisión:

```bash
nvidia-smi
sudo nvidia-smi -pm 1
```

El modo persistente de NVIDIA es opcional y depende del driver. Reduce el costo
de reinicializar el driver, pero no conserva el modelo después de cerrar
`server.py` o reiniciar la computadora. El proceso del servidor debe permanecer
activo mediante una terminal estable, `tmux` o un servicio de `systemd` adaptado
al entorno Python utilizado.

Tailscale solicita reautenticación periódica. En un servidor confiable que no
siempre tendrá una persona presente puede deshabilitarse **Key expiry** desde
`Machines -> qwen-mexico -> Disable key expiry`. Esto evita una desconexión por
expiración, pero aumenta el impacto de perder o comprometer ese equipo; la clave
debe revocarse inmediatamente si ocurre. Véase la documentación de
[key expiry](https://tailscale.com/docs/features/access-control/key-expiry).

#### 2. Preparar la computadora de Justina en el extranjero

Instalar Tailscale e iniciar sesión en el **mismo tailnet**:

```bash
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
sudo tailscale set --hostname=justina-corea
tailscale status
```

Desde el extranjero, comprobar primero el túnel y después HTTP:

```bash
tailscale ping qwen-mexico
curl http://qwen-mexico:8008/health
```

Si MagicDNS no está activo, se usa directamente la dirección `100.x.y.z` de la
computadora de México:

```bash
tailscale ping 100.95.12.34
curl http://100.95.12.34:8008/health
```

Comprobar una traducción real antes de iniciar ROS:

```bash
export QWEN_API_KEY='clave'
curl -X POST http://qwen-mexico:8008/translate \
  -H "Authorization: Bearer $QWEN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"command":"bring me the apple from the kitchen"}'
```

Si `qwen_gpsr/tools/check_server.py` también está disponible en ese equipo, prueba `/health` y
`/translate` en una sola ejecución:

```bash
python3 -m qwen_gpsr.tools.check_server \
  "bring me the apple from the kitchen" \
  --url http://qwen-mexico:8008 \
  --api-key "$QWEN_API_KEY"
```

#### 3. Configurar el nodo semántico de Justina

Antes de lanzar ROS se configuran el nombre MagicDNS, la misma API key y un
timeout suficientemente amplio para una conexión internacional:

```bash
export QWEN_SERVER_URL=http://qwen-mexico:8008
export QWEN_API_KEY='la-misma-clave-de-la-computadora-en-mexico'
export QWEN_TIMEOUT_SEC=10
export QWEN_RESPONSE_FORMAT=goals

ros2 launch semantic_parser semantic_parser.launch.xml \
  qwen_url:="$QWEN_SERVER_URL" \
  qwen_api_key:="$QWEN_API_KEY" \
  qwen_timeout_sec:="$QWEN_TIMEOUT_SEC" \
  qwen_response_format:="$QWEN_RESPONSE_FORMAT"
```

El nodo `qwen_semantic_node.py` envía únicamente `{"command": "..."}` a
`/translate`, recibe `normalized_input` y `prediction.goals`, y entrega los
goals al resto de la planeación local. Una prueba completa del servicio ROS es:

```bash
ros2 service call \
  /semantic_parser/semantic_parser \
  semantic_parser_interfaces/srv/Parser \
  "{command: 'bring me the apple from the kitchen'}"
```

#### 4. Diagnóstico por capas

Las pruebas deben ejecutarse en este orden:

1. `tailscale status` confirma que ambos equipos están conectados al tailnet;
2. `tailscale ping qwen-mexico` confirma conectividad privada y muestra si la
   ruta es `direct` o usa un relay;
3. `curl http://qwen-mexico:8008/health` confirma red, firewall y proceso;
4. `POST /translate` confirma API key, modelo, normalizador y adaptador;
5. `ros2 service call` confirma el nodo y el contrato de ROS.

Interpretación de fallos comunes:

| Síntoma | Revisión recomendada |
|---|---|
| MagicDNS no resuelve | usar la IP `100.x.y.z` o habilitar MagicDNS en el panel DNS |
| `tailscale ping` falla | verificar mismo tailnet, autorización del equipo y políticas de acceso |
| `Connection refused` | confirmar que `server.py` sigue activo y escucha en la IP correcta |
| HTTP `401` | las API keys de México y el extranjero no coinciden |
| `/health` funciona pero `/translate` da `422` | revisar la salida inválida registrada por el modelo |
| timeout desde ROS | probar `curl`, revisar GPU y aumentar `QWEN_TIMEOUT_SEC` a `60` |
| conexión `relay` | funciona y sigue cifrada, pero puede agregar latencia frente a `direct` |

Para ver la ruta actual y el proceso que escucha:

```bash
tailscale status
tailscale ping qwen-mexico
ss -ltnp 'sport = :8008'
```

La API key sigue siendo necesaria aunque Tailscale autentique los dispositivos.
Como defensa adicional, las políticas de
[control de acceso de Tailscale](https://tailscale.com/docs/features/access-control)
pueden limitar qué usuario o equipo de Corea alcanza `qwen-mexico:8008`.

<a id="seccion-15"></a>

## 15. Entrenamientos de 7B y 3B con 40,000 muestras

Las dos variantes parten de modelos **base**, no Instruct, y se especializan
para producir objetivos canónicos, no planes. El corpus de 40,000 muestras
es común a ambos ajustes según la declaración de procedencia del investigador
([declaración](reports/auditoria_cobertura_20261018/declaracion_investigador.json)).
Los scripts utilizan una partición del 10 % con semilla 42; los registros
confirman 36,000 muestras de entrenamiento y 4,000 de validación. No se
conservaron los índices históricos de esas particiones. El holdout de
entrenamiento es distinto del conjunto de 300 órdenes de la evaluación final;
los límites de independencia se documentan en el reporte.

<a id="entrenamiento-qwen7b"></a>

### 15.1 Qwen2.5-7B

El adaptador vigente está en `models/nl2cd_qwen7b`. El experimento utilizó 36,000 muestras para entrenamiento, 4,000 para validación, batch efectivo 8 y dos épocas.

| Resultado de entrenamiento | Valor |
|---|---:|
| pasos de optimización | 9,000 |
| tiempo total | 27,772.8 s (7 h 42 min 53 s) |
| muestras por segundo | 2.592 |
| `train_loss` promedio | 0.2415699 |
| `eval_loss` del último paso | 0.2321626 |
| mejor `eval_loss` observado | **0.2321400 (paso 5,000, época 1.11)** |

La diferencia entre el mejor valor y el último es aproximadamente `0.000023`,
por lo que la curva terminó esencialmente estable. En esta corrida
`load_best_model_at_end=True` estuvo activo: el estado de `Trainer` identificó
`models/nl2cd_qwen7b/checkpoint-5000` como el mejor y lo restauró antes de guardar y
evaluar el adaptador.

Al finalizar quedaron estos artefactos:

| Ruta | Contenido y uso |
|---|---|
| `models/nl2cd_qwen7b/` | mejor adaptador y tokenizer; ruta oficial para inferencia |
| `models/nl2cd_qwen7b/checkpoint-5000/` | mejor checkpoint completo; permite reanudar desde el paso 5,000 |
| `models/nl2cd_qwen7b/checkpoint-9000/` | estado del último paso; no fue el seleccionado para inferencia |

Se verificó que `models/nl2cd_qwen7b/adapter_model.safetensors` y el archivo homónimo
de `checkpoint-5000` tienen el mismo SHA-256. El adaptador de la raíz es, por
tanto, exactamente el mejor modelo restaurado y no el del paso 9,000.

![Curva de pérdida del entrenamiento de 40,000 muestras](reports/figures/curva_perdida_qwen.png)

La evaluación integrada posterior al entrenamiento utilizó 50 muestras del
holdout y se ejecutó sobre el mejor modelo restaurado:

| Métrica | Resultado |
|---|---:|
| exact match | 50/50 (100%) |
| F1 de slots | 100% |
| `kind=object` | 22/22 (100%) |
| `kind=person` | 33/33 (100%) |
| esquema válido | 50/50 (100%) |
| planificable en CLIPS | 50/50 (100%) |

Esta comprobación de 50 ejemplos cubrió 21 de las 29 familias. No sustituye al benchmark
fijo de `data/benchmarks/model_evaluation_cases.jsonl`, que debe ejecutarse nuevamente antes de
atribuir al adaptador vigente los resultados históricos de otro checkpoint.

El archivo `adapter_model.safetensors` ocupa aproximadamente 323 MB. La carpeta
completa puede ser mayor mientras conserve checkpoints intermedios; para
inferencia solo son necesarios el adaptador final, su configuración y los
archivos del tokenizer presentes en la raíz de `models/nl2cd_qwen7b`.

<a id="entrenamiento-qwen3b"></a>

### 15.2 Qwen2.5-3B para la comparación experimental

La condición **Qwen2.5-3B–CLIPS** utiliza el modelo base `Qwen/Qwen2.5-3B`
con el adaptador guardado en `models/nl2cd_qwen3b/`. Qwen interpreta la orden
como objetivos; el adaptador simbólico y CLIPS construyen el plan, igual que
en la condición de 7B. La implementación del entrenamiento está en
[`train_3b.py`](qwen_gpsr/training/train_3b.py).

| Parámetro | Qwen2.5-3B | Qwen2.5-7B |
|---|---|---|
| Modelo base | `Qwen/Qwen2.5-3B` | `Qwen/Qwen2.5-7B` |
| Entrenamiento / validación | 36,000 / 4,000 | 36,000 / 4,000 |
| Longitud máxima, prompt + respuesta | 512 tokens | 512 tokens |
| Batch por GPU × acumulación | 4 × 2 | 1 × 8 |
| Batch efectivo en una GPU | 8 | 8 |
| Épocas / pasos de optimización | 2 / 9,000 | 2 / 9,000 |
| Learning rate | `1e-4` | `1e-4` |
| Cuantización de la base | 4 bits, NF4, double quantization | 4 bits, NF4, double quantization |
| LoRA `r / alpha / dropout` | `32 / 64 / 0.05` | `32 / 64 / 0.05` |
| Scheduler / warmup | cosine / 150 pasos | cosine / 150 pasos |
| Evaluación / guardado | cada 250 pasos | cada 250 pasos |
| Selección del adaptador | menor `eval_loss` | menor `eval_loss` |
| Checkpoint seleccionado | 7,000 | 5,000 |

Ambas variantes ajustan `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`,
`up_proj` y `down_proj`. La supervisión es *completion-only*: el comando se
mantiene como contexto y sus tokens se enmascaran con `labels=-100`; la pérdida
se calcula sobre la respuesta del asistente. En 3B se registraron **59,867,136
parámetros entrenables** (1.9031 % del total contabilizado por PEFT).

Para iniciar un nuevo entrenamiento de 3B, tras las comprobaciones de la
sección 12:

```bash
python3 -m qwen_gpsr.training.train_3b
```

Este comando entrena y guarda artefactos; no es necesario ejecutarlo para usar
el adaptador existente en las pruebas.

Los resultados de la corrida conservada son:

| Resultado de entrenamiento de 3B | Valor |
|---|---:|
| Tiempo total | 10,042.3 s (2 h 47 min 22 s) |
| Muestras por segundo | 7.170 |
| `train_loss` promedio | 0.2358116 |
| `eval_loss` del último paso | 0.2272140 |
| Mejor `eval_loss` | **0.2271966 (paso 7,000)** |
| Exact match JSON posterior al entrenamiento | 50/50 (100 %) |
| Esquema válido / planificabilidad CLIPS en esa muestra | 50/50 / 50/50 |
| Tamaño de `adapter_model.safetensors` | 239,536,272 bytes (aprox. 240 MB) |

Fuentes: [log del entrenamiento de 3B](reports/training/python3%20m%20qwen_gpsr.training3b.txt),
[estado final de Trainer](models/nl2cd_qwen3b/checkpoint-9000/trainer_state.json)
y [configuración LoRA](models/nl2cd_qwen3b/adapter_config.json).

Los artefactos conservados son:

| Ruta | Contenido y uso |
|---|---|
| `models/nl2cd_qwen3b/` | Adaptador seleccionado, configuración y tokenizer para inferencia |
| `models/nl2cd_qwen3b/checkpoint-7000/` | Mejor checkpoint según `eval_loss` |
| `models/nl2cd_qwen3b/checkpoint-9000/` | Estado del último paso; no es el adaptador seleccionado |

Se comprobó que los pesos de la raíz y de `checkpoint-7000` tienen el mismo
SHA-256: `f2804e2ef8082f01821f8e1a3e794c46454ead24e4df50064cc4698ee7936ca7`.
Por tanto, la ruta de inferencia contiene los pesos del mejor checkpoint.

![Curva de pérdida del entrenamiento de Qwen2.5-3B](reports/figures/loss_curve3b.png)

#### Usar el adaptador 3B en las pruebas

Para servir el adaptador ya entrenado, desde la raíz del repositorio y con las
dependencias del servidor disponibles:

```bash
python3 server.py --adapter-path models/nl2cd_qwen3b --host 127.0.0.1 --port 8008
```

El servidor obtiene `Qwen/Qwen2.5-3B` de `adapter_config.json`; no basta con
cambiar la etiqueta de la condición experimental. El arranque predeterminado
sin `--adapter-path` sigue usando el adaptador 7B. Configurar el host accesible
y la autenticación según la sección 14 si el cliente está en otro equipo.

Para comprobar el modelo contra el benchmark fijo, en una ejecución separada
del servidor y sin mantener ambos modelos cargados en la GPU:

```bash
python3 -m qwen_gpsr.evaluation.evaluate_model \
  --adapter-path models/nl2cd_qwen3b \
  --output-json reports/evaluation/evaluation_qwen3b_actual.json
```

Este comando realiza inferencia y escribe un informe nuevo; no corresponde a
los resultados históricos de 50 muestras indicados arriba. Usar otra ruta de
salida si ese informe ya existe.

En las campañas de comparación se registra como `qwen3b_clips`, separada de
`qwen7b_clips` y `gpt_direct`, con sus propios metadatos y `config_id`. Ambas
variantes Qwen comparten el recorrido simbólico; cambia el intérprete y su
adaptador entrenado. La [guía de campañas](experiments/README.md#qwen25-3b-qwen25-7b-y-gpt-direct)
detalla cómo capturar metadatos, seleccionar cada condición y ejecutar por
bloques en una misma GPU. No hace falta volver a entrenar para utilizar el
adaptador conservado.


El exact match de 50 muestras es una comprobación limitada del holdout; no
acredita cumplimiento simbólico completo ni sustituye las pruebas de campaña.
Las pérdidas y los tiempos de entrenamiento tampoco determinan por sí solos
qué sistema planifica mejor. Los manifiestos de las campañas finales registran
el adaptador efectivo, la revisión observada de la base, la configuración de
inferencia y los demás componentes utilizados, según el
[protocolo](docs/experiment/Protocolo_experimento_final_tesis.md). La entrega
conserva esos registros por separado de la selección del checkpoint.

## Documentación complementaria

- [Programas experimentales GPT y Qwen–CLIPS](experiments/README.md).

- [Guía del experimento](docs/experiment/Guia_del_experimento.md).
- [Cuaderno de los 60 casos](docs/experiment/Cuaderno_desarrollo_60.md).
- [Planificador GPT](chatgpt_planner/README.md).
- [Catálogos y escenario GPSR](data/CompetitionTemplate/README.md).
- [Catálogo de objetos](data/CompetitionTemplate/objects/README.md).
- [Protocolo del experimento final](docs/experiment/Protocolo_experimento_final_tesis.md).
- [Criterios y registro de limpieza](docs/Limpieza_repositorio.md).
