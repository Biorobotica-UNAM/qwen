"""Análisis descriptivo de mensajes GPT, sin consultas ni dictámenes humanos."""
from collections import Counter, defaultdict
import re

from qwen_gpsr.domain.goal_schema import parse_goals

VERSION='gpt-nonplan-1.0-20261110'
LABELS={
    'location_catalog':'Ubicación, catálogo o alias',
    'unbound_reference':'Referente sin antecedente',
    'missing_information':'Información requerida sin especificar',
    'multiple_candidates':'Selección entre varios candidatos',
    'contradiction':'Contradicción en la solicitud',
    'unsupported_action':'Acción declarada no soportada',
    'combined_attributes':'Combinación de atributos no soportada',
    'unsupported_constraint':'Restricción o propiedad no soportada',
    'requested_selection':'Solicitud de selección de una entidad',
}


def classify_message(row, case):
    """Reglas retrospectivas explícitas; describen lo dicho, no su adecuación."""
    message=row['message'];low=message.lower();family=case['family_id']
    question='?' in low or bool(re.match(r'\s*(?:who|what|where|which|do you|did you|please specify)\b',low))
    matches=[]
    def add(category,rule,evidence):
        matches.append(dict(category=category,rule=rule,evidence=evidence))
    if 'contradict' in low:
        add('contradiction','literal_contradict',message)
    if family=='unbound_reference' and question:
        add('unbound_reference','approved_family_unbound_reference_and_question',message)
    if family=='missing_slot' and question:
        add('missing_information','approved_family_missing_slot_and_question',message)
    if family=='ambiguous_selection' and (question or 'tied' in low or 'tie-breaking' in low):
        add('multiple_candidates','approved_multiplicity_and_selection_message',message)
    action=re.search(r'walk(?:ing)? behind|open(?:ing)? (?:a )?window|switch(?:ing)? off|wash(?:ing)?|climb(?:ing)?|unlock(?:ing)?|cook(?:ing)?|charg(?:ing|e)|repair(?:ing)?',low)
    if action:
        add('unsupported_action','explicit_action_mentioned',action.group())
    combo=re.search(r'(?:gesture|pose)',low)
    if combo and 'clothing' in low:
        add('combined_attributes','gesture_or_pose_and_clothing',message)
    constraint=re.search(r'constraint|guarantee|conditional|distance|time-constrained|oldest|route|ten seconds|room is empty',low)
    if constraint:
        add('unsupported_constraint','explicit_constraint_mentioned',constraint.group())
    location=re.search(r'catalog|(?:do|did) you mean|(?:what|which)[^?]*(?:location|destination)|where[^?]*(?:pantry|place|put)|(?:location|destination)[^.]*(?:unsupported|not supported|not a supported)|unsupported[^.]*(?:location|destination)|not supported[^.]*(?:navigation|placement)',low)
    if location:
        add('location_catalog','explicit_location_or_alias_question',location.group())
    # Se aplica después de la ambigüedad documentada y del catálogo.
    selection=re.search(r'which[^?]*(?:drink|object|item|fruit|person|cup|toy)',low)
    if question and selection:
        add('requested_selection','explicit_entity_selection_question',selection.group())
    assert matches, (row['run_id'],message)
    primary=matches[0]
    return dict(version=VERSION,primary_motive=primary['category'],label=LABELS[primary['category']],
        rule=primary['rule'],evidence=primary['evidence'],all_matching_rules=matches,
        provenance='retrospective_rule_based_content_coding_with_approved_case_family',
        semantic_review='pending',is_human_verdict=False)


def prompt_catalog(prompt):
    result={}
    for title in ['Rooms','Locations','Generic placement supports']:
        found=re.search(re.escape(title)+r':\s*`([^`]+)`',prompt)
        assert found,title
        result[title]=[v.strip() for v in found.group(1).split(',')]
    return result


def reference_locations(ref):
    """Solo ubicaciones explícitas de referencias canónicas, nunca personas."""
    if ref.get('goals_ref') is None:return set()
    locations=set()
    for goal in parse_goals(ref['goals_ref']):
        if goal.name=='go' and goal.target:
            locations.add(goal.target.replace('_',' '))
        if goal.name in {'place','guide','follow'}:
            locations.update(v.replace('_',' ') for k,v in goal.kwargs.items() if k in {'at','in','on','to'})
    return locations


def analyze(rows,cases,refs,prompt,*,expected_nonplans=659,classifier=classify_message):
    gpt=[r for r in rows if r['condition_label']=='gpt_direct']
    nonplans=[r for r in gpt if r['response_kind'] in {'clarification','rejected'}]
    assert len(gpt)==1500 and len(nonplans)==expected_nonplans
    assert all(r['execution_status']=='completed' and r['validation']['response_schema_valid'] is True for r in nonplans)
    annotations={r['run_id']:classifier(r,cases[r['case_id']]) for r in nonplans}
    summary=[]
    for block in ['all','principal','composition','limits','ambiguity']:
        group=[r for r in gpt if block=='all' or cases[r['case_id']]['block']==block]
        for kind in ['clarification','rejected']:
            items=[r for r in group if r['response_kind']==kind]
            summary.append(dict(block=block,kind=kind,scheduled_attempts=len(group),nonplan_attempts=len(items),
                orders=len({r['case_id'] for r in items}),
                class_admissible=sum(r['evaluation']['response_kind_admissible'] is True for r in items),
                class_inadmissible=sum(r['evaluation']['response_kind_admissible'] is False for r in items),
                task_evaluable=sum(r['evaluation']['task_evaluable'] is True for r in items),
                human_reviews=sum(r['evaluation']['evaluation_status']=='completed' for r in items)))
    motives=[]
    for block in ['all','principal','composition','limits','ambiguity']:
        for kind in ['all','clarification','rejected']:
            group=[r for r in nonplans if (block=='all' or cases[r['case_id']]['block']==block) and (kind=='all' or r['response_kind']==kind)]
            for category,label in LABELS.items():
                selected=[r for r in group if annotations[r['run_id']]['primary_motive']==category]
                motives.append(dict(block=block,kind=kind,motive=category,label=label,attempts=len(selected),
                    orders=len({r['case_id'] for r in selected}),class_admissible=sum(r['evaluation']['response_kind_admissible'] is True for r in selected),
                    class_inadmissible=sum(r['evaluation']['response_kind_admissible'] is False for r in selected)))
    grouped=defaultdict(list)
    for r in gpt:grouped[r['case_id']].append(r)
    stability=[]
    for case,group in sorted(grouped.items()):
        chosen=[r for r in group if r['run_id'] in annotations]
        if not chosen:continue
        counts=Counter(r['response_kind'] for r in group)
        stability.append(dict(case_id=case,block=cases[case]['block'],nonplan_attempts=len(chosen),
            plans=counts['plan'],clarifications=counts['clarification'],rejections=counts['rejected'],
            technical_failures=sum(r['execution_status']!='completed' for r in group),
            different_response_kinds=len({r['response_kind'] for r in group}),
            unique_nonplan_messages=len({r['message'] for r in chosen}),
            primary_motives='|'.join(sorted({annotations[r['run_id']]['primary_motive'] for r in chosen}))))
    catalog=prompt_catalog(prompt)
    lookup={name for names in catalog.values() for name in names}
    catalog_rows=[]
    # Estos nombres se auditan literalmente en el prompt congelado. No se
    # inventa un mapa de sinónimos ni se cambia el dominio durante la campaña.
    for location in ['desk','bookshelf','pantry','kitchen table','bedside table','sink']:
        selected_cases={case for case,ref in refs.items() if cases[case]['block'] in {'principal','composition'} and location in reference_locations(ref)}
        selected=[r for r in gpt if r['case_id'] in selected_cases]
        chosen=[r for r in selected if r['run_id'] in annotations]
        catalog_rows.append(dict(location=location,literally_listed_in_prompt=location in lookup,
            catalog_sections='|'.join(k for k,values in catalog.items() if location in values),
            approved_orders=len(selected_cases),scheduled_attempts=len(selected),
            plans=sum(r['response_kind']=='plan' for r in selected),
            clarifications=sum(r['response_kind']=='clarification' for r in selected),
            rejections=sum(r['response_kind']=='rejected' for r in selected),
            technical_failures=sum(r['execution_status']!='completed' for r in selected),
            location_motive_nonplans=sum(annotations[r['run_id']]['primary_motive']=='location_catalog' for r in chosen)))
    records=[dict(run_id=r['run_id'],case_id=r['case_id'],repetition=r['repetition'],
        block=cases[r['case_id']]['block'],family=cases[r['case_id']]['family_id'],
        input=r['input_original'],kind=r['response_kind'],message=r['message'],
        admissible_classes=refs[r['case_id']]['admissible_response_classes'],
        response_kind_admissible=r['evaluation']['response_kind_admissible'],
        task_evaluable=r['evaluation']['task_evaluable'],task_fulfillment=r['evaluation']['task_fulfillment'],
        diagnosis=annotations[r['run_id']]) for r in nonplans]
    return dict(version=VERSION,
        coding_policy='Primer motivo coincidente: contradicción; referente; información faltante; multiplicidad documentada; acción; combinación de atributos; restricción; ubicación/catálogo; selección de entidad. Se guardan las demás reglas coincidentes.',
        classification_is_retrospective=True,semantic_verdicts_modified=False,catalog_cohorts_overlap=True,
        annotations=annotations,records=records,summary=summary,motives=motives,
        stability=stability,catalog=catalog,catalog_rows=catalog_rows,
        totals=dict(attempts=len(nonplans),clarifications=sum(r['response_kind']=='clarification' for r in nonplans),rejections=sum(r['response_kind']=='rejected' for r in nonplans),orders=len(stability),
            exact_unique_messages=len({r['message'] for r in nonplans}),
            class_admissible=sum(r['evaluation']['response_kind_admissible'] is True for r in nonplans),
            class_inadmissible=sum(r['evaluation']['response_kind_admissible'] is False for r in nonplans),
            always_nonplan_orders=sum(r['nonplan_attempts']==5 for r in stability),
            mixed_plan_nonplan_orders=sum(0<r['nonplan_attempts']<5 for r in stability),
            multiple_message_orders=sum(r['unique_nonplan_messages']>1 for r in stability)))
