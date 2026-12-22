import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate


class LabelTests(unittest.TestCase):
    def test_rounded_midpoint_and_reference(self):
        out = evaluate({"work": [[10, 15, 10]], "operations": [2]})
        self.assertEqual(out["label"]["headline"], 130)
        self.assertEqual(out["label"]["reference_pct"], 6.5)
        self.assertEqual(out["shorter"]["total_calories"], 100)
        self.assertEqual(out["longer"]["total_calories"], 150)

    def test_small_and_fixed_totals(self):
        for mins in (0.01, 0.25, 1.0, 5.5, 10.1):
            out = evaluate({"work": [[mins, mins, 10]], "operations": [1]})
            self.assertAlmostEqual(out["label"]["headline"], mins * 10)
            self.assertAlmostEqual(sum(row["calories"] for row in out["label"]["breakdown"]),
                                   mins * 10)

    def test_input_validation(self):
        for bad in (None, [], [1, 1], [1.5], [True], [0], [5], ["3"]):
            with self.assertRaises(ValueError):
                evaluate({"work": [[2, 3, 10]], "operations": bad})

    def test_exclusive_charges_with_overlapping_work(self):
        data = {"orientation": [1, 2, 5],
                "work": [[3, 5, 15, 3, 2], [4, 6, 10, 2, 2], [3, 7, 10, 3, 3]]}
        plain = evaluate(data)
        self.assertNotIn("label", plain)
        profiled = evaluate(dict(data, operations=[3, 3, 4]))
        label = profiled.pop("label")
        self.assertEqual(plain, profiled)
        self.assertEqual(sum(r["percent"] for r in label["breakdown"]), 100)
        self.assertEqual(sum(r["calories"] for r in label["breakdown"]), label["headline"])
        self.assertEqual([r["present"] for r in label["breakdown"]],
                         [True, False, False, True, True])

    def test_examples_render_the_actual_label(self):
        for path in (ROOT / "examples").glob("*.md"):
            text = path.read_text(encoding="utf8")
            public = text.split("\n---\n")[0]
            data = json.loads(re.search(r"^`(\{.*\})`$", text, re.M)[1])
            label = evaluate(data)["label"]
            self.assertEqual(public.splitlines()[2], f"# {label['headline']:,} cognitive calories")
            self.assertNotIn("Purpose fit", public)
            self.assertIn("What drives the effort?", public)
            self.assertEqual(public.count("\n|---"), 1)
            strip = label["strip"]
            for line in strip["rows"]:
                self.assertIn(line, public)
            for mark, row in zip(strip["marks"], label["breakdown"]):
                pct = "<1" if row["present"] and not row["percent"] else row["percent"]
                self.assertIn(f"| {mark} {row['display']} | {row['calories']:,} | {pct}% |", public)
            self.assertEqual(sum(r["percent"] for r in label["breakdown"]), 100)
            self.assertEqual(sum(r["calories"] for r in label["breakdown"]), label["headline"])
