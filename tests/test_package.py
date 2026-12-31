import json
from pathlib import Path
import unittest
from zipfile import ZipFile

import yaml


ROOT = Path(__file__).resolve().parents[1]
P = ROOT / 'reflexion'
S = P / 'skills/reflexion'
FILES = {'LICENSE', 'plugin.json', '.codex-plugin/plugin.json', 'assets/reflexion.svg',
         'skills/reflexion/SKILL.md', 'skills/reflexion/references/methode.md',
         'skills/reflexion/references/erhebung.md', 'skills/reflexion/references/analyse.md',
         'skills/reflexion/scripts/auswertung.py'}


class Package(unittest.TestCase):
    def test_metadata(self):
        main = json.loads((P/'plugin.json').read_text())
        compat = json.loads((P/'.codex-plugin/plugin.json').read_text())
        self.assertEqual(main['$schema'], 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json')
        self.assertEqual(main['name'], P.name)
        ui = main['extensions']['com.openai']['interface']
        self.assertEqual(ui['displayName'], 'Reflexion – Means-End Chain')
        self.assertLessEqual(len(ui['shortDescription']), 30)
        for key in ('composerIcon', 'logo'):
            self.assertTrue((P/ui[key]).is_file())
        self.assertEqual(compat['interface'], ui)
        self.assertEqual(compat['skills'], './skills')
        for key in ('name', 'version', 'description'):
            self.assertEqual(compat[key], main[key])

    def test_discovery_metadata(self):
        manifest = json.loads((P/'plugin.json').read_text())
        overlay = json.loads((P/'.codex-plugin/plugin.json').read_text())
        citation = yaml.safe_load((ROOT/'CITATION.cff').read_text())
        keywords = manifest['keywords']
        self.assertTrue(all(isinstance(term, str) and term.strip() for term in keywords))
        self.assertEqual(len(keywords), len({term.casefold().strip() for term in keywords}))
        self.assertTrue({'laddering', 'Bedürfnisanalyse', 'лэддеринг'} <= set(keywords))
        for key in ('keywords', 'repository', 'homepage'):
            self.assertEqual(manifest[key], overlay[key])
        self.assertEqual(manifest['repository'], citation['repository-code'])
        self.assertEqual(manifest['version'], citation['version'])
        self.assertCountEqual(keywords, citation['keywords'])

    def test_method(self):
        prefix, header, body = (S/'SKILL.md').read_text().split('---', 2)
        self.assertFalse(prefix)
        info = yaml.safe_load(header)
        self.assertEqual(info['name'], S.name)
        self.assertTrue(info['description'].strip())
        for term in ('references/methode.md', 'Hypothese', 'Essenz', 'Rückprüfung', 'Stopp'):
            self.assertIn(term, body)
        ref = (S/'references/methode.md').read_text()
        for term in ('LadderingTheoy_original.pdf', 'bootcamp_bootleg.pdf#page=23',
                     'Implikationsmatrix', 'Hypothese', 'Wie', 'Warum'):
            self.assertIn(term, ref)

    def test_distribution(self):
        version = json.loads((P/'plugin.json').read_text())['version']
        with ZipFile(ROOT/f'dist/Reflexion-{version}.zip') as z:
            self.assertIsNone(z.testzip())
            self.assertCountEqual(z.namelist(), ['reflexion/'+p for p in FILES])
            for path in FILES:
                self.assertEqual(z.read('reflexion/'+path), (P/path).read_bytes())

    def test_workflow(self):
        skill = (S/'SKILL.md').read_text()
        for file in ('erhebung.md','methode.md','analyse.md'):
            self.assertIn('references/'+file, skill)
        for word in ('Bedürfnis', 'Warum', 'Wie', 'Bedeutung', 'auswertung.py'):
            self.assertIn(word, skill)
        self.assertIn("nicht zwingend ändern oder den Versand verhindern", skill)
        self.assertEqual((S/'references/erhebung.md').read_text().count('### '),6)
        for code in ('A-D','N-D','A-I','N-I','N-O'):
            self.assertIn(code,(S/'references/analyse.md').read_text())

    def test_stanford_figure(self):
        # Originalabbildung, Druckseite 20. Beide Richtungen separat prüfen.
        text = (S/'references/methode.md').read_text()
        nodes = {}
        for line in text.splitlines():
            if line.startswith('| ') and len(line.split('|')[1].strip()) == 1:
                key, need, up, down = map(str.strip, line.split('|')[1:-1])
                self.assertNotIn(key, nodes)
                self.assertTrue(need)
                nodes[key] = (up, down)
        self.assertEqual(set(nodes), set('GHONPSZMVEKB'))
        self.assertEqual(nodes['G'][0], 'Spitze')
        expected = {'GH','GO','HN','HP','NS','PZ','PM','OV','OE','VK','EB'}
        self.assertEqual({up+k for k,(up,_) in nodes.items() if k != 'G'}, expected)
        self.assertEqual({k+c for k,(_,down) in nodes.items() if down != 'offen'
                          for c in down.split(', ')}, expected)

    def test_license(self):
        self.assertEqual((P/'LICENSE').read_bytes(), (ROOT/'LICENSE').read_bytes())
        for path in ('plugin.json', '.codex-plugin/plugin.json'):
            self.assertEqual(json.loads((P/path).read_text())['license'], 'LicenseRef-Stromdesigner-Creator-1.0')

    def test_tree_layout(self):
        skill = (S/'SKILL.md').read_text()
        tree = skill.split('```text\n', 1)[1].split('```', 1)[0].splitlines()
        # Eine gemeinsame Frage, vollständiger erster Zweig, dann der offene zweite.
        self.assertEqual([line.lstrip(' │├└─').split()[0] for line in tree],
                         ['A0','F1','A1a','F2','A2','F3','A3','F4','A4','A1b','F5','[offen'])
        self.assertTrue(tree[2].startswith('    ├── A1a'))
        self.assertTrue(all(line.startswith('    │') for line in tree[3:9]))
        self.assertTrue(tree[6].endswith('↩ A1a'))
        self.assertTrue(tree[8].endswith('↩ A0'))
        self.assertTrue(tree[9].startswith('    └── A1b'))
        self.assertTrue(tree[10].startswith('        └── F5'))
