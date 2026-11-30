"""Contrasta capítulos, HTML, figuras y huellas con la campaña final vigente."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote
import json,hashlib,csv,re
P=Path(__file__).resolve().parent;R=P.parents[1];A=R/'reports/analisis_final_20261109'
M=json.loads((A/'metricas.json').read_text());S=json.loads((A/'analisis_semantico_consolidado.json').read_text())
N={'qwen3b_clips':'Qwen 3B + CLIPS','qwen7b_clips':'Qwen 7B + CLIPS','gpt_direct':'GPT'}
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.images=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id'in a:self.ids.add(a['id'])
  if tag=='a'and'href'in a:self.links.append(a['href'])
  if tag=='img':self.images.append(a['src'])
h=Links();h.feed((P/'Reporte_tesis.html').read_text());missing=[]
for link in h.links+h.images:
 if link.startswith(('https:','http:')):continue
 if link.startswith('#'):
  if link[1:]not in h.ids:missing.append(link)
 elif not(P/unquote(link.split('#')[0])).exists():missing.append(link)
assert not missing,missing
manifest=json.loads((P/'manifest_reporte.json').read_text())
for group,base in [('sources',R),('outputs',P)]:
 for name,digest in manifest[group].items():assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest,name
text=(P/'Capitulos_6_y_7.md').read_text()
tables=[]
for block in re.findall(r'(?m)^\|[^\n]*\n(?:^\|[^\n]*\n)*',text):tables.append([[c.strip()for c in line.strip().strip('|').split('|')]for line in block.splitlines()])
def check(first,expected):
 matches=[t for t in tables if t[0][0]==first and (first!='Sistema' or t[0][1]=='Planes')];assert len(matches)==1,(first,len(matches));got=matches[0][2:];assert got==[[str(x)for x in row]for row in expected],(first,got,expected)
check('Sistema',[[N[r['model']],r['plans'],r['clarifications'],r['rejections'],r['error'],f"{r['contract_valid']}/{r['plans']}"]for r in M['summary']if r['block']=='all'])
# Los otros encabezados que empiezan por Sistema se distinguen por su segunda columna.
def check_header(second,expected):
 matches=[t for t in tables if len(t[0])>1 and t[0][1]==second];assert len(matches)==1,second
 assert matches[0][2:]==[[str(x)for x in row]for row in expected],second
semrows=[]
for block,label in [('principal','Principal'),('composition','Composición'),('limits','Límites')]:semrows.append([label]+[f"{r['task_resolution_n']}/{r['task_evaluable_n']} ({100*r['task_resolution_rate']:.2f} %)"for n in N for r in S['summary']if r['model']==n and r['block']==block])
check_header('Qwen 3B + CLIPS',semrows)
intervals=list(csv.DictReader((A/'diferencias_semanticas_emparejadas.csv').open(encoding='utf-8-sig')));labels={'principal':'Principal','composition':'Composición','limits':'Límites'}
check_header('Diferencia A − B',[[labels[r['block']],N[r['model_a']]+' − '+N[r['model_b']],f"{float(r['difference_pp']):.2f}",f"[{float(r['ci95_low_pp']):.2f}, {float(r['ci95_high_pp']):.2f}]"]for r in intervals if r['cluster']=='scenario_id'])
lat=[];cons=[]
for n in N:
 r=next(x for x in M['latency']if x['model']==n and x['block']=='all'and x['selection']=='completed'and x['stage']=='total_ms');p=next(x for x in M['latency']if x['model']==n and x['block']=='all'and x['selection']=='completed_plan'and x['stage']=='total_ms');lat.append([N[n],r['n'],f"{r['median']:.3f}",f"{r['p95']:.3f}",f"{p['median']:.3f}"])
 rs=[r for r in M['consistency']if r['model']==n];plans=[r for r in rs if r['all_five_are_plans']];cons.append([N[n],len(rs),sum(r['response_variants']>1 for r in rs),len(plans),sum(r['varying_operational_among_five_plans']for r in plans)])
check_header('Respuestas completadas',lat);check_header('Órdenes examinadas',cons)
usage=list(csv.DictReader((A/'gpt_perfil_por_respuesta.csv').open(encoding='utf-8-sig')))
check('Uso GPT en las 1.500 respuestas seleccionadas',[['Entrada',f"{sum(int(r['input_tokens_known'])for r in usage):,}"],['Entrada en caché, incluida en la anterior',f"{sum(int(r['cached_input_tokens_known'])for r in usage):,}"],['Salida',f"{sum(int(r['output_tokens_known'])for r in usage):,}"]])
training=json.loads((P/'evidencia_entrenamiento.json').read_text());assert all(r['selected_adapter_matches_checkpoint']for r in training)
check_header('Paso seleccionado',[[f"Qwen {r['model'].upper()}",r['best_step'],f"{r['best_loss']:.6f}",f"{r['last_loss']:.6f}",f"{r['train_runtime_seconds']/3600:.3f}"]for r in training])
categories=[('missing_required_attribute','Atributo obligatorio ausente'),('unsupported_argument','Argumento interno no admitido'),('unsupported_goal','Goal fuera del catálogo'),('invalid_goal_syntax','Sintaxis interna inválida'),('sequence_incoherence','Secuencia inválida')]
errors=[]
for code,label in categories:errors.append([label]+[next(r['primary_attempts']for r in M['failure_category_counts']if r['model']==n and r['block']=='all'and r['category']==code)for n in list(N)[:2]])
errors.append(['Total']+[next(r['error']for r in M['summary']if r['model']==n and r['block']=='all')for n in list(N)[:2]])
check('Causa general',errors)
assert len(h.images)==8
for name in ['01_respuestas_por_bloque','05_consistencia','06_latencia_planes','07_categorias_fallos_qwen','14_semantica_cumplimiento_bloque','15_semantica_desenlaces_bloque','16_semantica_adecuacion_rechazos']:
 for ext in ['svg','pdf']:assert(P/f'figuras/{name}.{ext}').read_bytes()==(A/f'figuras/{name}.{ext}').read_bytes()
assert S['totals']['pending']==S['totals']['unverifiable']==0
assert manifest['gpt_prompt_version']=='1.9-trash-destinations'
assert 'US$10,75' in text and 'US$29,40' in text
assert '1.088 cumplen y 119 incumplen' in text
assert '1.206 satisfacen el contrato y uno' in text
assert 'cuatro aclaraciones de límites' in text and '151 pertenecen al bloque de ambigüedad' in text
assert 'No se realizaron ejecuciones físicas' in text
for stale in ['GPT produjo 1.208','GPT cumple en 892','GPT presenta cuatro planes incorrectos','155 aclaraciones y 137 rechazos','GPT no cumple ninguna','4,294 a 4,820','El gasto ambas suma','|En composición']:
 assert stale not in text,stale
for heading in re.findall(r'(?m)^#{2,4} .+$',text):assert text.count(heading)==1,heading
for path in ['reports/promt 1.9/resultados.jsonl','reports/revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv']:
 assert hashlib.sha256((R/path).read_bytes()).hexdigest()==manifest['sources'][path]
out={'date':manifest['date'],'status':'passed','gpt_prompt_version':manifest['gpt_prompt_version'],'selected_attempts':S['totals']['selected_results'],'fulfilled_plans':S['totals']['fulfilled_plans'],'failed_plans':S['totals']['failed_plans'],'technical_errors':S['totals']['technical_errors'],'pending_verdicts':0,'gpt_contract_valid_plans':1206,'gpt_produced_plans':1207,'current_campaign_cost_usd':10.75,'numeric_tables_checked':8,'embedded_figures':len(h.images),'copied_current_figures_checked':14,'local_links_checked':len(h.links),'source_hashes_checked':len(manifest['sources']),'output_hashes_checked':len(manifest['outputs']),'selected_training_weights_verified':True,'raw_results_and_reviews_unchanged':True}
(P/'verificacion.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print(json.dumps(out,ensure_ascii=False))
