# Cierre y limpieza del repositorio

<a id="cierre-final-20261129"></a>

## Cierre del repositorio — 29 de noviembre de 2026

El material activo corresponde a la campaña final con GPT personalizado v1.9, Qwen 3B–CLIPS, Qwen 7B–CLIPS y los 236 controles auxiliares. La consulta principal es el [concentrado final](../reports/concentrado_final/index.html); la reproducción sin modelos está en [reproducibilidad](../reproducibilidad/README.md).

Se archivaron artículos preliminares, pilotos de octubre, ensayos de preparación, comprobaciones internas ya concluidas, salidas GPT anteriores que no son dependencias del cierre, y diarios extensos de adquisición. Se retiraron del análisis activo los programas y pruebas exclusivos de GPT v1.8 y las herramientas de revisión histórica que operaban sobre identificadores anteriores. Las pruebas de objetivos, mensajes y destino de basura se actualizaron para utilizar las salidas originales de v1.9.

Se conservaron los datos finales, los dictámenes y sus auditorías, el corpus y entrenamiento, las reglas y contratos, los instrumentos de evaluación, las pruebas del sistema y las fuentes históricas que el análisis final necesita. Algunas campañas contienen registros antiguos junto a los Qwen originales: se preservan sus archivos íntegros para mantener sus huellas, sin sumar esos GPT al resultado final. El archivo de resultados v1.8 editado se conserva únicamente para trazar la transferencia de dictámenes. El acta congelada mantiene su enlace a la configuración original.

El retiro se hizo después de comprimir y verificar cada archivo por SHA-256. El [plan](../archives/limpieza_final_20261129/plan.json), [inventario](../archives/limpieza_final_20261129/inventario.json) y [archivo recuperable](../archives/limpieza_final_20261129/material_retirado_y_versiones_previas.tar.gz) conservan rutas, tamaños, huellas y versiones previas de los documentos ajustados. Los diarios se archivan porque la reproducción final usa inferencias y evaluaciones guardadas; para inspeccionar el diario completo o repetir herramientas históricas debe restaurarse primero.

Para recuperar material sin sobrescribir los archivos actuales, desde la raíz:

```bash
mkdir -p /tmp/qwen-historico
# Sustituir la ruta final por el archivo o prefijo requerido del inventario.
tar -xzf archives/limpieza_final_20261129/material_retirado_y_versiones_previas.tar.gz \
  -C /tmp/qwen-historico --keep-old-files --wildcards 'reports/comparativo_escenario_20261024/*'
```

El respaldo de limpieza es local y no forma parte del paquete final. El paquete anterior se conserva como versión previa; la entrega limpia se identifica con su nuevo inventario y sus propias huellas. No se cambian inferencias, dictámenes, referencias aprobadas ni pesos al limpiar.

## Registros anteriores

# Limpieza y revisión documental — 4 de noviembre de 2026

Registro histórico. La organización vigente al 8 de noviembre y su verificación
se describen en el [informe consolidado de preparación](Limpieza_repositorio.md#cierre-final-20261129).

## Alcance

Se revisaron README principal, documentación del planificador, programas de
campaña, guía, cuaderno de desarrollo, protocolo final, informe consolidado y
suite automatizada. El repositorio ya contenía cambios locales; se conservaron.
No se alteraron campañas, respuestas, referencias, pesos ni informes históricos.

## Material retirado

Se retiró `legacy/`: `generator.py`, `egpsr_commands.py`, `gpsr_commands_v1.py`,
`llm.py` y su README. Su documentación los identificaba como prototipos ajenos al
flujo vigente; la búsqueda de referencias en Python y Markdown no encontró
consumidores activos fuera de esa carpeta. El generador soportado sigue siendo
`qwen_gpsr.generation.generate_dataset`. Se actualizaron los enlaces del README.

Respaldo local recuperable: `/tmp/qwen_limpieza_20261104_legacy.tar.gz`.
Los archivos también estaban versionados en Git. El respaldo temporal no es un
artefacto de reproducción ni debe asumirse permanente.

Se eliminaron cachés Python y pytest del código activo. Se regeneran al ejecutar
Python; los patrones de exclusión ya estaban en `.gitignore`.

## Pruebas que se conservan

No se identificaron pruebas automatizadas sin relación con el producto final.
El tamaño o el uso de respuestas simuladas no hacen prescindible una prueba:
los servidores simulados permiten comprobar fallos sin cargar pesos ni usar API.

| Archivos en `tests/` | Aporte al experimento |
|---|---|
| `test_dataset_quality.py`, `test_evaluate_model.py` | Contrato del corpus, cobertura, métricas y artefactos de evaluación |
| `test_experiments.py` | Campañas, control real CLIPS, aislamiento, límites, reanudación, huellas, recursos y denominadores |
| `test_server_metadata.py`, `test_runtime_paths.py`, `test_model_variant.py` | Identidad de configuración, rutas independientes del directorio y selección correcta 3B/7B |
| `test_planner_test_node.py`, `test_planning_protocol.py`, `test_completion_contract.py` | Esquema, interacción, destinos y cierre del plan |
| `test_clips_cleanup.py` | Reutilización de CLIPS y liberación de recursos en campañas largas |
| `test_gpt_request_pacing.py` | Pausas fuera de latencia y parada ante límites del proveedor |

Se conservan los pilotos preliminares y diagnósticos históricos en `reports/`:
explican correcciones y decisiones del piloto. Sus fuentes, copias anteriores y
huellas son evidencia de reproducción; no son entradas de producción. No se
eliminaron reportes previos por diferir del último dictamen.

## Documentación vigente

- `README.md`: entrada, arquitectura Qwen–CLIPS frente a GPT directo y estado experimental.
- `experiments/README.md`: comandos y comportamiento del instrumento actual.
- `docs/experiment/Guia_del_experimento.md`: estado vigente y antecedentes identificados como históricos.
- `docs/experiment/Cuaderno_desarrollo_60.md`: preparación y auditoría del conjunto de desarrollo.
- `reports/comparativo_escenario_20261024/INFORME.md`: consolidación del piloto de 900 primeros intentos.
- `docs/experiment/Protocolo_experimento_final_tesis.md`: propuesta independiente de 300 órdenes, cinco repeticiones y tres condiciones; pendiente de aprobación y congelación.

El soporte local de `at` se comprobó en `experiments/vendor/goal_adapter.py`;
no se certifica con ello la versión del workspace ROS externo. Las versiones
actuales de prompt y reglas no sustituyen las copias históricas de las campañas.

## Verificación realizada

- `python3 -m unittest discover -s tests -v`: 78 pruebas, resultado `OK`, con permiso para abrir sockets locales. La primera ejecución restringida produjo errores `PermissionError` en los servidores simulados.
- Enlaces Markdown locales de los siete documentos revisados: ninguno apunta a un archivo ausente.
- `git diff --check`: sin errores de espacios.
- La suite aún imprime avisos nativos CLIPS `ENVRNMNT8` al finalizar; pasar las pruebas no demuestra ausencia de crecimiento de memoria. No se modificó el motor durante esta limpieza.

No se ejecutaron inferencias reales ni campañas nuevas. No se certificaron las
capacidades físicas de Justina ni la disponibilidad de modelos o proveedores.

## Estabilización posterior de reportes

Con autorización posterior del usuario se archivaron 16 carpetas de reportes
superados y etapas editoriales, después de verificar sus 1,076 archivos mediante
SHA-256. La evidencia científica y los antecedentes requeridos por el consolidado
permanecen activos. El [índice de reportes](../reports/README.md) identifica las
fuentes vigentes y la restauración del archivo histórico. El
[estado estable](Estado_estable_20261104.md) registra los pendientes para retomar
el experimento final; esta limpieza no ejecuta ni congela esa evaluación.
