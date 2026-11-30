"""Auditoría offline de rechazos de Qwen 3B: principal y composición.

Conserva el estado técnico original; no repara ni somete goals a CLIPS.
"""
import json
from qwen_gpsr.domain.goal_schema import validate_goals

LABELS = {
    'unsupported_goal': 'Goal fuera del catálogo: walk',
    'unsupported_slots': 'Argumento no admitido: into=',
    'missing_kind': 'Falta kind en count',
}

GENERAL_LABELS = {
    'invalid_goal_syntax': 'Sintaxis interna de goal inválida',
    'unsupported_goal': 'Goal fuera del catálogo',
    'unsupported_argument': 'Argumento interno no admitido',
    'missing_required_attribute': 'Atributo obligatorio ausente',
    'sequence_incoherence': 'Incoherencia entre goals',
}
# Orden de prioridad para una categoría principal excluyente, no causalidad única.
CODE_CATEGORY = {
    'invalid_syntax': 'invalid_goal_syntax', 'invalid_goal': 'invalid_goal_syntax',
    'empty_goals': 'invalid_goal_syntax',
    'unsupported_goal': 'unsupported_goal',
    'unsupported_slots': 'unsupported_argument', 'unexpected_arguments': 'unsupported_argument',
    'missing_kind': 'missing_required_attribute', 'missing_target': 'missing_required_attribute',
    'missing_destination': 'missing_required_attribute',
    'kind_action_conflict': 'sequence_incoherence', 'kind_conflict': 'sequence_incoherence',
    'invalid_kind': 'sequence_incoherence', 'person_object_qualifier': 'sequence_incoherence',
    'object_person_qualifier': 'sequence_incoherence', 'object_not_taken': 'sequence_incoherence',
    'redundant_navigation': 'sequence_incoherence', 'redundant_destination': 'sequence_incoherence',
}
TAXONOMY_VERSION = 'qwen-goal-failures-2.0-20261110'


def classify_issues(issues):
    codes = {issue.code for issue in issues}
    assert codes and not codes - CODE_CATEGORY.keys(), f'Códigos no clasificados: {codes - CODE_CATEGORY.keys()}'
    observed = {CODE_CATEGORY[code] for code in codes}
    categories = [category for category in GENERAL_LABELS if category in observed]
    return categories[0], categories


def audit_qwen_failure(row):
    if row['condition_label'] not in {'qwen3b_clips','qwen7b_clips'} or row['execution_status']=='completed':
        return None
    body = json.loads(row['raw_output'])
    parsed = extract_like_runtime(body.get('raw',''))
    assert isinstance(parsed,dict) and isinstance(parsed.get('goals'),list), row['run_id']
    issues = validate_goals(parsed['goals'])
    primary, categories = classify_issues(issues)
    assert (row.get('qwen_clips') or {}).get('http_status')==422, row['run_id']
    assert body.get('error')=='Invalid JSON', row['run_id']
    assert (row.get('qwen_clips') or {}).get('clips_plan_raw') is None, row['run_id']
    return dict(version=TAXONOMY_VERSION,
        provenance='offline_deterministic_validation_of_saved_output_not_human_review',
        root_stage='goal_contract_validation',reason=primary,label=GENERAL_LABELS[primary],
        all_categories=categories,json_object_extractable=True,runtime_message=body['error'],
        http_status=422,extracted_goals=parsed['goals'],
        issues=[dict(code=i.code,message=i.message,goal_index=i.goal_index) for i in issues],
        generation=body.get('generation'),clips_reached=False,original_execution_status=row['execution_status'])


def extract_like_runtime(text):
    """Mismo algoritmo de extract_json del runtime, sin cargar el modelo."""
    start = text.find('{')
    if start == -1:
        return None
    count = 0
    for i in range(start, len(text)):
        if text[i] == '{':
            count += 1
        elif text[i] == '}':
            count -= 1
        if count == 0:
            try:
                return json.loads(text[start:i+1])
            except json.JSONDecodeError:
                return None
    return None


def audit_main_3b(row):
    if not (row['condition_label']=='qwen3b_clips' and row['case_id'].startswith('MAIN-')
            and row['execution_status']=='error'):
        return None
    return _audit_goal_rejection(row, 'main-3b-goal-rejections-1.0-20261110')


def audit_composition_3b(row):
    if not (row['condition_label']=='qwen3b_clips' and row['case_id'].startswith('COMP-')
            and row['execution_status']=='error'):
        return None
    return _audit_goal_rejection(row, 'composition-3b-goal-rejections-1.0-20261110')


def _audit_goal_rejection(row, version):
    body = json.loads(row['raw_output'])
    raw = body.get('raw', '')
    parsed = extract_like_runtime(raw)
    # Fail closed if the saved evidence does not support this detailed diagnosis.
    assert isinstance(parsed, dict) and isinstance(parsed.get('goals'), list), row['run_id']
    issues = validate_goals(parsed['goals'])
    codes = {issue.code for issue in issues}
    reason = next((code for code in LABELS if code in codes), None)
    assert reason is not None and body.get('error')=='Invalid JSON', row['run_id']
    return dict(
        version=version,
        provenance='offline_deterministic_validation_of_saved_output_not_human_review',
        root_stage='goal_contract_validation', reason=reason, label=LABELS[reason],
        json_object_extractable=True, runtime_message=body['error'],
        http_status=(row.get('qwen_clips') or {}).get('http_status'),
        extracted_goals=parsed['goals'],
        issues=[dict(code=i.code, message=i.message, goal_index=i.goal_index) for i in issues],
        generation=body.get('generation'),
        clips_reached=False, original_execution_status=row['execution_status'],
    )
