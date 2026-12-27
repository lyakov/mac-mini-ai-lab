"""Recalculate mechanical PM-01 scores offline. Python 3.9+."""
import hashlib
import json
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "evaluation"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def score(reference, answer):
    if set(answer) != set(reference):
        raise ValueError("Field mismatch")
    exact = arrays = matched = required = supplied = 0
    for field, ref in reference.items():
        item = answer[field]
        if (set(item) != {"value", "evidence"} or not isinstance(item["value"], str)
                or not isinstance(item["evidence"], list)
                or not all(isinstance(x, str) for x in item["evidence"])):
            raise ValueError(field)
        a, b = Counter(item["evidence"]), Counter(ref["evidence"])
        exact += item["value"] == ref["value"]
        arrays += a == b
        matched += sum((a & b).values())
        required += sum(b.values())
        supplied += sum(a.values())
    return exact, arrays, matched, required, supplied, int(exact == arrays == 6)


if __name__ == "__main__":
    cases = json.loads((DATA / "pm01.json").read_text())
    if digest(DATA / "request-template.json") != "b384a1d613c242f9250b5ae0e60103a8dfd656078b4cd8146c228621e3eec08b":
        raise SystemExit("Template changed")
    print("Split / variant: exact values, evidence arrays, matched, required, supplied, exact records")
    for prefix, variant, expected in [
        ("PM-", "D", (21, 26, 27, 30, 29, 0)),
        ("PM-", "G", (29, 30, 30, 30, 30, 4)),
        ("H-", "G", (28, 29, 27, 27, 28, 3)),
    ]:
        rows = [score(v["expected"], v[variant]) for k, v in cases.items() if k.startswith(prefix)]
        totals = tuple(map(sum, zip(*rows)))
        print(prefix, variant, totals)
        if len(rows) != 5 or totals != expected:
            raise SystemExit("Mismatch with recorded results")
