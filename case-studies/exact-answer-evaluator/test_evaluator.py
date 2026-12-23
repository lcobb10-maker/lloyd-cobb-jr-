import json
import tempfile
import unittest
from pathlib import Path
from evaluator import evaluate, load_responses

GOOD = {"sum": "13", "product": "63", "format": "BLUE", "difference": "11"}

class EvaluationTests(unittest.TestCase):
    def test_all_exact(self):
        self.assertEqual(evaluate(GOOD)["passed"], 4)

    def test_whitespace_rejected(self):
        self.assertEqual(evaluate({**GOOD, "sum": "13 "})["passed"], 3)

    def test_explanation_rejected(self):
        self.assertEqual(evaluate({**GOOD, "product": "9 x 7 = 63"})["passed"], 3)

    def test_wrong_case_rejected(self):
        self.assertEqual(evaluate({**GOOD, "format": "blue"})["passed"], 3)

    def test_wrong_arithmetic_rejected(self):
        self.assertEqual(evaluate({**GOOD, "difference": "12"})["passed"], 3)

    def test_nonstring_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({**GOOD, "sum": 13})

    def test_missing_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({"sum": "13"})

    def test_extra_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({**GOOD, "unexpected": "data"})

    def test_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.json"
            path.write_text('{"sum":"13","sum":"12"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                load_responses(path)

    def test_deterministic_output(self):
        self.assertEqual(json.dumps(evaluate(GOOD)), json.dumps(evaluate(GOOD)))

if __name__ == "__main__":
    unittest.main()
