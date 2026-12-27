"""Check original evidence, then create and verify a local-only archive. No inference."""
import json
import os
import tarfile
from pathlib import Path
from check_pm import DATA, digest

os.umask(0o077)
root = Path("/Volumes/AI-LAB/runs/pm-evaluation-v1")
dev = Path("challenges/development-v1")
g = dev / "PM-01G-v1"
hold = Path("challenges/holdout-v1")
batch = hold / "logs/PM-01G-HOLDOUT-v1"
manifests = [
    ("logs/PM-01-series-v1.sha256", "8236d69756f9178fa66a3629b5d4c5b626dffce06b06a3a94b2f8c65c9b3f866", 36),
    ("logs/PM-01-development-v1.sha256", "8fe2db56daafae11a9ea2d16b0ee3db9cf369b77b005cbf0028f212ac49458e3", 10),
    ("logs/PM-01-holdout-v1.sha256", "c14c3d3cb63184f10ab273bca90b5c4e9cc040172e0973eae5f7b3b38cf22225", 10),
    (dev / "logs/PM-01D-DEV-20261226-214429-566314/checksums.sha256", "8bd143d6f9505d9cf92db983b7f45ca22b97628f1da0b158f21d15d952769a1a", 23),
    (g / "configuration.sha256", "e9b2ac0ce6985754738346b8ab8207b959c3f85c784fc81f9f292698d9fbc422", 4),
    (g / "logs/PM-01G-DEV-20261226-215954-308958/checksums.sha256", "1c89e99446d4bc20d005a952decc6832143c257dd3f3620a31b7e42960c9b7ef", 23),
    (g / "candidate-v1/candidate.sha256", "054b89a14f31d15b31cba64f2a7e7bfd1e86df85ac9a2eb13c48b35adf727c89", 4),
    (batch / "checksums.sha256", "d509e9c9e024f39a3475ab65981bc70d86669636e51036688cde3065960f5c2a", 23),
]
files = {g / "logs/context-check-20261226-215717-661215.json":
         "10e9c3db0df14ced8e064c4f597c1421e0227acb5015c8a757a864380ff537fc"}
for name, expected, count in manifests:
    path = Path(name)
    if digest(root / path) != expected:
        raise SystemExit(f"Manifest changed: {path}")
    files[path] = expected
    lines = (root / path).read_text().splitlines()
    if len(lines) != count:
        raise SystemExit(f"Count mismatch: {path}")
    for line in lines:
        sha, rel = line.split("  ", 1)
        base = Path() if path.parent == Path("logs") else path.parent
        files[base / rel] = sha

for path, sha in files.items():
    p = root / path
    if p.resolve() != p or not p.is_file() or digest(p) != sha:
        raise SystemExit(f"Evidence check failed: {path}")

cases = json.loads((DATA / "pm01.json").read_text())
for key, case in cases.items():
    split = hold if key.startswith("H-") else dev
    src = root / split / "fixtures" / (key + ".txt")
    ref = json.loads((root / split / "expected" / (key + ".json")).read_text())
    if src.read_text().rstrip("\n") != case["source"] or any(ref[k] != v for k,v in case["expected"].items()):
        raise SystemExit(f"Fixture mismatch: {key}")
    for variant, folder in ([("G", batch)] if split == hold else
                            [("D", manifests[3][0].parent), ("G", manifests[5][0].parent)]):
        raw = json.loads((root / folder / "responses" / (key + ".json")).read_text())
        if json.loads(raw["choices"][0]["message"]["content"]) != case[variant]:
            raise SystemExit(f"Response mismatch: {key} {variant}")

out = Path.home() / "pm-archive-v0.7.0"
out.mkdir(mode=0o700)
review = out / "holdout-review.json"
review.write_bytes((DATA / review.name).read_bytes())
archive = out / "pm-evidence.tar.gz"
with tarfile.open(archive, "x:gz") as tar:
    for path in sorted(files):
        tar.add(root / path, arcname=str(path), recursive=False)
    tar.add(review, arcname=review.name)
import hashlib
checks = {str(k): v for k, v in files.items()}
checks[review.name] = digest(review)
with tarfile.open(archive) as tar:
    for member in tar:
        if not member.isfile() or hashlib.sha256(tar.extractfile(member).read()).hexdigest() != checks.pop(member.name):
            raise SystemExit("Archive verification failed")
if checks:
    raise SystemExit("Missing archive members")
(out / "checksums.sha256").write_text("".join(digest(p) + "  " + p.name + "\n" for p in (archive, review)))
print("Verified", len(files)+1, "members in", archive)
print("Archive SHA-256", digest(archive))
