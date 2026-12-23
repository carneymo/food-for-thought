import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from assess import assess
from inventory import inventory
from repeatability import compare


class Discernment(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/"references/example.json").read_text())
        self.task = self.data["workflows"][0]
        self.batch = self.task["sections"][1]["units"][0]

    def run_task(self):
        return assess(self.data)["results"][0]

    def test_static(self):
        x = inventory('<button role="tab">0/12 cards</button><script>alert("0/99 cards")</script>', True)
        self.assertEqual(x["observed"]["progress_counters"], ["0/12 cards"])
        self.assertEqual(x["observed"]["static_markup"]["controls"], 1)
        self.assertTrue(x["unknown"])

    def test_readability(self):
        easy = inventory("A bird can fly in the sky. "*25)["derived"]
        dense = inventory(("Interdependent organizational representations "*12+". ")*4)["derived"]
        self.assertLess(easy["sentence_words"]["p90"], dense["sentence_words"]["p90"])
        self.assertGreater(easy["flesch_ease_approx"], dense["flesch_ease_approx"])

    def test_partial_sample(self):
        del self.batch["sample_basis"]
        result = self.run_task()
        self.assertEqual(result["coverage"], "Partial")
        self.assertNotIn("workflow_calories", result)

    def test_missing_units(self):
        self.data["inventory"]["observed"]["cards"]=24
        self.task["expected_counts"]["cards"] = 24
        self.assertEqual(self.run_task()["coverage"], "Partial")

    def test_coverage(self):
        a,b = assess(self.data)["results"]
        self.assertEqual((a["coverage"],b["coverage"]),("Estimated","Insufficient"))
        self.assertNotIn("priced", b)
        self.batch["inspected"]=8
        self.assertEqual(self.run_task()["coverage"],"Complete")

    def test_unknown_count(self):
        self.batch.update(count=None,source="unknown")
        self.assertEqual(self.run_task()["coverage"],"Partial")

    def test_phases(self):
        r = self.run_task()["priced"]
        self.assertEqual(len(r["label"]["breakdown"]),4)
        self.assertEqual(r["discernment_included"],r["phases"]["reorient"])
        self.assertGreater(r["phases"]["orient"]["calories"],0)
        self.assertAlmostEqual(sum(p["calories"] for p in r["phases"].values()),
                               (r["shorter"]["total_calories"]+r["longer"]["total_calories"])/2,3)

    def test_same_decisions_different_presentation(self):
        dense=self.run_task()["priced"]
        del self.task["sections"][2]["units"][0]["activities"][1]
        clear=self.run_task()["priced"]
        self.assertEqual(dense["phases"]["engage"], clear["phases"]["engage"])
        self.assertAlmostEqual(dense["shorter"]["total_calories"]-clear["shorter"]["total_calories"],15)
        self.assertEqual(clear["discernment_included"]["calories"],0)

    def test_replay_and_scope(self):
        r=assess(self.data)
        self.assertEqual(r,assess(json.loads(json.dumps(r["inputs"]))))
        self.assertTrue(compare([r]*5)["checks"][0]["within_targets"])
        other=copy.deepcopy(r)
        other["results"][0]["task"]="One card"
        self.assertFalse(compare([r,other])["comparable"])

    def test_require_basis(self):
        self.batch["activities"][0][3]=[5,30]
        with self.assertRaises(ValueError):
            self.run_task()

    def test_lost_counter(self):
        del self.task["expected_counts"]
        with self.assertRaises(ValueError):
            self.run_task()

    def test_ocr_split(self):
        found = inventory("0/12 cards 0/5 History 0/9\nquestions")
        self.assertEqual(found["observed"]["ratio_candidates"],["0/12","0/5","0/9"])

    def test_multiple_orientations_and_resume(self):
        self.batch["activities"][0][0]="orient"
        self.batch["activities"][1][0]="resume"
        phases=self.run_task()["priced"]["phases"]
        self.assertGreater(phases["resume"]["minutes"],0)
        self.assertGreater(phases["orient"]["minutes"],3)

    def test_repeatability_rejects_drift(self):
        r = assess(self.data)
        other=copy.deepcopy(r)
        other["results"][0]["priced"]["label"]["headline"] *= 2
        self.assertFalse(compare([r,r,r,r,other])["checks"][0]["within_targets"])
