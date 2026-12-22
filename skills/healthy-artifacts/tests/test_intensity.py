import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from calculate import evaluate, display_number


class IntensityTests(unittest.TestCase):
    def test_rate_grid(self):
        expected = [(3, 4.5, 6.75, 10.125, 15.1875), (5, 7.5, 11.25, 16.875, 25.3125),
                    (8, 12, 18, 27, 40.5), (10, 15, 22.5, 33.75, 50.625),
                    (12, 18, 27, 40.5, 60.75)]
        for op, rates in enumerate(expected):
            for level, rate in enumerate(rates, 1):
                with self.subTest(op=op, level=level):
                    phases = [[2, 3, op, level]]
                    if op == 0:
                        phases.append([1, 1, 1, 1])
                    out = evaluate({"steps": phases})
                    step = out["composition"][int(op > 0)]
                    self.assertEqual(step["rate"], rate)
                    self.assertEqual(step["calories"], [2 * rate, 3 * rate])

    def test_equal_time_same_operation(self):
        costs = [evaluate({"steps": [[30, 30, 3, level]]})["shorter"]["total_calories"]
                 for level in range(1, 6)]
        self.assertEqual(costs, [300, 450, 675, 1012.5, 1518.75])

    def test_strongest_sustained_factor_sets_one_level(self):
        for index in range(4):
            factors = [1] * 4
            factors[index] = 4
            out = evaluate({"steps": [[2, 4, 3, factors]]})
            self.assertEqual(list(out["composition"][1]["factors"].values()), factors)
            self.assertEqual(out["composition"][1]["difficulty"], 4)
            self.assertEqual(out["label"], evaluate({"steps": [[2, 4, 3, [4]*4]]})["label"])
            self.assertEqual(out["shorter"]["total_calories"], 67.5)

    def test_twelve_mappings_versus_interdependent_clues(self):
        # Same activity and four minutes. Only the rated dependencies change.
        direct = [[1, 1, 1, 1], [3, 2, 1, 1], [4, 3, 4, 1], [5, 4, 5, 1]]
        estimates = [evaluate({"steps": [[4, 4, 3, f]]}) for f in direct]
        self.assertEqual([r["label"]["headline"] for r in estimates], [40, 90, 135, 202.5])
        self.assertTrue(all(r["longer"]["total_minutes"] == 4 for r in estimates))

    def test_no_truncation_or_global_rereading_fee(self):
        steps = [[10, 10, 1, [1]*4], [2, 2, 3, [2, 3, 5, 1]]]
        out = evaluate({"steps": steps, "insight_after": 1})
        self.assertEqual(out["shorter"]["first_insight_minutes"], 10)
        self.assertEqual(out["longer"]["total_minutes"], 12)
        self.assertEqual(out["label"]["headline"], 151.25)
        self.assertEqual(out["label"]["strip"]["extra_calories"], 1.25)
        self.assertEqual(out["label"]["breakdown"][3]["calories"], 101.25)

    def test_invalid_factor_profiles(self):
        for factors in ([], [1]*3, [1]*5, [1,2,3,0], [6,2,1,1],
                        [1,True,1,1], [2,2,1.5,2], ["1",1,1,1]):
            with self.assertRaises(ValueError):
                evaluate({"steps": [[1,2,2,factors]]})

    def test_first_insight_and_window(self):
        out = evaluate({"steps": [[.1,.2,0,1],[.2,.3,1,1],[40,60,3,4]], "insight_after": 1})
        for which, insight in (("shorter", .3), ("longer", .5)):
            self.assertEqual(out[which]["first_insight_minutes"], insight)
        self.assertAlmostEqual(out["shorter"]["calories_first_30"], 1.3 + 29.7 * 33.75)
        self.assertEqual(evaluate({"steps": [[1,2,1,1]], "insight_after": 1})
                         ["longer"]["first_insight_minutes"], 2)
        self.assertNotIn("first_insight_minutes", evaluate({"steps": [[2,3,1,2]]})["shorter"])

    def test_optional_overlap_never_increases_cost(self):
        rated = evaluate({"steps": [[10, 15, 3, 3, 3, 2], [2, 3, 4, 2, 1, 2]]})
        plain = evaluate({"steps": [[10, 15, 3, 3], [2, 3, 4, 2]]})
        self.assertEqual(rated["label"], plain["label"])
        self.assertEqual(rated["longer"]["integration_or_judgment_minutes"], 18)
        self.assertEqual(rated["longer"]["integration_minutes"], 15)
        self.assertNotIn("integration_minutes", plain["longer"])

    def test_invalid_steps(self):
        for steps in (None, [], [[1, 2, 0, 1]], [[1, 2, 1, 1], [0, 1, 0, 1]],
                      [[1, 2, 4, 0]], [[1, 2, 4, 6]], [[1, 2, 5, 1]], [[1, 2, True, 1]],
                      [[1, 2, 1, False]], [[1, 2, 1, 1, 1]], [[1, 2, 1, 1, 4, 0]],
                      [[1, 2, 1, 1, 2, True]], [[1, 0, 3, 1]], [[0, 0, 1, 2]],
                      [[0, float('inf'), 2, 1]], [[1, float('nan'), 2, 1]]):
            with self.assertRaises(ValueError):
                evaluate({"steps": steps})
        for key in ("orientation", "work", "operations"):
            with self.assertRaises(ValueError):
                evaluate({"steps": [[1, 2, 1, 2]], key: []})

    def test_reference_and_strip(self):
        for width in (15, 30):
            for total in (440, 450, 460, 890, 900, 910, 4000):
                out = evaluate({"steps": [[total / 10, total / 10, 3, 1]], "width": width})
                label = out["label"]
                self.assertEqual(label["strip"]["extra_calories"], max(0, total - 900))
                self.assertEqual(len("".join(label["strip"]["rows"]).replace(" ","")),
                                 min(total // 10, 90))
                if total == 890:
                    self.assertEqual(label["reference_share"], "45%")

    def test_display_rounding(self):
        self.assertEqual(display_number(.5), "1")
        self.assertEqual(display_number(.05, 1), "0.1")
        self.assertEqual(display_number(.01, 1), "<0.1")
        out = evaluate({"steps": [[16,26,3,2]]})["label"]
        self.assertEqual(out["servings"], "0.5–0.9")
        self.assertEqual(out["range"], "240–390")

    def test_default_examples(self):
        for path in (ROOT / "examples").glob("*.md"):
            text = path.read_text(encoding="utf8")
            model = json.loads(re.search(r"^`(\{.*\})`$", text, re.M)[1])
            label = evaluate(model)["label"]
            self.assertTrue(text.startswith("**"))
            self.assertIn(label["rate_text"] + " cal/min · " + label["intensity"], text)
            self.assertIn("Where your effort goes", text)
            self.assertEqual("Healthy habits" in text, path.stem != "brief")
            self.assertIn(label["range"] + " cognitive calories", text)
            self.assertIn(label["reference_share"] + " of the", text)
