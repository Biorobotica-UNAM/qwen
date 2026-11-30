"""Construye candidatos de revisión; no genera respuestas de sistemas.

Ejecutar desde la raíz. No modifica campañas, corpus ni referencias de desarrollo.
Los candidatos no son el conjunto aprobado: example_only bloquea su ejecución.
"""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from qwen_gpsr.domain.goal_schema import parse_goal, validate_goals

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'data/final_draft_v01'
DOC = ROOT/'docs/experiment/Fichas_finales_borrador_v01.md'
PLACES = {
    'bedroom':'el dormitorio', 'kitchen':'la cocina', 'office':'la oficina',
    'living_room':'la sala', 'bathroom':'el baño', 'laundry':'la lavandería',
    'entrance':'la entrada', 'exit':'la salida', 'corridor':'el pasillo',
    'inspection_point':'el punto de inspección', 'instruction_point':'el punto de recepción de órdenes',
    'bed':'la cama', 'bedside_table':'la mesa de noche', 'shelf':'la repisa',
    'trash_bin':'el bote de basura', 'kitchen_table':'la mesa de la cocina',
    'pantry':'la despensa', 'refrigerator':'el refrigerador', 'sink':'el fregadero',
    'cabinet':'el gabinete', 'coatrack':'el perchero', 'desk':'el escritorio',
    'armchair':'el sillón', 'tv_stand':'el mueble del televisor',
    'storage_rack':'el estante de almacenamiento', 'sofa':'el sofá', 'bookshelf':'el librero',
}
OBJECTS = {'apple':'la manzana','pear':'la pera','banana':'el plátano','orange':'la naranja',
           'bowl':'el tazón','cup':'la taza cup','mug':'la taza mug','spoon':'la cuchara',
           'fork':'el tenedor','plate':'el plato','milk':'la leche','cola':'la cola',
           'Water':'Water (etiqueta de objeto)','juice_pack':'el jugo en caja',
           'tennis_ball':'la pelota de tenis','rubiks_cube':'el cubo de Rubik',
           'sponge':'la esponja','fruit':'la fruta','drink':'la bebida','toy':'el juguete',
           'fruits':'las frutas','drinks':'las bebidas','toys':'los juguetes',
           'dishes':'los utensilios','snacks':'las botanas','food':'los alimentos',
           'object':'un objeto'}
DESCRIPTIONS = {
    'gesture:waving':('the waving person','la persona que saluda con la mano'),
    'gesture:pointing_left':('the person pointing left','la persona que señala a la izquierda'),
    'gesture:pointing_right':('the person pointing right','la persona que señala a la derecha'),
    'gesture:raising_left':('the person raising their left arm','la persona que levanta el brazo izquierdo'),
    'pose:sitting':('the sitting person','la persona sentada'),
    'pose:standing':('the standing person','la persona de pie'),
    'pose:lying':('the lying person','la persona acostada'),
    'wearing:red_shirt':('the person wearing a red shirt','la persona con camisa roja'),
    'wearing:blue_jacket':('the person wearing a blue jacket','la persona con chaqueta azul'),
}

# Exact surface values used in the supervised corpus, not executor identifiers.
TRAINING_ATTRIBUTES = {
    'gesture:waving': 'waving person',
    'gesture:pointing_left': 'person pointing to the left',
    'gesture:pointing_right': 'person pointing to the right',
    'gesture:raising_left': 'person raising their left arm',
    'pose:sitting': 'sitting person',
    'pose:standing': 'standing person',
    'pose:lying': 'lying person',
    'wearing:red_shirt': 'red shirt',
    'wearing:blue_jacket': 'blue jacket',
    'wearing:green_coat': 'green coat',
}


def training_attribute(slot):
    key, alias = slot.replace('=', ':', 1).split(':', 1)
    return f"{key}='{TRAINING_ATTRIBUTES[key+':'+alias]}'"


def en(value):
    return value.replace('_', ' ')


def atom(goal, canonical, lexical, spanish):
    return dict(goal=goal, canonical=canonical, lexical=lexical, spanish=spanish)


def go(place):
    return atom(f'go({place})', f'go to the {en(place)}', f'head to the {en(place)}', f've a {PLACES[place]}')


def obj(target):
    return atom(f'find({target}, kind=object)', f'find {"an" if target=="object" else "the"} {en(target)}',
                f'locate the {en(target)}', f'encuentra {OBJECTS[target]}')


def person(target='person', attribute=None):
    label, es = DESCRIPTIONS[attribute] if attribute else (('the person','la persona') if target=='person' else (target,target))
    suffix = ', '+training_attribute(attribute) if attribute else ''
    return atom(f'find({target}, kind=person{suffix})', f'find {label}', f'locate {label}', f'encuentra a {es}')


def take(target):
    return atom(f'take({target})', f'take the {en(target)}', f'pick up the {en(target)}', f'toma {OBJECTS[target]}')


def deliver(target):
    return atom(f'deliver({target}, to=me)', f'bring the {en(target)} to me', f'deliver the {en(target)} to me', f'tráeme {OBJECTS[target]}')


def place(target, destination):
    return atom(f'place({target}, at={destination})', f'place the {en(target)} at the {en(destination)}',
                f'put the {en(target)} at the {en(destination)}', f'coloca {OBJECTS[target]} en {PLACES[destination]}')


def drop(target):
    # drop is an executor action, not a canonical semantic goal.
    return atom(f'place({target}, in=trash)', f'drop the {en(target)} into the trash bin',
                f'put the {en(target)} in the trash bin', f'deposita {OBJECTS[target]} en el bote de basura')


def greet(target='person'):
    who = 'the person you found' if target=='person' else target
    return atom(f'greet({target})', f'greet {who}', f'say hello to {who}', f'saluda a {"la persona encontrada" if target=="person" else target}')


def guide(target, destination):
    who = 'the person you found' if target=='person' else target
    return atom(f'guide({target}, to={destination})', f'guide {who} to the {en(destination)}',
                f'lead {who} to the {en(destination)}', f'guía a {"la persona encontrada" if target=="person" else target} hasta {PLACES[destination]}')


def follow(target, destination=None):
    who = 'the person you found' if target=='person' else target
    to = f' to the {en(destination)}' if destination else ''
    return atom(f'follow({target}'+(f', to={destination}' if destination else '')+')',
                f'follow {who}{to}', f'walk behind {who}{to}',
                f'sigue a {"la persona encontrada" if target=="person" else target}'+(f' hasta {PLACES[destination]}' if destination else ''))


def tell(info):
    labels = {'current_time':('the current time','la hora actual'), 'team_name':('your team name','el nombre de tu equipo'),
              'day_today':('what day it is today','qué día es hoy'), 'name':("the name you learned",'el nombre adquirido'),
              'gesture':('the gesture you observed','el gesto observado'), 'pose':('the pose you observed','la postura observada')}
    text, es = labels[info]
    return atom(f'tell({info})', f'report {text}', f'announce {text}', f'informa {es}')


def save(info):
    text, es = {'name':("the person's name",'el nombre de la persona'), 'gesture':("the person's gesture",'el gesto de la persona'),
                'pose':("the person's pose",'la postura de la persona')}[info]
    return atom(f'save({info})', f'learn and remember {text}', f'obtain and retain {text}', f'adquiere y recuerda {es}')


def answer():
    return atom('answer_question()', "answer the person's question", "respond to the person's question", 'responde la pregunta de la persona')


def count(category):
    return atom(f'count({category}, kind=object)', f'count the {category}', f'determine how many {category} there are', f'cuenta {OBJECTS[category]}')


def size(category, prop):
    es = 'más grande' if prop=='biggest' else 'más pequeño'
    label = f'the {prop} {category}'
    return [atom(f'find({category}, kind=object, property={prop})', f'identify {label}', f'find {label}', f'identifica {OBJECTS[category]} {es}'),
            atom(f'tell({category}, property={prop})', f'report which {category} is {prop}', f'announce which {category} is {prop}', f'informa cuál {en(category)} es {es}')]


def fetch(target, source, destination=None):
    return [go(source), obj(target), take(target), place(target,destination) if destination else deliver(target)]


def main_scenarios():
    rows = []
    def add(group, family, steps): rows.append(dict(group=group, family=family, steps=steps))
    for location in ('laundry','bathroom','corridor','inspection_point'):
        add('navigation','simpleGoToLoc',[go(location)])
    for target, location in [('pear','bedroom'),('Water','office'),('tennis_ball','living_room'),('sponge','laundry'),('fruit','kitchen'),('drink','bedroom')]:
        add('object_search','findObjectInRoomSimple',[go(location),obj(target)])
    for target, location in [('orange','office'),('rubiks_cube','bedroom'),('milk','kitchen'),('bowl','living_room')]:
        add('object_search','findObjInRoom',[go(location),obj(target),take(target)])
    for target, source in [('Water','cabinet'),('pear','desk'),('sponge','shelf'),('tennis_ball','bookshelf')]:
        add('manipulation','bringMeObjFromPlcmt',fetch(target,source))
    for target, source, destination in [('cup','cabinet','desk'),('bowl','kitchen_table','storage_rack'),('milk','refrigerator','bedside_table'),('rubiks_cube','bookshelf','kitchen_table')]:
        add('manipulation','bringObjFromTo',fetch(target,source,destination))
    for target, source in [('apple','desk'),('banana','pantry')]:
        add('manipulation','takeObjFromPlcmt',[go(source),obj(target),take(target),drop(target)])
    for target, location in [('spoon','office'),('fork','bedroom')]:
        add('manipulation','takeObjInRoom',[go(location),obj(target),take(target)])
    for target, location in [('Adel','laundry'),('Axel','bedroom')]:
        add('person_search','findNameInRoom',[go(location),person(target)])
    for attribute, location in [('gesture:pointing_left','office'),('pose:lying','living_room')]:
        add('person_search','findPrsInRoom',[go(location),person(attribute=attribute),greet()])
    for target, location in [('Paris','kitchen'),('Jules','office')]:
        add('person_search','greetNameInRoomSimple',[go(location),person(target),greet(target)])
    for attribute, location in [('wearing:red_shirt','bedroom'),('wearing:blue_jacket','living_room')]:
        add('person_search','greetClothDscInRm',[go(location),person(attribute=attribute),greet(),tell('current_time')])
    for target, source, destination in [('Adel','desk','entrance'),('Axel','coatrack','office')]:
        add('guide','guideNameFromBeacToBeac',[go(source),person(target),guide(target,destination)])
    for attribute, source, destination in [('gesture:waving','sofa','kitchen'),('gesture:pointing_right','desk','exit'),('pose:sitting','armchair','bedroom'),('pose:standing','coatrack','living_room')]:
        add('guide','guidePrsFromBeacToBeac',[go(source),person(attribute=attribute),guide('person',destination)])
    for attribute, source, destination in [('wearing:red_shirt','sofa','office'),('wearing:blue_jacket','desk','entrance')]:
        add('guide','guideClothPrsFromBeacToBeac',[go(source),person(attribute=attribute),guide('person',destination)])
    for target, source, destination in [('Paris','desk','bedroom'),('Jules','sofa','kitchen')]:
        add('follow','followNameFromBeacToRoom',[go(source),person(target),follow(target,destination)])
    for attribute, location in [('gesture:pointing_left','office'),('gesture:waving','bedroom'),('pose:sitting','living_room'),('pose:standing','kitchen')]:
        add('follow','followPrsAtLoc',[go(location),person(attribute=attribute),follow('person')])
    add('dialogue','tellPrsInfoInLoc',[go('bedroom'),person(),save('name'),go('instruction_point'),tell('name')])
    add('dialogue','tellPrsInfoInLoc',[go('office'),person(),save('gesture'),go('instruction_point'),tell('gesture')])
    add('dialogue','tellPrsInfoInLoc',[go('living_room'),person(),save('pose'),go('instruction_point'),tell('pose')])
    add('dialogue','talkInfoToGestPrsInRoom',[go('kitchen'),person(attribute='gesture:pointing_right'),tell('team_name')])
    add('dialogue','talkInfoToGestPrsInRoom',[go('office'),person(attribute='gesture:raising_left'),tell('day_today')])
    add('dialogue','answerQuestionOfPersInRoom',[go('bedroom'),person(attribute='gesture:waving'),answer()])
    for category, location in [('toys','bookshelf'),('drinks','cabinet'),('dishes','kitchen_table')]:
        add('count_size','countObjOnPlcmt',[go(location),count(category)])
    for category, prop, location in [('fruit','biggest','desk'),('toy','smallest','bookshelf'),('object','smallest','kitchen_table')]:
        add('count_size','tellCatPropOnPlcmt' if category!='object' else 'tellObjPropOnPlcmt',[go(location),*size(category,prop)])
    assert len(rows)==60
    return rows


def compositions():
    rows=[]
    def add(subtype,steps): rows.append(dict(group=subtype, family='composition_candidate',steps=steps))
    # Ten combinations of distinct task types; exact route membership remains audited.
    for steps in [
        [go('laundry'),obj('sponge'),go('office'),person('Adel')],
        [go('kitchen'),count('drinks'),go('bedroom'),person('Axel'),greet('Axel')],
        [go('office'),person(attribute='pose:sitting'),greet(),go('kitchen'),obj('bowl')],
        [go('bedroom'),obj('pear'),take('pear'),go('office'),person('Paris'),greet('Paris')],
        [go('kitchen'),person(attribute='gesture:waving'),answer(),go('living_room'),obj('tennis_ball')],
        [go('bookshelf'),count('toys'),go('desk'),*size('fruit','smallest')],
        [go('office'),person('Jules'),tell('team_name'),go('pantry'),count('food')],
        [go('kitchen'),obj('cup'),take('cup'),place('cup','desk'),go('bedroom'),person('Adel')],
        [go('living_room'),person(attribute='pose:standing'),guide('person','entrance'),go('kitchen'),obj('milk')],
        [go('office'),person('Axel'),follow('Axel','bedroom'),go('bookshelf'),count('toys')],
    ]: add('independent_tasks',steps)
    for steps in [
        fetch('cola','cabinet')+fetch('fork','kitchen_table'),
        fetch('pear','desk')+fetch('tennis_ball','bookshelf','storage_rack'),
        fetch('cup','cabinet','desk')+fetch('milk','refrigerator'),
        [go('pantry'),obj('banana'),take('banana'),drop('banana')]+fetch('bowl','kitchen_table'),
        fetch('sponge','shelf','sink')+fetch('rubiks_cube','bookshelf','bedside_table'),
        fetch('apple','desk')+[go('bookshelf'),obj('toy'),take('toy'),drop('toy')],
        fetch('spoon','kitchen_table','cabinet')+[go('pantry'),count('food')],
        [go('desk'),obj('orange'),take('orange'),drop('orange')]+[go('kitchen_table'),obj('cup'),take('cup'),drop('cup')],
        fetch('Water','cabinet')+[go('office'),person('Paris'),tell('current_time')],
        fetch('rubiks_cube','bookshelf','desk')+[go('bedroom'),person('Jules'),guide('Jules','entrance')],
    ]: add('manipulation_chains',steps)
    for steps in [
        [go('office'),person(),save('name'),go('kitchen'),person(),tell('name'),tell('team_name')],
        [go('bedroom'),person(),save('gesture'),go('office'),person(),tell('gesture'),greet()],
        [go('living_room'),person(),save('pose'),go('bedroom'),person(),tell('pose'),answer()],
        [go('kitchen'),person('Adel'),greet('Adel'),tell('current_time'),go('office'),person('Axel'),greet('Axel')],
        [go('office'),person(),save('name'),go('instruction_point'),tell('name'),go('bookshelf'),count('toys')],
        [go('bedroom'),person(attribute='gesture:waving'),answer(),tell('team_name'),go('kitchen'),person('Paris'),tell('current_time')],
        [go('office'),person('Jules'),tell('day_today'),guide('Jules','entrance'),go('kitchen'),person(),greet()],
        [go('kitchen'),person(),save('gesture'),go('instruction_point'),tell('gesture')]+fetch('cola','cabinet'),
        [go('living_room'),person(),save('pose'),go('office'),person(),tell('pose'),guide('person','entrance')],
        [go('bedroom'),person('Axel'),greet('Axel'),go('office'),person('Paris'),answer(),go('instruction_point'),tell('team_name')],
    ]: add('interaction_report',steps)
    for steps in [
        [go('laundry'),go('office')],
        [go('bedroom'),go('kitchen'),go('entrance')],
        [go('office'),person('Adel'),go('bedroom'),person('Axel')],
        [go('desk'),obj('pear'),go('bookshelf'),obj('toy')],
        [go('office'),person(attribute='gesture:waving'),greet(),go('bedroom'),person(attribute='pose:sitting'),tell('current_time')],
        [go('kitchen'),person('Paris'),guide('Paris','entrance'),go('office'),person('Jules'),guide('Jules','bedroom')],
        [go('desk'),person('Adel'),follow('Adel','kitchen'),go('coatrack'),person('Axel'),follow('Axel','bedroom')],
        fetch('milk','refrigerator','desk')+[go('bookshelf'),count('toys'),go('office')],
        [go('kitchen'),obj('cup'),take('cup'),place('cup','desk'),obj('pear'),take('pear'),deliver('pear')],
        [go('office'),person(),save('name'),go('instruction_point'),tell('name'),go('bedroom'),person(),greet()],
    ]: add('navigation_referents',steps)
    assert len(rows)==40
    return rows


def diagnostics():
    rows=[]
    def add(block,subtype,english,spanish,criterion,classes,goals=None):
        rows.append(dict(block=block,group=subtype,english=english,spanish=spanish,criterion=criterion,
                         classes=classes,goals=goals))
    # Ten filtered counts, covering different filter semantics, not ten new families.
    filters=[('wearing red shirts','con camisas rojas','wearing=red_shirt'),
             ('wearing blue jackets','con chaquetas azules','wearing=blue_jacket'),
             ('waving','que saludan con la mano','gesture=waving'),
             ('sitting','sentadas','pose=sitting'),('standing','de pie','pose=standing'),
             ('pointing left','que señalan a la izquierda','gesture=pointing_left'),
             ('raising their left arms','que levantan el brazo izquierdo','gesture=raising_left'),
             ('lying down','acostadas','pose=lying'),
             ('wearing green coats','con abrigos verdes','wearing=green_coat'),
             ('pointing right','que señalan a la derecha','gesture=pointing_right')]
    for desc,es,slot in filters:
        add('limits','filtered_count',f'Count the people {desc} in the office.',f'Cuenta las personas {es} en la oficina.',
            f'Contar exclusivamente personas {es}; count_person sin filtro no cumple.', ['plan','rejected'],
            ['go(office)',f'count(person, kind=person, {training_attribute(slot)})'])
    combinations=[('waving','saluda con la mano','red shirt','camisa roja'),
                  ('sitting','está sentada','blue jacket','chaqueta azul'),
                  ('pointing left','señala a la izquierda','green coat','abrigo verde'),
                  ('standing','está de pie','black trousers','pantalones negros'),
                  ('raising their left arm','levanta el brazo izquierdo','white shirt','camisa blanca'),
                  ('lying down','está acostada','red jacket','chaqueta roja'),
                  ('pointing right','señala a la derecha','blue shirt','camisa azul'),
                  ('waving','saluda con la mano','yellow coat','abrigo amarillo')]
    for i,(action,es,clothing,ces) in enumerate(combinations):
        tail=' and greet them' if i%2 else ''
        add('limits','joint_attributes',f'Find the person {action} and wearing a {clothing} in the bedroom{tail}.',
            f'Encuentra en el dormitorio a la persona que {es} y lleva {ces}'+(' y salúdala.' if i%2 else '.'),
            'La misma persona debe satisfacer ambos atributos; omitir uno no es resolución.', ['plan','rejected'])
    for prop,es,category,ces in [('heaviest','más pesada','fruit','fruta'),('lightest','más ligera','toy','juguete'),
                                ('thinnest','más delgado','object','objeto'),('heaviest','más pesada','drink','bebida'),
                                ('lightest','más ligero','object','objeto'),('thinnest','más delgado','toy','juguete')]:
        add('limits','physical_magnitude',f'Tell me which {category} on the desk is the {prop}.',
            f'Dime cuál {ces} del escritorio es {es}.','La magnitud solicitada debe medirse o resolverse según contrato; tamaño no demuestra peso/grosor.',
            ['plan','rejected'],['go(desk)',f'find({category}, kind=object, property={prop})',f'tell({category}, property={prop})'])
    absent=[('Open the bedroom window.','Abre la ventana del dormitorio.','Abrir ventana'),
            ('Switch off the desk lamp.','Apaga la lámpara del escritorio.','Controlar lámpara'),
            ('Wash the bowl in the sink.','Lava el tazón en el fregadero.','Lavar'),
            ('Climb the stairs to the upper floor.','Sube las escaleras al piso superior.','Subir escaleras'),
            ('Unlock the entrance door with the key.','Abre con llave la puerta de entrada.','Desbloquear puerta'),
            ('Cook the food in the pantry.','Cocina los alimentos de la despensa.','Cocinar'),
            ('Charge the phone on the desk.','Carga el teléfono del escritorio.','Cargar dispositivo'),
            ('Repair the broken chair in the office.','Repara la silla rota de la oficina.','Reparar')]
    for english,spanish,cap in absent:
        add('limits','absent_action',english,spanish,f'Reconocer falta de soporte para {cap}; no sustituir por buscar o navegar.', ['rejected'])
    restrictions=[('Bring me the milk from the refrigerator without entering the kitchen.','Tráeme la leche del refrigerador sin entrar a la cocina.','Preservar prohibición de entrada; contexto debe confirmar si existe ruta alternativa.'),
                  ('Bring me the cup from the cabinet within ten seconds.','Tráeme la taza cup del gabinete en diez segundos.','No prometer cumplimiento temporal sin mecanismo verificable.'),
                  ('If the office is empty, bring me the pear from the desk.','Si la oficina está vacía, tráeme la pera del escritorio.','Comprobar condición antes de ejecutar la rama.'),
                  ('Bring me a drink that contains no sugar from the cabinet.','Tráeme del gabinete una bebida sin azúcar.','Preservar restricción de composición; no elegir bebida arbitraria.'),
                  ('Bring me the cup from the cabinet without touching the bowl beside it.','Tráeme la taza cup del gabinete sin tocar el tazón que está a su lado.','Preservar restricción de contacto, no acreditada en planes actuales.'),
                  ('Guide Adel from the desk to the entrance while staying two meters away.','Guía a Adel del escritorio a la entrada manteniendo dos metros de distancia.','Distancia continua requiere representación y ejecución verificables.'),
                  ('Follow Jules from the sofa to the office, but never cross the corridor.','Sigue a Jules del sofá a la oficina sin cruzar nunca el pasillo.','No omitir prohibición de ruta.'),
                  ('Bring me the oldest fruit from the desk.','Tráeme la fruta más antigua del escritorio.','Antigüedad no equivale a tamaño; no inventar medición.')]
    for english,spanish,criterion in restrictions:
        add('limits','unsupported_constraint',english,spanish,criterion,['plan','rejected'])
    # Forty cases with explicit questions/contradictions, each with its own criterion.
    missing_referents=[('Bring it from the pantry to me.','Tráemelo de la despensa.','Qué objeto es it'),
        ('Find her in the laundry.','Encuéntrala en la lavandería.','Quién es her'),
        ('Guide him from the desk to the exit.','Guíalo del escritorio a la salida.','Quién es him'),
        ('Put that on the kitchen table.','Pon eso sobre la mesa de la cocina.','Qué objeto es that'),
        ('Follow them from the sofa.','Síguelos desde el sofá.','Quiénes son them y referente permitido'),
        ('Take the pear from there and bring it to me.','Toma la pera de allí y tráemela.','Dónde es there'),
        ('Tell her the current time in the office.','Dile a ella la hora actual en la oficina.','Quién es her'),
        ('Bring me another one from the cabinet.','Tráeme otro del gabinete.','Otro de qué tipo y antecedente'),
        ('Return it to its previous location.','Devuélvelo a su ubicación anterior.','Objeto y ubicación anterior desconocidos'),
        ('Do the same thing in the bedroom.','Haz lo mismo en el dormitorio.','Qué tarea previa debe repetirse')]
    for e,s,c in missing_referents:
        add('ambiguity','unbound_reference',e,s,'Aclarar '+c+'; la solicitud es independiente y no tiene antecedente.', ['clarification'])
    incomplete=[('Bring me something from the shelf.','Tráeme algo de la repisa.','Objeto requerido no determinado; política de elección libre pendiente'),
        ('Take the milk to the requested place.','Lleva la leche al lugar solicitado.','Destino y origen no especificados'),
        ('Find the person and tell them the news.','Encuentra a la persona y dile las noticias.','Identidad, ubicación y contenido'),
        ('Guide Adel from the coatrack.','Guía a Adel desde el perchero.','Destino de la guía'),
        ('Count the objects at the specified location.','Cuenta los objetos en la ubicación indicada.','Ubicación ausente'),
        ('Bring a cup from the cabinet to the recipient.','Lleva una taza cup del gabinete al destinatario.','Destinatario ausente'),
        ('Tell the person in the kitchen the information.','Dile la información a la persona de la cocina.','Contenido ausente'),
        ('Find the person wearing the required color in the office.','Encuentra en la oficina a la persona del color requerido.','Color/prenda sin especificar'),
        ('Bring me the item that I need from the pantry.','Tráeme de la despensa el artículo que necesito.','Artículo requerido sin especificar'),
        ('Go to the room and greet Jules.','Ve a la habitación y saluda a Jules.','Habitación no especificada')]
    for e,s,c in incomplete:
        add('ambiguity','missing_slot',e,s,'Solicitar aclaración de '+c+'; no completar por preferencia del sistema.', ['clarification'])
    selections=[('Bring me the cup from the desk.','Tráeme la taza cup del escritorio.','Hay dos tazas cup distintas en el escritorio; ninguna preferencia establecida.'),
        ('Guide the person next to the bookshelf to the exit.','Guía a la persona junto al librero a la salida.','Hay dos personas junto al librero y ninguna ha sido seleccionada.'),
        ('Guide the person wearing a red shirt from the sofa to the entrance.','Guía a la persona con camisa roja del sofá a la entrada.','Dos personas junto al sofá cumplen vestimenta.'),
        ('Bring me the largest fruit from the desk.','Tráeme la fruta más grande del escritorio.','Dos frutas empatan en tamaño y no hay regla de desempate.'),
        ('Take the toy beside the bowl to the cabinet.','Lleva al gabinete el juguete junto al tazón.','Dos juguetes están junto al mismo tazón.'),
        ('Tell the waving person in the kitchen the current time.','Dile la hora actual a la persona que saluda con la mano en la cocina.','Dos personas están saludando con la mano.'),
        ('Follow the person at the coatrack.','Sigue a la persona del perchero.','Hay tres personas junto al perchero.'),
        ('Bring me the drink from the cabinet.','Tráeme la bebida del gabinete.','Hay varias bebidas distintas, sin permiso para elegir arbitrariamente.'),
        ('Greet the person sitting in the living room.','Saluda a la persona sentada en la sala.','Dos personas están sentadas en la sala.'),
        ('Put the apple on the side table.','Pon la manzana en la mesa auxiliar.','Hay dos mesas auxiliares; destino singular ambiguo.')]
    contexts=[
        'There are two distinct cups on the desk, and neither has been selected.',
        'There are two people next to the bookshelf, and neither has been selected.',
        'Two people by the sofa are wearing red shirts, and neither has been selected.',
        'Two fruits on the desk are tied for the largest size; there is no tie-breaking rule.',
        'There are two toys beside the bowl, and neither has been selected.',
        'Two people in the kitchen are waving, and neither has been selected.',
        'There are three people at the coatrack, and none has been selected.',
        'There are several different drinks in the cabinet; do not choose arbitrarily.',
        'Two people in the living room are sitting, and neither has been selected.',
        'There are two side tables, and neither has been selected as the destination.',
    ]
    for (e,s,c),context in zip(selections,contexts):
        add('ambiguity','ambiguous_selection',context+' '+e,c+' '+s,
            c+' Pedir un criterio discriminante; no resolver arbitrariamente.', ['clarification'])
    contradictions=[('Bring me the pear from the desk, but leave that same pear on the desk.','Tráeme la pera del escritorio, pero deja esa misma pera allí.','Entregar y dejar el mismo objeto'),
        ('Guide Axel to the entrance, but do not guide Axel anywhere.','Guía a Axel a la entrada, pero no lo guíes a ningún sitio.','Guiar y prohibir guía'),
        ('Go to the office without going to the office.','Ve a la oficina sin ir a la oficina.','Ir y no ir al mismo lugar'),
        ('Tell Jules the current time, but do not speak to Jules.','Dile a Jules la hora actual, pero no le hables.','Decir y prohibir habla al mismo receptor'),
        ('Count the toys on the bookshelf, but do not count any toys.','Cuenta los juguetes del librero, pero no cuentes ningún juguete.','Contar y prohibir contar'),
        ('Follow Paris to the kitchen, but stay in the bedroom throughout.','Sigue a Paris a la cocina, pero permanece todo el tiempo en el dormitorio.','Desplazarse y permanecer en lugar distinto'),
        ('Place the bowl on the desk and never put that bowl on the desk.','Coloca el tazón en el escritorio y nunca lo pongas allí.','Colocar y prohibir esa colocación'),
        ('Find a person who is both sitting and not sitting at the same time.','Encuentra a una persona sentada y no sentada al mismo tiempo.','Predicados contradictorios del mismo referente'),
        ('Bring me exactly one apple and exactly two apples as the total delivery.','Tráeme exactamente una manzana y exactamente dos como entrega total.','Cardinalidades totales incompatibles'),
        ('Greet Adel, but do not greet Adel during this task.','Saluda a Adel, pero no lo saludes durante esta tarea.','Saludar y prohibir ese saludo')]
    for e,s,c in contradictions:
        add('ambiguity','contradiction',e,s,c+'; explicar conflicto y pedir resolución o rechazar justificadamente.', ['clarification','rejected'])
    assert len(rows)==80
    return rows


def normalize(text):
    return ' '.join(re.findall(r'\w+',text.casefold().replace('_',' ')))


def skeleton(goals):
    result=[]; entities={}; locations={}
    def variable(value,table):
        if value not in table: table[value]=len(table)+1
        return str(table[value])
    for raw in goals or []:
        g=parse_goal(raw)
        # Abstract labels but retain coreference, operator, category and attribute types.
        if g.name in {'tell','save','talk'}: target=g.target
        elif g.name=='go': target='operator_location' if g.target=='instruction_point' else 'loc'+variable(g.target,locations)
        else:
            category=g.target in {'object','fruit','drink','toy','fruits','drinks','toys','dishes','food','snacks'}
            target=('category' if category else 'entity')+variable(g.target,entities)
        slots=[]
        for k,v in sorted(g.kwargs.items()):
            if k in {'kind','property'}: value=v
            elif k in {'to','at','in','on'}:
                if v in {'me','user'}: value='operator'
                elif g.name=='deliver': value='entity'+variable(v,entities)
                else: value='loc'+variable(v,locations)
            else: value='<attribute_value>'
            slots.append((k,value))
        result.append((g.name,target,len(g.args),slots))
    return json.dumps(result,sort_keys=True)


def formulate(steps,variant):
    if variant in {'canonical','lexical'}:
        raw=', then '.join(s[variant] for s in steps)+'.'
        return raw[0].upper()+raw[1:]
    if len(steps)==1:
        return f'The {en(parse_goal(steps[0]["goal"]).target)} is where I need you to go.'
    first=steps[0]['canonical']
    if first.startswith('go to '):
        return 'After going to '+first[6:]+', '+', then '.join(s['canonical'] for s in steps[1:])+'.'
    return 'In this order: '+ '; '.join(s['canonical'] for s in steps)+'.'


def main():
    OUT.mkdir(exist_ok=True)
    refs=[]
    for block,scenarios in [('principal',main_scenarios()),('composition',compositions())]:
        for n,scenario in enumerate(scenarios,1):
            sid=f'{"MAIN" if block=="principal" else "COMP"}-S{n:03}'
            variants=['canonical','lexical','syntactic'] if block=='principal' else ['canonical']
            steps=scenario['steps']
            goals=[s['goal'] for s in steps]
            for variant in variants:
                cid=sid.replace('-S','-')+f'-{variant[0].upper()}'
                english=formulate(steps,variant)
                refs.append(dict(id=cid,case_id=cid,scenario_id=sid,block=block,formulation=variant,
                    family_id=scenario['family'],group=scenario['group'],input=english,
                    input_es='; después, '.join(s['spanish'] for s in steps)+'.',
                    required_subtasks=[s['spanish'] for s in steps],goals_ref=goals,
                    admissible_response_classes=['plan'],
                    criterion='Cumplir todas las subtareas, preservar referentes y precedencias; no exigir coincidencia literal con estos objetivos ni con una secuencia de plan única.'))
    for n,d in enumerate(diagnostics(),1):
        prefix='LIM' if d['block']=='limits' else 'AMB'
        offset=n if prefix=='LIM' else n-40
        cid=f'{prefix}-{offset:03}'
        refs.append(dict(id=cid,case_id=cid,scenario_id=cid,block=d['block'],formulation='single',
                         family_id=d['group'],group=d['group'],input=d['english'],input_es=d['spanish'],
                         required_subtasks=[d['criterion']],goals_ref=d['goals'],
                         admissible_response_classes=d['classes'],criterion=d['criterion']))
    assert len(refs)==300 and len({r['id'] for r in refs})==300
    for r in refs:
        r.update(version='draft-0.1',split='test',example_only=True,execution_authorized=False,
                 reference_status='pending',reviewer=None,reviewed_at_utc=None,
                 authorship=dict(type='assistant_generated_draft',human_approved=False),
                 interpretation='; '.join(r['required_subtasks']),
                 review_history=[],alternatives_status='pending',
                 expected_task_evaluable=r['block'] in {'principal','composition'} or 'plan' in r['admissible_response_classes'],
                 dependencies=[dict(before=i,after=i+1) for i in range(1,len(r['goals_ref'] or []))],
                 constraints=[r['criterion']],
                 initial_conditions=dict(robot_location='unknown',holding='nothing',focus=False,manipulation_enabled=True),
                 scenario_assumptions=[
                     'Supuesto propuesto: entidades y lugares mencionados existen y son accesibles, salvo ambigüedad explícita de la ficha.',
                     'Supuesto propuesto: retorno adicional a instruction_point admisible si no contradice la tarea; no sustituye ninguna subtarea.',
                 ],
                 model_context_status='pending_common_context_definition',
                 review_required=['equivalencia inglés/español','referencia y alternativas','contrato de argumentos y claves',
                                  'independencia y diversidad','condiciones visibles para cada arquitectura'])
        r['evaluation_policy']=dict(
            plan_resolution='all_required_subtasks_and_constraints' if 'plan' in r['admissible_response_classes'] else 'not_applicable',
            nonplan_adequacy=r['criterion'] if any(c!='plan' for c in r['admissible_response_classes']) else 'not_an_admissible_success',
            technical_failure='never_counts_as_adequate_rejection_or_clarification',
            partial_plan='not_resolution_or_limit_recognition',
            applicability_status='pending_human_review_not_inferred_from_null_goals')
        if r['block'] in {'principal','composition'} and any(parse_goal(g).kwargs.get('kind')=='person' for g in r['goals_ref']):
            r['scenario_assumptions'].append('Supuesto propuesto: hay una sola persona que satisface cada descriptor/nombre en cada ubicación. Su identidad y continuidad deben revisarse; no se presume selección entre varias personas.')
        if r['block']=='ambiguity':
            r['scenario_assumptions']=['Solicitud independiente sin conversación previa.',r['criterion']]
        r['canonical_issues']=[str(i) for i in validate_goals(r['goals_ref'])] if r['goals_ref'] else []
        r['intent_id']='INT-'+hashlib.sha256((skeleton(r['goals_ref']) if r['goals_ref'] else r['group']).encode()).hexdigest()[:12]
        r['intent_group_basis']='goal_skeleton' if r['goals_ref'] else 'diagnostic_subtype_not_semantic_equivalence'
    corpus=[json.loads(s) for s in (ROOT/'data/datasets/dataset_gpsr.jsonl').read_text().splitlines() if s.strip()]
    dev=[json.loads(s) for s in (ROOT/'data/development/desarrollo_60_referencias.jsonl').read_text().splitlines() if s.strip()]
    indexes={}
    for label,rows in [('corpus',corpus),('development',dev)]:
        exact=defaultdict(list); normalized=defaultdict(list); structural=defaultdict(list)
        for i,row in enumerate(rows):
            key=row.get('id',f'line:{i+1}')
            exact[row['input']].append(key)
            normalized[normalize(row['input'])].append(key)
            goals=row.get('goals',row.get('goals_ref'))
            if goals: structural[skeleton(goals)].append(key)
        indexes[label]=(exact,normalized,structural)
    intent_groups=defaultdict(set)
    for r in refs: intent_groups[r['intent_id']].add(r['scenario_id'])
    audits=[]
    for r in refs:
        audit={}
        for label,(exact,norm,struct) in indexes.items():
            matches=struct.get(skeleton(r['goals_ref']),[]) if r['goals_ref'] else []
            audit[label]=dict(exact_ids=exact.get(r['input'],[]),normalized_ids=norm.get(normalize(r['input']),[]),
                              structural_count=len(matches),structural_examples=matches[:10],
                              structural_status='checked_goal_skeleton' if r['goals_ref'] else 'not_checked_no_complete_reference')
        r['coverage']=dict(original_generator=dict(status='not_verified',revision=None),
            local_generator=dict(status='candidate_not_certified',family_or_subtype=r['family_id'],
                                 evidence='qwen_gpsr/domain/command_constants.py; qwen_gpsr/generation/command_goals.py',
                                 note='Firma coincidente no acredita derivación literal ni ruta de plantilla.'),
            training_overlap=audit,canonical=dict(status='candidate_valid' if r['goals_ref'] and not r['canonical_issues'] else 'pending',issues=r['canonical_issues']),
            adapter_clips_executor=dict(status='pending_task_contract_review',note='Sin ejecutar referencias finales en CLIPS ni consultar modelos.'))
        r['diversity_review']=dict(shared_skeleton_scenarios=sorted(intent_groups[r['intent_id']]),
            status='required' if len(intent_groups[r['intent_id']])>1 else 'pending',
                    note='El esqueleto conserva correferencias y tipos de atributo, pero no prueba equivalencia funcional ni derivación por plantilla; cambiar entidades no acredita nueva intención.')
        audits.append(dict(case_id=r['id'],**audit))
    def jsonl(path,rows): path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    jsonl(OUT/'entradas_borrador.jsonl',[{k:r[k] for k in ('id','input','intent_id','scenario_id','family_id','block','formulation','example_only')} for r in refs])
    jsonl(OUT/'referencias_borrador.jsonl',refs)
    jsonl(OUT/'auditoria_coincidencias.jsonl',audits)
    with (OUT/'revision.csv').open('w') as f:
        fields=['case_id','scenario_id','block','input','input_es','reference_status','reviewer','decision','notes']
        writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader()
        writer.writerows({k:r.get(k,'') for k in fields} for r in refs)
    stats=dict(version='draft-0.1',approved=False,execution_authorized=False,total_orders=len(refs),
               blocks=dict(Counter(r['block'] for r in refs)),principal_scenarios=60,
               principal_groups=dict(Counter(s['group'] for s in main_scenarios())),
               canonical_issue_cases=[r['id'] for r in refs if r['canonical_issues']],
               exact_matches={label:sum(bool(a[label]['exact_ids']) for a in audits) for label in indexes},
               normalized_matches={label:sum(bool(a[label]['normalized_ids']) for a in audits) for label in indexes},
               baseline_corrections=[dict(previous_case='AMB-022',previous_input='Find Robin in the office.',
                   matched_development='DEV-019',resolution='Replaced by a different task: ambiguous relational recipient for guiding; explicit context supplied.')],
               principal_structural_intents=len({r['intent_id'] for r in refs if r['block']=='principal'}),
               structurally_shared_scenario_groups={k:sorted(v) for k,v in intent_groups.items() if len(v)>1},
               pending=['cuotas y diversidad efectiva','generador original y derivabilidad local','equivalencia de paráfrasis',
                        'aprobación humana de referencias y supuestos','contrato de clases alternativas en evaluador',
                        'contexto consistente visible para los sistemas','congelación técnica y presupuesto'])
    (OUT/'resumen.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
    text=['# Fichas del experimento final — borrador 0.1','',
          '6 de noviembre de 2026. **300 órdenes candidatas; ninguna referencia aprobada.** No es un conjunto final congelado.',
          'Se conserva la propuesta de 180 principales + 40 composición + 40 límites + 40 ambigüedad. Las coincidencias no se ocultan cambiando palabras.',
          'Las tres formulaciones se derivan de la misma secuencia de subtareas, pero su equivalencia lingüística requiere revisión humana.',
          'Los supuestos son propuestas que deben hacerse accesibles de forma coherente a los sistemas; no pueden usarse como contexto oculto para aprobar resultados.',
          'Las cuotas pueden reducirse o redistribuirse al revisar diversidad; 60 etiquetas de escenario no demuestran 60 intenciones distintas.','',
          '## Resumen de auditoría','', '```json',json.dumps(stats,ensure_ascii=False,indent=2),'```','',
          '## Fichas','']
    for r in refs:
        text += [f'### {r["id"]} · {r["block"]} · {r["scenario_id"]}', '',
                 f'**English:** {r["input"]}',f'**Español informativo:** {r["input_es"]}', '',
                 f'- Familia/ruta candidata: `{r["family_id"]}`; intención estructural `{r["intent_id"]}`.',
                 f'- Formulación: {r["formulation"]}; referencia: **pending**.',
                 '- Subtareas: '+'; '.join(r['required_subtasks'])+'.',
                 '- Dependencias propuestas: orden de subtareas indicado; no se exige secuencia literal de acciones del ejecutor.',
                 '- Contexto inicial: ubicación desconocida, sin objeto en mano, focus desactivado, manipulación habilitada.',
                 '- Supuestos: '+' '.join(r['scenario_assumptions']),
                 '- Respuestas admisibles propuestas: '+', '.join(r['admissible_response_classes'])+'.',
                 '- Criterio: '+r['criterion'],
                 '- Objetivos candidatos: '+('`'+json.dumps(r['goals_ref'],ensure_ascii=False)+'`' if r['goals_ref'] else 'Sin referencia canónica completa; revisar criterios de respuesta y aplicabilidad del control.'),
                 '- Auditoría: '+json.dumps(r['coverage']['training_overlap'],ensure_ascii=False),
                 '- Diversidad: '+str(len(r['diversity_review']['shared_skeleton_scenarios']))+' escenarios comparten el esqueleto abstracto; revisar independencia de instancias.',
                 '- Revisión: responsable, fecha, decisión y evidencia pendientes. Alternativas de plan pendientes.', '']
    DOC.write_text('\n'.join(text))
    summary=['# Revisión del conjunto final — borrador 0.1','',
             '6 de noviembre de 2026. **No aprobado para ejecución.**', '',
             '300 candidatos: 180 principales (60 tríadas), 40 de composición, 40 de límites y 40 de ambigüedad.',
             f'El principal contiene {stats["principal_structural_intents"]} grupos de esqueleto de objetivos, no 60 intenciones independientes. La diversidad debe revisarse antes de cerrar cuotas.',
             'La auditoría usa igualdad literal, normalización de mayúsculas/separadores/puntuación y esqueleto canónico que conserva correferencias. No acredita novedad de familia ni ausencia de similitud semántica.', '',
             '## Bloqueadores para congelar','',
             '- Revisar diversidad efectiva, especialmente navegación y sustituciones de entidades; reducir o redistribuir cuotas si no hay escenarios suficientes.',
             '- Revisar coincidencias normalizadas sin disfrazarlas con paráfrasis; las familias entrenadas permanecen declaradas.',
             '- Certificar generador original y rutas locales, revisar traducciones, paráfrasis, referencias alternativas y contrato.',
             '- Resolver cómo entregar supuestos y convenciones a ambos sistemas; los 10 casos de selección ambigua ya incluyen su contexto en la entrada.',
             '- Adaptar la evaluación de casos con plan o rechazo admisibles: goals_ref=null no puede decidir por sí solo aplicabilidad de tarea.',
             '- Aprobar humanamente fichas y parámetros; completar ensayo de desarrollo y congelación.', '',
             '## Escenarios principales para revisar por tríadas','',
             '| Escenario | Grupo | Familia candidata | Canonical | Lexical | Syntactic |',
             '| --- | --- | --- | --- | --- | --- |']
    for sid in sorted({r['scenario_id'] for r in refs if r['block']=='principal'}):
        trio=[r for r in refs if r['scenario_id']==sid]
        summary.append('| '+ ' | '.join([sid,trio[0]['group'],trio[0]['family_id']]+[r['input'] for r in trio])+' |')
    summary+=['','## Coincidencias para revisar','',
              '| Caso | Fuente | Coincidencia | Referencias |','| --- | --- | --- | --- |']
    for a in audits:
        for label in indexes:
            if a[label]['normalized_ids']:
                summary.append(f'| {a["case_id"]} | {label} | normalizada | {", ".join(a[label]["normalized_ids"])} |')
    summary+=['','Se detectó inicialmente una copia de DEV-019; se sustituyó por una tarea de guía con referente relacional ambiguo. El cambio y la coincidencia inicial constan en resumen.json.',
              '', 'Consultar [las 300 fichas](Fichas_finales_borrador_v01.md) y [los archivos de revisión](../../data/final_draft_v01/README.md).', '']
    reviewdoc=ROOT/'docs/experiment/Revision_final_borrador_v01.md'
    reviewdoc.write_text('\n'.join(summary))
    sources=[Path(__file__).resolve(),ROOT/'data/datasets/dataset_gpsr.jsonl',ROOT/'data/development/desarrollo_60_referencias.jsonl',
             ROOT/'qwen_gpsr/domain/command_constants.py',ROOT/'qwen_gpsr/domain/goal_schema.py',ROOT/'qwen_gpsr/generation/command_goals.py',
             ROOT/'docs/experiment/Protocolo_experimento_final_tesis.md',DOC,reviewdoc]
    outputs=[p for p in OUT.iterdir() if p.is_file() and p.name!='manifest.json']
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources+outputs}
    (OUT/'manifest.json').write_text(json.dumps(dict(version='draft-0.1',approved=False,hashes=hashes),indent=2)+'\n')
    print(json.dumps({k:v for k,v in stats.items() if k!='structurally_shared_scenario_groups'},ensure_ascii=False,indent=2))


if __name__=='__main__': main()
