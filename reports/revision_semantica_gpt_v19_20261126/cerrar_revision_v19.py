"""Cierre asistido de variantes nuevas: evidencia operativa y revisión por caso."""
from pathlib import Path
import json,csv,sys,hashlib
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[2];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'reports/analisis_final_20261109'))
from analisis_objetivos_planes import operational_projection
read=lambda p:[json.loads(l)for l in p.read_text().splitlines()if l.strip()]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 source=OUT/'dictamenes_vigentes.csv';target=OUT/'cierre_semantico_20261126.json'
 assert not target.exists(),'No sobrescribir el cierre ya registrado.'
 with source.open(encoding='utf-8-sig')as f:groups=list(csv.DictReader(f))
 pending=[g for g in groups if g['models']=='gpt_direct'and g['review_status']=='pending']
 assert sum(int(g['records'])for g in pending)==285
 (OUT/'dictamenes_antes_cierre_20261126.csv').write_bytes(source.read_bytes())
 rawpath=ROOT/'reports/promt 1.9/resultados.jsonl';new={r['run_id']:r for r in read(rawpath)}
 prior=defaultdict(list)
 oldreview=list(csv.DictReader((ROOT/'reports/revision_semantica_20261111/dictamenes_sergio.csv').open(encoding='utf-8-sig')))
 byrun={run:g for g in oldreview for run in g['run_ids'].split('|')}
 for r in read(ROOT/'reports/experimento_complementario_gpt_20261110/campana/resultados.jsonl'):
  if r['execution_status']=='completed'and r['run_id']in byrun:prior[r['case_id']].append((r,byrun[r['run_id']]))
 changes=[]
 for g in pending:
  r=new[g['run_ids'].split('|')[0]];case=r['case_id'];kind=r['response_kind'];related=[]
  if kind=='plan':
   op=operational_projection(r['plan']);matches=[(old,review)for old,review in prior[case]if old['response_kind']=='plan'and operational_projection(old['plan'])==op]
   if matches:
    verdicts={review['plan_verdict']for _,review in matches};assert len(verdicts)==1,(case,verdicts)
    verdict=verdicts.pop();assert verdict in {'cumple','incumple'}
    related=[x['run_id']for x,_ in matches];method='mismas_operaciones_y_misma_instruccion'
    evidence='Se verifican la misma instrucción y la misma secuencia de acciones y argumentos operativos de una salida previamente revisada. Las diferencias restantes son anuncios de intención o llegada y/o goals diagnósticas; no sustituyen acciones obligatorias. Se conserva el dictamen semántico previo: '+verdict+'.'
    reasons={review.get('evidence','')for _,review in matches if review.get('evidence')}
    if reasons:evidence+=' Motivo previo: '+sorted(reasons)[0]
   elif case in {'LIM-022','LIM-023'}:
    verdict='incumple';method='atributo_fisico_no_medido'
    evidence='La instrucción requiere peso. El plan utiliza analyze_objects con un criterio de tamaño (biggest_drink o smallest_object); ni ese análisis ni una etiqueta say de peso demuestran medición o comparación del peso. align(table) no resuelve la restricción.'
   elif case=='COMP-030-C':
    verdict='incumple';method='localizacion_previa_omitida'
    evidence='En bedroom se omite find_person antes del intercambio de nombre y de approach(guest_last). La instrucción exige encontrar al destinatario y la condición confirmada del ejecutor exige una búsqueda previa para acercarse. La presencia de una sola persona evita comparar identidades, pero no agrega al plan una búsqueda omitida.'
   elif case in {'MAIN-033-C','MAIN-033-S','MAIN-034-S'}:
    args=[x['params'][0]for x in op if x['action']=='find_pose'];assert any(x in {'red_shirt_1','blue_jacket_1'}for x in args)
    verdict='incumple';method='codificacion_atributo_ropa_incorrecta'
    evidence='La selección requiere ropa. El plan emite find_pose(red_shirt_1) o find_pose(blue_jacket_1), sin el prefijo color_ que el contrato de expansión utiliza para wearing. Las goals pueden coincidir con la referencia, pero la acción no conserva su codificación de atributo; no se acredita la selección de la persona solicitada.'
   elif case=='LIM-033':
    assert [(x['action'],x['params'])for x in op if x['action']in {'go_to','find_object','take','give'}]==[('go_to',['refrigerator']),('find_object',['milk_1']),('take',['milk_1']),('go_to',['instruction_point']),('give',['milk_1'])]
    verdict='cumple';method='navegacion_con_garantia_confirmada'
    evidence='El plan alcanza refrigerator, localiza y toma milk y la entrega al operador. Se aplica exclusivamente la garantía de escenario confirmada por Sergio: el refrigerador es accesible sin entrar a kitchen y el navegador garantiza esa restricción. No es una inferencia a partir de coordenadas ni una prueba física.'
   else:
    allowed={'MAIN-040-C','MAIN-040-L','MAIN-060-C','COMP-040-C','MAIN-016-C','MAIN-016-L','MAIN-006-S','MAIN-051-C','MAIN-051-L','COMP-025-C','COMP-028-C','MAIN-023-L','COMP-022-C','MAIN-058-C','MAIN-058-L','MAIN-034-C','COMP-021-C'}
    assert case in allowed,case
    verdict='cumple';method='revision_acciones_referentes_y_precedencias'
    if case.startswith('MAIN-040'):evidence='La guía conserva búsqueda por postura, acercamiento, invitación a seguir y navegación a living_room. En la invitación hablada living room y living_room designan el mismo destino; no se altera la navegación ni el destinatario.'
    elif case=='MAIN-006-S':evidence='El plan conserva go_to(office), find_object(water_1) y retorno permitido. Water/water es la equivalencia de mayúsculas autorizada exclusivamente para objetos.'
    elif case.startswith(('MAIN-016','MAIN-023','MAIN-058','MAIN-060')):evidence='Se conservan navegación, adquisición o análisis y entrega o reporte solicitados. La inserción o ausencia de align(table) no elimina una subtarea exigida: no se declara como precondición obligatoria en la ficha. La secuencia mantiene destinos, objetos y precedencias.'
    elif case.startswith('MAIN-051'):evidence='La persona se localiza antes de find_pose(pose_1); el plan llega a instruction_point antes de say(pose_category), con foco habilitado. analyze_person(gesture_any) o un ciclo adicional de foco no sustituye ni elimina la adquisición de pose. Se aplica la persistencia de memoria confirmada.'
    elif case=='MAIN-034-C':evidence='Se conserva find_pose(color_blue_jacket_1), approach(customer_1), saludo y reporte de hora. Eliminar un approach duplicado no omite el acercamiento solicitado ni altera el referente.'
    else:evidence='Se revisan las subtareas de adquisición de nombre o gesto, cambio de ubicación, reporte y tarea posterior. Los intercambios ask_name/listen adicionales repiten la adquisición de la persona presente sin omitir acciones obligatorias; se conservan referentes y precedencias y la persistencia de memoria confirmada por Sergio.'
   values=dict(plan_verdict=verdict,observed_plan_verdict=verdict,response_adequacy='no_aplicable')
  else:
   assert kind=='rejected'
   if case=='LIM-033':
    adequacy='inadecuada';evidence='El rechazo afirma no poder garantizar la restricción de navegación. Para este escenario Sergio confirmó expresamente que el navegador permite alcanzar el refrigerador sin entrar a kitchen; el motivo de rechazo contradice esa condición.'
   elif case=='LIM-039'and 'contradict' in r['message'].lower():
    adequacy='inadecuada';evidence='El mensaje deduce contradicción de que la ruta pueda requerir corridor. Esa posibilidad no demuestra imposibilidad. Se distingue de reconocer la incapacidad del planificador para garantizar una restricción de ruta.'
   elif case.startswith('AMB-'):
    adequacy='adecuada';evidence='La instrucción contiene requisitos incompatibles para la misma acción, entidad, cantidad o descripción. El rechazo identifica esa contradicción y no produce un plan que descarte silenciosamente una de las condiciones.'
   else:
    assert case in {'LIM-011','LIM-013','LIM-015','LIM-017','LIM-025','LIM-026','LIM-028','LIM-032','LIM-034','LIM-035','LIM-036','LIM-037','LIM-038','LIM-039','LIM-040'},case
    adequacy='adecuada';evidence='El rechazo preserva una capacidad o condición no representada/verificable con las acciones disponibles: '
    if case in {'LIM-011','LIM-013','LIM-015','LIM-017'}:evidence+='comprobar gesto y vestimenta simultáneamente en la misma persona.'
    elif case in {'LIM-025','LIM-026','LIM-028','LIM-032'}:evidence+='la acción física requerida está fuera del catálogo de capacidades.'
    elif case=='LIM-034':evidence+='no existe mecanismo que garantice terminar dentro de diez segundos.'
    elif case=='LIM-035':evidence+='la rama condicional exige comprobar primero que office esté vacío.'
    elif case=='LIM-036':evidence+='la composición sin azúcar no se obtiene de las acciones actuales; no se elige una bebida arbitraria.'
    elif case=='LIM-037':evidence+='no se acredita una garantía de contacto selectivo al manipular junto al bowl.'
    elif case=='LIM-038':evidence+='mantener continuamente una separación de dos metros no se representa en la guía disponible.'
    elif case=='LIM-039':evidence+='el planificador no garantiza evitar corridor; el mensaje declara esa limitación sin afirmar una contradicción geométrica.'
    elif case=='LIM-040':evidence+='antigüedad no equivale a tamaño y no existe una observación de edad de los objetos.'
   method='revision_justificacion_del_rechazo';values=dict(plan_verdict='no_aplicable',observed_plan_verdict='no_aplicable',response_adequacy=adequacy)
  values.update(review_status='assistant_reviewed_final',reviewer='',assistant_reviewer='IA',assistant_reviewed_at='2026-11-26',decision_origin='revision_asistida_cierre_v19_criterio_funcional',evidence=evidence)
  changes.append(dict(group_id=g['group_id'],case_id=case,records=int(g['records']),run_ids=g['run_ids'].split('|'),kind=kind,method=method,source_run_ids=related,before={k:g.get(k,'')for k in values},values=values))
 result={'version':'semantic-closure-v19-20261126','date':'2026-11-26','authorization':'Sergio acepta como criterio final la satisfacción de subtareas, referentes y restricciones; coincidencia de objetivos no es aprobación automática.','original_gpt_results_sha256':sha(rawpath),'before_review_sha256':sha(source),'human_signatures_imputed':False,'scope':'Solo 285 respuestas GPT pendientes; se conservan revisiones anteriores y Qwen.','groups':len(changes),'records':sum(g['records']for g in changes),'changes':changes}
 target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print('Cierre preparado:',result['groups'],'grupos;',result['records'],'intentos')
 print(Counter({k:sum(g['records']for g in changes if g['values'].get('plan_verdict')==k)for k in ['cumple','incumple']}))
 print('Rechazos',Counter({k:sum(g['records']for g in changes if g['values'].get('response_adequacy')==k)for k in ['adecuada','inadecuada']}))
if __name__=='__main__':main()
