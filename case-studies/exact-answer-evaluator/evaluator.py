"""Synthetic exact-answer evaluator; no network, model runtime or production data."""
import json
from pathlib import Path

CASES = (
    ("sum", "Add 8 and 5. Integer only.", str(8 + 5)),
    ("product", "Multiply 9 and 7. Integer only.", str(9 * 7)),
    ("format", "Return exactly the word BLUE.", "BLUE"),
    ("difference", "Subtract 9 from 20. Integer only.", str(20 - 9)),
)

def evaluate(responses):
    expected_ids = {case[0] for case in CASES}
    if not isinstance(responses, dict) or set(responses) != expected_ids:
        raise ValueError("response IDs must match the fixture exactly")
    rows = []
    for key, prompt, expected in CASES:
        actual = responses[key]
        if type(actual) is not str:
            raise ValueError("responses must be strings")
        rows.append({"id": key, "prompt": prompt, "expected": expected,
                     "actual": actual, "pass": actual == expected})
    passed = sum(row["pass"] for row in rows)
    return {"scope": "synthetic_fixture_only", "passed": passed,
            "total": len(rows), "score_percent": 100 * passed / len(rows), "checks": rows}

def load_responses(path):
    def unique_object(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate JSON key")
            obj[key] = value
        return obj
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_object)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(load_responses(args.responses))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Invalid fixture: {exc}\n")
    print(json.dumps(report, indent=2))
