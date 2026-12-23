import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from presentation import duration, band, public_label
from assess import assess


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

    def test_strip(self):
        for scale in (1, 1000):
            label = dict(rate_text="18.1",breakdown=[dict(calories=v*scale) for v in (19,811,687,693)])
            public_label(label)
            self.assertEqual(label["strip"]["counts"],[0,8,6,6])
            self.assertEqual(len(label["strip"]["rows"]),2)
            self.assertNotIn("extra_calories",label["strip"])
            self.assertEqual(label["intensity"],"High")

    def test_bands(self):
        for rate, mark in [(11.9,"🟦"),(12,"🟩"),(16,"🟨"),(25,"🟥")]:
            self.assertEqual(band(rate)[0],mark)
        section=self.report["results"][0]["sections"]
        self.assertIn("🟨 High",section)
        self.assertNotIn(".png",section)

    def test_no_color(self):
        data=self.report["inputs"]
        result=assess(dict(data,style=2))["results"][0]
        self.assertFalse(result["priced"]["label"]["strip"]["rows"])
        self.assertNotIn("🟨",result["sections"])
