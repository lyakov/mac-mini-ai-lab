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
