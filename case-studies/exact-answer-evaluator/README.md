# Exact Answers, Clear Evidence

An original, standalone engineering demonstration of deterministic reference answers and strict response evaluation, using fictional response fixtures only.

## Run locally

Python 3.10 or newer; no dependencies, API keys, model weights or network access needed.

```sh
python3 -m unittest -v
python3 evaluator.py sample-responses.json
```

The four-case example intentionally includes three exact answers and one mathematically correct answer with extra prose. The expected synthetic result is 3/4 (75%). This is not a measurement of real model performance.

The evaluator compares each submitted string to a deterministic reference answer without normalizing case or whitespace. It rejects missing or unexpected identifiers, non-string values, and duplicate JSON keys. An invalid fixture exits with status 2; a valid but imperfect fixture produces a score without treating the process as broken.

The 10 tests cover exact matches, repeatability, incorrect arithmetic, casing, spacing, extra explanation, malformed response types, and missing, unexpected or duplicate identifiers.

## Limitations

Exact string comparison is appropriate only for tasks that explicitly require exact outputs. It does not assess open-ended reasoning, semantic equivalence, model training, or deployed system performance.
