"""Por qué difieren los objetivos de planes con contrato válido.

Compara referencias y evidencia de adaptación/expansión sin repararlas ni
modificar el diagnóstico entities-1.1. No califica cumplimiento semántico.
"""
from collections import Counter
import difflib
import json
import re

from experiments.vendor.goal_adapter import GoalParser
from comparacion_goals import entity_key

VERSION='valid-plan-goal-differences-1.0-20261110'
LABELS={
    'action_change':'Goals omitidas, añadidas o sustituidas',
    'goal_order':'Cambio de orden de las goals',
    'relation_change':'Relación de colocación distinta',
    'location_change':'Ubicación de navegación distinta',
    'entity_naming':'Nombre o categoría de entidad diferente',
    'visual_attribute':'Atributo visual diferente',
    'destination_naming':'Denominación de destino diferente',
    'runtime_normalization':'Normalización resuelta por el adaptador',
    'information_key':'Clave o contenido de información diferente',
}
MODELS=['qwen3b_clips','qwen7b_clips','gpt_direct']
BLOCKS=['principal','composition','limits','ambiguity']


def operational_projection(plan):
    return [{k:v for k,v in step.items() if k!='step'} for step in plan
        if not (step.get('action')=='say' and step.get('params')
                and str(step['params'][0]).startswith(('I will ','I have ')))]


def adapted_key(goals):
    """Compara registros adaptados, aplicando solo equivalencias ya aprobadas."""
    expressions=[]
    for g in goals:
        args=[json.dumps(v,ensure_ascii=False) for v in g['args']]
        args += [f'{k}={json.dumps(v,ensure_ascii=False)}' for k,v in (g.get('kwargs') or {}).items()]
        expressions.append(f'{g["name"]}({", ".join(args)})')
    return entity_key(expressions)


def adapt_reference(goals):
    return [dict(name=g.name,args=list(g.args),kwargs=g.kwargs or {},kind=g.kind)
        for g in GoalParser().parse_many(json.dumps(goals))]


def structural_differences(predicted,reference):
    p=entity_key(predicted);r=entity_key(reference)
    edits=[]
    for tag,i,j,k,l in difflib.SequenceMatcher(a=r,b=p,autojunk=False).get_opcodes():
        if tag!='equal':
            edits.append(dict(operation=tag,reference_positions=[i+1,j],predicted_positions=[k+1,l],
                reference=r[i:j],predicted=p[k:l]))
    categories=[];details=[]
    def add(category,detail):
        if category not in categories:categories.append(category)
        details.append(dict(category=category,detail=detail))
    p_names=[g[0] for g in p];r_names=[g[0] for g in r]
    if Counter(p_names)!=Counter(r_names):
        add('action_change',dict(reference_actions=r_names,predicted_actions=p_names,
            omitted=list((Counter(r_names)-Counter(p_names)).elements()),
            added=list((Counter(p_names)-Counter(r_names)).elements())))
    elif p_names!=r_names:
        add('goal_order',dict(reference_actions=r_names,predicted_actions=p_names))
    # Comparación por posición solo cuando las acciones mantienen su alineación.
    # Si una secuencia omite acciones, los edits anteriores preservan todo el
    # detalle sin atribuir un argumento a una goal que no le corresponde.
    if p_names==r_names:
        for i,(pg,rg) in enumerate(zip(p,r),1):
            name,args,kwargs=pg;_,ref_args,ref_kwargs=rg
            kw=dict(kwargs);ref_kw=dict(ref_kwargs)
            if name=='place' and (set(kw)&{'at','in','on','to'}) != (set(ref_kw)&{'at','in','on','to'}):
                add('relation_change',dict(goal_index=i,reference=ref_kw,predicted=kw))
            if name=='go' and args!=ref_args:
                add('location_change',dict(goal_index=i,reference=ref_args,predicted=args))
            elif args!=ref_args:
                cat='information_key' if name in {'tell','save'} else 'entity_naming'
                add(cat,dict(goal_index=i,action=name,reference=ref_args,predicted=args))
            for slot in sorted(set(kw)|set(ref_kw)):
                if kw.get(slot)==ref_kw.get(slot):continue
                if slot in {'gesture','pose','wearing','property','kind'}:
                    add('visual_attribute',dict(goal_index=i,slot=slot,reference=ref_kw.get(slot),predicted=kw.get(slot)))
                elif slot in {'at','in','on','to'} and slot in kw and slot in ref_kw:
                    add('destination_naming',dict(goal_index=i,slot=slot,reference=ref_kw[slot],predicted=kw[slot]))
    return categories,details,edits


def analyze(rows,controls,refs):
    control_by_case={r['case_id']:r for r in controls}
    annotations={};cohort=[]
    for row in rows:
        if row['response_kind']!='plan' or row['execution_status']!='completed' or row['evaluation']['plan_contract_valid'] is not True:
            continue
        case=row['case_id'];ref=refs[case];match=row['evaluation']['goals_entity_match']
        if ref.get('goals_ref') is None:
            assert match is None
            cohort.append(dict(run_id=row['run_id'],case_id=case,repetition=row['repetition'],model=row['condition_label'],
                block=row['case']['block'],goals_match=None,reference_available=False,
                operational_projection_equal=None,adapter_goal_equality=None))
            continue
        control=control_by_case[case]
        op_equal=operational_projection(row['plan'])==operational_projection(control['plan'])
        qwen=row['condition_label'].startswith('qwen')
        adapted=(row.get('qwen_clips') or {}).get('goals_after_adapter')
        adapter_equal=adapted_key(adapted)==adapted_key(adapt_reference(ref['goals_ref'])) if qwen else None
        cohort.append(dict(run_id=row['run_id'],case_id=case,repetition=row['repetition'],model=row['condition_label'],
            block=row['case']['block'],goals_match=match,reference_available=True,
            operational_projection_equal=op_equal,adapter_goal_equality=adapter_equal))
        if match is not False:continue
        categories,details,edits=structural_differences(row['goals_pred'],ref['goals_ref'])
        assert categories,(row['run_id'],edits)
        if adapter_equal:
            categories=['runtime_normalization']+[c for c in categories if c!='runtime_normalization']
        ordered=[c for c in LABELS if c in categories]
        if adapter_equal:ordered.remove('runtime_normalization');ordered.insert(0,'runtime_normalization')
        primary=ordered[0]
        visual=[d['detail'] for d in details if d['category']=='visual_attribute']
        opposite=False
        for v in visual:
            a=set(re.findall(r'\b(?:left|right)\b',str(v['predicted'])))
            b=set(re.findall(r'\b(?:left|right)\b',str(v['reference'])))
            opposite |= bool(a and b and a.isdisjoint(b))
        annotations[row['run_id']]=dict(version=VERSION,primary_reason=primary,label=LABELS[primary],
            all_categories=ordered,details=details,edits=edits,goals_pred=row['goals_pred'],goals_ref=ref['goals_ref'],
            adapter_goal_equality=adapter_equal,
            adapter_scope='Actual captured Qwen adaptation vs adapted canonical reference' if qwen else 'Not applicable: GPT did not use the Qwen adapter',
            operational_projection_equal=op_equal,control_run_id=control['run_id'],
            visual_left_right_conflict=opposite,
            provenance='retrospective_deterministic_comparison_not_human_verdict',semantic_review='pending',
            current_entity_match_modified=False)
    summary=[];reasons=[]
    for model in MODELS:
        for block in ['all']+BLOCKS:
            group=[r for r in cohort if r['model']==model and (block=='all' or r['block']==block)]
            diff=[r for r in group if r['goals_match'] is False]
            summary.append(dict(model=model,block=block,valid_contract_plans=len(group),
                comparable_plans=sum(r['reference_available'] for r in group),
                goals_match=sum(r['goals_match'] is True for r in group),goals_differ=len(diff),
                no_canonical_reference=sum(not r['reference_available'] for r in group),
                differing_unique_orders=len({r['case_id'] for r in diff}),
                differing_resolved_by_adapter=sum(r['adapter_goal_equality'] is True for r in diff),
                differing_with_same_operational_projection=sum(r['operational_projection_equal'] is True for r in diff),
                matching_with_different_operational_projection=sum(r['goals_match'] is True and r['operational_projection_equal'] is False for r in group)))
            for category,label in LABELS.items():
                selected=[r for r in diff if annotations[r['run_id']]['primary_reason']==category]
                reasons.append(dict(model=model,block=block,category=category,label=label,
                    primary_attempts=len(selected),orders=len({r['case_id'] for r in selected}),
                    any_presence_attempts=sum(category in annotations[r['run_id']]['all_categories'] for r in diff)))
    return dict(version=VERSION,annotations=annotations,cohort=cohort,summary=summary,reasons=reasons,
        category_priority=list(LABELS),adapter_resolution_takes_priority=True,
        existing_goal_match_diagnostic_modified=False,semantic_verdicts_modified=False)
