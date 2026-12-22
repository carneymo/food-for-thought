import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from presentation import duration
from assess import assess, charts


class Compact(unittest.TestCase):
    def setUp(self):
        self.report = assess(json.loads((ROOT/'references/example.json').read_text()))

    def test_duration(self):
        for minutes, label in [(0.1,'<15 sec'),(.5,'30 sec'),(.9,'1 min'),(4.9,'5 min'),
                               (26.3,'25 min'),(59,'1 hr'),(74,'1 hr 15 min'),(122,'2 hr')]:
            self.assertEqual(duration(minutes), label)

    def test_numeric_fallback(self):
        result = self.report['results'][0]
        self.assertNotRegex(result['sections'],r'[█░#]{4}|[0-9]+\.[0-9]+ min')
        self.assertIn('**',result['sections'])
        self.assertIn('range',result['priced']['label'])
        self.assertNotIn('–',result['time'])

    @unittest.skipUnless(importlib.util.find_spec('PIL'),'Pillow optional')
    def test_png(self):
        from PIL import Image
        result = self.report['results'][0]
        with tempfile.TemporaryDirectory() as d:
            charts(self.report,Path(d))
            if 'chart_error' in result and 'font' in result['chart_error']:
                self.skipTest('No matching local fonts')
            with Image.open(result['chart']) as img:
                self.assertEqual(img.format,'PNG')
                self.assertIn((173,66,20),[rgb for _, rgb in img.getcolors(100000)])
            self.assertNotIn('chart',self.report['results'][1])
