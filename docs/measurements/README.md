# Research measurements and data dictionary

This directory contains the aggregate measurements supporting
the Mac Mini AI Lab memory, stability and output scaling research
prepared for release v0.9.0.

The experiments used Qwen3.5-4B-Q4_K_M on an Apple M6 Mac mini
with 32 GiB of unified memory.

The research evaluates local inference performance, memory
consumption and operational stability. Application accuracy
requires separate evaluation.

## Published datasets

| Dataset | Records | Fields | Purpose |
|---|---:|---:|---|
| [Context scaling](context-scaling.csv) | 10 | 23 | Input and context scaling |
| [Output scaling](output-scaling.csv) | 4 | 8 | Measured output length comparisons |
| [Operating profiles](operating-profiles.csv) | 7 | 16 | Reference configurations |
| [Timing catalog](output-timing-catalog.csv) | 28 | 12 | Measured and estimated processing times |
| **Total** | **49** | **59** | |

The field count includes fields repeated across datasets.

## CSV file preservation

The context and output scaling datasets are direct copies
of the original engineering exports. Their published bytes
retain the original CRLF line endings.

| Dataset | Recorded line endings | Preservation policy |
|---|---|---|
| `context-scaling.csv` | CRLF | Preserve original engineering bytes |
| `output-scaling.csv` | CRLF | Preserve original engineering bytes |
| `operating-profiles.csv` | LF | Generated operating profile dataset |
| `output-timing-catalog.csv` | LF | Generated timing catalog |

The repository [file attributes](../../.gitattributes) disable
automatic Git text conversion for the two original engineering
exports. File-specific whitespace rules recognize CRLF line
endings while retaining checks for trailing spaces and tabs.

The rules leave generated SVG charts under their existing LF
policy. They do not change global or user-level Git settings.

### Verifying dataset preservation

From the repository root, inspect the applicable Git attributes
and run the research validator.

~~~sh
git check-attr -a -- docs/measurements/context-scaling.csv
git check-attr -a -- docs/measurements/output-scaling.csv
git diff --check
python3 scripts/validate_memory_data.py --check
~~~

The validator checks measurement relationships and selected
published values. A separate byte comparison or SHA-256 check
is required to establish identity with an original engineering
export.

Git attributes prevent automatic line-ending conversion.
An editor or external program can still rewrite CSV bytes.
Verify the original engineering checksums before accepting
changes to either source export.

## Research coverage

| Experiment | Accepted requests | Purpose |
|---|---:|---|
| MEM-01 through MEM-10 | 10 | Context and memory scaling |
| SUSTAIN-01 | 57 | Sustained inference |
| RECOVERY-01 | 10 | Repeated loading and shutdown |
| OUTPUT-01 | 12 | Output length scaling |
| **Total** | **89** | |

The accepted requests processed 2,723,840 input tokens and
generated 20,992 output tokens.

Calibration, model loading, integration tests and preliminary
checks are excluded from these request totals.

## Measurement units

- One MiB equals 1,048,576 bytes.
- One GiB equals 1,024 MiB.
- Time is expressed in seconds unless otherwise stated.
- Throughput is expressed in tokens per second.
- Context labels use binary multiples. For example, 32K means 32,768 tokens.
- Boolean values are True or False.
- Blank timing and reserve fields identify requests that exceed context capacity.

Published numerical values are rounded. Calculations using
the CSV values can differ slightly from calculations using
the original measurement precision.

## Memory monitor calibration

The calibration experiment observed the resident memory of
a controlled allocation workload.

| Measurement | Result |
|---|---:|
| Expected allocation | 512 MiB |
| Initial median RSS | 10.594 MiB |
| Allocated median RSS | 522.625 MiB |
| Observed increase | 512.031 MiB |
| Absolute difference | 0.031 MiB |
| Relative difference | 0.006% |
| Released-stage median RSS | 522.625 MiB |

The monitor detected the expected allocation increase.
RSS remained elevated during the released stage.

This calibration supports allocation sensitivity for the tested
workload. It does not demonstrate immediate RSS recovery, validate
every operating system memory category or establish a general
measurement error bound.

## Initial model loading

A separate loading experiment used a 4,096-token context with
automatic model warmup enabled and no user inference requests.

| Measurement | Result |
|---|---:|
| Startup time | 0.3637 seconds |
| Loading samples | 4 |
| Loaded idle samples | 265 |
| Total samples | 269 |
| Median loaded idle RSS | 2,990.781 MiB |
| Maximum sampled RSS | 2,991.297 MiB |
| Maximum sampled RSS | 2.9212 GiB |

This experiment provides a model-loading reference.
Automatic warmup contributes to the observed state.

## Measurement tools and sampling

| Tool | Measurement |
|---|---|
| macOS ps | Server process resident memory |
| macOS vmmap -summary | Process memory mapping and physical footprint |
| macOS vm_stat | System memory pages and paging counters |
| macOS sysctl vm.swapusage | Swap allocation and usage |
| macOS memory_pressure | System-wide memory pressure indicator |
| macOS powermetrics | Processor power estimates and thermal telemetry |
| llama.cpp response timings | Prompt processing and output generation |

The context benchmark polled process RSS using ps. Its inference
sampling loop included a 0.1-second sleep between observations.
Command execution and scheduling contribute additional elapsed
time.

SUSTAIN-01, RECOVERY-01 and OUTPUT-01 configured RSS sampling
at one-second intervals and system memory sampling at five-second
intervals.

A sampled maximum can miss activity between observations.
Lifetime peak RSS in the context dataset refers to the maximum
across the collected stages. It is a sampled statistic.

Physical footprint and RSS use different accounting methods.
They should be interpreted separately. Physical footprint values
retain the precision limitations of the original vmmap display.

System memory page counts were converted using the reported page
size. The test system used 16,384-byte pages.

Memory in MiB = page count × page size in bytes / 1,048,576.

The memory_pressure percentage is a system indicator. It should
not be interpreted as the percentage of unused physical RAM.

## Context experiment swap checkpoints

Each context experiment collected six discrete swap observations.

1. Before server startup.
2. After model loading.
3. Before inference.
4. At the recorded inference checkpoint.
5. At the final server observation.
6. After server shutdown.

The ten context experiments therefore supplied 60 checkpoints.

Zero observed swap at these checkpoints does not establish
continuous zero swap usage between observations.

## Synthetic input construction

All ten context experiments used the same numbered sentence template.
Each source starts at 0001. Numbers have at least four digits and
continue through 16000 for MEM-10. The UTF-8 records have one LF
separator and no final newline. The Python example below recreated
all ten archived source files byte for byte.

### Recreate the source text

Run this example with Python 3.9 or later. It prints each experiment
ID, byte count and source SHA-256. It runs offline.

~~~python
import hashlib
import json

def source(records):
    sentence = (
        "The project team reviewed the implementation schedule, "
        "testing progress, outstanding risks and assigned follow-up "
        "activities for the next reporting period."
    )
    return "\n".join(
        f"Record {i:04d}: {sentence}" for i in range(1, records + 1)
    ).encode("utf-8")

def prompt_digest(prompt):
    data = json.dumps(prompt, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(data.encode("ascii")).hexdigest()

if __name__ == "__main__":
    counts = (100, 300, 300, 300, 600, 1000, 2000, 4000, 8000, 16000)
    for i, count in enumerate(counts, 1):
        data = source(count)
        print(f"MEM-{i:02d}", len(data), hashlib.sha256(data).hexdigest())
~~~

| Experiment | Records | Bytes | Source SHA-256 |
|---|---:|---:|---|
| MEM-01 | 100 | 16,899 | `c1419f1548a83d7d0a9c66453ca17f46ea037409e9e1810d6d000143593730c6` |
| MEM-02 | 300 | 50,699 | `f2bd01ffb132caac950db465952f17ae6ea1ee739730b18bbdcf5ddab6de9561` |
| MEM-03 | 300 | 50,699 | `f2bd01ffb132caac950db465952f17ae6ea1ee739730b18bbdcf5ddab6de9561` |
| MEM-04 | 300 | 50,699 | `f2bd01ffb132caac950db465952f17ae6ea1ee739730b18bbdcf5ddab6de9561` |
| MEM-05 | 600 | 101,399 | `ace9c3a3e4ff0269ec63ed961c8a08decef446f18999dd4f8c70f8c43bdf5d24` |
| MEM-06 | 1,000 | 168,999 | `2cf76eec50198c7038cebd0f82956f6a163f9c038804786494d97dac33589ed6` |
| MEM-07 | 2,000 | 337,999 | `76913fb2f1c03c40a5be7794582f8c677bd2a9f7efa3e92e593ba29adad20e74` |
| MEM-08 | 4,000 | 675,999 | `1cff734fecf84a38ef465b75069911887edf8ec1e48d60b5b7561cb9f5b2914f` |
| MEM-09 | 8,000 | 1,351,999 | `73e8e8f519c532a1e61c9e1b54fe041a11a828ab0cc4a892192c881f36977c1f` |
| MEM-10 | 16,000 | 2,710,000 | `24da3c8f68ba970cb5821e8697e137c8c8aa2ca79ac106cdcd95f2725546505b` |

### Verify a tokenized prompt

Use the original model and tokenizer for comparison. Submit the decoded
source text to `/tokenize` with `add_special` and `parse_special` both
set to `false`. For the MEM-01 procedure, take the first 512 IDs.
For other runs, test the corresponding prefix length below against
the archived prompt digest. Check the length before comparing.

The table covers the integer array in the `prompt` field of each
archived request. Use `prompt_digest` above on the array in its
original order. The hash covers compact JSON encoded as ASCII with
no trailing newline. Source bytes and stored prompts were checked
separately. This verification did not rerun tokenization.

| Experiment | Prompt tokens | Prompt SHA-256 |
|---|---:|---|
| MEM-01 | 512 | `54d8614873bc2216f05eb7357e4a2280ad9ae3361c0ce65bc94ff9a177b0c936` |
| MEM-02 | 1,024 | `4bd285068c4d3d64fae079127c7afb251f56f1b66fb0e6d23db7dde90d3b22b0` |
| MEM-03 | 2,048 | `e725320b0d59cf371ad8051cb006a0cae276554e3cfcef3ae91c99a5e2a8b137` |
| MEM-04 | 3,584 | `b2c02d7a4505a2f3399dd98e7719673d16ba45633bc72818bee863b34f0666bc` |
| MEM-05 | 7,168 | `6a3cf50d13bdd5606271b8ecbfc2f9c6efe7e63620c293d99d8077d3902c29b5` |
| MEM-06 | 14,336 | `d63ba850ddc3741750042dfcad1fa00b2da0e3e97ff42a4382d21c135751cd9f` |
| MEM-07 | 28,672 | `e7b119e64b722e2916e398c36d46933c52b55042db6f60bac14f697b8e3f92dd` |
| MEM-08 | 57,344 | `6be1ee3e80816cc2dcefe839f20995f0bdeb72e5cb73a0ba7a1ca595e41fcdc3` |
| MEM-09 | 114,688 | `ec2bd92451406931474976c908b7b93092eba7a7da6a230e41cc463944e3a67a` |
| MEM-10 | 229,376 | `526af586c707514edc8e3756a1a84bc229596c452cc4a85c2bb7a17862e0de99` |

The 28,672-token MEM-07 prompt matched six request configurations,
one each for SUSTAIN-01 and RECOVERY-01 and four for OUTPUT-01
(128, 512, 1,024 and 2,048 output tokens). A seventh file held
the same reference prompt. It adds no independent observation.

The context monitors used `ps -p PID -o rss=` for resident memory
and `vmmap -summary PID` for memory mapping summaries. Replace
`PID` with the server process ID.

Repeated synthetic records allow controlled performance comparisons.
They do not establish behavior on diverse project documents.

## Request settings

| Parameter | Setting |
|---|---|
| temperature | 0 |
| seed | 42 |
| stream | false |
| cache_prompt | false |
| ignore_eos | true |
| n_predict for the context experiments | 128 |
| n_predict for sustained and recovery experiments | 128 |
| n_predict for output scaling | 128, 512, 1,024 or 2,048 |

The benchmark supplied token identifiers as the prompt.
Prompt caching was disabled for the controlled requests.
Ignoring the end-of-sequence token allowed the experiments to
measure the requested output lengths.

These settings support controlled timing comparisons.
They are not a general recommendation for document generation.

## Calculation methods

### Context utilization

Prompt occupancy = input tokens / context capacity × 100.

Request utilization = (input tokens + output tokens) / context capacity × 100.

The context_utilization_pct column records request utilization.

For MEM-07, 28,672 input tokens occupy 87.5% of the 32,768-token
context. Including 128 generated tokens produces 87.890625%
request utilization, published as 87.891%.

### Processing throughput

Prompt throughput = input tokens / prompt seconds.

Generation throughput = (output tokens - 1) / generation seconds.

The generation calculation follows the timing convention observed
in the engine measurements. A 128-token response contributes
127 token intervals to this calculation.

Engine time = prompt seconds + generation seconds.

Engine time excludes model startup, shutdown, scheduled idle
periods and recovery observation periods.

### Estimated output time

The longer-output estimates use the corresponding context
experiment's measured prompt time and generation throughput.

Estimated seconds = prompt seconds + (requested output tokens - 1) / generation tokens per second.

To reproduce an estimated result, locate its operating profile,
follow reference_test to the context dataset and use that row's
prompt_seconds and generation_tokens_per_second.

The catalog's Operating profiles v1 evidence label identifies
the original estimate calculation. The public context measurements
and formula above allow the calculation to be repeated.

All 15 published estimates were recalculated from the public
measurements. The largest absolute difference was below
0.001 seconds.

Estimates assume unchanged generation throughput. Only the
32K profile has three independent measurements at each of the
four published output lengths.

### Memory calculations

Active RSS increase = active peak RSS - loaded idle RSS.

Peak RSS in GiB = sampled peak RSS in MiB / 1,024.

Context reserve = configured context - input tokens - output tokens.

A zero reserve leaves no capacity for additional tokens.
Application prompts may require additional formatting, instructions
or special tokens.

### Statistical conventions

OUTPUT-01 used three independent server processes at each
requested output length.

The median is the middle observation after sorting the three
measurements.

The engine time coefficient of variation uses the population
standard deviation of the observed runs.

CV percentage = population standard deviation / arithmetic mean × 100.

The population convention describes the observed measurements.
Three repetitions provide limited evidence about variability
outside the tested runs.

## Recovery acceptance criteria

RECOVERY-01 evaluated the following thirteen technical criteria.

| Criterion | Result |
|---|---|
| All ten planned cycles completed successfully | PASS |
| All cycles accepted | PASS |
| Independent server processes | PASS |
| Zero cached prompt tokens | PASS |
| Zero context truncations | PASS |
| Zero swap growth | PASS |
| Zero observed swap activity | PASS |
| Successful server shutdowns | PASS |
| All inference servers stopped | PASS |
| Display report unchanged | PASS |
| Prompt throughput decline within 10% | PASS |
| Generation throughput decline within 10% | PASS |
| Final recovery observation completed | PASS |

Throughput comparisons used the median of the first three
cycles and the median of the last three cycles.

The protocol also defined separate memory review thresholds.

| Review condition | Threshold |
|---|---:|
| Growth in sampled peak server RSS | 128 MiB |
| Growth in recovered wired memory | 256 MiB |
| Final wired memory above baseline | 256 MiB |

None of these review flags was raised in RECOVERY-01.

These thresholds apply to the repeated loading experiment.
The separate sustained experiment retained a qualified recovery
result. Its original recovery measurement was 416.172 MiB above
baseline.

See the [stability and recovery report](../stability-results.md)
for the distinction between these experiments.

## Data dictionary

### context-scaling.csv

Records: 10. Fields: 23.

| Field | Unit or type | Definition |
|---|---|---|
| `test_id` | Identifier | Context experiment identifier from MEM-01 through MEM-10. |
| `context` | Tokens | Configured context capacity. |
| `input_tokens` | Tokens | Number of input tokens submitted for processing. |
| `output_tokens` | Tokens | Number of generated output tokens. |
| `context_utilization_pct` | Percent | Combined input and output tokens divided by configured context capacity, multiplied by 100. |
| `startup_seconds` | Seconds | Elapsed server startup time recorded by the benchmark. |
| `kv_buffer_mib` | MiB | Key-value cache buffer allocation reported by the inference engine. |
| `loaded_idle_rss_mib` | MiB | Representative loaded idle server resident memory before the user request. |
| `active_peak_rss_mib` | MiB | Maximum sampled resident memory during inference. |
| `post_inference_rss_mib` | MiB | Reported resident memory during the post-inference observation period. |
| `active_increase_mib` | MiB | Active peak RSS minus loaded idle RSS. |
| `lifetime_peak_rss_mib` | MiB | Largest RSS observation across all sampled server stages. |
| `lifetime_peak_rss_gib` | GiB | Lifetime sampled peak RSS in MiB divided by 1,024. |
| `peak_footprint_mib` | MiB | Reported peak physical footprint from the memory mapping inspection, subject to source display precision. |
| `inference_samples` | Count | RSS observations collected during inference. |
| `prompt_tokens_per_second` | Tokens/s | Input token count divided by prompt processing seconds. |
| `generation_tokens_per_second` | Tokens/s | Generated token count minus one, divided by generation seconds. |
| `prompt_seconds` | Seconds | Engine-reported prompt processing time. |
| `generation_seconds` | Seconds | Engine-reported output generation time. |
| `engine_seconds` | Seconds | Sum of prompt and generation time, subject to rounding. |
| `swap_checkpoints` | Count | Number of discrete swap observations. |
| `zero_swap_at_checkpoints` | Boolean | True when observed swap usage was zero at every recorded checkpoint. |
| `validation_passed` | Boolean | Whether the experiment passed its recorded technical validation checks. |

### output-scaling.csv

Records: 4. Fields: 8.

| Field | Unit or type | Definition |
|---|---|---|
| `output_tokens` | Tokens | Requested and validated output length. |
| `context` | Tokens | Fixed configured context capacity. |
| `input_tokens` | Tokens | Fixed input length shared by the output experiments. |
| `runs` | Count | Independent server runs contributing to the group. |
| `reference_seconds` | Seconds | Original 128-token measurement or longer-output estimate used for comparison. |
| `median_engine_seconds` | Seconds | Median measured engine time across the independent runs. |
| `median_generation_tps` | Tokens/s | Median generation throughput across the independent runs. |
| `engine_cv_pct` | Percent | Population standard deviation of engine time divided by its arithmetic mean, multiplied by 100. |

### operating-profiles.csv

Records: 7. Fields: 16.

| Field | Unit or type | Definition |
|---|---|---|
| `profile` | Name | Descriptive operating profile. |
| `reference_test` | Identifier | Context experiment supplying the profile measurement. |
| `context` | Tokens | Configured context capacity. |
| `tested_input_tokens` | Tokens | Input length used by the reference experiment. |
| `tested_output_tokens` | Tokens | Output length used by the reference experiment. |
| `remaining_context_tokens` | Tokens | Context capacity remaining after the tested input and output. |
| `kv_mib` | MiB | Reference key-value cache buffer allocation. |
| `peak_rss_gib` | GiB | Maximum sampled server resident memory for the reference experiment. |
| `prompt_tps` | Tokens/s | Reference prompt processing throughput. |
| `generation_tps` | Tokens/s | Reference output generation throughput. |
| `measured_engine_seconds` | Seconds | Engine time from the single reference context experiment. |
| `proposed_use` | Text | Suggested workload category requiring separate application evaluation. |
| `provisional_default` | Boolean | Whether the profile is the provisional starting configuration. |
| `sustained_inference_tested` | Boolean | Whether sustained inference was evaluated at this context. |
| `repeated_loading_tested` | Boolean | Whether repeated server loading and shutdown were evaluated at this context. |
| `application_accuracy_validated` | Boolean | Whether application accuracy was established by these performance experiments. |

### output-timing-catalog.csv

Records: 28. Fields: 12.

| Field | Unit or type | Definition |
|---|---|---|
| `profile` | Name | Operating profile associated with the timing scenario. |
| `context` | Tokens | Configured context capacity. |
| `input_tokens` | Tokens | Assumed input length for this timing scenario. |
| `output_tokens` | Tokens | Requested output length for this timing scenario. |
| `remaining_tokens` | Tokens | Capacity remaining after input and output. Blank when the request exceeds capacity. |
| `fits_context` | Boolean | Whether combined input and output fit within the configured capacity. |
| `zero_context_reserve` | Boolean | Whether the request consumes exactly the configured capacity. |
| `engine_seconds` | Seconds | Measured or estimated engine time. Blank when the request exceeds capacity. |
| `timing_status` | Category | Evidence classification defined below. |
| `repetitions` | Count | Number of directly measured runs represented by the timing entry. |
| `evidence` | Text | Reference experiment, estimate source or context capacity explanation. |
| `application_accuracy_validated` | Boolean | Whether this scenario has application accuracy validation from these experiments. |

## Timing evidence classifications

| Classification | Entries | Interpretation |
|---|---:|---|
| MEASURED_MEDIAN | 4 | Median of three independent measurements |
| MEASURED_SINGLE_RUN | 6 | One measured context experiment |
| ESTIMATED | 15 | Calculated from the reference prompt time and generation rate |
| DOES_NOT_FIT | 3 | Combined input and output exceed context capacity |

Of the 28 catalog entries, 25 fit arithmetically within the
configured context. Three of these consume the entire context,
leaving 22 entries with positive reserve.

The operating profile names describe proposed workload categories.
They represent engineering recommendations pending application
evaluation.

## Reproducibility and limitations

The public repository provides aggregate measurements,
calculation definitions, research reports and the chart generator.

Readers can independently check the following items using the
published datasets.

- Context utilization and remaining capacity.
- Resident memory unit conversions.
- Active resident memory increases.
- Prompt and generation throughput within rounding precision.
- Estimated output processing times.
- Timing evidence classifications.
- Research chart generation.

The original raw measurements, complete synthetic token arrays,
monitoring controllers, server logs and individual response
artifacts are retained separately.

Exact experiment reproduction and independent recalculation of
all aggregate statistics require additional source artifacts.

The context scaling comparison contains one observation per
configuration. Prompt length and configured context increased
together in the scaling experiment.

The output experiment used one fixed synthetic input and three
repetitions per output length. Results may differ with other
inputs, engines, quantizations, hardware or concurrent workloads.

No production readiness or application accuracy conclusion
follows from these performance measurements.

## Related documentation

- [Memory and context scaling](../memory-results.md)
- [Stability and recovery](../stability-results.md)
- [Output scaling](../output-scaling.md)
- [Operating profiles](../operating-profiles.md)
- [Chart generator](../../scripts/build_memory_charts.py)
- [Project overview](../../README.md)
