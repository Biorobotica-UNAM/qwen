"""Consolida dictámenes sin cambiar evaluaciones congeladas ni atribuir firmas humanas."""
import csv, hashlib, json
from collections import Counter
from pathlib import Path

VERSION='semantic-csv-consolidation-1.0-20261112'
MODELS=['qwen3b_clips','qwen7b_clips','gpt_direct']
BLOCKS=['principal','composition','limits','ambiguity']
OUTCOME_LABELS={
 'plan_cumple':'Plan cumple',
 'plan_incumple':'Plan incumple',
 'plan_no_admitido':'Plan no admitido por la ficha',
 'error_tecnico':'Error técnico',
 'rechazo_adecuado':'Rechazo adecuado',
 'rechazo_inadecuado':'Rechazo inadecuado',
 'aclaracion_fuera_alcance':'Aclaración fuera de alcance',
 'no_verificable':'No verificable',
 'pendiente':'Dictamen pendiente',
}
PROVENANCE_LABELS={
 'marca_previa_sin_firma':'Marca previa del CSV sin firma de revisión',
 'revision_IA':'Revisión asistida por IA',
 'IA_con_escenario_confirmado':'Revisión IA con condiciones confirmadas por Sergio',
 'regla_automatica':'Regla automática documentada',
 'politica_de_alcance':'Política de alcance de aclaraciones',
 'revision_humana_registrada':'Revisión humana registrada en el CSV',
}
VERDICTS={'cumple','incumple','no_aplicable','no_verificable',''}
ADEQUACY={'adecuada','inadecuada','no_aplicable','no_verificable',''}

def ratio(a,b):return a/b if b else None

def analyze(rows,csv_path):
    csv_path=Path(csv_path)
    with csv_path.open(encoding='utf-8-sig',newline='') as f:groups=list(csv.DictReader(f))
    index={r['run_id']:r for r in rows}
    if len(index)!=len(rows):raise ValueError('run_id duplicado en los resultados.')
    seen=set();group_ids=set();records=[]
    for group in groups:
        gid=group['group_id']
        if gid in group_ids:raise ValueError('group_id duplicado en el CSV.')
        group_ids.add(gid);ids=group['run_ids'].split('|')
        if len(ids)!=int(group['records']) or len(set(ids))!=len(ids):raise ValueError('Tamaño o duplicidad de run_ids del grupo incorrectos.')
        if any(run in seen for run in ids):raise ValueError('Una ejecución tiene más de un dictamen de grupo.')
        if any(run not in index for run in ids):raise ValueError('Dictamen referido a una ejecución ajena a la selección.')
        members=[index[run] for run in ids]
        if any(r['case_id']!=group['case_id'] or r['block']!=group['block'] for r in members):raise ValueError('El grupo mezcla órdenes o bloques.')
        if set(group['models'].split('|'))!={r['model'] for r in members}:raise ValueError('Sistemas del grupo inconsistentes.')
        signatures={json.dumps([r['status'],r['kind'],r.get('goals'),r.get('plan'),r.get('message'),r.get('error')],sort_keys=True,ensure_ascii=False) for r in members}
        if len(signatures)!=1:raise ValueError('El grupo contiene salidas distintas: no se transfiere un dictamen.')
        pv=group['plan_verdict'];observed=group.get('observed_plan_verdict','');adequacy=group['response_adequacy']
        if pv not in VERDICTS or observed not in VERDICTS or adequacy not in ADEQUACY:raise ValueError('Dictamen no reconocido.')
        origin=group.get('decision_origin','');human=group.get('reviewer')=='Sergio' and group.get('review_status')=='completed'
        provenance=('revision_humana_registrada' if human else 'IA_con_escenario_confirmado' if group.get('scenario_confirmation_by')=='Sergio' else 'revision_IA' if group.get('assistant_reviewer')=='IA' or 'IA' in origin or 'asistida' in origin else 'politica_de_alcance' if group.get('clarification_review_scope')=='trabajo_futuro' else 'regla_automatica' if 'automatica' in origin else 'marca_previa_sin_firma')
        for r in members:
            seen.add(r['run_id']);evaluable=r['task_evaluable']
            if not isinstance(evaluable,bool):raise ValueError('Aplicabilidad de tarea ausente o no booleana.')
            has_plan=r['status']=='completed' and r['kind']=='plan'
            plan_verdict=(pv if evaluable else observed) if has_plan else 'no_aplicable'
            if has_plan and plan_verdict=='no_aplicable':raise ValueError('Plan producido sin dictamen observado; consultar ficha y revisión.')
            if r['status']!='completed':outcome='error_tecnico'
            elif r['kind']=='clarification':outcome='aclaracion_fuera_alcance'
            elif r['kind']=='rejected':outcome={'adecuada':'rechazo_adecuado','inadecuada':'rechazo_inadecuado','no_verificable':'no_verificable'}.get(adequacy,'pendiente')
            elif has_plan:
                if r['response_admissible'] is False:outcome='plan_no_admitido'
                else:outcome={'cumple':'plan_cumple','incumple':'plan_incumple','no_verificable':'no_verificable'}.get(plan_verdict,'pendiente')
            else:raise ValueError('Tipo de respuesta completada desconocido.')
            task_outcome=outcome if evaluable else 'no_aplicable'
            records.append(dict(run_id=r['run_id'],group_id=gid,model=r['model'],case_id=r['case_id'],block=r['block'],repetition=r['repetition'],status=r['status'],kind=r['kind'],task_evaluable=evaluable,has_plan=has_plan,plan_verdict_csv=pv,observed_plan_verdict_csv=observed,plan_semantic_verdict=plan_verdict,response_adequacy=adequacy,semantic_outcome=outcome,task_outcome=task_outcome,provenance=provenance,review_status=group['review_status'],reviewer=group.get('reviewer',''),human_review_registered=human,decision_origin=origin,scenario_confirmation_by=group.get('scenario_confirmation_by',''),evidence=group.get('evidence','')))
    if seen!=set(index):raise ValueError('Faltan dictámenes para ejecuciones seleccionadas.')
    summaries=[];outcomes=[];provenance_rows=[]
    for model in MODELS:
        for block in ['all']+BLOCKS:
            subset=[r for r in records if r['model']==model and (block=='all' or r['block']==block)]
            tasks=[r for r in subset if r['task_evaluable']];plans=[r for r in subset if r['has_plan']];rejections=[r for r in subset if r['kind']=='rejected' and r['status']=='completed']
            count=Counter(r['semantic_outcome'] for r in subset);task_count=Counter(r['task_outcome'] for r in tasks);pv=Counter(r['plan_semantic_verdict'] for r in plans);adequacy=Counter(r['response_adequacy'] for r in rejections)
            completed_plans_on_tasks=sum(r['has_plan'] for r in tasks)
            item=dict(model=model,block=block,attempts=len(subset),task_evaluable_n=len(tasks),task_not_applicable_n=len(subset)-len(tasks),plans_completed_n=len(plans),plans_on_evaluable_tasks_n=completed_plans_on_tasks,plans_fulfilled_n=pv['cumple'],plans_failed_n=pv['incumple'],plans_unverifiable_n=pv['no_verificable'],plans_pending_n=pv[''],task_resolution_n=task_count['plan_cumple'],task_resolution_rate=ratio(task_count['plan_cumple'],len(tasks)),fulfillment_among_plans_rate=ratio(pv['cumple'],len(plans)),task_plan_failure_n=task_count['plan_incumple']+task_count['plan_no_admitido'],task_technical_error_n=task_count['error_tecnico'],task_adequate_rejection_n=task_count['rechazo_adecuado'],task_inadequate_rejection_n=task_count['rechazo_inadecuado'],task_clarification_n=task_count['aclaracion_fuera_alcance'],task_unverifiable_n=task_count['no_verificable'],task_pending_n=task_count['pendiente'],technical_error_n=count['error_tecnico'],unadmitted_plan_n=count['plan_no_admitido'],rejections_n=len(rejections),adequate_rejections_n=adequacy['adecuada'],inadequate_rejections_n=adequacy['inadecuada'],unverifiable_rejections_n=adequacy['no_verificable'],pending_rejections_n=adequacy[''],adequate_rejection_rate=ratio(adequacy['adecuada'],len(rejections)),clarifications_n=count['aclaracion_fuera_alcance'],human_review_registered_n=sum(r['human_review_registered'] for r in subset))
            assert item['task_resolution_n']+item['task_plan_failure_n']+sum(item[k] for k in ['task_technical_error_n','task_adequate_rejection_n','task_inadequate_rejection_n','task_clarification_n','task_unverifiable_n','task_pending_n'])==len(tasks)
            assert sum(pv.values())==len(plans)
            summaries.append(item)
            for outcome,label in OUTCOME_LABELS.items():outcomes.append(dict(model=model,block=block,outcome=outcome,label=label,records=count[outcome],denominator=len(subset),rate=ratio(count[outcome],len(subset))))
            for source,label in PROVENANCE_LABELS.items():provenance_rows.append(dict(model=model,block=block,provenance=source,label=label,records=sum(r['provenance']==source for r in subset)))
    totals=dict(selected_results=len(records),groups=len(groups),actual_plans=sum(r['has_plan'] for r in records),fulfilled_plans=sum(r['has_plan'] and r['plan_semantic_verdict']=='cumple' for r in records),failed_plans=sum(r['has_plan'] and r['plan_semantic_verdict']=='incumple' for r in records),technical_errors=sum(r['status']!='completed' for r in records),unadmitted_plans=sum(r['semantic_outcome']=='plan_no_admitido' for r in records),task_evaluable=sum(r['task_evaluable'] for r in records),task_not_applicable=sum(not r['task_evaluable'] for r in records),clarifications_out_of_scope=sum(r['semantic_outcome']=='aclaracion_fuera_alcance' for r in records),adequate_rejections=sum(r['semantic_outcome']=='rechazo_adecuado' for r in records),inadequate_rejections=sum(r['semantic_outcome']=='rechazo_inadecuado' for r in records),unverifiable=sum(r['semantic_outcome']=='no_verificable' for r in records),pending=sum(r['semantic_outcome']=='pendiente' for r in records),human_review_registered=sum(r['human_review_registered'] for r in records))
    return dict(version=VERSION,source_csv=str(csv_path),source_sha256=hashlib.sha256(csv_path.read_bytes()).hexdigest(),policy={'unit':'Cada ejecución; los grupos se expanden por run_id sin duplicación.','task_denominator':'Todas las ejecuciones cuya ficha declara tarea evaluable, incluidos errores, rechazos y aclaraciones.','plan_denominator':'Solo planes realmente producidos; se informa por separado del cumplimiento sobre todas las tareas evaluables.','rejection_denominator':'Solo rechazos observados; cero rechazos significa tasa no aplicable, no 100 %.','no_global_mixed_success_rate':True,'no_physical_execution':True,'review_provenance':'Dictámenes del CSV: marcas previas, revisión IA, reglas y condiciones confirmadas; no se imputan firmas humanas.','goals_diagnostics_not_used_as_semantic_approval':True},totals=totals,summary=summaries,outcomes=outcomes,provenance=provenance_rows,records=records)


def paired_resolution_intervals(analysis,source_rows,replications=10000,seed=20261109):
    """Diferencias descriptivas emparejadas; remuestreo conjunto de los tres sistemas."""
    import numpy as np
    import itertools
    index={r['run_id']:r for r in source_rows};output=[]
    for block in BLOCKS:
        base=[r for r in analysis['records'] if r['block']==block and r['task_evaluable']]
        if not base:continue
        for cluster in ['scenario_id','intent_id','family']:
            keys=sorted({index[r['run_id']][cluster] for r in base});pos={key:i for i,key in enumerate(keys)}
            num=np.zeros((len(MODELS),len(keys)));den=np.zeros_like(num)
            for r in base:
                i=MODELS.index(r['model']);j=pos[index[r['run_id']][cluster]]
                num[i,j]+=r['task_outcome']=='plan_cumple';den[i,j]+=1
            if not (np.array_equal(den[0],den[1]) and np.array_equal(den[0],den[2])):raise ValueError('La comparación emparejada requiere denominadores comunes.')
            draws=np.random.default_rng(seed).integers(0,len(keys),size=(replications,len(keys)))
            rates=num[:,draws].sum(axis=2)/den[:,draws].sum(axis=2);point=num.sum(axis=1)/den.sum(axis=1)
            for i,j in itertools.combinations(range(len(MODELS)),2):
                ci=np.quantile(100*(rates[i]-rates[j]),[.025,.975])
                output.append(dict(block=block,metric='task_resolution_by_csv_verdict',cluster=cluster,clusters=len(keys),model_a=MODELS[i],model_b=MODELS[j],n_per_model=int(den[i].sum()),difference_pp=float(100*(point[i]-point[j])),ci95_low_pp=float(ci[0]),ci95_high_pp=float(ci[1]),replications=replications,seed=seed))
    return output
