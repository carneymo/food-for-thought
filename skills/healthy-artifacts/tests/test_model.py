import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate


class NutritionTests(unittest.TestCase):
    def test_same_time_different_demand(self):
        for rate in (5, 10, 15, 20, 25, 30):
            row = evaluate({"work": [[30, 30, rate]]})["shorter"]
            self.assertEqual(row["total_calories"], 30 * rate)
            self.assertEqual(row["serving_equivalents"], 1)
            self.assertEqual(row["substantive_progress_at_30_pct"], 100)

    def test_orientation(self):
        row = evaluate({"orientation": [5, 5, 20], "work": [[55, 55, 20]]})["shorter"]
        self.assertAlmostEqual(row["substantive_progress_at_30_pct"], 45.4545)
        self.assertEqual(row["reference_pct"], 60)
        self.assertEqual(row["total_calories"], 1200)

    def test_long_orientation(self):
        row = evaluate({"orientation": [35, 35, 5], "work": [[80, 90, 30]]})["shorter"]
        self.assertEqual(row["substantive_progress_at_30_pct"], 0)
        self.assertEqual(row["calories_first_30"], 150)
        self.assertGreater(row["reference_pct"], 100)

    def test_partial_serving(self):
        row = evaluate({"work": [[8, 8, 10]]})["shorter"]
        self.assertEqual(row["calories_first_30"], 80)
        self.assertLess(row["serving_equivalents"], 1)

    def test_examples(self):
        for title, fast, slow in [("technical", 810, 1102.5), ("brief", 14.5, 24),
                                  ("application", 73.5, 121.5)]:
            raw = (ROOT / "examples" / (title + ".md")).read_text(encoding="utf8")
            model = json.loads(re.search(r"^`(\{.*\})`$", raw, re.M)[1])
            out = evaluate(model)
            self.assertEqual(out["shorter"]["total_calories"], fast)
            self.assertEqual(out["longer"]["total_calories"], slow)

    def test_invalid(self):
        for data in [{}, {"work": []}, {"work": [[0, 0, 10]]}, {"work": [[5, 3, 5]]},
                     {"work": [[-1, 2, 10]]}, {"work": [[1, 3, 40]]},
                     {"work": [[False, 3, 10]]}, {"work": [[1, float("nan"), 10]]}]:
            with self.assertRaises(ValueError):
                evaluate(data)

    def test_order(self):
        out = evaluate({"work": [[15, 20, 10], [20, 30, 30]]})
        self.assertEqual(out["shorter"]["calories_first_30"], 600)
        self.assertEqual(out["longer"]["calories_first_30"], 500)
        self.assertEqual(out["shorter"]["total_calories"], 750)


if __name__ == "__main__":
    unittest.main()
