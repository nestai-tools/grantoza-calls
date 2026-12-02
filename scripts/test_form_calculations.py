"""Check the calculated field operations used by prepared Grantoza calls."""
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools/grantoza/skills/grants/scripts'))
from grouped_forms import Form


class CalculationTests(unittest.TestCase):
    def test_map_uses_source_value_and_preserves_blank_input(self):
        form = object.__new__(Form)
        form.issues = []
        form.value = Mock(side_effect=['PL', '', 'other'])
        field = dict(operacja='mapuj', pole='Q-001', mapa={'PL': 'Polska'})

        self.assertEqual(form.calculate(field, None), 'Polska')
        self.assertEqual(form.calculate(field, None), '')
        self.assertEqual(form.issues, [])
        self.assertEqual(form.calculate(field, None), '')
        self.assertEqual(len(form.issues), 1)

    def test_unresolved_calculation_has_no_result(self):
        form = object.__new__(Form)
        self.assertEqual(form.calculate(dict(operacja='nieustalone'), None), '')

    def test_unknown_calculation_remains_an_error(self):
        form = object.__new__(Form)
        with self.assertRaisesRegex(ValueError, 'Nieznana operacja'):
            form.calculate(dict(operacja='unsupported'), None)
