import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from calculate import evaluate


class StripTests(unittest.TestCase):
    def label(self, count, **options):
        return evaluate(dict(work=[[count, count, 10]], operations=[2], **options))["label"]

    def test_width_and_groups(self):
        for n in (5, 15, 30, 45, 60, 90):
            strip = self.label(n)["strip"]
            self.assertEqual(len(strip["rows"]), (n + 14) // 15)
            self.assertEqual(" ".join(strip["rows"]).split(), ["🟩" * 5] * (n // 5))
            self.assertEqual(strip["extra_calories"], 0)

    def test_same_cost_and_composition_in_each_style(self):
        model = dict(orientation=[1, 1, 10], work=[[n, n, 10] for n in (3, 4, 4, 3)],
                     operations=[1, 2, 3, 4])
        original = evaluate(model)["label"]
        for style in (0, 1, 2):
            label = evaluate(dict(model, style=style))["label"]
            self.assertEqual(label["breakdown"], original["breakdown"])
            self.assertEqual(label["headline"], 150)
            strip = label["strip"]
            text = "".join(strip["rows"]).replace(" ", "")
            self.assertEqual([text.count(m) for m in strip["marks"]], [1, 3, 4, 4, 3])
            self.assertEqual(text.isascii(), style == 2)

    def test_overflow_is_bounded_and_representative(self):
        for width in (15, 30):
            strip = evaluate(dict(work=[[100, 100, 10], [300, 300, 10]],
                                  operations=[1, 4], width=width))["label"]["strip"]
            self.assertEqual(len(strip["rows"]), 90 // width)
            marks = "".join(strip["rows"]).replace(" ", "")
            self.assertEqual(len(marks), 90)
            self.assertLessEqual(abs(marks.count("🟥") - 0.75 * len(marks)), 1)
            self.assertEqual(10 * len(marks) + strip["extra_calories"], 4000)

    def test_small_or_partial(self):
        for n in (0.01, 0.5, 1.1, 3.3, 83, 10**9):
            strip = self.label(n)["strip"]
            count = sum(line.count("🟩") for line in strip["rows"])
            self.assertEqual(count, min(90, int(n)))
            self.assertAlmostEqual(count * 10 + strip["extra_calories"], n * 10)

    def test_reject_unknown_options(self):
        for args in ({"style": True}, {"style": -1}, {"style": 3}, {"width": 1},
                     {"width": "15"}, {"style": "color"}):
            with self.assertRaises(ValueError):
                self.label(5, **args)
