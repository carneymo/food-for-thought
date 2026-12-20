import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate


class CompositionTests(unittest.TestCase):
    def test_scenarios_reconcile(self):
        for path in (ROOT / "examples").glob("*.md"):
            text = path.read_text(encoding="utf8")
            model = json.loads(re.search(r"^`(\{.*\})`$", text, re.M)[1])
            result = evaluate(model)
            for k, name in enumerate(("shorter", "longer")):
                for item in ("minutes", "calories"):
                    self.assertAlmostEqual(sum(p[item][k] for p in result["composition"]),
                                           result[name]["total_" + item], msg=path.name)
            totals = text.split("| **Total** |")[1].splitlines()[0].replace(",", "")
            times, rate, calories = totals.strip().strip("|").split("|")
            values = list(map(float, re.findall(r"\d+(?:\.\d+)?", times + " " + calories)))
            self.assertEqual(values, [result[name][metric] for metric in
                                      ("total_minutes", "total_calories")
                                      for name in ("shorter", "longer")], path.name)

    def test_position_and_rates(self):
        out = evaluate({"orientation": [0.5, 1, 5], "work": [[3, 6, 10], [2, 4, 10]]})
        parts = out["composition"]
        self.assertEqual([p["phase"] for p in parts], ["orientation", "work", "work"])
        self.assertEqual([p["index"] for p in parts], [0, 1, 2])
        self.assertEqual([p["calories"] for p in parts], [[2.5, 5], [30, 60], [20, 40]])

    def test_no_orientation_cost(self):
        parts = evaluate({"work": [[8, 8, 20]]})["composition"]
        self.assertEqual(parts[0]["minutes"], [0, 0])
        self.assertEqual(parts[1]["calories"], [160, 160])

    def test_core_and_optional_reading(self):
        out = evaluate({"orientation": [0.5, 1, 10], "work":
                        [[5, 7, 10], [3, 5, 20], [1, 1, 20], [2, 3, 15]]})
        rows = out["composition"]
        for i in (0, 1):
            self.assertEqual(sum(p["calories"][i] for p in rows[:3]), [115, 180][i])
            self.assertEqual(sum(p["calories"][i] for p in rows[3:]), [50, 65][i])
