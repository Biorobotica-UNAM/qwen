"""Corrección autorizada de referencia; nunca reescribe predicciones o fuentes."""
from copy import deepcopy
import re
from experiments.common import INITIAL_STATE,digest
from experiments.symbolic import SymbolicPlanner
from experiments.validation import plan_issues
from experiments.evaluate import goals_object_case_match
from comparacion_goals import entity_match

VERSION='trash-place-specificity-1.1-20261111'
PATTERN=re.compile(r'\bin\s*=\s*trash\s*(?=\))')

def correct_reference_goals(goals,instruction):
    """Capa limitada a los destinos de desecho explícitos, en orden de cláusula.

    No es un traductor general. Si texto y referencias no se alinean, exige
    revisión en vez de convertir un trash genérico por una mención ajena de bin.
    """
    result=list(goals)
    positions=[i for i,g in enumerate(goals) if g.strip().startswith('place(') and PATTERN.search(g)]
    if not positions:return result,[]
    destinations=[]
    for clause in re.split(r'[,;.]|\bthen\b',instruction,flags=re.I):
        match=re.search(r'\b(?:place|put|drop|discard|throw|dump|dispose(?:\s+of)?)\b.*?\b(?:in|into|at|to|on)\s+(?:the\s+)?(trash\s+bin|trash)\b',clause,flags=re.I)
        if match:destinations.append(' '.join(match.group(1).lower().split()))
    if len(destinations)!=len(positions):
        raise ValueError('La corrección de referencia de basura requiere alinear manualmente cláusulas y goals')
    changes=[]
    for i,destination in zip(positions,destinations):
        if destination=='trash bin':
            result[i]=PATTERN.sub('at=trash bin',goals[i])
            changes.append(dict(goal_index=i+1,before=goals[i],after=result[i],explicit_command_destination=destination))
    return result,changes


def apply_correction(root,rows,controls,refs):
    corrected=deepcopy(refs);changes=[]
    for cid,ref in corrected.items():
        goals=ref.get('goals_ref')
        if goals is None:continue
        goals,replacements=correct_reference_goals(goals,ref['input'])
        ref['goals_ref']=goals
        if replacements:
            ref['reference_correction']=dict(version=VERSION,changes=replacements)
            changes.append(dict(case_id=cid,changes=replacements))
    changed={r['case_id'] for r in changes};assert len(changed)==9 and sum(len(r['changes']) for r in changes)==10
    selected=[];effects=[]
    for row in rows:
        if row['case_id'] not in changed:selected.append(row);continue
        r=dict(row);e=dict(row['evaluation']);reference=corrected[r['case_id']]['goals_ref']
        old=e['goals_entity_match']
        e['before_reference_correction']={k:e.get(k) for k in ['goals_exact_match','goals_object_case_match','goals_entity_match','goals_representation_match','goals_separator_match']}
        e['goals_exact_match']=r['goals_pred']==reference
        e['goals_object_case_match']=goals_object_case_match(r['goals_pred'],reference)
        for key,kwargs in [('goals_entity_match',{}),('goals_representation_match',dict(location_aliases=False)),('goals_separator_match',dict(object_case=False,location_aliases=False))]:
            e[key]=entity_match(r['goals_pred'],reference,**kwargs)
        e['derived_reference_version']=VERSION;r['evaluation']=e;selected.append(r)
        effects.append(dict(run_id=r['run_id'],model=r['condition_label'],case_id=r['case_id'],repetition=r['repetition'],before_match=old,after_match=e['goals_entity_match'],manual_output_corrected=bool(row.get('manual_output_correction')),goals_pred=r['goals_pred'],goals_ref=reference))
    # Reexpansión local de las nueve referencias, sin llamadas a modelos o robot.
    rules=root/'experiments/vendor/goals_planning.clp'
    planner=SymbolicPlanner([rules]);derived=[];current_controls=[]
    try:
        for old in controls:
            if old['case_id'] not in changed:current_controls.append(old);continue
            ref=corrected[old['case_id']];adapted,facts=planner.adapt(ref['goals_ref'])
            fired=planner.plan(facts,INITIAL_STATE);plan,details=planner.extract(fired)
            issues=plan_issues(plan)
            assert not issues and details['planning_done'] and not details['remaining_goals'] and not details['unsupported_goal'],(old['case_id'],issues)
            new_id='derived-trash-at-'+old['run_id']
            proof=dict(run_id=new_id,source_control_run_id=old['run_id'],case_id=old['case_id'],goals_ref=ref['goals_ref'],adapted_goals=adapted,facts=facts,plan=plan,plan_contract_valid=True,details=details,version=VERSION)
            derived.append(proof)
            c=dict(old,run_id=new_id,plan=plan,goals_pred=ref['goals_ref'],reference_correction=proof)
            c['evaluation']=dict(old['evaluation'],plan_contract_valid=True,derived_reference_version=VERSION)
            current_controls.append(c)
    finally:planner.close()
    assert len(derived)==9
    audit=dict(version=VERSION,authorization='Sergio: trash bin explícito usa at=trash bin; solo trash usa in=trash. Se distingue el cubo específico del destino genérico.',
        scope='Explicit trash bin in the corresponding disposal clause uses place(..., at=trash bin); generic trash retains place(..., in=trash). No prediction repair or global destination alias.',
        reference_changes=changes,affected_orders=9,corrected_goals=10,affected_model_attempts=len(effects),effects=effects,
        derived_controls=derived,source_rules_sha256=digest(rules),source_adapter_sha256=digest(root/'experiments/vendor/goal_adapter.py'),
        raw_results_modified=False,frozen_references_modified=False,human_semantic_verdicts_modified=False,model_inference_calls=0,local_control_reexpansions=9)
    return selected,current_controls,corrected,audit
