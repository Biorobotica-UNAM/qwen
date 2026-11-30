"""Regresiones de la corrección de espacios del 10 de noviembre."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from comparacion_goals import entity_match


class EntityComparisonTests(unittest.TestCase):
    def test_locations_and_object_references(self):
        self.assertTrue(entity_match(
            ['go(living room)', 'find(rubiks cube, kind=object)', 'take(rubiks cube)', 'place(rubiks cube, at=kitchen table)'],
            ['go(living_room)', 'find(rubiks_cube, kind=object)', 'take(rubiks_cube)', 'place(rubiks_cube, at=kitchen_table)']))

    def test_object_case_remains_supported(self):
        self.assertTrue(entity_match(['find(Rubiks Cube, kind=object)'], ['find(rubiks_cube, kind=object)']))
        self.assertFalse(entity_match(['find(Rubiks Cube, kind=object)'], ['find(rubiks_cube, kind=object)'], object_case=False))

    def test_real_errors_not_hidden(self):
        pairs = [
            (['go(living room)'], ['go(bedroom)']),
            (['find(tennis ball, kind=object)'], ['find(rubiks_cube, kind=object)']),
            (['find(rubiks cube, kind=object)'], ['find(rubiks_cube, kind=person)']),
            (['find(Mary Ann, kind=person)'], ['find(Mary_Ann, kind=person)']),
            (["find(person, kind=person, gesture='waving person')"], ["find(person, kind=person, gesture='waving_person')"]),
            (['tell(current time)'], ['tell(current_time)']),
            (['go(living room)', 'go(kitchen table)'], ['go(kitchen_table)', 'go(living_room)']),
            (['place(rubiks cube, at=side tables)'], ['place(rubiks_cube, in=side_tables)']),
        ]
        for pred, ref in pairs:
            with self.subTest(pred=pred, ref=ref):
                self.assertFalse(entity_match(pred, ref))

    def test_destination_and_typed_object_tell(self):
        self.assertTrue(entity_match(['guide(Axel, to=living room)'], ['guide(Axel, to=living_room)']))
        self.assertTrue(entity_match(['find(tennis ball, kind=object)', 'tell(tennis ball)'], ['find(tennis_ball, kind=object)', 'tell(tennis_ball)']))
        self.assertFalse(entity_match(None, ['go(living_room)']))

    def test_bedside_location_alias_in_navigation(self):
        for alias in ['side table', 'side tables', 'side_table', 'side_tables']:
            with self.subTest(alias=alias):
                self.assertTrue(entity_match([f'go({alias})'], ['go(bedside_table)']))
        self.assertFalse(entity_match(['go(side tables)'], ['go(bedside table)'], location_aliases=False))

    def test_bedside_location_alias_in_destinations(self):
        for action, args in [('place','milk, at='),('place','milk, on='),('deliver','milk, to='),('guide','Axel, to='),('follow','Axel, to=')]:
            with self.subTest(action=action,args=args):
                self.assertTrue(entity_match([f'{action}({args}side tables)'], [f'{action}({args}bedside_table)']))

    def test_bedside_alias_does_not_change_other_entities_or_semantics(self):
        for pred, ref in [
            (['go(side table)'], ['go(kitchen table)']),
            (['go(side table)'], ['go(coffee table)']),
            (['find(side table, kind=object)'], ['find(bedside table, kind=object)']),
            (['find(side table, kind=person)'], ['find(bedside table, kind=person)']),
            (["find(person, kind=person, wearing='side table')"], ["find(person, kind=person, wearing='bedside table')"]),
            (['place(milk, at=side table)'], ['place(milk, in=bedside table)']),
            (['take(milk)', 'place(milk, at=side table)'], ['place(milk, at=bedside table)', 'take(milk)']),
        ]:
            with self.subTest(pred=pred,ref=ref):
                self.assertFalse(entity_match(pred,ref))


if __name__ == '__main__':
    unittest.main()
