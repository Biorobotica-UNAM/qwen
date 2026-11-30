"""Diagnóstico de entidades; no adapta acciones ni declara éxito semántico."""
from qwen_gpsr.domain.goal_schema import parse_goals


LOCATION_ALIASES = {'bedside table': 'side table', 'side table': 'side table', 'side tables': 'side table'}


def entity_key(goals, *, object_case=True, location_aliases=True):
    parsed = parse_goals(goals)

    def spaces(value):
        return value.replace('_', ' ')

    def location(value):
        value = spaces(value)
        return LOCATION_ALIASES.get(value, value) if location_aliases else value

    objects = {spaces(g.target).casefold() for g in parsed if g.entity_kind == 'object'}
    persons = {spaces(g.target).casefold() for g in parsed if g.entity_kind == 'person'}
    result = []
    for goal in parsed:
        args = list(goal.args)
        kwargs = dict(goal.kwargs)
        is_object = goal.entity_kind == 'object' or (
            goal.name == 'tell' and spaces(goal.target).casefold() in objects - persons)
        if args and (goal.name == 'go' or is_object):
            args[0] = location(args[0]) if goal.name == 'go' else spaces(args[0])
            if is_object and object_case:
                args[0] = args[0].casefold()
        if goal.name in {'place', 'deliver', 'guide', 'follow'}:
            for slot in {'at', 'in', 'on', 'to'} & kwargs.keys():
                kwargs[slot] = location(kwargs[slot])
        # Conserva orden, acción, kind, personas, atributos y claves de diálogo.
        result.append((goal.name, tuple(args), tuple(sorted(kwargs.items()))))
    return result


def entity_match(predicted, reference, *, object_case=True, location_aliases=True):
    if not isinstance(predicted, list) or not isinstance(reference, list):
        return False
    try:
        return entity_key(predicted, object_case=object_case, location_aliases=location_aliases) == entity_key(reference, object_case=object_case, location_aliases=location_aliases)
    except (ValueError, TypeError, AttributeError):
        return False
