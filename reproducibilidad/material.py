"""Verifica, reproduce y empaqueta la entrega sin inferencia ni red."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'reproducibilidad'
ANALYSIS = 'reports/analisis_final_20261109'
CAMPAIGN = 'reports/promt 1.9'
REVIEW = 'reports/revision_semantica_gpt_v19_20261126'
MODELS = ['qwen3b_clips', 'qwen7b_clips', 'gpt_direct']


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def read_lines(path):
    with Path(path).open(encoding='utf-8') as handle:
        return [json.loads(line) for line in handle if line.strip()]


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source(rel):
    path = ROOT / rel
    require(path.resolve().is_relative_to(ROOT.resolve()), 'Ruta fuera del material.')
    return path


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def write_csv(path, rows):
    with Path(path).open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def candidates():
    """Lista explícita: incluye fuentes locales ignoradas por Git; excluye pesos."""
    names = set()
    for folder in ['qwen_gpsr', 'experiments', 'chatgpt_planner', 'tests',
                   'data/CompetitionTemplate', 'data/final_v1_20261108', 'data/development',
                   'data/benchmarks', 'docs', 'reproducibilidad',
                   'reports/figures', 'reports/training', 'reports/evaluation',
                   'reports/auditoria_cobertura_20261018',
                   ANALYSIS, 'reports/reporte_tesis_20261112', REVIEW,
                   'reports/revision_semantica_20261111', 'reports/concentrado_final',
                   'reports/descargas']:
        for p in source(folder).rglob('*'):
            if not p.is_file() or p.is_symlink():
                continue
            rel = p.relative_to(ROOT)
            if any(part.startswith('.') or part in {'__pycache__', 'salidas', 'entrega'} for part in rel.parts):
                continue
            if p.suffix in {'.pyc', '.bin', '.safetensors', '.pth', '.pt', '.pem', '.key'}:
                continue
            if rel.as_posix() == 'reproducibilidad/manifest_entrega.json':
                continue
            names.add(rel.as_posix())
    names.update(['README.md', '.gitignore', 'requirements-server.txt', 'install_server.sh',
                  'server.py', 'Requisitos_programa_experimental.md',
                  'data/datasets/dataset_gpsr.jsonl', 'reports/README.md',
                  'reports/preparar_descarga_html.py',
                  'reports/preparacion_final/cierre_configuracion_20261108/configuracion_congelada.json'])
    # Dependencias de los manifiestos históricos y del reporte: no se confunden
    # con inferencias seleccionadas; permiten comprobar su procedencia.
    manifests = [(f'{ANALYSIS}/manifest_analisis.json', 'source_hashes'),
                 ('reports/reporte_tesis_20261112/manifest_reporte.json', 'sources')]
    for rel, key in manifests:
        names.update(p for p in read_json(source(rel))[key] if not p.endswith('.safetensors'))
    for folder in [CAMPAIGN, 'reports/experiments/final_tesis_v1_20261108',
                   'reports/experiments/final_tesis_v2_20261108',
                   'reports/experiments/final_control_v1_20261108',
                   'reports/experimento_final_v2_20261108/reevaluacion_3b',
                   'reports/experimento_final_v2_20261108/reevaluacion_control']:
        for p in source(folder).rglob('*'):
            if p.is_file() and not p.is_symlink() and p.name not in {'journal.jsonl', '.lock'} and '__pycache__' not in p.parts:
                names.add(p.relative_to(ROOT).as_posix())
    # Configuración/tokenizer y estados de entrenamiento pequeños sí se entregan.
    for variant in ['3b', '7b']:
        model = source(f'models/nl2cd_qwen{variant}')
        for p in model.iterdir():
            if p.is_file() and p.suffix in {'.json', '.txt', '.jinja', '.md'}:
                names.add(p.relative_to(ROOT).as_posix())
    for rel in names:
        require(source(rel).is_file(), f'Falta la fuente requerida: {rel}')
        require(not rel.endswith(('.safetensors', '.bin', '.pem', '.key')), f'Archivo excluido: {rel}')
    return sorted(names)


def inventory():
    names = candidates()
    data = dict(version='entrega-tesis-gpt-v19-20261129-cierre-limpio',
                gpt_prompt='1.9-trash-destinations', selected_attempts=4500,
                policy='Inferencias y dictámenes conservados; pesos externos; sin nuevas consultas.',
                files={p: dict(bytes=source(p).stat().st_size, sha256=digest(source(p))) for p in names})
    write_json(HERE / 'manifest_entrega.json', data)
    return dict(files=len(names), bytes=sum(x['bytes'] for x in data['files'].values()))


def load_records():
    cases = {x['id']: x for x in read_lines(source('data/final_v1_20261108/indice_casos.jsonl'))}
    index = read_json(source('reports/experimento_final_v2_20261108/indice_fuentes_finales.json'))
    records = []
    for model in MODELS:
        if model == 'gpt_direct':
            raw = read_lines(source(f'{CAMPAIGN}/resultados.jsonl'))
            evaluations = read_lines(source(f'{CAMPAIGN}/evaluaciones.jsonl'))
        else:
            cfg = next(x for x in index['sources'] if x['condition'] == model)
            raw = [x for x in read_lines(source(cfg['results_path'])) if x['condition_label'] == model]
            evaluations = [x for x in read_lines(source(cfg['evaluation_path']))
                           if x['evaluator_version'] == cfg['evaluator_version']]
        ev = {x['run_id']: x for x in evaluations}
        require(len(raw) == 1500, f'Número de inferencias incorrecto: {model}')
        require({(x['case_id'], x['repetition']) for x in raw} ==
                {(case, rep) for case in cases for rep in range(1, 6)}, f'Cobertura incorrecta: {model}')
        for r in raw:
            require(r['attempt'] == 1 and not r.get('manual_retry'), 'La selección contiene un reintento.')
            e = ev[r['run_id']]
            frozen_digest = hashlib.sha256(json.dumps(r, sort_keys=True, ensure_ascii=False,
                                                     separators=(',', ':')).encode()).hexdigest()
            require(e['result_sha256'] == frozen_digest, 'Evaluación no vinculada a la inferencia original.')
            if model == 'gpt_direct':
                provider = json.loads(r['raw_output'])
                require(r['execution_status'] == 'completed', 'Incidencia GPT inesperada.')
                require((r['goals_pred'], r['plan'], r['message']) ==
                        (provider['goals'], provider['plan'], provider['message']), 'Salida GPT editada.')
            c = cases[r['case_id']]
            records.append(dict(run_id=r['run_id'], model=model, case_id=r['case_id'],
                                repetition=r['repetition'], block=c['block'], scenario_id=c['scenario_id'],
                                intent_id=c['intent_id'], family=c['family_id'], formulation=c['formulation'],
                                status=r['execution_status'], kind=r['response_kind'],
                                goals=r['goals_pred'], plan=r['plan'], message=r['message'], error=r['error'],
                                task_evaluable=e['task_evaluable'],
                                response_admissible=e['response_kind_admissible'], raw=r))
    require(len({x['run_id'] for x in records}) == 4500, 'Identificadores duplicados.')
    return records


def verify(models=False):
    manifest = read_json(HERE / 'manifest_entrega.json')
    for rel, info in manifest['files'].items():
        require(source(rel).is_file(), f'Falta: {rel}')
        require(source(rel).stat().st_size == info['bytes'] and digest(source(rel)) == info['sha256'],
                f'Archivo distinto del inventario: {rel}')
    rows = load_records()
    gpt = [x['raw']['gpt'] for x in rows if x['model'] == 'gpt_direct']
    identities = Counter((x['requested_model'], x['returned_model']) for x in gpt)
    model_status = 'pesos externos no requeridos para verificar resultados'
    if models:
        for item in read_json(HERE / 'modelos.json')['models']:
            p = source(item['weights_path'])
            require(p.is_file(), f'Descarga pendiente: {item["weights_path"]}')
            require(digest(p) == item['weights_sha256'], f'Pesos distintos: {item["weights_path"]}')
        model_status = 'pesos locales 3B y 7B verificados'
    return dict(status='passed', files_verified=len(manifest['files']), original_attempts=len(rows),
                gpt_original_outputs=1500,
                gpt_models=[dict(requested=a, returned=b, responses=n) for (a, b), n in identities.items()],
                models=model_status)


def reproduce(output):
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    output = Path(output).resolve()
    protected = [ROOT / 'reports', ROOT / 'data', ROOT / 'models', HERE]
    require(not any(output == p or output.is_relative_to(p) for p in protected if p != HERE) and
            output != ROOT and (not output.is_relative_to(HERE) or output.is_relative_to(HERE / 'salidas')),
            'Usa una carpeta de salida nueva fuera de las fuentes, por ejemplo reproducibilidad/salidas/nueva.')
    require(not output.exists(), 'La salida ya existe; elige un directorio nuevo.')
    verification = verify()
    rows = load_records()
    spec = importlib.util.spec_from_file_location('semantic_frozen', source(f'{ANALYSIS}/analisis_semantico_consolidado.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    semantic = module.analyze(rows, source(f'{REVIEW}/dictamenes_vigentes.csv'))
    frozen = read_json(source(f'{ANALYSIS}/analisis_semantico_consolidado.json'))
    require(semantic['totals'] == frozen['totals'] and semantic['summary'] == frozen['summary'],
            'El recálculo semántico difiere del cierre conservado.')
    intervals = module.paired_resolution_intervals(semantic, rows)
    with source(f'{ANALYSIS}/diferencias_semanticas_emparejadas.csv').open(encoding='utf-8-sig') as handle:
        expected_intervals = list(csv.DictReader(handle))
    require(len(intervals) == len(expected_intervals), 'Número de intervalos distinto.')
    for a, b in zip(intervals, expected_intervals):
        for key in ['block', 'cluster', 'model_a', 'model_b']:
            require(a[key] == b[key], 'Orden de contrastes diferente.')
        for key in ['difference_pp', 'ci95_low_pp', 'ci95_high_pp']:
            require(np.isclose(a[key], float(b[key])), f'Intervalo distinto: {key}')
    outcome = {x['run_id']: x for x in semantic['records']}
    latency, consistency, robust = [], [], []
    signature = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)
    metrics = read_json(source(f'{ANALYSIS}/metricas.json'))
    for model in MODELS:
        group = [x for x in rows if x['model'] == model]
        for block in ['all', 'principal', 'composition', 'limits', 'ambiguity']:
            for selection in ['completed', 'completed_plan']:
                subset = [x for x in group if x['status'] == 'completed' and
                          (block == 'all' or x['block'] == block) and
                          (selection == 'completed' or x['kind'] == 'plan')]
                values = [x['raw']['timing']['total_ms'] / 1000 for x in subset]
                if not values:
                    continue
                item = dict(model=model, block=block, selection=selection, n=len(values),
                            median=float(np.median(values)), p95=float(np.quantile(values, .95)))
                ref = next(x for x in metrics['latency'] if x['model'] == model and x['block'] == block
                           and x['selection'] == selection and x['stage'] == 'total_ms')
                require(item['n'] == ref['n'] and np.isclose(item['median'], ref['median']) and
                        np.isclose(item['p95'], ref['p95']), 'Latencia distinta de la fuente.')
                latency.append(item)
        by_case = defaultdict(list)
        for x in group:
            by_case[x['case_id']].append(x)
        total = dict(model=model, orders=len(by_case), response_variation=0,
                     five_plans=0, literal_variation=0, operational_variation=0)
        for members in by_case.values():
            kinds = {x['kind'] if x['status'] == 'completed' else 'error' for x in members}
            total['response_variation'] += len(kinds) > 1
            plans = [x['plan'] for x in members if x['kind'] == 'plan']
            if len(plans) == 5:
                projection = lambda p: [{k: v for k, v in step.items() if k != 'step'} for step in p
                                       if not (step.get('action') == 'say' and step.get('params') and
                                               str(step['params'][0]).startswith(('I will ', 'I have ')))]
                total['five_plans'] += 1
                total['literal_variation'] += len({signature(p) for p in plans}) > 1
                total['operational_variation'] += len({signature(projection(p)) for p in plans}) > 1
        refs = [x for x in metrics['consistency'] if x['model'] == model]
        require(total['response_variation'] == sum(x['response_variants'] > 1 for x in refs) and
                total['five_plans'] == sum(x['all_five_are_plans'] for x in refs) and
                total['literal_variation'] == sum(x['varying_plan_among_five_plans'] for x in refs) and
                total['operational_variation'] == sum(x['varying_operational_among_five_plans'] for x in refs),
                'Consistencia distinta de la fuente.')
        consistency.append(total)
        main = [x for x in group if x['block'] == 'principal']
        triplets, scenarios, orders = defaultdict(list), defaultdict(list), defaultdict(list)
        item = dict(model=model)
        for form in ['canonical', 'lexical', 'syntactic']:
            item[form] = sum(outcome[x['run_id']]['task_outcome'] == 'plan_cumple'
                             for x in main if x['formulation'] == form)
        for x in main:
            ok = outcome[x['run_id']]['task_outcome'] == 'plan_cumple'
            triplets[x['scenario_id'], x['repetition']].append(ok)
            scenarios[x['scenario_id']].append(ok)
            orders[x['case_id']].append(ok)
        item.update(complete_triplets=sum(all(v) for v in triplets.values()),
                    sustained_scenarios=sum(all(v) for v in scenarios.values()),
                    sustained_orders=sum(all(v) for v in orders.values()))
        robust.append(item)
    tokens = {key: sum(x['raw']['gpt']['usage'][key] for x in rows if x['model'] == 'gpt_direct')
              for key in ['input_tokens', 'output_tokens', 'cached_input_tokens']}
    with source(f'{ANALYSIS}/gpt_perfil_por_respuesta.csv').open(encoding='utf-8-sig') as handle:
        usage = list(csv.DictReader(handle))
    for key, value in tokens.items():
        require(value == sum(int(x[key.replace('_tokens', '_tokens_known')]) for x in usage),
                f'Uso de tokens distinto: {key}')
    output.mkdir(parents=True)
    write_json(output / 'verificacion.json', verification)
    write_json(output / 'resumen.json', dict(totals=semantic['totals'], tokens=tokens, consistency=consistency,
                                           robustness=robust, review_source=f'{REVIEW}/dictamenes_vigentes.csv'))
    write_csv(output / 'cumplimiento.csv', semantic['summary'])
    write_csv(output / 'intervalos.csv', intervals)
    write_csv(output / 'latencias.csv', latency)
    write_csv(output / 'robustez.csv', robust)
    write_csv(output / 'consistencia.csv', consistency)
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42, 'svg.fonttype': 'none'})
    fig, ax = plt.subplots(figsize=(9, 4.5))
    blocks = ['principal', 'composition', 'limits']
    for i, (model, label) in enumerate(zip(MODELS, ['Qwen 3B–CLIPS', 'Qwen 7B–CLIPS', 'GPT'])):
        values = [100 * next(x['task_resolution_rate'] for x in semantic['summary']
                             if x['model'] == model and x['block'] == b) for b in blocks]
        ax.bar(np.arange(3) + (i - 1) * .24, values, .24, label=label)
    ax.set_xticks(np.arange(3), ['Principal', 'Composición', 'Límites'])
    ax.set(ylabel='Cumplimiento simbólico completo (%)', ylim=(0, 110))
    ax.legend(); fig.tight_layout()
    for ext in ['pdf', 'svg']:
        fig.savefig(output / f'cumplimiento.{ext}')
    plt.close(fig)
    require(verify()['status'] == 'passed', 'Las fuentes cambiaron durante el recálculo.')
    return dict(status='passed', output=str(output), semantic_totals_match=True,
                paired_intervals_match=True, latency_match=True, consistency_match=True, tokens_match=True)


def bundle(output):
    verify()
    output = Path(output).resolve()
    require(not output.exists(), 'El archivo de entrega ya existe.')
    output.parent.mkdir(parents=True, exist_ok=True)
    manifest = read_json(HERE / 'manifest_entrega.json')
    with tarfile.open(output, 'w:gz') as archive:
        for rel in sorted([*manifest['files'], 'reproducibilidad/manifest_entrega.json']):
            archive.add(source(rel), arcname='qwen-clips-tesis/' + rel, recursive=False)
    checksum = output.with_name(output.name + '.sha256')
    checksum.write_text(f'{digest(output)}  {output.name}\n', encoding='utf-8')
    return dict(status='passed', archive=str(output), sha256=digest(output),
                files=len(manifest['files']) + 1, weights_included=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['inventariar', 'verificar', 'reproducir', 'empaquetar'])
    parser.add_argument('--modelos', action='store_true', help='Comprueba también los pesos descargados.')
    parser.add_argument('--salida', type=Path, help='Directorio nuevo de análisis o archivo .tar.gz nuevo.')
    args = parser.parse_args()
    try:
        if args.action == 'inventariar':
            result = inventory()
        elif args.action == 'verificar':
            result = verify(args.modelos)
        else:
            require(args.salida is not None, 'Se requiere --salida.')
            result = reproduce(args.salida) if args.action == 'reproducir' else bundle(args.salida)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError) as error:
        print(f'No se completó: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
