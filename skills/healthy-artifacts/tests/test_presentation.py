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
            label = dict(rate_text="18.1",headline=2210*scale,breakdown=[dict(calories=v*scale) for v in (19,811,687,693)])
            public_label(label)
            self.assertEqual(label["strip"]["counts"],[1,28,23,23])
            self.assertEqual(len(label["strip"]["rows"]),5)
            self.assertNotIn("extra_calories",label["strip"])
            self.assertEqual(label["intensity"],"High")

    def test_bands(self):
        for rate, mark in [(11.9,"🟦"),(12,"🟩🟩"),(15.9,"🟩🟩"),(16,"🟨🟨🟨"),(20,"🟨🟨🟨"),(20.1,"🟥🟥🟥🟥")]:
            self.assertEqual(band(rate)[0],mark)
        section=self.report["results"][0]["sections"]
        self.assertIn("| Intensity | Cal/min |",section)
        self.assertNotIn("🟦 Low",section)
        self.assertNotIn(".png",section)

    def test_no_color(self):
        data=self.report["inputs"]
        result=assess(dict(data,style=2))["results"][0]
        self.assertFalse(result["priced"]["label"]["strip"]["rows"])
        self.assertNotIn("🟨",result["sections"])

    def test_size_and_cap(self):
        for cost, size in [(3,1),(50,5),(150,15),(155,16),(300,30),(750,75),(751,75),(9000,75)]:
            label = dict(rate_text="10",headline=cost,breakdown=[dict(calories=v) for v in [cost,0,0,0]])
            public_label(label)
            rows = label["strip"]["rows"]
            self.assertEqual("".join(rows).replace(" ",""), "🟦"*size)
            self.assertTrue(all(len(r.replace(" ",""))<=15 for r in rows))

    def test_book_strip_uses_serving(self):
        label = dict(rate_text="10", headline=3000,long_form={"headline":300},
                     breakdown=[dict(calories=v) for v in [0,1500,0,1500]])
        public_label(label)
        self.assertEqual(label["long_form"]["strip"]["counts"],[0,15,0,15])
        self.assertEqual(sum(label["strip"]["counts"]),75)
