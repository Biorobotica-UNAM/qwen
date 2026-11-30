"""Construye los capítulos de tesis desde evidencia local; no modifica las fuentes."""
from pathlib import Path
import json, csv, hashlib, shutil, ast, re
import markdown
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
A=ROOT/'reports/analisis_final_20261109'
M=json.loads((A/'metricas.json').read_text())
S=json.loads((A/'analisis_semantico_consolidado.json').read_text())
N={'qwen3b_clips':'Qwen 3B + CLIPS','qwen7b_clips':'Qwen 7B + CLIPS','gpt_direct':'GPT'}
sources=[A/'metricas.json',A/'analisis_semantico_consolidado.json',A/'diferencias_semanticas_emparejadas.csv',A/'gpt_perfil_por_respuesta.csv',ROOT/'reports/revision_semantica_20261111/dictamenes_sergio.csv',ROOT/'reports/revision_semantica_20261111/confirmaciones_escenario_ejecutor_20261112.json',ROOT/'docs/experiment/Protocolo_experimento_final_tesis.md',ROOT/'docs/experiment/Acta_configuracion_final_v01.md',ROOT/'docs/experiment/Acta_configuracion_final_v02.md',ROOT/'docs/experiment/Contexto_y_contrato_final_v01.md',ROOT/'reports/promt 1.9/manifest.json',ROOT/'data/datasets/dataset_gpsr.jsonl',ROOT/'qwen_gpsr/training/train.py',ROOT/'qwen_gpsr/training/train_3b.py']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(map(str,r))+' |' for r in rows])
(OUT/'figuras').mkdir(exist_ok=True)
training=[]
fig,ax=plt.subplots(figsize=(9,4.5))
for short,step,log in [('3b',7000,'python3 m qwen_gpsr.training3b.txt'),('7b',5000,'python3 Nl Cl.txt')]:
 p=ROOT/f'models/nl2cd_qwen{short}/checkpoint-9000/trainer_state.json';sources.append(p)
 d=json.loads(p.read_text());history=[x for x in d['log_history'] if 'eval_loss'in x]
 a=ROOT/f'models/nl2cd_qwen{short}/adapter_model.safetensors';b=a.parent/f'checkpoint-{step}/adapter_model.safetensors'
 sources.extend([a,b]);same=sha(a)==sha(b)
 lp=ROOT/'reports/training'/log;sources.append(lp)
 runtime=None
 for line in lp.read_text().splitlines():
  if "'train_runtime':" in line:runtime=ast.literal_eval(line[line.index('{'):line.rindex('}')+1])['train_runtime']
 training.append({'model':short,'best_step':step,'best_loss':d['best_metric'],'last_loss':history[-1]['eval_loss'],'train_runtime_seconds':runtime,'selected_adapter_matches_checkpoint':same})
 line=ax.plot([x['step'] for x in history],[x['eval_loss'] for x in history],label=f'Qwen {short.upper()}')[0]
 ax.scatter([step],[d['best_metric']],marker='*',s=140,color=line.get_color(),zorder=3)
ax.set(xlabel='Paso de optimización',ylabel='Pérdida de validación',title='Especialización de Qwen: pérdida de validación')
ax.grid(alpha=.2);ax.legend();fig.tight_layout()
for ext in ['svg','png','pdf']:fig.savefig(OUT/f'figuras/00_entrenamiento.{ext}',dpi=180)
plt.close(fig)
(OUT/'evidencia_entrenamiento.json').write_text(json.dumps(training,indent=2,ensure_ascii=False)+'\n')
figs=['01_respuestas_por_bloque','05_consistencia','06_latencia_planes','07_categorias_fallos_qwen','14_semantica_cumplimiento_bloque','15_semantica_desenlaces_bloque','16_semantica_adecuacion_rechazos']
for f in figs:
 for ext in ['svg','pdf']:shutil.copy2(A/f'figuras/{f}.{ext}',OUT/f'figuras/{f}.{ext}')
def image(name,caption):return f'\n![{caption}](figuras/{name}.svg)\n\n*{caption}*\n'
semrows=[]
for block,label in [('principal','Principal'),('composition','Composición'),('limits','Límites')]:
 r=[x for x in S['summary'] if x['block']==block]
 semrows.append([label]+[f"{x['task_resolution_n']}/{x['task_evaluable_n']} ({100*x['task_resolution_rate']:.2f} %)" for model in N for x in r if x['model']==model])
responses=[[N[x['model']],x['plans'],x['clarifications'],x['rejections'],x['error']]for x in M['summary'] if x['block']=='all']
lat=[]
for model in N:
 r=next(x for x in M['latency'] if x['model']==model and x['block']=='all' and x['selection']=='completed' and x['stage']=='total_ms')
 p=next(x for x in M['latency'] if x['model']==model and x['block']=='all' and x['selection']=='completed_plan' and x['stage']=='total_ms')
 lat.append([N[model],r['n'],f"{r['median']:.3f}",f"{r['p95']:.3f}",f"{p['median']:.3f}"])
cons=[]
for model in N:
 rs=[x for x in M['consistency'] if x['model']==model];p=[x for x in rs if x['all_five_are_plans']]
 cons.append([N[model],len(rs),sum(x['response_variants']>1 for x in rs),len(p),sum(x['varying_operational_among_five_plans'] for x in p)])
tokens=list(csv.DictReader((A/'gpt_perfil_por_respuesta.csv').open(encoding='utf-8-sig')))
toksum={k:sum(int(r[k]) for r in tokens) for k in ['input_tokens_known','output_tokens_known','cached_input_tokens_known']}
intervals=list(csv.DictReader((A/'diferencias_semanticas_emparejadas.csv').open(encoding='utf-8-sig')))
icrows=[[r['block'],N[r['model_a']]+' − '+N[r['model_b']],f"{float(r['difference_pp']):.2f}",f"[{float(r['ci95_low_pp']):.2f}, {float(r['ci95_high_pp']):.2f}]"]for r in intervals if r['cluster']=='scenario_id']
sources.extend([OUT/'Capitulos_6_y_7.md', ROOT/'reports/revision_semantica_gpt_v19_20261126/dictamenes_vigentes.csv', ROOT/'reports/revision_semantica_gpt_v19_20261126/cierre_semantico_20261126.json', ROOT/'reports/revision_semantica_gpt_v19_20261126/coste_declarado.json', ROOT/'reports/promt 1.9/resultados.jsonl', ROOT/'reports/promt 1.9/evaluaciones.jsonl', ROOT/'reports/promt 1.9/assets/system_prompt.md'])
# El Markdown editado es la única fuente del texto: jamás recuperar un borrador anterior.
md=OUT/'Capitulos_6_y_7.md'
if not md.exists():raise FileNotFoundError('Falta el documento canónico de capítulos 6 y 7.')
report=md.read_text()
renderer=markdown.Markdown(extensions=['tables','toc','fenced_code'],extension_configs={'toc':{'permalink':False}})
body=renderer.convert(report)
css='body{margin:0;background:#edf1f5;color:#233044;font:17px/1.65 Georgia,serif}main{max-width:1050px;margin:28px auto;background:white;padding:48px 64px;box-shadow:0 5px 25px #20304718}h1,h2,h3,h4,nav{font-family:system-ui,sans-serif;line-height:1.3}h1{font-size:30px}h2{margin-top:60px;border-top:3px solid #187e81;padding-top:24px}h3{margin-top:38px;color:#175d69}h4{margin-top:26px}img{display:block;max-width:100%;height:auto;margin:28px auto 8px}table{border-collapse:collapse;width:100%;font:14px/1.5 system-ui,sans-serif;display:block;overflow-x:auto;margin:24px 0}td,th{padding:10px 12px;border-bottom:1px solid #ccd8df;text-align:left}th{background:#e6f1f1}tr:nth-child(even){background:#f6f8fa}a{color:#086a80}code{font-size:.88em;overflow-wrap:anywhere}nav{background:#edf5f5;padding:18px;border-radius:8px;font-size:14px}.toc ul{padding-left:20px}p{orphans:3;widows:3}@media(max-width:700px){main{margin:0;padding:25px 18px}body{font-size:16px}h1{font-size:25px}}@media print{body{background:white;font-size:11pt}main{margin:0;padding:0;box-shadow:none;max-width:none}nav{display:none}h2{break-before:page}h2,h3,h4{break-after:avoid}img{max-height:210mm}a{color:inherit;text-decoration:none}}'
date_match=re.search(r'Versión documental: (\d+) de (\w+) de (\d{4})',report)
assert date_match, 'Falta la fecha documental.'
day,month,year=date_match.groups()
months={'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'septiembre':9,'octubre':10,'noviembre':11,'diciembre':12}
doc_date=f'{year}-{months[month]:02d}-{int(day):02d}'
nav=f'<nav><strong>Reporte para tesis · {day} de {month} de {year}</strong> · <a href="Capitulos_6_y_7.md">Markdown</a> · <a href="../analisis_final_20261109/Resultados_experimento_final.html">Explorar resultados</a><details><summary>Contenido del reporte</summary>{renderer.toc}</details></nav>'
html='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Capítulos 6 y 7 · GPT v1.9 · Experimento GPSR</title><style>'+css+'</style></head><body><main>'+nav+body+'</main></body></html>'
(OUT/'Reporte_tesis.html').write_text(html)
manifest={'date':doc_date,'gpt_prompt_version':M['selection']['gpt_prompt_version'],'selected_results':M['selected_results'],'semantic_status':M['status'],'policy':'Markdown canónico editado por el usuario; solo se generan HTML, figuras y metadatos. Inferencias y dictámenes sin modificaciones.','sources':{str(p.relative_to(ROOT)):sha(p) for p in dict.fromkeys(sources)},'outputs':{str(p.relative_to(OUT)):sha(p) for p in OUT.rglob('*') if p.is_file() and p.name not in ['manifest_reporte.json','verificacion.json'] and '__pycache__'not in p.parts}}
(OUT/'manifest_reporte.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'words':len(report.split()),'date':doc_date,'gpt_prompt_version':M['selection']['gpt_prompt_version'],'figures':len(figs)+1,'canonical_markdown_preserved':True},ensure_ascii=False))
