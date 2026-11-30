"""Versioned, offline correction of the historical align contract omission."""
import copy
from pathlib import Path
import shutil
import tempfile

from .campaign import load_campaign_artifacts, source_inventory
from .common import REPO, digest, read_json, read_jsonl, utc, write_json
from .evaluate import EVALUATOR_VERSION, evaluate_campaign


def source_hashes(directory, manifest):
    names = ['manifest.json', manifest['output_path'], 'journal.jsonl', 'evaluaciones.jsonl']
    return {name: digest(directory/name) for name in names if (directory/name).is_file()}


def reevaluate_align(directory, output_directory, evaluator_version=EVALUATOR_VERSION, reviews=None):
    """Publish new evaluations without editing, replaying or repairing results.

    Only the addition of align to the original plan schema is allowed. Historical
    GPT responses require a separate policy and are deliberately not accepted.
    """
    directory=Path(directory).resolve()
    output=Path(output_directory).resolve()
    if output.exists() or output.is_relative_to(directory):
        raise ValueError('Elegir una carpeta nueva fuera de la campaña original')
    manifest=load_campaign_artifacts(directory)
    before=source_hashes(directory, manifest)
    results=read_jsonl(directory/manifest['output_path'])
    if not results or any(r['architecture'] not in {'qwen_clips','reference_clips'} for r in results):
        raise ValueError('Esta corrección requiere resultados Qwen/CLIPS o controles, sin GPT histórico')
    configs={c['config_id']:c for c in manifest['configs']}
    if len({r['run_id'] for r in results}) != len(results):
        raise ValueError('Resultados con run_id duplicado')
    for row in results:
        if (row['campaign_id'] != manifest['campaign_id'] or row['config_id'] not in configs or
                row['architecture'] != configs[row['config_id']]['architecture']):
            raise ValueError('Resultado ajeno a la campaña o configuración')
    started={e['run_id'] for e in read_jsonl(directory/'journal.jsonl') if e['event']=='started'}
    if started - {r['run_id'] for r in results}:
        raise ValueError('Hay solicitudes sin resultado; resolverlas antes de reevaluar')
    original=read_json(directory/manifest['plan_contract_schema']['path'])
    revised=read_json(REPO/'chatgpt_planner/response_schema.json')
    stripped=copy.deepcopy(revised)
    actions=stripped['properties']['plan']['items']['properties']['action']['enum']
    if actions.count('align') != 1:
        raise ValueError('El contrato corregido debe incluir align una sola vez')
    actions.remove('align')
    if stripped != original:
        raise ValueError('La corrección histórica admite únicamente agregar align al contrato original')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.reevaluation-',dir=output.parent) as temp:
        temp=Path(temp)
        count=evaluate_campaign(directory,evaluator_version=evaluator_version,reviews=reviews,
                                output_directory=temp)
        after=source_hashes(directory,manifest)
        load_campaign_artifacts(directory)
        if before != after:
            raise ValueError('La evidencia original cambió durante la reevaluación')
        shutil.copyfile(REPO/'chatgpt_planner/response_schema.json',temp/'plan_contract_schema.json')
        write_json(temp/'manifest.json',{
            'version':'align-contract-reevaluation-1.0','created_at_utc':utc(),
            'source_campaign':str(directory),'source_campaign_id':manifest['campaign_id'],
            'source_hashes':before,'evaluator_version':evaluator_version,
            'contract_path':'plan_contract_schema.json',
            'contract_sha256':digest(temp/'plan_contract_schema.json'),
            'evaluations_sha256':digest(temp/'evaluaciones.jsonl'),
            'source_inventory':source_inventory(),'records':count,
            'scope':'offline contract correction only; no model queries or automatic semantic approval'})
        (temp/'manifest.sha256').write_text(digest(temp/'manifest.json')+'\n')
        # Publish atomically. Existing destinations are never overwritten.
        temp.rename(output)
    return count


def verify_reevaluation(directory, output_directory):
    directory=Path(directory).resolve()
    output=Path(output_directory).resolve()
    if digest(output/'manifest.json') != (output/'manifest.sha256').read_text().strip():
        raise ValueError('El manifiesto de reevaluación cambió')
    overlay=read_json(output/'manifest.json')
    manifest=load_campaign_artifacts(directory)
    if (overlay['source_campaign_id'] != manifest['campaign_id'] or
            overlay['source_hashes'] != source_hashes(directory,manifest)):
        raise ValueError('La reevaluación no corresponde a la evidencia original actual')
    if overlay['contract_path'] != 'plan_contract_schema.json':
        raise ValueError('Ruta de contrato de reevaluación inválida')
    if (digest(output/'plan_contract_schema.json') != overlay['contract_sha256'] or
            digest(output/'evaluaciones.jsonl') != overlay['evaluations_sha256']):
        raise ValueError('Los artefactos de reevaluación cambiaron')
    return manifest
