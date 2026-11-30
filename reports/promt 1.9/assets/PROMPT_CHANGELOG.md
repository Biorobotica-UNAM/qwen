# Historial del prompt experimental

Registro iniciado el 17 de octubre de 2026. Las entradas anteriores se reconstruyen
a partir del trabajo documentado y los artefactos disponibles; no se atribuyen
fechas ni huellas desconocidas. La evidencia exacta de cada ensayo es el prompt
congelado en su campaña, no este resumen.

## v1.9-trash-destinations — 11 de noviembre de 2026

- Prompt activo, basado en la copia verificable v1.8-catalog-context.
- Prueba interna separada del 11 de noviembre: 8 órdenes × 2 repeticiones;
  16 planes con contratos válidos y goals de colocación esperadas. Sin errores
  técnicos ni parada por saldo. Evidencia en
  `reports/prueba_interna_gpt_v19_20261111/`; no se integra a los resultados v1.8.
- A petición de Sergio, un destino explícito `trash bin` se representa como
  `place(X, at=trash bin)`, incluso con "in/into" en la instrucción inglesa.
  El destino genérico `trash` conserva `place(X, in=trash)`; no identifica un
  cubo concreto ni añade navegación a uno. La decisión depende del destino de
  cada cláusula, no de una coincidencia global de palabras en la oración.
- Se elimina la regla genérica de desecho que enviaba todo a `in=trash`; se
  añaden ejemplos contrastados. Se conservan adquisición, orden y expansión
  ejecutora de v1.8 byte por byte. No se añade una goal find para el cubo.
- Copia estable en `prompts/system_prompt_v1_9_trash_destinations.md` y huella
  en `prompt_history.json`. Las campañas congeladas y sus resultados no cambian.
- Referencia general consultada: [OpenAI Docs: prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering).

## v1.8-catalog-context — 10 de noviembre de 2026

- Se registran retrospectivamente la copia y huella realmente usadas en la
  comprobación breve y en la campaña vigente de 1,500 combinaciones GPT.
- Amplía ubicaciones, explicita convenciones generales del escenario y el
  alias de ubicación bedside/side table(s). Su copia congelada se conserva;
  la regla de desecho anterior explica parte del desajuste analizado.

## v1.7 — 8 de noviembre de 2026

- Corrige una omisión de instrumentación detectada después de la fase 3B final:
  las reglas CLIPS y el ejecutor Justina ya admitían `align table`, pero el enum
  del esquema y la expansión de búsqueda de objetos del prompt lo omitían.
- El esquema incorpora únicamente la acción ejecutora `align`. El prompt emite
  `align table` antes de buscar/analizar un objeto cuando la ubicación contiene
  `table` o `mesa`, como `table-support` en las reglas existentes. No añade un
  objetivo semántico ni modifica pesos, normalizador, adaptador o reglas.
- La modificación se declara posterior a observar resultados finales de 3B.
  Las inferencias y validaciones v1 se conservan; su reevaluación del contrato
  se publica separada y versionada. Las fases restantes requieren campaña v2.

## v1.6 — 17 de octubre de 2026

- Motivo: el piloto del 17 de octubre con v1.5 anunció `task completed` al inicio
  en diez casos; cuatro también lo duplicaron al final y seis omitieron el cierre
  final. «Habla sin focus» se podía confundir con la lista de anuncios iniciales.
- Cambio: `task completed` se añade explícitamente a `operations`, exactamente una
  vez, como último paso. Nunca se añade a `announcements`. Si falta desactivar
  focus, se hace antes del cierre. Las demás frases de estado conservan su posición.
- El validador también detecta cierres prematuros o duplicados; no repara la salida.
  Es un cambio del instrumento de evaluación, separado del cambio del prompt.
- Se incorporan `prompt_version`, historial y huellas al manifiesto de campañas
  nuevas cuando el prompt coincide con una versión registrada.
- Se mantienen modelo, esquema, entradas y política CLIPS del piloto previo para
  la nueva prueba. La eficacia del cambio se determina en los resultados, no aquí.

## v1.5 — versión conservada en pilotos del 9 y 17 de octubre

- Política general de focus: bloques contiguos de say/listen para el mismo
  interlocutor, incluso entre objetivos. Anuncios y otras acciones cierran el bloque.
- Conserva `waving person` y la distinción entre superficies de colocación.
- Defecto observado: cierre prematuro o duplicado; corregido en v1.6.

## v1.4 — revisión intermedia

- Ciclo continuo de focus para preguntar, escuchar y confirmar el nombre.

## v1.3 — revisión intermedia

- Dos ciclos separados: pregunta/escucha y confirmación, según la política
  discutida entonces. Sustituida por v1.4.

## v1.2 — revisión intermedia

- Focus antes de preguntar el nombre; evita una segunda activación tras escuchar.
- Hace explícitas `storage_rack → shelf`, `table → table` y
  `gesture='waving person'`, conservando `waving_1` para el ejecutor.

No se conservó aquí una copia independiente verificable de v1.2–v1.4. Estas
descripciones no sustituyen sus textos completos ni se usan para inventar hashes.

## v1.1 — versión conservada en el piloto del 8 de octubre

- Prompt de referencia del primer piloto, con objetivos y expansión del plan.
- Se observaron dos diferencias de superficie y una activación adicional de focus.

## Cómo rastrear un resultado

`resultados.jsonl` contiene `campaign_id`, `config_id` y la huella del manifiesto.
El manifiesto identifica modelo, parámetros y `prompt.path`/`prompt.sha256`.
Las campañas nuevas también incluyen la versión declarada y copias del historial
cuando existe una entrada con la misma huella. El historial no se envía al modelo.
Un prompt personalizado sin coincidencia conserva su copia y hash, pero no recibe
una asociación de historial inventada. Los resultados históricos no se modifican.
