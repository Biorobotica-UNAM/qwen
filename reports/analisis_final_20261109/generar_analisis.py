"""Análisis reproducible sin consultas: fuentes verificadas, figuras y HTML offline.

Ejecutar desde la raíz: python3 reports/analisis_final_20261109/generar_analisis.py
"""
from collections import Counter, defaultdict
import csv
import hashlib
import itertools
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from experiments.common import object_digest
from comparacion_goals import entity_match, LOCATION_ALIASES
from diagnostico_fallos import audit_main_3b, audit_composition_3b
from diagnostico_fallos import audit_qwen_failure, GENERAL_LABELS, CODE_CATEGORY, TAXONOMY_VERSION
from actualizacion_gpt_v19 import select as select_v19, bridge as bridge_v19, report as report_v19, template_current, classify_v19
from correccion_referencia_trash import apply_correction as correct_trash_reference
from analisis_objetivos_planes import analyze as analyze_goal_plans, LABELS as GOAL_REASONS, operational_projection
from analisis_gpt_no_plan import analyze as analyze_gpt_nonplans, LABELS as GPT_MOTIVES
from analisis_semantico_consolidado import analyze as consolidate_semantics, paired_resolution_intervals, OUTCOME_LABELS as SEMANTIC_LABELS, PROVENANCE_LABELS

OUT = Path(__file__).resolve().parent
SOURCE = REPO / 'reports/experimento_final_v2_20261108'
MODELS = ['qwen3b_clips', 'qwen7b_clips', 'gpt_direct']
LABELS = dict(zip(MODELS, ['Qwen 3B + CLIPS', 'Qwen 7B + CLIPS', 'GPT']))
BLOCKS = ['principal', 'composition', 'limits', 'ambiguity']
BLOCK_LABELS = dict(zip(BLOCKS, ['Principal', 'Composición', 'Límites', 'Ambigüedad / contradicción']))
COLORS = ['#167c80', '#7259bd', '#d47725']
FIGURES = []


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def readl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def writej(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)+'\n')


def csvfile(name, rows):
    with (OUT / name).open('w', newline='', encoding='utf-8-sig') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def describe(values):
    a = np.array([v for v in values if v is not None], dtype=float)
    if not len(a):
        return dict(n=0, mean=None, q1=None, median=None, q3=None, p95=None, p99=None, maximum=None)
    return dict(n=len(a), mean=float(a.mean()), q1=float(np.quantile(a,.25)),
                median=float(np.median(a)), q3=float(np.quantile(a,.75)),
                p95=float(np.quantile(a,.95)), p99=float(np.quantile(a,.99)), maximum=float(a.max()))


def signature(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',',':'))


def operational(plan):
    return operational_projection(plan)


def load():
    index = json.loads((SOURCE/'indice_fuentes_finales.json').read_text())
    hashes = {}
    def checked(rel, expected=None):
        p = REPO/rel
        observed = sha(p)
        if expected:
            assert observed==expected, f'Fuente modificada: {rel}'
        hashes[rel]=observed
        return p
    checked('reports/experimento_final_v2_20261108/indice_fuentes_finales.json')
    cases = {r['id']:r for r in readl(checked('data/final_v1_20261108/indice_casos.jsonl'))}
    refs = {r['id']:r for r in readl(checked('data/final_v1_20261108/referencias.jsonl'))}
    frozen = json.loads(checked('reports/experimento_final_v2_20261108/configuracion_v2.json').read_text())
    checked('reports/experiments/final_tesis_v2_20261108/assets/system_prompt.md', frozen['prompt_sha256'])
    checked('docs/experiment/Contexto_y_contrato_final_v01.md')
    checked('reports/experimento_final_v2_20261108/lotes_gpt/presupuesto.json')
    checked('reports/experimento_final_v2_20261108/reintento_503_complementario/resumen.json')
    checked('qwen_gpsr/domain/command_normalizer.py')
    checked('qwen_gpsr/runtime/inference.py')
    checked('qwen_gpsr/domain/goal_schema.py')
    rows, controls = [], []
    for src in index['sources']:
        raw = readl(checked(src['results_path'],src['results_sha256']))
        ev = readl(checked(src['evaluation_path'],src['evaluation_sha256']))
        ev = [e for e in ev if e['evaluator_version']==src['evaluator_version']]
        assert len({e['run_id'] for e in ev})==len(ev)
        evaluations = {e['run_id']:e for e in ev}
        selected = [r for r in raw if r['condition_label']==src['condition']]
        assert len(selected)==src['records']
        for r in selected:
            assert r['attempt']==1 and not r.get('manual_retry')
            e=dict(evaluations[r['run_id']])
            assert e['result_sha256']==object_digest(r), r['run_id']
            ref = refs[r['case_id']]
            applicable = src['condition']!='reference_clips' and ref.get('goals_ref') is not None
            e['goals_entity_match'] = entity_match(r['goals_pred'], ref['goals_ref']) if applicable else None
            e['goals_representation_match'] = entity_match(r['goals_pred'], ref['goals_ref'], location_aliases=False) if applicable else None
            e['goals_separator_match'] = entity_match(r['goals_pred'], ref['goals_ref'], object_case=False, location_aliases=False) if applicable else None
            item=dict(r, evaluation=e, case=cases[r['case_id']])
            (controls if src['condition']=='reference_clips' else rows).append(item)
    assert len(rows)==4500 and len(controls)==236
    assert len({r['run_id'] for r in rows})==4500
    expected={(case,rep) for case in cases for rep in range(1,6)}
    for model in MODELS:
        assert {(r['case_id'],r['repetition']) for r in rows if r['condition_label']==model}==expected
    return rows, controls, cases, refs, hashes, frozen


def aggregate(rows):
    result=[]
    for model in MODELS:
        for block in ['all']+BLOCKS:
            group=[r for r in rows if r['condition_label']==model and (block=='all' or r['case']['block']==block)]
            types=Counter(r['response_kind'] for r in group)
            plan=[r for r in group if r['response_kind']=='plan']
            goals=[r for r in group if r['evaluation']['goals_object_case_match'] is not None]
            tasks=[r for r in group if r['evaluation']['task_evaluable']]
            result.append(dict(model=model,block=block,n=len(group),
                completed=sum(r['execution_status']=='completed' for r in group),
                error=sum(r['execution_status']=='error' for r in group),
                timeout=sum(r['execution_status']=='timeout' for r in group),
                plans=types['plan'],clarifications=types['clarification'],rejections=types['rejected'],
                contract_valid=sum(r['evaluation']['plan_contract_valid'] is True for r in plan),
                contract_invalid=sum(r['evaluation']['plan_contract_valid'] is False for r in plan),
                goal_reference_n=len(goals),goal_literal_match=sum(r['evaluation']['goals_exact_match'] is True for r in goals),
                goal_object_case_match=sum(r['evaluation']['goals_object_case_match'] is True for r in goals),
                goal_entity_match=sum(r['evaluation']['goals_entity_match'] is True for r in goals),
                goal_representation_match=sum(r['evaluation']['goals_representation_match'] is True for r in goals),
                task_evaluable_n=len(tasks),task_automatic_fail=sum(r['evaluation']['task_fulfillment']=='fail' for r in tasks),
                task_pending=sum(r['evaluation']['task_fulfillment']=='pending' for r in tasks),
                human_review_completed=sum(r['evaluation']['evaluation_status']=='completed' for r in group),
                inadmissible_response_kind=sum(r['evaluation']['response_kind_admissible'] is False and r['execution_status']=='completed' for r in group)))
    return result


def bootstrap(rows, frozen):
    """IC descriptivos emparejados; ningún dictamen semántico se estima aquí."""
    cfg=frozen['preserved_parameters']
    assert cfg['bootstrap_replications']==10000 and cfg['bootstrap_seed']==20261109
    output=[]
    for block in BLOCKS:
        for metric in ['completed','goal_entity_match']:
            base=[r for r in rows if r['case']['block']==block and
                  (metric=='completed' or r['evaluation']['goals_entity_match'] is not None)]
            if not base:continue
            for cluster in ['scenario_id','intent_id','family_id']:
                keys=sorted({r['case'][cluster] for r in base})
                pos={key:i for i,key in enumerate(keys)}
                num=np.zeros((3,len(keys)));den=np.zeros_like(num)
                for r in base:
                    i=MODELS.index(r['condition_label']);j=pos[r['case'][cluster]]
                    num[i,j]+= r['execution_status']=='completed' if metric=='completed' else r['evaluation']['goals_entity_match'] is True
                    den[i,j]+=1
                assert np.array_equal(den[0],den[1]) and np.array_equal(den[0],den[2])
                rng=np.random.default_rng(cfg['bootstrap_seed'])
                draws=rng.integers(0,len(keys),size=(cfg['bootstrap_replications'],len(keys)))
                rates=num[:,draws].sum(axis=2)/den[:,draws].sum(axis=2)
                point=num.sum(axis=1)/den.sum(axis=1)
                for i,j in itertools.combinations(range(3),2):
                    ci=np.quantile(100*(rates[i]-rates[j]),[.025,.975])
                    output.append(dict(block=block,metric=metric,cluster=cluster,clusters=len(keys),
                         model_a=MODELS[i],model_b=MODELS[j],n_per_model=int(den[i].sum()),
                         difference_pp=float(100*(point[i]-point[j])),ci95_low_pp=float(ci[0]),ci95_high_pp=float(ci[1]),
                         replications=cfg['bootstrap_replications'],seed=cfg['bootstrap_seed']))
    return output


def consistency(rows):
    groups=defaultdict(list)
    for r in rows:groups[r['condition_label'],r['case_id']].append(r)
    output=[]
    for (model,case),g in sorted(groups.items()):
        plans=[r for r in g if r['response_kind']=='plan']
        completed=[r for r in g if r['execution_status']=='completed']
        categories={r['response_kind'] if r['execution_status']=='completed' else 'error:'+str((r.get('error') or {}).get('type')) for r in g}
        output.append(dict(model=model,case_id=case,block=g[0]['case']['block'],
             completed_n=len(completed),plan_n=len(plans),response_variants=len(categories),
             goals_variants=len({signature(r['goals_pred']) for r in plans}),
             literal_plan_variants=len({signature(r['plan']) for r in plans}),
             operational_plan_variants=len({signature(operational(r['plan'])) for r in plans}),
             all_five_are_plans=len(plans)==5,
             varying_plan_among_five_plans=len(plans)==5 and len({signature(r['plan']) for r in plans})>1,
             varying_operational_among_five_plans=len(plans)==5 and len({signature(operational(r['plan'])) for r in plans})>1))
    return output


def resource_summary(rows):
    output=[]
    for model in MODELS:
        g=[r for r in rows if r['condition_label']==model]
        for scope in ['client','model_internal']:
            for metric,unit in [('cpu_seconds','CPU s'),('rss_peak_sampled_bytes','MiB'),('gpu_allocated_peak','MiB'),('gpu_reserved_peak','MiB')]:
                values=[]
                for r in g:
                    obj=r['resources'].get(scope) or {}
                    if metric.startswith('gpu_'):
                        devices=(obj.get('gpu') or {}).get('devices') or []
                        key='allocated_peak_sampled_bytes' if metric=='gpu_allocated_peak' else 'reserved_peak_sampled_bytes'
                        measured=[d.get(key) for d in devices]
                        v=sum(measured) if measured and all(x is not None for x in measured) else None
                    else:v=obj.get(metric)
                    values.append(v/(1024**2) if v is not None and unit=='MiB' else v)
                output.append(dict(model=model,scope=scope,metric=metric,unit=unit,missing_n=sum(x is None for x in values),**describe(values)))
    return output


def figure(name,fig):
    fig.savefig(OUT/'figuras'/f'{name}.png',dpi=180,bbox_inches='tight')
    fig.savefig(OUT/'figuras'/f'{name}.svg',bbox_inches='tight',metadata={'Date':None})
    fig.savefig(OUT/'figuras'/f'{name}.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
    plt.close(fig)
    FIGURES.append(name)


def plots(rows, summary, consistent):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.hashsalt':'thesis-final-20261109'})
    fig,axes=plt.subplots(2,2,figsize=(12,8),layout='constrained')
    kinds=['plans','clarifications','rejections','error'];colors=['#167c80','#d6ad34','#8a6db0','#c85454']
    for ax,block in zip(axes.flat,BLOCKS):
        g=[next(s for s in summary if s['model']==m and s['block']==block) for m in MODELS]
        left=np.zeros(3)
        for kind,color,label in zip(kinds,colors,['Plan','Aclaración','Rechazo','Error técnico']):
            vals=np.array([s[kind]/s['n']*100 for s in g]);ax.barh(range(3),vals,left=left,color=color,label=label)
            for i,s in enumerate(g):
                if vals[i]>=7:ax.text(left[i]+vals[i]/2,i,str(s[kind]),ha='center',va='center',fontsize=9,color='white' if kind!='clarifications' else '#222')
            left+=vals
        ax.set(yticks=range(3),yticklabels=[LABELS[m] for m in MODELS],xlim=(0,100),xlabel='% de resultados seleccionados del bloque',title=f'{BLOCK_LABELS[block]} · n={g[0]["n"]} por modelo')
    axes[0,0].legend(loc='lower left',bbox_to_anchor=(0,1.15),ncol=4,fontsize=8)
    fig.suptitle('Tipos de respuesta observados',fontsize=14)
    figure('01_respuestas_por_bloque',fig)
    fig,axes=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
    for i,m in enumerate(MODELS):
        for ax,status in zip(axes,['completed','error']):
            a=np.array([r['timing']['total_ms']/1000 for r in rows if r['condition_label']==m and r['execution_status']==status])
            if len(a):
                a=np.sort(a);ax.step(a,np.arange(1,len(a)+1)/len(a),where='post',color=COLORS[i],label=f'{LABELS[m]} (n={len(a)})')
                ax.legend(fontsize=8)
    for ax,title in zip(axes,['Respuestas completadas','Intentos con error técnico']):
        ax.set(xlabel='Latencia total del cliente (s)',ylabel='Fracción acumulada dentro del estado',title=title,ylim=(0,1.02))
        ax.grid(alpha=.2)
    fig.suptitle('Latencia por estado · completado incluye planes, aclaraciones y rechazos')
    figure('02_latencia_por_estado',fig)
    fig=plt.figure(figsize=(12,7),layout='constrained')
    grid=fig.add_gridspec(2,4)
    axes=[fig.add_subplot(grid[0,:2]),fig.add_subplot(grid[0,2:]),fig.add_subplot(grid[1,1:3])]
    reference_blocks=[b for b in BLOCKS if any(s['goal_reference_n'] for s in summary if s['block']==b)]
    for ax,block in zip(axes,reference_blocks):
        g=[next(s for s in summary if s['model']==m and s['block']==block) for m in MODELS]
        if not g[0]['goal_reference_n']:
            ax.text(.5,.5,'Sin objetivos canónicos de referencia',ha='center',va='center',transform=ax.transAxes);ax.set_axis_off();continue
        for j,(key,label,alpha) in enumerate([('goal_literal_match','Literal (sin normalización)',.4),('goal_entity_match','Entidades: separadores, caso y alias de ubicación',1)]):
            ax.bar(np.arange(3)+(j-.5)*.34,[100*s[key]/s['goal_reference_n'] for s in g],width=.32,color=COLORS,alpha=alpha,label=label)
        for i,s in enumerate(g):ax.text(i,100*s['goal_entity_match']/s['goal_reference_n']+2,f'{s["goal_entity_match"]}/{s["goal_reference_n"]}',ha='center',fontsize=9)
        ax.set(xticks=range(3),xticklabels=['3B + CLIPS','7B + CLIPS','GPT'],ylim=(0,112),ylabel='% de resultados seleccionados con referencia',title=BLOCK_LABELS[block])
        ax.legend(fontsize=7)
    fig.suptitle('Coincidencia de objetivos: diagnóstico de referencia, no exactitud semántica')
    fig.supxlabel('Ambigüedad: sin objetivos canónicos de referencia',fontsize=9,color='#536873')
    figure('03_objetivos_diagnostico',fig)
    ids=sorted({r['case_id'] for r in rows if r['case']['block']=='principal'})
    fig,axes=plt.subplots(3,1,figsize=(15,6),layout='constrained')
    for ax,m in zip(axes,MODELS):
        matrix=np.zeros((5,len(ids)))
        for r in rows:
            if r['condition_label']==m and r['case']['block']=='principal':
                code=0 if r['execution_status']!='completed' else {'plan':1,'clarification':2,'rejected':3}[r['response_kind']]
                matrix[r['repetition']-1,ids.index(r['case_id'])]=code
        from matplotlib.colors import ListedColormap, BoundaryNorm
        ax.imshow(matrix,aspect='auto',cmap=ListedColormap(['#c85454','#167c80','#d6ad34','#8a6db0']),norm=BoundaryNorm([-.5,.5,1.5,2.5,3.5],4))
        ax.set(yticks=range(5),yticklabels=range(1,6),ylabel=LABELS[m],xticks=np.arange(0,len(ids),15),xticklabels=[ids[i] for i in range(0,len(ids),15)])
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=c,label=l) for c,l in zip(['#c85454','#167c80','#d6ad34','#8a6db0'],['Error técnico','Plan','Aclaración','Rechazo'])],loc='outside upper right',ncol=4)
    fig.suptitle('Bloque principal · tipo de respuesta por orden y repetición',x=.3)
    figure('04_mapa_principal',fig)
    fig,ax=plt.subplots(figsize=(10,4.5),layout='constrained')
    for j,(key,label) in enumerate([('response_variants','Cambio de tipo / estado'),('varying_plan_among_five_plans','Cambio de plan literal (5 planes)'),('varying_operational_among_five_plans','Cambio operativo (5 planes)')]):
        vals=[];nums=[]
        for m in MODELS:
            g=[c for c in consistent if c['model']==m and (key=='response_variants' or c['all_five_are_plans'])]
            n=sum(c[key]>1 if key=='response_variants' else c[key] for c in g)
            vals.append(100*n/len(g) if g else 0);nums.append(f'{n}/{len(g)}')
        x=np.arange(3)+(j-1)*.25;bars=ax.bar(x,vals,width=.24,label=label)
        for b,text_ in zip(bars,nums):ax.text(b.get_x()+b.get_width()/2,b.get_height()+1,text_,ha='center',fontsize=8)
    ax.set(xticks=range(3),xticklabels=[LABELS[m] for m in MODELS],ylim=(0,112),ylabel='% de órdenes del denominador indicado',title='Variación entre cinco repeticiones · estabilidad no equivale a corrección')
    ax.legend(fontsize=8)
    figure('05_consistencia',fig)
    fig,axes=plt.subplots(1,3,figsize=(13,4.5),layout='constrained')
    for ax,block in zip(axes,['principal','composition','limits']):
        data=[]
        for m in MODELS:
            g=[r for r in rows if r['condition_label']==m and r['case']['block']==block and r['execution_status']=='completed' and r['response_kind']=='plan']
            data.append([r['timing']['total_ms']/1000 for r in g])
        ax.boxplot(data,tick_labels=['3B','7B','GPT'],showfliers=False)
        ax.set(ylabel='Latencia total de planes completados (s)')
        ax.set_title(BLOCK_LABELS[block],pad=30)
        for i,a in enumerate(data):ax.text(i+1,1.01,f'n={len(a)}',transform=ax.get_xaxis_transform(),ha='center',fontsize=8)
    fig.suptitle('Planes completados por bloque · subconjuntos distintos, sin comparación causal')
    figure('06_latencia_planes',fig)


def main():
    (OUT/'figuras').mkdir(exist_ok=True)
    rows,controls,cases,refs,hashes,frozen=load()
    rows,comp=select_v19(REPO,rows,cases,refs)
    hashes.update(comp['source_hashes'])
    historical_summary={'cohort':'excluded_previous_gpt','note':'v1.7/v1.8 excluded; current GPT original prompt 1.9'}
    rows,controls,refs,trash_correction=correct_trash_reference(REPO,rows,controls,refs)
    writej('correccion_referencia_trash_20261111.json',trash_correction)
    clarification_policy_path=REPO/'reports/revision_semantica_20261111/alcance_aclaraciones_20261112.json'
    clarification_policy=json.loads(clarification_policy_path.read_text())
    hashes[str(clarification_policy_path.relative_to(REPO))]=sha(clarification_policy_path)
    assert sum(r['response_kind']=='clarification' for r in rows)==clarification_policy['clarification_records']
    assisted_path=REPO/'reports/revision_semantica_20261111/auditoria_revision_autonoma_20261112.json'
    assisted_audit=json.loads(assisted_path.read_text())
    hashes[str(assisted_path.relative_to(REPO))]=sha(assisted_path)
    assisted_records=[{k:g[k] for k in ['group_id','case_id','block','models','records','run_ids','scope','plan_verdict','response_adequacy','reason','evidence','evidence_needed']} for g in assisted_audit['groups']]
    dependency_counts=Counter()
    for g in assisted_records:
        if g['scope']=='plan_no_verificable':dependency_counts[g['reason']]+=g['records']
    confirmation_path=REPO/'reports/revision_semantica_20261111/confirmaciones_escenario_ejecutor_20261112.json'
    confirmation=json.loads(confirmation_path.read_text())
    hashes[str(confirmation_path.relative_to(REPO))]=sha(confirmation_path)
    confirmed={g['group_id']:g for g in confirmation['changes']}
    for g in assisted_records:
        if g['group_id'] in confirmed:
            c=confirmed[g['group_id']]
            for key in ['plan_verdict','response_adequacy','reason','evidence','evidence_needed']:g[key]=c[key]
    rejection_counts={key:sum(g['records'] for g in assisted_records if g['scope']=='rechazo' and g['response_adequacy']==key) for key in ['adecuada','inadecuada','no_verificable']}
    resolved_plans={key:sum(g['records'] for g in assisted_records if g['scope']=='plan_no_verificable' and g['plan_verdict']==key) for key in ['cumple','incumple','no_verificable']}
    assisted_summary=dict(version='assisted-review-with-scenario-confirmations-20261112',local_date=assisted_audit['local_date'],origin='revision_asistida_por_IA_con_condiciones_confirmadas_por_Sergio',groups=assisted_audit['groups_reviewed'],records=assisted_audit['records_reviewed'],human_review_claimed=False,scenario_confirmed_by='Sergio',scenario_confirmation_version=confirmation['version'],post_observation_scenario_confirmation=True,rejections=rejection_counts,previously_unverifiable_plans=263,resolved_plans=resolved_plans,unverifiable_plans=resolved_plans['no_verificable'],previous_dependencies=dict(dependency_counts))
    csvfile('revision_asistida_vigente_por_grupo.csv',assisted_records)
    writej('revision_asistida_resumen.json',assisted_summary)
    manual_summary=dict(type='original_model_inferences',affected_records=0,corrected_place_goals=0,plans_changed=False)
    writej('correcciones_manuales_salidas_gpt.json',dict(summary=manual_summary,changes=[]))
    selection=dict(version='current-results-qwen-original-gpt-v1.9-20261126',selected_results=4500,
        qwen_first_attempts=3000,gpt_tasks=1500,gpt_raw_attempts=1500,
        gpt_credit_error_excluded_from_selected_results=0,gpt_manual_recovery_included=0,
        recovered_run_ids=[],historical_gpt_excluded=True,
        gpt_campaign='reports/promt 1.9',gpt_prompt_version=comp['prompt_version'],
        post_observation_prompt_change_disclosed=True,manual_output_correction=manual_summary)
    writej('seleccion_resultados_vigentes.json',selection)
    goal_analysis=analyze_goal_plans(rows,controls,refs)
    writej('analisis_objetivos_planes_validos.json',goal_analysis)
    csvfile('objetivos_planes_resumen.csv',goal_analysis['summary'])
    csvfile('objetivos_planes_causas.csv',goal_analysis['reasons'])
    csvfile('objetivos_planes_cohorte.csv',goal_analysis['cohort'])
    csvfile('objetivos_planes_diferencias.csv',[dict(run_id=k,**{key:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for key,v in d.items()}) for k,d in goal_analysis['annotations'].items()])
    goal_cohort={r['run_id']:r for r in goal_analysis['cohort']}
    gpt_analysis=analyze_gpt_nonplans(rows,cases,refs,(REPO/'reports/promt 1.9/assets/system_prompt.md').read_text(),expected_nonplans=sum(r['response_kind'] in {'clarification','rejected'} for r in rows if r['condition_label']=='gpt_direct'),classifier=classify_v19)
    gpt_profiles=[]
    for kind in ['plan','clarification','rejected']:
        group=[r for r in rows if r['condition_label']=='gpt_direct' and r['response_kind']==kind]
        timing=describe([r['timing']['total_ms']/1000 for r in group])
        usages=[r['gpt']['usage'] for r in group if (r.get('gpt') or {}).get('usage',{}).get('total_tokens') is not None]
        cached=[u['cached_input_tokens'] for u in usages if u.get('cached_input_tokens') is not None]
        gpt_profiles.append(dict(kind=kind,attempts=len(group),latency_median_s=timing['median'],latency_mean_s=timing['mean'],
            latency_q1_s=timing['q1'],latency_q3_s=timing['q3'],latency_p95_s=timing['p95'],
            known_usage_records=len(usages),missing_usage_records=len(group)-len(usages),
            input_tokens_known=sum(u['input_tokens'] for u in usages),output_tokens_known=sum(u['output_tokens'] for u in usages),
            cached_input_tokens_known=sum(cached) if cached else None,cached_usage_records=len(cached)))
    gpt_analysis['profiles']=gpt_profiles
    writej('analisis_aclaraciones_rechazos_gpt.json',{k:v for k,v in gpt_analysis.items() if k!='annotations'})
    csvfile('gpt_no_plan_por_bloque.csv',gpt_analysis['summary'])
    csvfile('gpt_no_plan_motivos.csv',gpt_analysis['motives'])
    csvfile('gpt_no_plan_consistencia.csv',gpt_analysis['stability'])
    csvfile('gpt_catalogo_ubicaciones.csv',gpt_analysis['catalog_rows'])
    csvfile('gpt_perfil_por_respuesta.csv',gpt_profiles)
    csvfile('gpt_no_plan_por_intento.csv',[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        block=r['block'],kind=r['kind'],message=r['message'],primary_motive=r['diagnosis']['primary_motive'],
        classification_rule=r['diagnosis']['rule'],class_admissible=r['response_kind_admissible'],
        task_evaluable=r['task_evaluable'],task_fulfillment=r['task_fulfillment'],human_semantic_review='pending') for r in gpt_analysis['records']])
    main_audits={r['run_id']:d for r in rows if (d:=audit_main_3b(r)) is not None}
    composition_audits={r['run_id']:d for r in rows if (d:=audit_composition_3b(r)) is not None}
    assert len(main_audits)==55 and len(composition_audits)==30
    audits={r['run_id']:d for r in rows if (d:=audit_qwen_failure(r)) is not None}
    assert len(audits)==335
    failure_rows=[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        model=r['condition_label'],input=r['input_original'],diagnostic=main_audits[r['run_id']])
        for r in rows if r['run_id'] in main_audits]
    writej('auditoria_fallos_main_3b.json',dict(
        version='main-3b-goal-rejections-1.0-20261110',attempts=55,orders=11,
        scope='Solo rechazos HTTP 422 de Qwen 3B en el bloque principal',
        original_results_and_evaluations_modified=False,failures=failure_rows))
    csvfile('fallos_main_3b.csv',[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        reason=r['diagnostic']['reason'],label=r['diagnostic']['label'],
        issue_codes='|'.join(i['code'] for i in r['diagnostic']['issues']),
        generated_goals=signature(r['diagnostic']['extracted_goals'])) for r in failure_rows])
    composition_failure_rows=[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        model=r['condition_label'],input=r['input_original'],diagnostic=composition_audits[r['run_id']])
        for r in rows if r['run_id'] in composition_audits]
    writej('auditoria_fallos_composicion_3b.json',dict(
        version='composition-3b-goal-rejections-1.0-20261110',attempts=30,orders=6,
        scope='Solo rechazos HTTP 422 de Qwen 3B en composición',
        original_results_and_evaluations_modified=False,failures=composition_failure_rows))
    csvfile('fallos_composicion_3b.csv',[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        reason=r['diagnostic']['reason'],label=r['diagnostic']['label'],
        issue_codes='|'.join(i['code'] for i in r['diagnostic']['issues']),
        generated_goals=signature(r['diagnostic']['extracted_goals'])) for r in composition_failure_rows])
    all_failure_rows=[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        model=r['condition_label'],block=r['case']['block'],input=r['input_original'],diagnostic=audits[r['run_id']])
        for r in rows if r['run_id'] in audits]
    failure_summary=[]
    for model in MODELS[:2]:
        for block in ['all']+BLOCKS:
            group=[r for r in all_failure_rows if r['model']==model and (block=='all' or r['block']==block)]
            for category,label in GENERAL_LABELS.items():
                selected=[r for r in group if r['diagnostic']['reason']==category]
                failure_summary.append(dict(model=model,block=block,category=category,label=label,
                    primary_attempts=len(selected),orders=len({r['case_id'] for r in selected}),
                    any_presence_attempts=sum(category in r['diagnostic']['all_categories'] for r in group),
                    failed_attempts_in_block=len(group)))
    writej('auditoria_fallos_qwen.json',dict(version=TAXONOMY_VERSION,
        scope='Todos los primeros intentos fallidos de ambos Qwen: 205 de 3B y 130 de 7B',
        prior_audited_3b_attempts=85,newly_audited_3b_attempts=120,newly_audited_7b_attempts=130,
        primary_category_priority=list(GENERAL_LABELS),category_labels=GENERAL_LABELS,code_category_map=CODE_CATEGORY,
        counting_policy='Una categoría principal por intento según prioridad; all_categories conserva defectos concurrentes. any_presence_attempts puede solaparse.',
        classification_source='Reaplicación determinista del validador del runtime sobre la evidencia guardada; no revisión humana ni inferencia nueva.',
        original_results_and_evaluations_modified=False,failures=all_failure_rows))
    csvfile('categorias_fallos_qwen.csv',failure_summary)
    csvfile('fallos_qwen_por_intento.csv',[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        model=r['model'],block=r['block'],primary_category=r['diagnostic']['reason'],
        all_categories='|'.join(r['diagnostic']['all_categories']),
        issue_codes='|'.join(sorted({i['code'] for i in r['diagnostic']['issues']})),
        issue_occurrences=len(r['diagnostic']['issues']),
        generated_goals=signature(r['diagnostic']['extracted_goals'])) for r in all_failure_rows])
    summary=aggregate(rows);consistent=consistency(rows);paired=bootstrap(rows,frozen)
    latency=[]
    for model in MODELS:
        for block in ['all']+BLOCKS:
            for latency_selection in ['completed','completed_plan','completed_clarification','completed_rejected','error','timeout']:
                g=[r for r in rows if r['condition_label']==model and (block=='all' or r['case']['block']==block)
                   and (r['execution_status']==latency_selection if not latency_selection.startswith('completed_') else r['execution_status']=='completed' and r['response_kind']==latency_selection.removeprefix('completed_'))]
                for stage in ['total_ms','model_request_ms','planning_ms']:
                    latency.append(dict(model=model,block=block,selection=latency_selection,stage=stage,unit='s',**describe([r['timing'][stage]/1000 if r['timing'][stage] is not None else None for r in g])))
    resources=resource_summary(rows)
    diagnostics=[]
    control_by_case={r['case_id']:r for r in controls}
    for model in MODELS[:2]:
        for block in BLOCKS:
            g=[r for r in rows if r['condition_label']==model and r['case']['block']==block and r['case_id'] in control_by_case]
            diagnostics.append(dict(model=model,block=block,attempts_with_control=len(g),
                literal_control_plan_equal=sum(r['plan'] is not None and r['plan']==control_by_case[r['case_id']]['plan'] for r in g),
                operational_control_plan_equal=sum(r['plan'] is not None and operational(r['plan'])==operational(control_by_case[r['case_id']]['plan']) for r in g),
                note='Coincidencia estructural diagnóstica; no certifica semántica ni identifica por sí sola la causa del error'))
    primary=sorted(rows,key=lambda r:(r['case_id'],MODELS.index(r['condition_label']),r['repetition']))
    # Additional cuts preserve the same denominators and never infer task success.
    cuts=[]
    for cut in ['family_id','formulation']:
        for value in sorted({r['case'][cut] for r in rows}):
            for model in MODELS:
                g=[r for r in rows if r['case'][cut]==value and r['condition_label']==model]
                goals=[r for r in g if r['evaluation']['goals_object_case_match'] is not None]
                cuts.append(dict(cut=cut,value=value,model=model,orders=len({r['case_id'] for r in g}),n=len(g),
                    completed=sum(r['execution_status']=='completed' for r in g),
                    plans=sum(r['response_kind']=='plan' for r in g),
                    clarifications=sum(r['response_kind']=='clarification' for r in g),
                    rejections=sum(r['response_kind']=='rejected' for r in g),
                    goal_reference_n=len(goals),goal_matches=sum(r['evaluation']['goals_entity_match'] is True for r in goals)))
    csvfile('familias_y_formulaciones.csv',cuts)
    sustained=[]
    for model in MODELS:
        g=[r for r in rows if r['condition_label']==model and r['case']['block']=='principal']
        orders=defaultdict(list);rounds=defaultdict(list);scenarios=defaultdict(list)
        for r in g:
            orders[r['case_id']].append(r)
            rounds[r['case']['scenario_id'],r['repetition']].append(r)
            scenarios[r['case']['scenario_id']].append(r)
        sustained.append(dict(model=model,completed_5_of_5=sum(all(r['execution_status']=='completed' for r in a) for a in orders.values()),orders=180,
            three_formulations_completed=sum(all(r['execution_status']=='completed' for r in a) for a in rounds.values()),scenario_rounds=300,
            completed_15_of_15=sum(all(r['execution_status']=='completed' for r in a) for a in scenarios.values()),scenarios=60,
            note='Solo continuidad técnica; no robustez de cumplimiento semántico'))
    csvfile('continuidad_tecnica_principal.csv',sustained)
    csvfile('metricas_por_bloque.csv',summary);csvfile('latencias.csv',latency)
    csvfile('consistencia_por_orden.csv',consistent);csvfile('diferencias_emparejadas.csv',paired)
    csvfile('recursos.csv',resources);csvfile('diagnostico_control.csv',diagnostics)
    flat=[];browse=[]
    for r in primary:
        e=r['evaluation'];c=r['case'];ref=refs[r['case_id']]
        item=dict(run_id=r['run_id'],model=r['condition_label'],case_id=r['case_id'],scenario_id=c['scenario_id'],
            intent_id=c['intent_id'],family=c['family_id'],block=c['block'],formulation=c['formulation'],repetition=r['repetition'],campaign_id=r['campaign_id'],attempt=r['attempt'],manual_retry=bool(r.get('manual_retry')),
            input=r['input_original'],interpretation=ref.get('interpretation',''),status=r['execution_status'],kind=r['response_kind'],
            latency_s=r['timing']['total_ms']/1000,contract=e['plan_contract_valid'],goals_match=e['goals_entity_match'],
            historical_object_case_match=e['goals_object_case_match'],separator_match=e['goals_separator_match'],
            representation_match=e['goals_representation_match'],
            literal_match=e['goals_exact_match'],task_evaluable=e['task_evaluable'],task_fulfillment=e['task_fulfillment'],
            response_admissible=e['response_kind_admissible'],human_review=e['evaluation_status'])
        item['failure_reason']=(audits.get(r['run_id']) or {}).get('reason')
        item['failure_categories']='|'.join((audits.get(r['run_id']) or {}).get('all_categories',[]))
        item['gpt_nonplan_motive']=(gpt_analysis['annotations'].get(r['run_id']) or {}).get('primary_motive')
        gc=goal_cohort.get(r['run_id'])
        item['valid_plan_goal_status']=('no_reference' if not gc['reference_available'] else 'match' if gc['goals_match'] else 'differ') if gc else None
        item['goal_difference_reason']=(goal_analysis['annotations'].get(r['run_id']) or {}).get('primary_reason')
        item['manual_goal_correction']=bool(r.get('manual_output_correction'))
        flat.append(item)
        browse.append(dict(item,goals=r['goals_pred'],plan=r['plan'],message=r['message'],error=r['error'],
            manual_output_correction=r.get('manual_output_correction'),
            goal_difference_diagnostic=goal_analysis['annotations'].get(r['run_id']),
            failure_diagnostic=audits.get(r['run_id']),
            gpt_nonplan_analysis=gpt_analysis['annotations'].get(r['run_id']),
            issues=r['validation']['issues'],failed_checks=e['failed_checks'],
            raw_output=r['raw_output'] if r['execution_status']!='completed' else None,
            reference_correction=ref.get('reference_correction'),
            goals_ref=ref.get('goals_ref'),admissible=ref.get('admissible_response_classes'),
            requirements=ref.get('required_subtasks',[]),constraints=ref.get('constraints',[]),dependencies=ref.get('dependencies',[])))
        browse[-1]['scenario_assumptions']=ref.get('scenario_assumptions',[])
    semantic_source=bridge_v19(REPO,rows)
    semantic=consolidate_semantics(browse,semantic_source)
    hashes[str(semantic_source.relative_to(REPO))]=semantic['source_sha256']
    for file in [OUT/'actualizacion_gpt_v19.py',REPO/'reports/revision_semantica_gpt_v19_20261126/auditoria_transferencia.json',REPO/'reports/revision_semantica_20261111/dictamenes_sergio.csv',REPO/'reports/experimento_complementario_gpt_20261110/campana/resultados.jsonl',REPO/'reports/revision_semantica_gpt_v19_20261126/cerrar_revision_v19.py']:
        hashes[str(file.relative_to(REPO))]=sha(file)
    hashes[str((OUT/'analisis_semantico_consolidado.py').relative_to(REPO))]=sha(OUT/'analisis_semantico_consolidado.py')
    closure_path=REPO/'reports/revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json'
    if closure_path.exists():hashes[str(closure_path.relative_to(REPO))]=sha(closure_path)
    semantic['paired_intervals']=paired_resolution_intervals(semantic,browse)
    if semantic['totals']['pending']:
        semantic['paired_intervals']=[r for r in semantic['paired_intervals'] if 'gpt_direct' not in [r['model_a'],r['model_b']]]
    writej('analisis_semantico_consolidado.json',semantic)
    csvfile('resultados_semanticos_por_intento.csv',semantic['records'])
    csvfile('metricas_semanticas_por_bloque.csv',semantic['summary'])
    csvfile('desenlaces_semanticos_por_bloque.csv',semantic['outcomes'])
    csvfile('procedencia_dictamenes.csv',semantic['provenance'])
    csvfile('diferencias_semanticas_emparejadas.csv',semantic['paired_intervals'])
    csvfile('intentos_principales.csv',flat)
    # Exact output groups are for review scheduling only, never automatic approvals.
    review_groups=defaultdict(list)
    for r in primary:
        key=signature([r['case_id'],r['execution_status'],r['response_kind'],r['goals_pred'],r['plan'],r['message'],r['error']])
        review_groups[key].append(r)
    queue=[]
    for key,g in sorted(review_groups.items()):
        queue.append(dict(group_id=hashlib.sha256(key.encode()).hexdigest()[:16],case_id=g[0]['case_id'],
            block=g[0]['case']['block'],records=len(g),models='|'.join(sorted({r['condition_label'] for r in g})),
            run_ids='|'.join(r['run_id'] for r in g),review_status='pending',reviewer='',notes=''))
    csvfile('grupos_revision_pendiente.csv',queue)
    metrics=dict(semantic_consolidation={k:v for k,v in semantic.items() if k!='records'},historical_assisted_review_excluded_gpt=assisted_summary,clarification_review_scope={k:v for k,v in clarification_policy.items() if k!='changes'},manual_output_correction=manual_summary,selection=selection,historical_gpt_summary=historical_summary,status=('gpt_v19_semantic_review_closed_assisted' if not semantic['totals']['pending'] else 'gpt_v19_semantic_review_partial'),
        selected_results=len(rows),orders=len(cases),controls=len(controls),
        control_contract_valid=sum(r['evaluation']['plan_contract_valid'] is True for r in controls),
        sources_sha256=hashes,summary=summary,latency=latency,resources=resources,consistency=consistent,
        paired_bootstrap=paired,control_diagnostics=diagnostics,review_groups=len(queue),cuts=cuts,technical_continuity=sustained,
        goal_diagnostic_version='entities-1.1-20261110',location_aliases=LOCATION_ALIASES,
        main_3b_failure_reasons=dict(Counter(d['reason'] for d in main_audits.values())),
        composition_3b_failure_reasons=dict(Counter(d['reason'] for d in composition_audits.values())),
        failure_taxonomy_version=TAXONOMY_VERSION,failure_category_counts=failure_summary,
        valid_plan_goals={k:v for k,v in goal_analysis.items() if k not in {'annotations','cohort'}},
        gpt_nonplan_analysis={k:v for k,v in gpt_analysis.items() if k not in {'annotations','records'}},
        reference_correction_version=trash_correction['version'],
        reference_correction_summary=dict(affected_orders=9,corrected_goals=10,local_control_reexpansions=9,model_inference_calls=0),
        scope_notes=['Cohorte vigente: 3000 primeros intentos Qwen y 1500 inferencias originales GPT v1.9; sin errores, recuperación ni edición manual. GPT v1.7/v1.8 excluidos.',
         'Corrección posterior 2026-11-10: espacios y _ equivalentes en entidades objeto/ubicación; originales preservados.',
         'Referencia corregida autorizada: place(objeto, at=trash bin), con controles CLIPS derivados. Las salidas GPT v1.9 permanecen sin modificaciones.',
         'Alias de ubicación autorizado: bedside table = side table; side tables es la forma normalizada del proyecto.',
         'Evaluación corregida final-2.2; 3B usa reevaluación externa.',
         'Revisión GPT v1.9 asistida: transferencia exacta y cierre documentado de variantes nuevas por subtareas, referentes y restricciones. No se imputan firmas humanas.',
         'No hay ejecución física del robot; recursos internos GPT no disponibles.',
         'IC percentiles agrupados: 10000 remuestreos, semilla 20261109; sensibilidad intención/familia.',
         'Comparación descriptiva de arquitecturas y fases; no efecto causal aislado del tamaño del modelo.'])
    cost_file=REPO/'reports/revision_semantica_gpt_v19_20261126/coste_declarado.json'
    if cost_file.exists():
        metrics['declared_gpt_cost']=json.loads(cost_file.read_text())
        hashes[str(cost_file.relative_to(REPO))]=sha(cost_file)
    corrections=[dict(run_id=r['run_id'],model=r['condition_label'],case_id=r['case_id'],repetition=r['repetition'],
        historical_match=r['evaluation']['goals_object_case_match'],corrected_entity_match=r['evaluation']['goals_representation_match'])
        for r in primary if r['evaluation']['goals_representation_match']!=r['evaluation']['goals_object_case_match']]
    writej('correccion_espacios_20261110.json',dict(diagnostic_version='entities-1.0-20261110',
        date='2026-11-10',reason='Nombres compuestos de ubicaciones y objetos con espacios son válidos en las goals; el adaptador normaliza para CLIPS.',
        approved_data_and_raw_results_modified=False,semantic_verdicts_modified=False,changes=corrections))
    alias_changes=[dict(run_id=r['run_id'],model=r['condition_label'],case_id=r['case_id'],repetition=r['repetition'],
        before_alias_match=r['evaluation']['goals_representation_match'],corrected_entity_match=r['evaluation']['goals_entity_match'],
        goals_pred=r['goals_pred'],goals_ref=refs[r['case_id']]['goals_ref'])
        for r in primary if r['evaluation']['goals_representation_match']!=r['evaluation']['goals_entity_match']]
    writej('correccion_alias_bedside_20261110.json',dict(diagnostic_version='entities-1.1-20261110',date='2026-11-10',
        authorization='Usuario: para el análisis bedside table = side table',aliases=LOCATION_ALIASES,
        plural_evidence='qwen_gpsr/domain/command_normalizer.py: side table se normaliza a side tables',
        scope='Solo argumentos de ubicación/destino, para los tres sistemas; no se infiere sinonimia general.',
        training_absence_status='Informado por el usuario; esta corrección no certifica una auditoría del corpus de entrenamiento.',
        approved_data_and_raw_results_modified=False,semantic_verdicts_modified=False,changes=alias_changes))
    writej('metricas.json',metrics)
    plots(rows,summary,consistent)
    display_categories=['missing_required_attribute','unsupported_argument','unsupported_goal','invalid_goal_syntax','sequence_incoherence']
    fig,ax=plt.subplots(figsize=(12,6),layout='constrained')
    for i,model in enumerate(MODELS[:2]):
        counts={s['category']:s['primary_attempts'] for s in failure_summary if s['model']==model and s['block']=='all'}
        vals=[counts[c] for c in display_categories]
        positions=np.arange(len(display_categories))+(i-.5)*.35
        ax.barh(positions,vals,height=.32,color=COLORS[i],label=f'{LABELS[model]} · {sum(vals)} fallos / 1,500 intentos')
        for pos,value in zip(positions,vals):ax.text(value+1,pos,str(value),va='center')
    ax.set(yticks=np.arange(len(display_categories)),yticklabels=[GENERAL_LABELS[c] for c in display_categories],
        xlim=(0,108),xlabel='Intentos fallidos · una categoría principal por intento',
        title='Todos los rechazos Qwen: categorías generales del contrato de goals')
    ax.legend(fontsize=9)
    figure('07_categorias_fallos_qwen',fig)
    fig,axes=plt.subplots(1,2,figsize=(14,5),layout='constrained')
    cat_colors=['#d4a434','#cc6e3c','#b54e65','#8063b3','#476f9b']
    for ax,model in zip(axes,MODELS[:2]):
        left=np.zeros(4)
        for category,color in zip(display_categories,cat_colors):
            vals=np.array([next(s['primary_attempts'] for s in failure_summary if s['model']==model and s['block']==b and s['category']==category) for b in BLOCKS])
            ax.barh(range(4),vals,left=left,color=color,label=GENERAL_LABELS[category])
            for i,value in enumerate(vals):
                if value:ax.text(left[i]+value/2,i,str(value),ha='center',va='center',fontsize=9,color='#222' if category=='missing_required_attribute' else 'white')
            left+=vals
        for i,total in enumerate(left):ax.text(total+1,i,str(int(total)),va='center')
        ax.set(yticks=range(4),yticklabels=[BLOCK_LABELS[b] for b in BLOCKS],xlim=(0,84),
               title=LABELS[model],xlabel='Intentos fallidos (previstos: principal 900; otros bloques 200)')
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside lower center',ncol=3,fontsize=8)
    fig.suptitle('Distribución de categorías principales por bloque')
    figure('08_fallos_qwen_por_bloque',fig)
    fig,ax=plt.subplots(figsize=(13,7),layout='constrained')
    keys=sorted(GPT_MOTIVES,key=lambda c:-next(s['attempts'] for s in gpt_analysis['motives'] if s['block']=='all' and s['kind']=='all' and s['motive']==c))
    left=np.zeros(len(keys))
    for kind,color,label in [('clarification','#c6a12b','Aclaración'),('rejected','#8063b3','Rechazo')]:
        vals=np.array([next(s['attempts'] for s in gpt_analysis['motives'] if s['block']=='all' and s['kind']==kind and s['motive']==c) for c in keys])
        ax.barh(range(len(keys)),vals,left=left,color=color,label=label)
        for i,value in enumerate(vals):
            if value>=10:ax.text(left[i]+value/2,i,str(value),ha='center',va='center',color='#222' if kind=='clarification' else 'white')
        left+=vals
    for i,n in enumerate(left):ax.text(n+3,i,str(int(n)),va='center')
    ax.set(yticks=range(len(keys)),yticklabels=[GPT_MOTIVES[c] for c in keys],xlim=(0,max(left)*1.2+1),
        xlabel='Respuestas sin plan · un motivo principal por respuesta',title='GPT: motivos expresados en 155 aclaraciones y 137 rechazos')
    ax.invert_yaxis();ax.legend()
    figure('09_motivos_aclaraciones_rechazos_gpt',fig)
    fig,ax=plt.subplots(figsize=(12,5),layout='constrained')
    cohort_summary=[r for r in goal_analysis['summary'] if r['block']=='all']
    left=np.zeros(3)
    for key,color,label in [('goals_match','#167c80','Coinciden'),('goals_differ','#bc684b','Difieren'),('no_canonical_reference','#a9b7bf','Sin referencia canónica')]:
        vals=np.array([r[key] for r in cohort_summary]);ax.barh(range(3),vals,left=left,color=color,label=label)
        for i,n in enumerate(vals):ax.text(left[i]+n/2,i,str(n),ha='center',va='center',color='white' if key!='no_canonical_reference' else '#182c35')
        left+=vals
    ax.set(yticks=range(3),yticklabels=[LABELS[m] for m in MODELS],xlabel='Planes con contrato válido · conteos condicionados a disponer de plan',title='Contrato válido y coincidencia de objetivos son diagnósticos distintos',xlim=(0,1600))
    ax.legend(loc='lower right');figure('12_objetivos_planes_validos',fig)
    fig,ax=plt.subplots(figsize=(13,7),layout='constrained')
    keys=[k for k in GOAL_REASONS if any(r['category']==k and r['block']=='all' and r['primary_attempts'] for r in goal_analysis['reasons'])]
    for i,m in enumerate(MODELS):
        vals=[next(r['primary_attempts'] for r in goal_analysis['reasons'] if r['model']==m and r['block']=='all' and r['category']==k) for k in keys]
        pos=np.arange(len(keys))+(i-1)*.25
        ax.barh(pos,vals,height=.23,color=COLORS[i],label=LABELS[m])
        for y,n in zip(pos,vals):
            if n:ax.text(n+.7,y,str(n),va='center',fontsize=8)
    ax.set(yticks=range(len(keys)),yticklabels=[GOAL_REASONS[k] for k in keys],xlabel='Intentos con contrato válido y objetivos diferentes · una categoría principal',title='Por qué difieren las goals: clasificación retrospectiva sin aprobación semántica',xlim=(0,140))
    ax.invert_yaxis();ax.legend();figure('13_causas_objetivos_diferentes',fig)
    # Denominadores semánticos independientes de disponibilidad de plan y de rechazo.
    fig,axes=plt.subplots(1,3,figsize=(13,4.7),layout='constrained')
    for ax,block in zip(axes,['principal','composition','limits']):
        stats=[next(r for r in semantic['summary'] if r['model']==m and r['block']==block) for m in MODELS]
        vals=[100*r['task_resolution_rate'] for r in stats]
        bars=ax.bar(range(3),vals,color=COLORS,width=.65)
        for bar,r in zip(bars,stats):ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+2,f'{r["task_resolution_n"]}/{r["task_evaluable_n"]}'+(f'\n{r["task_pending_n"]} pendientes' if r['task_pending_n'] else ''),ha='center',fontsize=10)
        ax.set(xticks=range(3),xticklabels=['3B + CLIPS','7B + CLIPS','GPT'],ylim=(0,114),title=BLOCK_LABELS[block])
        ax.set_axisbelow(True);ax.grid(axis='y',alpha=.2)
    axes[0].set_ylabel('% de tareas evaluables con plan que cumple')
    fig.suptitle('Cumplimiento de tareas según dictámenes finales' if not semantic['totals']['pending'] else 'Cumplimiento confirmado · revisión de nuevas variantes GPT pendiente')
    fig.supxlabel('Denominador: todas las tareas evaluables del bloque, incluidos errores, rechazos y aclaraciones.',fontsize=9)
    figure('14_semantica_cumplimiento_bloque',fig)
    semantic_colors={'plan_cumple':'#167c80','plan_incumple':'#bc684b','plan_no_admitido':'#8060a0','error_tecnico':'#c85454','rechazo_adecuado':'#497fb2','rechazo_inadecuado':'#88394a','aclaracion_fuera_alcance':'#d6ad34','no_verificable':'#8a969b','pendiente':'#ced5d9'}
    fig,axes=plt.subplots(2,2,figsize=(13,8.5),layout='constrained')
    for ax,block in zip(axes.flat,BLOCKS):
        left=np.zeros(3)
        for key,color in semantic_colors.items():
            vals=np.array([next(r['records'] for r in semantic['outcomes'] if r['model']==m and r['block']==block and r['outcome']==key) for m in MODELS])
            den=np.array([next(r['attempts'] for r in semantic['summary'] if r['model']==m and r['block']==block) for m in MODELS])
            widths=100*vals/den
            ax.barh(range(3),widths,left=left,color=color,label=SEMANTIC_LABELS[key])
            for i,n in enumerate(vals):
                if widths[i]>=5:ax.text(left[i]+widths[i]/2,i,str(n),ha='center',va='center',fontsize=9,color='white' if key!='aclaracion_fuera_alcance' else '#222')
            left+=widths
        ax.set(yticks=range(3),yticklabels=['3B + CLIPS','7B + CLIPS','GPT'],xlim=(0,100),xlabel='% de ejecuciones del sistema en el bloque',title=BLOCK_LABELS[block])
        ax.invert_yaxis()
    from matplotlib.patches import Patch
    present=[key for key in semantic_colors if any(r['records'] for r in semantic['outcomes'] if r['outcome']==key)]
    fig.legend(handles=[Patch(color=semantic_colors[key],label=SEMANTIC_LABELS[key]) for key in present],loc='outside lower center',ncol=3,fontsize=9)
    fig.suptitle('Desenlaces por bloque según los dictámenes del CSV')
    figure('15_semantica_desenlaces_bloque',fig)
    fig,ax=plt.subplots(figsize=(10,4.8),layout='constrained')
    rejection_blocks=[b for b in BLOCKS if next(r['rejections_n'] for r in semantic['summary'] if r['model']=='gpt_direct' and r['block']==b)]
    left=np.zeros(len(rejection_blocks))
    for key,label,color in [('adequate_rejections_n','Adecuado','#167c80'),('inadequate_rejections_n','Inadecuado','#bc684b'),('unverifiable_rejections_n','No verificable','#8a969b')]:
        vals=np.array([next(r[key] for r in semantic['summary'] if r['model']=='gpt_direct' and r['block']==b) for b in rejection_blocks])
        if not vals.any():continue
        ax.barh(range(len(rejection_blocks)),vals,left=left,label=label,color=color)
        for i,n in enumerate(vals):
            if n:ax.text(left[i]+n/2,i,str(n),ha='center',va='center',color='white',fontsize=10)
        left+=vals
    for i,n in enumerate(left):ax.text(n+1,i,f'n={int(n)}',va='center',fontsize=9)
    ax.set(yticks=range(len(rejection_blocks)),yticklabels=[BLOCK_LABELS[b] for b in rejection_blocks],xlim=(0,max(left)*1.18),xlabel='Rechazos observados (conteo)',title='GPT: adecuación de los rechazos observados')
    ax.invert_yaxis();ax.legend(loc='lower right')
    fig.supxlabel('Evaluación del rechazo; no es cumplimiento del plan. Qwen no emitió rechazos explícitos.',fontsize=9)
    figure('16_semantica_adecuacion_rechazos',fig)
    # Sustituye únicamente figuras derivadas anteriores; conserva toda evidencia cruda.
    for obsolete in ['10_gpt_clases_admisibles_por_bloque','11_gpt_catalogo_ubicaciones','07_causas_fallos_main_3b','08_causas_fallos_composicion_3b','14_gpt_comparacion_prompts','15_gpt_motivos_antes_despues','16_gpt_transiciones_primeros_intentos']:
        for suffix in ['png','svg','pdf']:
            (OUT/'figuras'/f'{obsolete}.{suffix}').unlink(missing_ok=True)
    report_v19(summary,latency,consistent,paired,metrics)
    semantic_display=[{k:r[k] for k in ['run_id','group_id','plan_semantic_verdict','response_adequacy','semantic_outcome','task_outcome','provenance','review_status','human_review_registered','evidence']} for r in semantic['records']]
    payload=json.dumps(dict(semantic_summary={k:v for k,v in semantic.items() if k!='records'},semantic_records=semantic_display,semantic_labels=SEMANTIC_LABELS,provenance_labels=PROVENANCE_LABELS,autonomous_summary=None,autonomous_records=[],rows=browse,summary=summary,labels=LABELS,blocks=BLOCK_LABELS,
        selection=selection,historical_gpt_summary=historical_summary,goal_reason_labels=GOAL_REASONS,goal_analysis={k:v for k,v in goal_analysis.items() if k not in {'annotations','cohort'}},
        failure_labels=GENERAL_LABELS,failure_summary=failure_summary,gpt_motive_labels=GPT_MOTIVES,
        gpt_nonplan={k:v for k,v in gpt_analysis.items() if k not in {'annotations','records'}}),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('&','\\u0026')
    template=template_current((OUT/'plantilla.html').read_text(),metrics)
    gallery=''.join('<figure><svg'+ (OUT/'figuras'/f'{name}.svg').read_text().split('<svg',1)[1] + f'<figcaption><a href="figuras/{name}.png">PNG</a> · <a href="figuras/{name}.svg">SVG</a> · <a href="figuras/{name}.pdf">PDF</a></figcaption></figure>' for name in FIGURES)
    # Embed SVGs and data so the dashboard opens directly with file://, without a server.
    (OUT/'Resultados_experimento_final.html').write_text(template.replace('__DATA__',payload).replace('__FIGURES__',gallery))
    assert all(sha(REPO/p)==expected for p,expected in hashes.items()), 'Fuentes cambiaron durante análisis'
    outputs={str(p.relative_to(OUT)):sha(p) for p in OUT.rglob('*') if p.is_file() and p.name!='manifest_analisis.json' and '__pycache__' not in p.parts}
    writej('manifest_analisis.json',dict(source_hashes=hashes,output_hashes=outputs,
        goal_diagnostic_version='entities-1.1-20261110',location_aliases=LOCATION_ALIASES,
        reference_correction_version=trash_correction['version'],
        failure_taxonomy_version=TAXONOMY_VERSION,
        valid_plan_goal_analysis_version=goal_analysis['version'],
        gpt_nonplan_analysis_version=gpt_analysis['version'],
        bootstrap_seed=20261109,bootstrap_replications=10000,source_files_unchanged=True,
        current_selection=selection,
        selected_results=4500,controls=236,gpt_v1_7_excluded=True,credit_recovery_included=False))
    print(json.dumps({'attempts':len(rows),'controls':len(controls),'review_groups':len(queue),'figures':len(FIGURES),'html':str(OUT/'Resultados_experimento_final.html')},ensure_ascii=False))


if __name__=='__main__':
    main()
