import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sections import breakdown
from calculate import intensity, rate_text


class Sections(unittest.TestCase):
    groups = [{"title": "Scope", "steps": [[1,1,0,1],[10,10,2,1]]},
              {"title": "Vote", "steps": [[2,2,4,3]]}]

    def test_peaks_and_weighting(self):
        result, text = breakdown({"sections": self.groups}, True)
        self.assertEqual(result["label"]["headline"], 137)
        self.assertAlmostEqual(result["label"]["mean_rate"], 137/13, places=4)
        for item in ("Highest rate — Vote", "Largest total — Scope", "0–30", "#"):
            self.assertIn(item, text)

    def test_workflow_scope(self):
        result, text = breakdown({"workflows": self.groups, "selected": 1})
        self.assertEqual(result["label"]["headline"], 54)
        self.assertNotIn("**Total**", text)
        self.assertIn("Vote only", text)

    def test_no_duplicate_setup(self):
        with self.assertRaises(ValueError):
            breakdown({"sections": self.groups*2})

    def test_missing_evidence(self):
        with self.assertRaises(ValueError):
            breakdown({"sections": []})

    def test_bands(self):
        for edge, name in zip([8,12,16,20,25], ["Low","Moderate","High","Very high","Extreme"]):
            self.assertEqual(intensity(edge), name)
            self.assertNotEqual(intensity(float(rate_text(edge-.001))), name)
