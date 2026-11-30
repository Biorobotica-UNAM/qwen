"""Campaña GPT 1.9 original, con transferencia conservadora de dictámenes."""
import json,csv,hashlib,re
from collections import Counter,defaultdict
from pathlib import Path
from experiments.common import digest,object_digest
from comparacion_goals import entity_match

CAMPAIGN='reports/promt 1.9'
REVIEW='reports/revision_semantica_gpt_v19_20261126'
def read(p):return [json.loads(l)for l in p.read_text().splitlines()if l.strip()]
def signature(r):return json.dumps([r['case_id'],r['execution_status'],r['response_kind'],r['goals_pred'],r['plan'],r['message'],r['error']],sort_keys=True,ensure_ascii=False)
def select(root,original,cases,refs):
 p=root/CAMPAIGN;m=json.loads((p/'manifest.json').read_text());assert digest(p/'manifest.json')==(p/'manifest.sha256').read_text().strip()
 cfg=next(x for x in m['configs']if x['architecture']=='gpt_direct');assert cfg['prompt_version']=='1.9-trash-destinations'
 assert digest(p/cfg['prompt']['path'])==cfg['prompt']['sha256']
 rs=read(p/'resultados.jsonl');ev={r['run_id']:r for r in read(p/'evaluaciones.jsonl')}
 assert len(rs)==len(ev)==1500
 assert {(r['case_id'],r['repetition'])for r in rs}=={(c,i)for c in cases for i in range(1,6)}
 assert all(r['attempt']==1 and r['execution_status']=='completed' and not r.get('manual_retry') for r in rs)
 selected=[r for r in original if r['condition_label']!='gpt_direct']
 for r in rs:
  provider=json.loads(r['raw_output'])
  assert (r['goals_pred'],r['plan'],r['message'])==(provider['goals'],provider['plan'],provider['message']), 'Salida editada respecto del texto original del proveedor'
  e=dict(ev[r['run_id']]);assert e['result_sha256']==object_digest(r)
  assert r['input_original']==refs[r['case_id']]['input']
  for key,kwargs in [('goals_entity_match',{}),('goals_representation_match',dict(location_aliases=False)),('goals_separator_match',dict(object_case=False,location_aliases=False))]:e[key]=entity_match(r['goals_pred'],refs[r['case_id']]['goals_ref'],**kwargs)if refs[r['case_id']].get('goals_ref')is not None else None
  selected.append(dict(r,evaluation=e,case=cases[r['case_id']],manual_output_correction=None))
 assert len(selected)==4500 and len({r['run_id']for r in selected})==4500
 h={str(f.relative_to(root)):digest(f)for f in [p/'manifest.json',p/'manifest.sha256',p/'resultados.jsonl',p/'evaluaciones.jsonl',p/cfg['prompt']['path'],p/m['inputs']['path'],p/m['references']['path']]}
 return selected,dict(source_hashes=h,prompt_version=cfg['prompt_version'],retry_run_ids=[],raw_attempts=1500)

def bridge(root,rows):
 out=root/REVIEW;out.mkdir(exist_ok=True)
 src=root/'reports/revision_semantica_20261111/dictamenes_sergio.csv'
 with src.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);fields=reader.fieldnames;oldgroups=list(reader)
 byid={run:g for g in oldgroups for run in g['run_ids'].split('|')}
 old=read(root/'reports/experimento_complementario_gpt_20261110/campana/resultados.jsonl')
 exact=defaultdict(list)
 for r in old:
  if r['run_id']in byid:exact[signature(r)].append((r['run_id'],byid[r['run_id']]))
 ids={r['run_id']for r in rows};groups=[];audit=[]
 # Conservar las revisiones Qwen incluso en grupos antes compartidos con GPT.
 for g in oldgroups:
  members=[r for r in rows if r['run_id']in g['run_ids'].split('|')]
  if not members:continue
  c=dict(g);c.update(group_id='qwen-'+g['group_id'],run_ids='|'.join(r['run_id']for r in members),records=str(len(members)),models='|'.join(sorted({r['condition_label']for r in members})));groups.append(c)
 buckets=defaultdict(list)
 for r in rows:
  if r['condition_label']=='gpt_direct':buckets[signature(r)].append(r)
 for sig,rs in buckets.items():
  r=rs[0];c={k:''for k in fields};matches=exact.get(sig,[]);e=r['evaluation'];kind=r['response_kind']
  if matches:
   verdicts={(g['plan_verdict'],g.get('observed_plan_verdict',''),g['response_adequacy'])for _,g in matches}
   assert len(verdicts)==1,'Dictámenes previos contradictorios para la misma salida'
   c.update(matches[0][1]);c.update(reviewer='',review_status='transferred_exact_output',decision_origin='transferencia_automatica_salida_identica_revision_previa',evidence='Salida íntegramente idéntica para la misma orden; se conserva dictamen previo y su procedencia. '+c.get('evidence',''))
   method='exact_output';oldids=[x[0]for x in matches]
  else:
   c.update(review_status='pending',plan_verdict=''if kind=='plan'else'no_aplicable',observed_plan_verdict=''if kind=='plan'else'no_aplicable',response_adequacy=''if kind=='rejected'else'no_aplicable',decision_origin='nueva_salida_v19_pendiente',evidence='Salida nueva: no se transfiere cumplimiento por coincidencia de goals o referencia.');method='pending_new_output';oldids=[]
  if kind=='clarification':
   c.update(plan_verdict='no_aplicable',observed_plan_verdict='no_aplicable',response_adequacy='no_aplicable',review_status='out_of_scope_clarification',clarification_review_scope='trabajo_futuro',decision_origin='politica_de_alcance_solicitada_por_Sergio_20261112',evidence='Aclaración sin plan: fuera del alcance de la evaluación del diálogo.');method='clarification_scope'
  elif e['response_kind_admissible']is False:
   if kind=='plan':c.update(plan_verdict='incumple'if e['task_evaluable']else'no_aplicable',observed_plan_verdict='incumple')
   else:c.update(plan_verdict='no_aplicable',observed_plan_verdict='no_aplicable',response_adequacy='inadecuada')
   c.update(review_status='automatic_rule',decision_origin='regla_automatica_clase_no_admitida',evidence='La ficha no admite este tipo de respuesta; no equivale a una revisión humana.');method='inadmissible_response_rule'
  c.update(group_id='v19-'+hashlib.sha256(sig.encode()).hexdigest()[:16],case_id=r['case_id'],block=r['case']['block'],models='gpt_direct',run_ids='|'.join(x['run_id']for x in rs),records=str(len(rs)))
  groups.append(c);audit.append(dict(group_id=c['group_id'],case_id=r['case_id'],records=len(rs),method=method,source_run_ids=oldids,new_run_ids=[x['run_id']for x in rs]))
 closure_path=out/'cierre_semantico_20261126.json'
 closure=json.loads(closure_path.read_text()) if closure_path.exists() else None
 if closure:
  assert closure['original_gpt_results_sha256']==digest(root/CAMPAIGN/'resultados.jsonl')
  index={g['group_id']:g for g in groups};seen=set()
  for change in closure['changes']:
   group=index[change['group_id']]
   assert group['models']=='gpt_direct' and group['review_status']=='pending'
   assert group['case_id']==change['case_id'] and set(group['run_ids'].split('|'))==set(change['run_ids'])
   assert not (seen & set(change['run_ids']));seen.update(change['run_ids'])
   group.update(change['values'])
  assert len(seen)==closure['records']==285
 target=out/'dictamenes_vigentes.csv'
 with target.open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(groups)
 summary=dict(campaign=CAMPAIGN,previous_review_source=str(src.relative_to(root)),previous_review_sha256=digest(src),groups=len(groups),gpt_records_by_method=dict(Counter({k:sum(g['records']for g in audit if g['method']==k)for k in {g['method']for g in audit}})),human_signatures_imputed=False,exact_comparison_fields=['case_id','execution_status','response_kind','goals_pred','plan','message','error'],groups_audit=audit)
 if closure:summary['semantic_closure']=dict(source=str(closure_path.relative_to(root)),sha256=digest(closure_path),groups=closure['groups'],records=closure['records'],pending_after_closure=0,human_signatures_imputed=False)
 (out/'auditoria_transferencia.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 return target

def report(summary,latency,consistent,paired,metrics):
 out=Path(__file__).resolve().parent;selection=metrics['selection'];sem=metrics['semantic_consolidation'];pending=sem['totals']['pending']
 text=['# Resultados vigentes: GPT prompt 1.9','', 'Actualización: 26 de noviembre de 2026. Se sustituyen las 1.500 salidas GPT anteriores por 1.500 inferencias originales de `reports/promt 1.9`. Qwen conserva sus 3.000 resultados. No se editaron goals, planes ni mensajes de la nueva campaña. Los datos y el análisis anterior están respaldados en archives/sustitucion_gpt_v19_20261126/.','',f'**Revisión semántica parcial:** {pending} resultados nuevos pendientes de dictamen. Solo se conservan dictámenes ante salidas íntegramente idénticas de la misma orden; se aplican por separado las reglas de clase no admitida y alcance de aclaraciones. No se atribuyen firmas humanas. Las tasas con pendientes son cumplimiento confirmado provisional, no una estimación final.','', '## Tipos de respuesta','', '| Sistema | Planes | Aclaraciones | Rechazos | Errores |','|---|---:|---:|---:|---:|']
 labels={'qwen3b_clips':'Qwen 3B + CLIPS','qwen7b_clips':'Qwen 7B + CLIPS','gpt_direct':'GPT'}
 for r in summary:
  if r['block']=='all':text.append(f"| {labels[r['model']]} | {r['plans']} | {r['clarifications']} | {r['rejections']} | {r['error']} |")
 text+=['','## Cumplimiento confirmado y revisión pendiente','','| Bloque | Sistema | Cumplen / tareas evaluables | Pendientes en tareas |','|---|---|---:|---:|']
 for r in sem['summary']:
  if r['block']in ['principal','composition','limits']:text.append(f"| {r['block']} | {labels[r['model']]} | {r['task_resolution_n']}/{r['task_evaluable_n']} | {r['task_pending_n']} |")
 text+=['','## Latencia','','| Sistema | Respuestas | Mediana (s) | P95 (s) |','|---|---:|---:|---:|']
 for model in labels:
  r=next(x for x in latency if x['model']==model and x['block']=='all'and x['selection']=='completed'and x['stage']=='total_ms');text.append(f"| {labels[model]} | {r['n']} | {r['median']:.3f} | {r['p95']:.3f} |")
 text+=['','## Procedencia y límites','', 'Campaña nueva: 300 órdenes × cinco repeticiones, todos primeros intentos completados. Prompt `1.9-trash-destinations` congelado y verificado. La pausa sigue siendo 0,3 s y queda fuera de la latencia individual. El costo de esta campaña, comunicado por Sergio el 26 de noviembre de 2026, es US$10,75 por 1.500 intentos (US$0,00717 por intento en promedio). Las campañas anteriores costaron US$8,20 y US$10,45; el total comunicado de las tres es US$29,40, sin incluir pruebas internas de costo no comunicado.','', 'Se conservan las equivalencias autorizadas de entidades, la distinción trash/trash bin y la corrección de align. Las referencias derivadas y controles no modifican predicciones. Las aclaraciones siguen fuera de la evaluación del diálogo. No hubo ejecución física ni se infiere acuerdo entre revisores.','', 'Las diferencias e intervalos semánticos de GPT se reservan hasta resolver los dictámenes pendientes. Las coincidencias de objetivos siguen siendo diagnóstico, no aprobación semántica.','', 'Archivos: seleccion_resultados_vigentes.json; metricas.json; resultados_semanticos_por_intento.csv; metricas_semanticas_por_bloque.csv; ../revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv y auditoria_transferencia.json. Reproducción: python3 reports/analisis_final_20261109/generar_analisis.py.']
 if pending==0:
  text[2]='Actualización: 26 de noviembre de 2026. Se utilizan las 1.500 inferencias originales de GPT prompt 1.9, sin edición manual, junto con los 3.000 resultados Qwen. La revisión semántica asistida está cerrada; los dictámenes, criterios y cambios se conservan en la auditoría de cierre.'
  text[4]='**Cierre semántico:** cero dictámenes pendientes. Se revisaron las 285 variantes nuevas: 205 planes cumplen, 20 incumplen, 56 rechazos son adecuados y cuatro inadecuados. La aprobación usa subtareas, acciones, referentes y restricciones, no coincidencia literal. No se imputan firmas humanas ni ejecución física.'
  text=[line.replace('## Cumplimiento confirmado y revisión pendiente','## Cumplimiento según dictámenes finales').replace('Las diferencias e intervalos semánticos de GPT se reservan hasta resolver los dictámenes pendientes.','Se presentan diferencias e intervalos semánticos agrupados por escenario; describen los dictámenes finales y no un efecto causal de arquitectura.') for line in text]
  text+=['','Auditoría del cierre: ../revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json. Los dictámenes anteriores, los 285 cambios y la evidencia por grupo permanecen disponibles. El cierre corresponde a una evaluación computacional asistida, sin acuerdo entre revisores ni validación física.']
 (out/'INFORME.md').write_text('\n'.join(text)+'\n')

def template_current(template,metrics):
 sem=metrics['semantic_consolidation'];pending=sem['totals']['pending'];g=next(x for x in metrics['summary']if x['model']=='gpt_direct'and x['block']=='all')
 template=template.replace('actualización 12 nov 2026','actualización 26 nov 2026')
 # Elimina párrafos con cifras o procedencia pertenecientes a la cohorte excluida.
 def clean(m):
  p=m.group()
  stale=['45 registros','996 originales','v1.8-catalog-context','979 grupos','En composición, los dictámenes','Se explican 601','GPT usa solo los resultados v1.8','155 aclaraciones y 137 rechazos','45 ediciones manuales','incluye una recuperación manual por saldo','motivos dominantes','contradicciones (']
  if any(x in p for x in stale):return ''
  return p
 template=re.sub(r'<p\b[^>]*>.*?</p>',clean,template,flags=re.S)
 notice=f'<p class="notice"><strong>GPT: nuevas inferencias originales con prompt 1.9.</strong> {g["plans"]} planes, {g["clarifications"]} aclaraciones y {g["rejections"]} rechazos; sin errores técnicos ni edición manual. <strong>{pending} respuestas nuevas pendientes de revisión semántica.</strong> El cumplimiento mostrado es provisional; las salidas distintas no heredan aprobación. <a href="../revision_semantica_gpt_v19_20261126/auditoria_transferencia.json">Auditoría de transferencia</a>.</p>'
 template=template.replace('<section id="semanticResults">','<section id="semanticResults">'+notice)
 template=re.sub(r'<section id="assistedReviewSection">.*?</section>','',template,flags=re.S)
 method='<section id="method"><h2>Método y archivos</h2><p>Se usan 3.000 resultados Qwen originales y las 1.500 inferencias completas de GPT con prompt 1.9. Las cohortes GPT anteriores y sus modificaciones manuales quedan excluidas. Se verifican huellas, cobertura, evaluaciones y selección por run_id. No hubo reintentos en esta nueva campaña.</p><p>Los dictámenes anteriores solo se transfieren si coincide íntegramente la salida de la misma orden. Las variantes nuevas quedan pendientes; no se aprueban por coincidir con goals de referencia. Se mantienen las reglas de clase no admitida y alcance de aclaraciones. Las condiciones de escenario y equivalencias autorizadas siguen documentadas. No hubo ejecución física.</p><p>El costo declarado de esta campaña GPT es US$10,75 por 1.500 intentos. Las tres campañas suman US$29,40; las pruebas internas de costo no comunicado quedan fuera.</p><a href="INFORME.md">Informe actualizado</a> · <a href="seleccion_resultados_vigentes.json">Selección</a> · <a href="../revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv">Dictámenes vigentes</a> · <a href="metricas.json">Métricas</a> · <a href="manifest_analisis.json">Huellas</a></section>'
 template=re.sub(r'<section id="method">.*?</section>',method,template,flags=re.S)
 template=re.sub(r'<section id="history">.*?</section>','<section id="history"><h2>Antecedentes</h2><p>Las campañas v1.7 y v1.8, incluida la edición manual posterior de goals, se conservan como antecedentes y están excluidas de las tablas, gráficas y explorador vigentes. El reporte de tesis del 12 de noviembre permanece como documento histórico hasta revisar la nueva cohorte.</p></section>',template,flags=re.S)
 template=template.replace('<strong>US$10.45</strong>','<strong>US$10.75</strong>').replace('Coste GPT declarado','Costo de la nueva campaña GPT').replace('renderAssistedReview();','')
 # Nueva sección retirada: su función histórica no se invoca.
 template=template.replace("para este destino se admite in=.","para el destino explícito trash bin se admite at=trash bin.")
 template=template.replace('Resultados del experimento final · 9 noviembre 2026','Resultados del experimento final · 26 noviembre 2026')
 template=template.replace('<a href="#assistedReviewSection">Revisión asistida</a>','')
 template=template.replace('Segunda campaña · importe declarado por Sergio','Campaña prompt 1.9 · importe declarado por Sergio')
 template=template.replace('Dictámenes sin resolver</small><strong>0</strong>',f'Dictámenes sin resolver</small><strong>{pending}</strong>')
 template=template.replace('Ver respuestas por ubicación del catálogo v1.8','Ver respuestas por ubicación del catálogo vigente')
 a=metrics['gpt_nonplan_analysis']['totals']
 template=re.sub(r'<div class="notice"><strong>Clase de respuesta y adecuación del contenido son distintas.</strong>.*?</div>',f'<div class="notice"><strong>Clase de respuesta y adecuación del contenido son distintas.</strong> {a["class_admissible"]} mensajes tienen clase admitida y {a["class_inadmissible"]} no admitida. El contenido de las variantes nuevas requiere revisión.</div>',template,flags=re.S)
 template=template.replace('<section id="gptNonplans">','<section id="gptNonplans">'+f'<p>GPT prompt 1.9: {g["clarifications"]} aclaraciones y {g["rejections"]} rechazos; {a["attempts"]} mensajes sin plan en {a["orders"]} órdenes. Se analizan los mensajes originales de esta campaña.</p>')
 template=template.replace('Las cinco aclaraciones LIM-036 permanecen dentro del denominador de límites.','Las aclaraciones de tareas evaluables permanecen dentro del denominador de límites.')
 template=re.sub(r'<p>57 órdenes tuvieron respuesta sin plan.*?</p>',f'<p>{a["always_nonplan_orders"]} órdenes tuvieron respuesta sin plan en las cinco repeticiones; {a["mixed_plan_nonplan_orders"]} alternaron plan y mensaje. Hay {a["exact_unique_messages"]} mensajes distintos y {a["multiple_message_orders"]} órdenes con variaciones de redacción.</p>',template,flags=re.S)
 if pending==0:
  template=re.sub(r'<p class="notice"><strong>GPT: nuevas inferencias originales con prompt 1.9.</strong>.*?</p>',f'<p class="notice"><strong>Campaña GPT prompt 1.9: revisión semántica cerrada.</strong> {g["plans"]} planes, {g["clarifications"]} aclaraciones y {g["rejections"]} rechazos; sin errores técnicos ni edición manual. Se resolvieron las 285 variantes nuevas mediante revisión asistida de acciones, referentes y restricciones. No se infiere cumplimiento de la coincidencia literal. <a href="../revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json">Auditoría del dictamen final</a>.</p>',template,flags=re.S)
  template=template.replace('Las salidas diferentes no heredan aprobación; el cumplimiento mostrado es provisional.','Las variantes diferentes se revisaron con justificación explícita.')
  template=template.replace('Las variantes nuevas quedan pendientes; no se aprueban por coincidir con goals de referencia.','Las variantes nuevas se revisaron por su contenido operativo; no se aprueban por coincidir con goals de referencia.')
  template=template.replace('El contenido de las variantes nuevas requiere revisión.','La adecuación del contenido se muestra en el dictamen semántico final.')
  template=template.replace('El reporte de tesis del 12 de noviembre permanece como documento histórico hasta revisar la nueva cohorte.','El reporte de tesis del 12 de noviembre es el documento anterior; los dictámenes finales de esta campaña se consultan en el presente panel y su informe.')
 return template

def classify_v19(row,case):
 from analisis_gpt_no_plan import classify_message,LABELS
 try:return classify_message(row,case)
 except AssertionError:
  message=row['message'];low=message.lower()
  # Reglas aún aplicables al texto final, conservadas sin importar campañas antiguas.
  if case['family_id']=='contradiction' and 'while staying' in low:
   category='contradiction';rule='explicit_follow_and_stay_conflict'
  elif case['family_id']=='unsupported_constraint' and 'avoid' in low and ('not a supported' in low or 'unsupported' in low):
   category='unsupported_constraint';rule='explicit_avoid_contact_constraint'
  else:category=None
  if category:
   return dict(version='gpt-complementary-catalog-1.0',primary_motive=category,label=LABELS[category],rule=rule,evidence=message,all_matching_rules=[dict(category=category,rule=rule,evidence=message)],provenance='retrospective_rule_based_content_coding_with_approved_case_family',semantic_review='pending',is_human_verdict=False)
  if case['family_id']=='contradiction' and (('tell'in low and 'avoid speaking'in low) or ('both delivered'in low and 'left on'in low)):
   category='contradiction';rule='v19_mutually_exclusive_requested_actions'
  elif case['family_id']=='unsupported_constraint' and 'cannot determine' in low and 'no sugar'in low:
   category='unsupported_constraint';rule='v19_sugar_property_not_observable'
  else:raise
  return dict(version='gpt-nonplan-v19-20261126',primary_motive=category,label=LABELS[category],rule=rule,evidence=message,all_matching_rules=[dict(category=category,rule=rule,evidence=message)],provenance='retrospective_explicit_message_rule',semantic_review='pending',is_human_verdict=False)
