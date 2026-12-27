"""Check published aggregates offline. Optionally compare a private Mac report."""
import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--report', type=Path)
args = parser.parse_args()
fields = ('meetings', 'total_fields', 'semantic_correct', 'exact_values',
          'strict_acceptances', 'matched_links', 'required_links', 'supplied_links')
expected = {
    'PM-01G': (15, 90, 84, 79, 4, 77, 90, 80),
    'PM-02A': (18, 123, 121, 121, 14, 111, 116, 112),
    'combined': (33, 213, 205, 200, 18, 188, 206, 192),
}
report = {}
if args.report:
    records = json.loads(args.report.read_text())['experiments']
    report = {r['experiment']: r for r in records}
    if len(records) != 5 or len(report) != 5:
        raise SystemExit('Expected five distinct experiments')

rows = {}
with (Path(__file__).resolve().parents[1] / 'evaluation/advanced.csv').open() as f:
    reader = csv.reader(f)
    print(*next(reader)[2:])
    for name, candidate, *values in reader:
        numbers = tuple(map(int, values))
        m, n, s, x, a, hit, need, sent = numbers
        if (name in rows or candidate not in ('PM-01G', 'PM-02A')
                or min(numbers) < 0 or x > s or s > n or a > m or hit > min(need, sent)):
            raise SystemExit('Invalid row ' + name)
        if args.report:
            r = report.get(name, {})
            if r.get('candidate') != candidate + '-v1' or tuple(r.get(k) for k in fields) != numbers:
                raise SystemExit('Private report mismatch ' + name)
        rows[name] = candidate, numbers
if len(rows) != 5:
    raise SystemExit('Expected five experiments')
for group, target in expected.items():
    subset = [v for c, v in rows.values() if group in (c, 'combined')]
    totals = tuple(map(sum, zip(*subset)))
    if totals != target:
        raise SystemExit('Unexpected totals for ' + group)
    print(group, *totals)
