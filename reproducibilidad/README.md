# Material reproducible de entrega de tesis

Versión de entrega: 29 de noviembre de 2026, cierre limpio del repositorio. Fuente experimental: selección final cerrada el 26 de noviembre, con el prompt personalizado v1.9. Esta guía corresponde al repositorio Qwen–CLIPS; la revisión editorial de la tesis se realiza por separado.

## Qué contiene y qué permite comprobar

- Las 300 órdenes y referencias, índice de escenarios y contexto de evaluación.
- Los 3 000 primeros intentos Qwen y las 1 500 inferencias originales GPT v1.9, junto con sus evaluaciones. Los 236 controles auxiliares permanecen separados.
- Prompt, esquema, reglas y adaptador simbólico, configuraciones y metadatos de campañas.
- Los dictámenes finales y su cierre asistido, sin sustituir ni atribuir una revisión humana nueva.
- CSV, JSON, figuras y reporte HTML/Markdown; código, corpus supervisado y pruebas.
- Configuración y tokenizer de los adaptadores, estados JSON de entrenamiento y logs necesarios para consultar la selección de checkpoints. Los pesos se obtienen mediante los enlaces del [README principal](../README.md#descarga-de-adaptadores-3b-y-7b).
- Un [inventario SHA-256](manifest_entrega.json), las [huellas de pesos y enlaces](modelos.json) y el [entorno observado](entorno_observado.json).

La selección conserva solo GPT con prompt técnico `1.9-trash-destinations`. Algunos archivos anteriores se incluyen como dependencias de trazabilidad; no se suman sus inferencias a los resultados finales. Los diarios extensos de adquisición, bloqueos de procesos, pesos, optimizadores, entornos virtuales y credenciales no forman parte del paquete.

## 1. Verificación sin instalar dependencias

Desde la raíz extraída `qwen-clips-tesis/`, con Python 3.10 o superior:

```bash
python3 reproducibilidad/material.py verificar
```

Solo utiliza la biblioteca estándar. Verifica tamaños y SHA-256, 1 500 combinaciones orden–repetición por sistema, primer intento, vínculo de cada evaluación con su inferencia y correspondencia de objetivos, planes y mensajes GPT con el texto original guardado del proveedor. No inicia servidores, descarga modelos ni realiza llamadas a la API.

En las 1 500 respuestas GPT constan `gpt-5.6-terra` como modelo solicitado e informado. La variable usada fue `export OPENAI_MODEL='gpt-5.6-terra'`. Ese registro no permite identificar por sí solo un snapshot inmutable del proveedor.

## 2. Recalcular las métricas sin GPU ni API

```bash
python3 -m venv .venv-analisis
source .venv-analisis/bin/activate
python3 -m pip install -r reproducibilidad/requirements-analisis.txt
python3 reproducibilidad/material.py reproducir --salida reproducibilidad/salidas/analisis_01
```

La carpeta de salida debe ser nueva. El programa:

1. Verifica las fuentes contra el inventario.
2. Vuelve a aplicar los dictámenes finales a las inferencias originales mediante el consolidador conservado.
3. Recalcula cumplimiento y desenlaces por bloque, intervalos bootstrap emparejados con 10 000 remuestreos y semilla 20261109, robustez por formulación, consistencia, latencia y tokens.
4. Compara cumplimiento, intervalos, latencia, consistencia y tokens con los resultados finales conservados.
5. Escribe CSV, resumen JSON, comprobación y gráfica de cumplimiento PDF/SVG en la salida nueva. Verifica de nuevo que las fuentes no cambiaron.

Los valores esperados son 845/900, 900/900 y 888/900 en principal; 150/200, 140/200 y 198/200 en composición; 5/160, 5/160 y 2/160 en límites, para 3B, 7B y GPT respectivamente. La robustez GPT comprende 289/300 tripletas completas y 55/60 escenarios sostenidos.

El programa reconstruye esos resultados a partir de registros y dictámenes congelados. No realiza una nueva evaluación semántica ni reconstruye físicamente las tareas. El diagnóstico detallado de objetivos y las figuras originales se entregan como productos conservados, identificados por sus huellas; la gráfica regenerada puede diferir de ellos en estilo. Los scripts históricos escriben en sus propias carpetas y algunos requieren pesos o infraestructura adicional: no son el comando recomendado para verificar la entrega sin modelos.

El [reporte HTML](../reports/reporte_tesis_20261112/Reporte_tesis.html) se abre directamente en un navegador. El [explorador](../reports/analisis_final_20261109/Resultados_experimento_final.html) conserva el detalle por ejecución. No necesitan servir la API.

## 3. Usar los adaptadores en nuevas inferencias

Descargar el archivo de la variante desde los enlaces del [README principal](../README.md#descarga-de-adaptadores-3b-y-7b). Extraer si está comprimido y colocar sus pesos en:

```text
models/nl2cd_qwen3b/adapter_model.safetensors
models/nl2cd_qwen7b/adapter_model.safetensors
```

La entrega incluye configuración y tokenizer; comprobar los pesos descargados:

```bash
python3 reproducibilidad/material.py verificar --modelos
```

La comprobación compara el SHA-256 de cada archivo con el adaptador local seleccionado, previamente contrastado con su mejor checkpoint: paso 7 000 para 3B y 5 000 para 7B. No se verificó el contenido remoto descargándolo durante esta preparación.

Instalar el entorno de inferencia según el [README principal](../README.md#comandos-principales), que utiliza `requirements-server.txt` y el instalador del servidor. Después, servir una variante a la vez:

```bash
python3 server.py --adapter-path models/nl2cd_qwen3b --host 127.0.0.1 --port 8008
# O, en una ejecución distinta:
python3 server.py --adapter-path models/nl2cd_qwen7b --host 127.0.0.1 --port 8008
```

El modelo base se obtiene de Hugging Face: `Qwen/Qwen2.5-3B` o `Qwen/Qwen2.5-7B`. Las revisiones observadas en las campañas están en sus metadatos; `revision` es nulo en los adaptadores. Por ello, los archivos disponibles no acreditan que esa revisión se fijara explícitamente durante cada entrenamiento. El [entorno observado](entorno_observado.json) es un inventario de preparación, no un registro retrospectivo de todos los entornos históricos.

Las [instrucciones experimentales](../experiments/README.md) explican cómo crear una campaña nueva y congelar sus recursos. Para GPT se requieren credenciales propias y una configuración de modelo accesible; nuevas consultas tienen costo y no están incluidas en la reproducción sin API. El historial del servicio puede impedir reproducir exactamente las salidas originales aunque el nombre del modelo coincida. La integración física con ROS y Justina utiliza un workspace externo y no forma parte de esta comprobación computacional.

## 4. Archivo transportable de entrega

El inventario incluye fuentes locales que Git ignora, en particular campañas bajo `reports/experiments/` y metadatos pequeños bajo `models/`. Descargar solo el repositorio Git puede ser insuficiente. Desde la copia local completa:

```bash
python3 reproducibilidad/material.py empaquetar --salida reproducibilidad/entrega/qwen-clips-tesis-v19.tar.gz
```

Se obtiene un `.tar.gz` y su `.sha256`; no se incluyen los pesos grandes. Para comprobar y extraer en otro directorio:

```bash
sha256sum -c qwen-clips-tesis-v19.tar.gz.sha256
mkdir entrega-revisada
tar -xzf qwen-clips-tesis-v19.tar.gz -C entrega-revisada
cd entrega-revisada/qwen-clips-tesis
python3 reproducibilidad/material.py verificar
```

El archivo incluye el contenido actual de trabajo inventariado, también archivos necesarios aún sin commit. Su identidad se establece mediante SHA-256; no se presenta como una revisión Git publicada.

Para preparar deliberadamente otra versión después de modificar documentación o fuentes, ejecutar `python3 reproducibilidad/material.py inventariar` y volver a verificar. Este comando crea un inventario nuevo; no certifica igualdad con la versión anterior ni debe utilizarse para ocultar una discrepancia de archivos recibidos. Los usuarios de la entrega solo necesitan `verificar`, `reproducir` y, opcionalmente, `--modelos`.

## 5. Alcance del cierre limpio

Los pilotos, artículos preliminares, ensayos y diarios extensos de adquisición están en el [archivo de limpieza](../docs/Limpieza_repositorio.md). La entrega conserva las fuentes originales, las auditorías y el código que reproducen el experimento final. Los programas de comparación GPT anteriores y sus pruebas exclusivas se retiraron del árbol activo; las pruebas de mensajes, objetivos y referencias de basura utilizan v1.9. Las pruebas de generación, contratos, servidor e integración se conservan porque protegen el sistema GPSR del experimento.

La nueva identidad del inventario declara esta limpieza. No representa inferencias o dictámenes nuevos. Los resultados y las fuentes científicas se contrastan contra las huellas de la versión anterior antes de publicar el paquete limpio.
