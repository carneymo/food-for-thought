import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate


class SustainedTests(unittest.TestCase):
    def test_separate_stretches_and_nonreasoning(self):
        data = {"steps": [[2, 2, 0, 3], [1, 3, 2, 3], [4, 4, 1, 4],
                          [2, 4, 3, 2], [1, 3, 4, 4]]}
        result = evaluate(data)
        row = result["label"]["complex_reasoning"]
        # 36 for comprehension and 81 for judgment, over 243 total.
        self.assertEqual(row["minutes"], 4)
        self.assertAlmostEqual(row["calorie_share_pct"], 117 / 243 * 100, places=4)
        self.assertEqual(row["display"], "4 min total · 48% of calories")
        self.assertEqual(result["label"]["headline"], 240)
        self.assertEqual(result["shorter"]["total_minutes"], 10)

    def test_qualifying_threshold_and_factor_overlap(self):
        for activity in range(5):
            for level in range(1, 6):
                x = evaluate({"steps": [[1, 1, activity, [level]*4], [1, 1, 1, 1]]})
                self.assertEqual(x["label"]["complex_reasoning"]["minutes"],
                                 int(activity >= 2 and level >= 3))

    def test_small_minutes_and_partial_percent(self):
        for steps, expected in [
            ([[.1, .1, 3, 3], [60, 60, 1, 1]], "<1 min total · <1% of calories"),
            ([[.1, .1, 1, 1], [100, 100, 3, 3]], "100 min total · >99% of calories"),
            ([[2, 3, 4, 5]], "3 min total · 100% of calories"),
            ([[1, 1, 3, 2]], "0 min total · 0% of calories")]:
            self.assertEqual(evaluate({"steps": steps})["label"]["complex_reasoning"]["display"],
                             expected)

    def test_legacy_rate_is_not_difficulty(self):
        x = evaluate({"work": [[10, 20, 30]], "operations": [4]})
        self.assertNotIn("complex_reasoning", x["label"])

    def test_examples_show_one_line_after_serving(self):
        for path in (ROOT / "examples").glob("*.md"):
            body = path.read_text(encoding="utf8")
            data = json.loads(re.search(r"^`(\{.*\})`$", body, re.M)[1])
            display = evaluate(data)["label"]["complex_reasoning"]["display"]
            self.assertEqual(body.count("**Sustained complex reasoning**"), 1)
            self.assertIn("**Sustained complex reasoning** — " + display,
                          body.split("**Serving**")[1].split("**Purpose**")[0])
