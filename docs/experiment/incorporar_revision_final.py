"""Publica una versión de datos aprobados a partir de una revisión trazable.

No consulta modelos, no crea campañas y no sobrescribe versiones existentes.
"""
import argparse
import hashlib
import json
import shutil
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path

from qwen_gpsr.domain.goal_schema import validate_goals

ROOT = Path(__file__).resolve().parents[2]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')


def write_rows(path, rows):
    path.write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in rows))


def validate_review(source, review_path):
    document = json.loads(review_path.read_text())
    if document.get('schema_version') != 'command-review-1':
        raise ValueError('Formato de revisión no admitido')
    if document.get('dataset_sha256') != digest(source):
        raise ValueError('La revisión no corresponde a la huella de las referencias')
    rows = read_rows(source)
    ids = {r['id'] for r in rows}
    reviews = document.get('reviews')
    if len(ids) != len(rows) or not isinstance(reviews, dict) or set(reviews) != ids:
        raise ValueError('Referencias/revisión incompletas o con IDs duplicados/desconocidos')
    if not document.get('reviewer', '').strip():
        raise ValueError('La revisión carece de responsable')
    for row in rows:
        review = reviews[row['id']]
        if review.get('case_id') != row['id'] or review.get('scenario_id') != row['scenario_id']:
            raise ValueError('Identificadores de revisión incompatibles: '+row['id'])
        if review.get('input_original') != row['input']:
            raise ValueError('Texto de entrada distinto: '+row['id'])
        if review.get('decision') != 'approved' or review.get('checks') != [True]*5:
            raise ValueError('Revisión sin aprobación completa: '+row['id'])
        if not review.get('reviewer', '').strip():
            raise ValueError('Falta responsable de ficha: '+row['id'])
        for field in ('notes', 'suggested_input', 'suggested_es', 'scenario_notes'):
            if review.get(field, '').strip():
                raise ValueError('Requiere integrar observaciones antes de publicar: '+row['id'])
        timestamp = datetime.fromisoformat(review['updated_at_utc'].replace('Z','+00:00'))
        if timestamp.tzinfo is None:
            raise ValueError('Fecha de revisión sin zona horaria')
        history = review.get('history', [])
        if not history or history[-1].get('action') not in {'decision','scenario_decision'}:
            raise ValueError('Falta decisión explícita al final del historial: '+row['id'])
        for event in history:
            if event.get('action') == 'reference_changed_requires_review':
                invalidated = datetime.fromisoformat(event['at_utc'].replace('Z','+00:00'))
                if timestamp < invalidated:
                    raise ValueError('Aprobación anterior a cambio de referencia: '+row['id'])
        if row.get('goals_ref') is not None and validate_goals(row['goals_ref']):
            raise ValueError('Objetivos canónicos inválidos: '+row['id'])
    for draft in document.get('scenario_drafts', {}).values():
        if draft.get('notes','').strip():
            raise ValueError('Existen observaciones de escenario pendientes de integrar')
    return rows, document


def publish(source, review_path, output):
    if output.exists():
        raise ValueError('La versión de salida ya existe; verificarla o elegir otra ruta')
    rows, document = validate_review(source, review_path)
    approved = []
    for row in rows:
        review = document['reviews'][row['id']]
        new = dict(row)
        new.update(version='final-data-1.0', example_only=False,
                   execution_authorized=False, reference_status='approved',
                   reviewer=review['reviewer'], reviewed_at_utc=review['updated_at_utc'],
                   alternatives_status='approved_as_documented', review_required=[])
        new['authorship'] = dict(row['authorship'], human_approved=True)
        new['draft_review_requirements'] = row['review_required']
        new['human_approval'] = dict(source_review_sha256=digest(review_path),
            source_reference_sha256=digest(source), decision='approved', checks=review['checks'],
            scope='case_wording_reference_context_and_criteria_not_campaign_freeze')
        new['review_history'] = [*row['review_history'],dict(
            action='human_reference_approval', reviewer=review['reviewer'],
            at_utc=review['updated_at_utc'], review_case_id=row['id'])]
        new['control_applicable'] = new['goals_ref'] is not None
        approved.append(new)
    # Approval preserves every English input, goal and substantive rubric verbatim.
    for before, after in zip(rows, approved):
        for field in ('input','input_es','goals_ref','required_subtasks','scenario_assumptions',
                      'constraints','dependencies','criterion','admissible_response_classes','coverage'):
            if before[field] != after[field]:
                raise ValueError('La aprobación alteró contenido científico: '+field)
    primary = [r for r in approved if r['block']=='principal']
    for sid in {r['scenario_id'] for r in primary}:
        trio = [r for r in primary if r['scenario_id']==sid]
        if len(trio)!=3 or len({json.dumps(r['goals_ref']) for r in trio})!=1:
            raise ValueError('Tríada inconsistente: '+sid)
    counts = Counter(r['block'] for r in approved)
    null_with_plan = [r['id'] for r in approved if r['goals_ref'] is None and 'plan' in r['admissible_response_classes']]
    summary = dict(version='final-data-1.0', human_reference_review_approved=True,
        campaign_frozen=False, execution_authorized=False, total_orders=len(approved),
        blocks=dict(counts), principal_scenarios=len({r['scenario_id'] for r in primary}),
        principal_goal_skeleton_groups=len({r['intent_id'] for r in primary}),
        reviewers=dict(Counter(r['reviewer'] for r in approved)),
        reference_controls_applicable=sum(r['control_applicable'] for r in approved),
        reference_controls_not_applicable=sum(not r['control_applicable'] for r in approved),
        evaluable_plan_without_canonical_reference=null_with_plan,
        multiple_admissible_response_classes=sum(len(r['admissible_response_classes'])>1 for r in approved),
        planned_main_first_attempts=len(approved)*5*3,
        pending=['Revisar evaluador: goals_ref=null no equivale siempre a tarea no aplicable.',
                 'Fijar contexto común visible para los modelos y registrar contrato efectivo.',
                 'Cerrar evidencia de generadores/cobertura y declarar límites de independencia.',
                 'Ensayo técnico con datos de desarrollo y servidores reales.',
                 'Congelar configuraciones, análisis, responsables, presupuesto y calendario.'])
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.approved-',dir=output.parent) as temporary:
        target=Path(temporary)/'package';target.mkdir()
        shutil.copyfile(review_path,target/'revision_humana_original.json')
        write_rows(target/'referencias.jsonl',approved)
        fields=('id','case_id','scenario_id','intent_id','family_id','block','formulation','input','version','example_only','execution_authorized')
        write_rows(target/'entradas.jsonl',[{f:r[f] for f in fields} for r in approved])
        write_rows(target/'indice_casos.jsonl',[{f:r[f] for f in ('id','scenario_id','intent_id','family_id','block','formulation')} for r in approved])
        write_rows(target/'controles_aplicables.jsonl',[dict(case_id=r['id'],control_applicable=r['control_applicable'],reason='approved_canonical_reference' if r['control_applicable'] else 'no_complete_canonical_reference') for r in approved])
        write_json(target/'resumen.json',summary)
        (target/'README.md').write_text('# Datos aprobados — 8 de noviembre de 2026\n\n'
            '300 fichas aprobadas por Sergio. Versión de datos final-data-1.0, separada del borrador y de las campañas.\n\n'
            'La revisión humana original se conserva íntegra. Entradas, traducciones, objetivos, contexto y criterios se mantienen; se añade la procedencia de aprobación.\n\n'
            'Esta aprobación no congela la configuración experimental ni autoriza iniciar consultas. `execution_authorized=false` es metadato documental: el ejecutor actual no lo comprueba como bloqueo. No usar estas entradas en campañas hasta cerrar la preparación.\n\n'
            '236 fichas disponen de objetivos para control; 64 no tienen referencia canónica completa. Esto decide aplicabilidad del control, no cumplimiento o aplicabilidad de la tarea. Hay 16 casos de límites que admiten plan sin referencia canónica completa. Revisar el evaluador antes de ejecutar.\n\n'
            'El bloque principal comprende 60 escenarios y 29 grupos de esqueleto; no son 60 intenciones independientes. Las coincidencias con entrenamiento y los estados de cobertura no verificados permanecen declarados. La aprobación humana no fabrica evidencia de admisión del generador original ni sustituye esa auditoría.\n\n'
            'Archivos: entradas.jsonl, referencias.jsonl, indice_casos.jsonl, controles_aplicables.jsonl, revision_humana_original.json, resumen.json y manifest.json. El manifiesto fija huellas de esta entrega de datos, no de una campaña.\n')
        manifest=dict(version='final-data-1.0',scope='approved_dataset_not_experiment_freeze',
            reference_review_approved=True,campaign_frozen=False,execution_authorized=False,
            sources={str(source.relative_to(ROOT)):digest(source),str(review_path.relative_to(ROOT)):digest(review_path),
                     str(Path(__file__).relative_to(ROOT)):digest(Path(__file__))},
            files={p.name:digest(p) for p in sorted(target.iterdir())})
        write_json(target/'manifest.json',manifest)
        target.rename(output)
    return summary


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--references',type=Path,default=ROOT/'data/final_draft_v01/referencias_borrador.jsonl')
    parser.add_argument('--review',type=Path,default=ROOT/'docs/experiment/revision_comandos_2026-11-08.json')
    parser.add_argument('--output',type=Path,default=ROOT/'data/final_v1_20261108')
    args=parser.parse_args()
    print(json.dumps(publish(args.references.resolve(),args.review.resolve(),args.output.resolve()),ensure_ascii=False,indent=2))


if __name__=='__main__': main()
