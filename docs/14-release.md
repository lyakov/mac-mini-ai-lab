## 14. Release record

Copy this table into each experiment issue. Leave unknowns blank.

| Field | Entry |
|---|---|
| Date, machine, OS build, Git commit | |
| Hypothesis and variable changed | |
| Engine, backend, model revision and SHA-256 | |
| Context, reasoning, sampling, input and output tokens | |
| Prompt ID and dataset revision | |
| Cold load, first answer, total elapsed | |
| Prompt and generation rates, repetitions, spread | |
| Memory pressure and swap change | |
| Correct, missed, unsupported and misattributed facts | |
| Evidence location, limitations, next decision | |

**Operational release criteria:** a fresh login can unlock the SSD, start the model offline, pass the attribution test, reproduce the benchmark and restore a sample file from each volume. Record the initial benchmark milestone separately alongside the two successful file restores. Publish only reviewed, sanitized results. Leave failures visible in the research record.

### Memory research release checks

Before publishing, run all three verification commands from the
repository root using Python 3.9 or later.

~~~sh
python3 scripts/build_memory_charts.py --check
python3 scripts/build_manuals.py --check
python3 scripts/validate_memory_data.py --check
~~~

Stop if any command returns a nonzero exit code. Investigate the
reported discrepancy and repeat all three checks after correction.

The [research data dictionary](../docs/measurements/README.md)
defines the published fields and calculation methods. Consult the
[validation record](../docs/releases/v0.9.0-validation.md) for
the documented release checks and their limitations.

Review the [timing catalog](../docs/measurements/output-timing-catalog.csv)
for measured and estimated values. Keep raw responses, logs, host details
and private archives out of the release.

The research archive passed a file-content restore test across 926 files.
An independent offline copy remains outstanding. The restore did not
test environment reconstruction or answer accuracy.
