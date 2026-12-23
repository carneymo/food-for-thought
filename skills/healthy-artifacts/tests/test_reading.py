import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from reading import assess, markdown, peaks, scale_for


class ReadingTests(unittest.TestCase):
    def setUp(self):
        guide = (ROOT / "references/reading-reports.md").read_text(encoding="utf8")
        self.source = json.loads(guide.split("```json")[1].split("```")[0])["books"][0]

    def test_short_peak_vs_total(self):
        book = assess(self.source)
        a, b = book["rows"]
        self.assertGreater(a["cost"], b["cost"])
        self.assertLess(a["rate"], b["rate"])
        self.assertEqual(peaks(book["rows"]), {0, 1})
        self.assertEqual(book["serving"]["words"], 6900)
        self.assertEqual(book["label"]["headline"], 390)

    def test_parts_no_double_count(self):
        b = assess(dict(self.source, parts=[["All", 2]]))
        self.assertEqual(b["label"], assess(self.source)["label"])
        self.assertAlmostEqual(b["parts"][0]["rate"], (28.5*8+7*22.5)/35.5, places=4)
        for bad in [[["First",1]], [["All",3]], [["One",1],["Two",1]]]:
            with self.assertRaises(ValueError):
                assess(dict(self.source, parts=bad))

    def test_unknown_words_and_escaped_pipe(self):
        ch = self.source["chapters"][1]
        ch.update(words=None, title="A | B")
        book = assess(self.source)
        self.assertIsNone(book["serving"]["words"])
        text = io.StringIO()
        with contextlib.redirect_stdout(text):
            markdown([book], True)
        self.assertIn(r"A \| B", text.getvalue())
        self.assertIn("Extreme | **22.5**", text.getvalue())
        self.assertNotIn("###.", text.getvalue())

    def test_scale_across_books(self):
        first = assess(self.source)
        self.source["chapters"][1]["steps"] = [[5,10,4,5]]
        self.assertEqual(scale_for([first, assess(self.source)]), 66)

    def test_refuse_duplicate_orientation(self):
        self.source["chapters"][1]["steps"].insert(0, [0.2,0.4,0,[1,1,1,1]])
        with self.assertRaises(ValueError):
            assess(self.source)

    @unittest.skipUnless(importlib.util.find_spec("reportlab"), "Optional PDF dependency")
    def test_single_and_multi_page(self):
        from reading_pdf import Report
        book = assess(self.source)
        single = Report([book])
        self.assertTrue(single.finish().startswith(b"%PDF"))
        self.assertEqual(single.page, 2)
        long_book = assess(dict(self.source, chapters=self.source["chapters"]*40))
        compare = Report([book, long_book])
        self.assertTrue(compare.finish().rstrip().endswith(b"%%EOF"))
        self.assertGreaterEqual(compare.page, 5)
