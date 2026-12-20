import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from calculate import evaluate


class BookTests(unittest.TestCase):
    def setUp(self):
        self.model = dict(words=12000, long_form=[3, 1],
                          steps=[[30, 40, 2, [2, 1, 1, 1]], [30, 40, 3, [3, 3, 2, 2]]])

    def test_representative_vs_first(self):
        out = evaluate(self.model)
        label = out["label"]
        book = label["long_form"]
        self.assertEqual(out["shorter"]["calories_first_30"], 360)
        self.assertEqual(book["headline"], 518)
        self.assertEqual(book["complex_minutes"], 15)
        self.assertEqual(book["words_per_30"], 5143)
        self.assertEqual(book["strip"]["extra_calories"], 8)
        self.assertEqual(label["calories_per_1000_words"], 100.625)
        self.assertEqual((book["continuity"], book["resumption"]), ("High", "Low"))

    def test_invariant_scope(self):
        original = evaluate(dict(steps=self.model["steps"]))
        for ratings in ([1, 3], [0, 0], [2, 1]):
            out = evaluate(dict(self.model, long_form=ratings))
            del out["label"]["long_form"], out["label"]["calories_per_1000_words"]
            self.assertEqual(out, original)

    def test_weight_by_duration_and_cap(self):
        out = evaluate(dict(long_form=[2, 2], style=2, steps=[[10, 10, 2, 1], [50, 50, 4, 5]]))
        book = out["label"]["long_form"]
        self.assertEqual(book["headline"], 1559)
        self.assertEqual(book["strip"]["extra_calories"], 659)
        self.assertEqual(book["complex_minutes"], 25)
        self.assertIsNone(book["words_per_30"])
        self.assertNotIn("calories_per_1000_words", out["label"])

    def test_plain_prose(self):
        out = evaluate(dict(steps=[[2, 3, 2, 1]], words=500))
        self.assertEqual(out["label"]["calories_per_1000_words"], 40)
        self.assertNotIn("long_form", out["label"])

    def test_invalid_inputs(self):
        for bad in [None, False, 0, -1, 1.5]:
            with self.assertRaises(ValueError):
                evaluate(dict(self.model, words=bad))
        for bad in [None, [], [True, 1], [1, 4], [0, -1], [1, 1, 1]]:
            with self.assertRaises(ValueError):
                evaluate(dict(self.model, long_form=bad))
        for bad in [dict(work=[[50, 60, 10]], words=2000),
                    dict(steps=[[1, 2, 1, 2]], long_form=[1, 2])]:
            with self.assertRaises(ValueError):
                evaluate(bad)
