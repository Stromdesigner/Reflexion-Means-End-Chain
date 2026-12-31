"""Künstliche Rechenbeispiele, keine Befragungsdaten."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/'reflexion/skills/reflexion/scripts/auswertung.py'


def daten(*folgen):
    return {'codes': dict(a='A', b='C', c='C', d='V'),
            'leitern': [{'person': person, 'folge': list(folge)}
                        for person, folge in folgen]}


class Auswertung(unittest.TestCase):
    def run_cli(self, data, *args, fail=False):
        result = subprocess.run([sys.executable, '-B', str(SCRIPT), '-', '--schwellen', '1', '2', *args],
                                input=json.dumps(data), capture_output=True, text=True, timeout=10)
        if fail:
            self.assertEqual(result.returncode, 2, result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_matrix(self):
        out = self.run_cli(daten(('p', 'abcd')))
        self.assertEqual(out['summen'], [3, 3])
        self.assertEqual(out['matrix']['a']['d'], [0, 1])
        self.assertEqual(out['matrix']['b']['c'], [1, 0])
        self.assertEqual(out['eingang']['d'], [1, 2])
        self.assertEqual(out['ausgang']['c'], [1, 0])
        self.assertEqual(out['karten'][1]['abdeckung'], 0)

    def test_person(self):
        x = daten(('1', 'abd'), ('1', 'abd'), ('1', 'ad'), ('2', 'acd'))
        self.assertEqual(self.run_cli(x)['matrix']['a']['d'], [1, 3])
        out = self.run_cli(x, '--modus', 'person')
        self.assertEqual(out['matrix']['a']['d'], [1, 1])
        self.assertEqual(out['matrix']['a']['b'], [1, 0])

    def test_force_five_types(self):
        x = daten(('1', 'abcd'), ('2', 'ac'), ('3', 'ac'), ('4', 'bcd'),
                  ('5', 'bcd'), ('6', 'abc'), ('7', 'ab'))
        x['karte'] = [['a','b'], ['b','c'], ['c','d']]
        graph = self.run_cli(x)['manuell'][1]
        self.assertEqual(graph['typen']['a']['b'], 'A-D')
        self.assertEqual(graph['typen']['a']['c'], 'N-D')
        self.assertEqual(graph['typen']['b']['d'], 'N-I')
        self.assertEqual(graph['typen']['a']['d'], 'N-O')
        x['karte'] = [['a','b'], ['b','d']]
        self.assertEqual(self.run_cli(x)['manuell'][1]['typen']['b']['d'], 'A-I')

    def test_aggregate_is_not_individual(self):
        x = daten(('1', 'ab'), ('2', 'bcd'))
        graph = self.run_cli(x, '--basis', 'direkt')['karten'][0]
        self.assertEqual(graph['abdeckung'], 1)
        self.assertEqual(graph['pfade'][0]['exakte_leitern'], 0)
        self.assertEqual(graph['pfade'][0]['belegte_paare'], 4)
        self.assertEqual(graph['pfade'][0]['moegliche_paare'], 6)
        self.assertEqual(graph['pfade'][0]['summen'], [3, 1])

    def test_cycle(self):
        out = self.run_cli(daten(('1','abc'), ('2','acb')))
        self.assertIn('fehler', out['karten'][0])
        self.assertNotIn('pfade', out['karten'][0])
        self.assertNotIn('fehler', out['karten'][1])

    def test_no_unsupported_edges(self):
        x = daten(('1','ab'))
        x['karte'] = [['b','d']]
        self.run_cli(x, fail=True)

    def test_invalid(self):
        for case in (daten(), daten(('p','aba')), daten(('p','db')), daten(('p','ax')),
                     daten(('', 'ab')), {'leitern': ['xx']}, daten(('p',''))):
            self.run_cli(case, fail=True)

    def test_unfinished_and_singleton(self):
        out = self.run_cli(daten(('1','a')))
        self.assertEqual(out['summen'], [0, 0])
        self.assertIsNone(out['karten'][0]['abdeckung'])
        self.assertEqual(out['karten'][0]['pfade'], [])

    def test_per_type(self):
        x = daten(('1', 'abd'), ('1', 'abd'), ('1', 'ad'), ('2', 'acd'))
        out = self.run_cli(x, '--modus', 'person-typ')
        self.assertEqual(out['matrix']['a']['d'], [1, 2])
        self.assertEqual(out['matrix']['a']['b'], [1, 0])

    def test_unmapped_and_mixed(self):
        graph = self.run_cli(daten(('p', 'abd')))['karten'][1]
        self.assertFalse(any(graph['typen'].values()))
        graph = self.run_cli(daten(('p', 'abd'), ('q', 'ad')))['karten'][1]
        self.assertEqual(graph['typen']['a']['d'], 'gemischt')

    def test_combinations(self):
        keys = list('a1234567z')
        data = {'codes': {k: 'C' for k in keys},
                'leitern': [{'person':'p', 'folge': keys}]}
        data['codes'].update(a='A', z='V')
        paths = self.run_cli(data)['karten'][0]['pfade']
        self.assertEqual(len(paths), 128)
        self.assertEqual(sum(p['exakte_leitern'] for p in paths), 1)

    def test_documented_example(self):
        sample = Path(__file__).resolve().parents[1]/'examples/leitern.json'
        result = self.run_cli(json.loads(sample.read_text()), '--basis', 'direkt')
        self.assertEqual(result['summen'], [5, 4])
        self.assertEqual(result['ohne_wert'], 1)
        self.assertEqual(result['matrix']['A1']['V1'], [0, 1])
        first, second = result['karten']
        self.assertEqual(first['pfade'][0]['exakte_leitern'], 1)
        self.assertFalse(second['pfade'])
        self.assertAlmostEqual(second['abdeckung'], 6/9)
