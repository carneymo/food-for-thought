import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate


class ReasoningTests(unittest.TestCase):
    def test_integration_with_fixed_time_and_content(self):
        for level, rate in enumerate((10, 15, 20, 25)):
            out = evaluate({"work": [[6, 9, 10, level, 0]]})
            self.assertEqual(out["shorter"]["total_calories"], 6 * rate)
            self.assertEqual(out["longer"]["total_minutes"], 9)
            self.assertEqual(out["composition"][1]["integration"], level)

    def test_judgment_with_fixed_time_and_content(self):
        for level, rate in enumerate((10, 20, 25, 30)):
            out = evaluate({"work": [[6, 9, 10, 0, level]]})
            self.assertEqual(out["longer"]["total_calories"], 9 * rate)
            self.assertEqual(out["shorter"]["total_minutes"], 6)
            self.assertEqual(out["composition"][1]["judgment"], level)

    def test_overlapping_demands_and_short_peak(self):
        phases = [[20, 20, 10, 0, 0], [2, 2, 15, 3, 3], [1, 1, 25, 1, 0]]
        out = evaluate({"work": phases})
        self.assertEqual(out["shorter"]["total_calories"], 285)
        self.assertEqual([p["rate"] for p in out["composition"][1:]], [10, 30, 25])

    def test_first_insight_and_partial_serving(self):
        data = {"orientation": [1, 2, 5], "work": [[2, 5, 10, 0, 0], [4, 7, 10, 2, 1],
                                                  [30, 45, 15, 3, 3]], "insight_after": 2}
        out = evaluate(data)
        self.assertEqual(out["shorter"]["first_insight_minutes"], 7)
        self.assertEqual(out["longer"]["first_insight_minutes"], 14)
        self.assertEqual(out["shorter"]["calories_first_30"], 5 + 20 + 80 + 23 * 30)
        self.assertEqual(out["longer"]["calories_first_30"], 10 + 50 + 140 + 16 * 30)
        del data["insight_after"]
        self.assertEqual(out["composition"], evaluate(data)["composition"])

    def test_legacy_replay(self):
        old = evaluate({"orientation": [1, 2, 10], "work": [[2, 4, 10], [4, 7, 20]]})
        new = evaluate({"orientation": [1, 2, 10], "work": [[2, 4, 10, 0, 0], [4, 7, 20, 0, 0]]})
        for scenario in ("shorter", "longer"):
            self.assertEqual(old[scenario], {k: new[scenario][k] for k in old[scenario]})
        self.assertNotIn("judgment", old["composition"][1])

    def test_invalid_profiles_and_indices(self):
        for p in [[1, 2, 10, 1], [1, 2, 10, True, 0], [1, 2, 10, 1, -1],
                  [1, 2, 10, 4, 0], [1, 2, 10, 1, 1.5], [1, 2, 10, 1, "high"]]:
            with self.assertRaises(ValueError):
                evaluate({"work": [p]})
        for index in (0, 2, None, True, 1.5):
            with self.assertRaises(ValueError):
                evaluate({"work": [[1, 2, 5]], "insight_after": index})

    def test_example_insight_matches_inputs(self):
        for path in (ROOT / "examples").glob("*.md"):
            body = path.read_text(encoding="utf8")
            data = json.loads(re.search(r"^`(\{.*\})`$", body, re.M)[1])
            self.assertTrue(all(len(p) == 4 for p in data["steps"]))
            out = evaluate(data)
            label = re.search(r"First insight in ([0-9.]+)–([0-9.]+)", body)
            self.assertEqual([float(x) for x in label.groups()],
                             [out[k]["first_insight_minutes"] for k in ("shorter", "longer")])

    def test_profile_minutes_show_overlap_without_double_counting(self):
        out = evaluate({"orientation": [2, 4, 20], "work": [
            [3, 4, 15, 2, 0], [4, 5, 15, 0, 2], [5, 7, 20, 3, 3], [1, 2, 25, 1, 1]]})
        for key, expected in (("shorter", (8, 9, 12, 15)), ("longer", (11, 12, 16, 22))):
            self.assertEqual(tuple(out[key][x + "_minutes"] for x in
                                   ("integration", "judgment", "integration_or_judgment", "total")),
                             expected)

    def test_incomplete_profiles_are_unknown(self):
        out = evaluate({"work": [[2, 4, 25], [3, 5, 10, 3, 3]]})
        self.assertNotIn("integration_minutes", out["shorter"])
        self.assertNotIn("judgment_minutes", out["longer"])
