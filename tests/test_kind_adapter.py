"""Tipos explícitos a través del adaptador y CLIPS, sin modelos."""
import json
import unittest
from pathlib import Path

from experiments.common import INITIAL_STATE, ROOT
from experiments.symbolic import SymbolicPlanner
from experiments.validation import goals_issues, plan_issues
from experiments.vendor.goal_adapter import GoalParser


CASES = json.loads((Path(__file__).parent/'fixtures/kind_development.json').read_text())


def inspect_case(planner, case):
    adapted, facts = planner.adapt(case['goals'])
    plan, details = planner.extract(planner.plan(facts, INITIAL_STATE))
    ops = [(p['action'], p['params'][0]) for p in plan if p['step'] >= 1001]
    issues = goals_issues(case['goals']) + plan_issues(plan)
    if [g['kind'] for g in adapted] != case['kinds']:
        issues.append('adapted kinds differ')
    for kind, fact in zip(case['kinds'], facts):
        if f'(kind {kind})' not in fact:
            issues.append('fact kind differs')
    for operation in case['required']:
        if tuple(operation) not in ops:
            issues.append(f'missing operation: {operation}')
    for action in case['forbidden_actions']:
        if any(a == action for a, _ in ops):
            issues.append(f'forbidden action: {action}')
    if not details['planning_done'] or details['remaining_goals'] or details['unsupported_goal']:
        issues.append('incomplete planning')
    return dict(case_id=case['id'], goals=case['goals'], adapted=adapted,
                facts=facts, plan=plan, issues=issues, passed=not issues)


class KindAdapterTests(unittest.TestCase):
    def test_twelve_development_cases(self):
        planner = SymbolicPlanner([ROOT/'vendor/goals_planning.clp'])
        try:
            for case in CASES:
                with self.subTest(case=case['id']):
                    result = inspect_case(planner, case)
                    self.assertEqual(result['issues'], [])
        finally:
            planner.close()

    def test_legacy_goals_without_kind_keep_inference(self):
        goals = GoalParser().parse_many(json.dumps(['find(Water)', 'find(robin)', 'guide(robin, to=office)']))
        self.assertEqual([g.kind for g in goals], ['person', 'person', 'person'])

    def test_invalid_explicit_kind_is_rejected(self):
        for kind in ('', 'robot'):
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                GoalParser().parse_many(json.dumps([f'find(apple, kind={kind})']))

    def test_explicit_object_is_not_overridden_by_context(self):
        # Even contradictory context must not silently change the declared type.
        case = dict(goals=['find(apple, kind=object)', 'guide(apple, to=office)'],
                    kinds=['object', 'person'], required=[['find_object', 'apple_1']],
                    forbidden_actions=['find_person'], id='TYPE-CONFLICT')
        planner = SymbolicPlanner([ROOT/'vendor/goals_planning.clp'])
        try:
            result = inspect_case(planner, case)
            # The contradictory task has no semantic verdict here; check typing only.
            self.assertEqual(result['issues'], [
                'goal 2: kind_action_conflict: guide requires person, but apple is object'])
        finally:
            planner.close()
