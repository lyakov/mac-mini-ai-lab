# Output length and execution time

Mac Mini AI Lab | December 2026

Research series OUTPUT-01

## Executive summary

How much additional time does a local language model need
to produce a longer response after processing a large
document?

This experiment examined four output lengths while holding
the model, input, context and inference configuration constant.

The model evaluated 28,672 synthetic input tokens and
generated responses of 128, 512, 1,024 and 2,048 tokens.

Each configuration was repeated three times using a fresh
server process.

Increasing the requested output length by a factor of
16 increased median engine execution time by a factor
of approximately 2.66.

Median execution time increased from 31.79 seconds to
84.61 seconds. Generation throughput declined by
approximately 1.03%.

Peak sampled server RSS varied by only 2.61 MiB across
all twelve experiments.

The results support practical timing estimates for
the tested configuration. Response accuracy and usefulness
require separate application-level evaluation.

## Key findings

| Measurement | Result |
|---|---:|
| Independent server processes | 12 |
| Accepted requests | 12 |
| Output configurations | 4 |
| Repetitions per configuration | 3 |
| Configured context | 32,768 tokens |
| Input per request | 28,672 tokens |
| Total input tokens | 344,064 |
| Total generated tokens | 11,136 |
| Total engine time | 645.0184 seconds |
| Maximum output length | 2,048 tokens |
| Maximum sampled server RSS | 4,064 MiB |
| Maximum observed swap | 0 MiB |
| Acceptance criteria passed | 14 |
| Review flags raised | 0 |

## Research objectives

1. Measure execution time at four response lengths.
2. Determine whether generation speed changes as output grows.
3. Examine memory consumption across output lengths.
4. Compare measured execution times with previous estimates.
5. Establish a provisional timing model for subsequent testing.

## Test configuration

| Component | Configuration |
|---|---|
| Computer | Mac mini |
| Processor | Apple M6 |
| Unified memory | 32 GiB |
| Model | Qwen3.5-4B |
| Quantization | Q4_K_M |
| Engine | llama.cpp, llama-server |
| Engine build | 13368 |
| Backend | Metal |
| GPU offload | All 33 layers |
| Flash Attention | Enabled |
| CPU threads | 2 |
| Parallel request slots | 1 |
| Configured context | 32,768 tokens |
| Input tokens | 28,672 |
| Temperature | 0 |
| Seed | 42 |
| Prompt cache reuse | Disabled |
| End-of-sequence stopping | Ignored |
| Input material | Synthetic |

The experiment reused the synthetic input from the MEM-07
reference configuration.

Ignoring the end-of-sequence token allowed the experiment
to request a fixed number of generated tokens. It does not
establish the natural response length of any application.

## Experimental design

The [research data dictionary](measurements/README.md)
documents the controlled request settings, shared input sequence,
measurement procedures and statistical conventions.

All four output configurations used the same 28,672-token input
array. Each output length was measured using three independent
server processes.

### Output configurations

| Test | Output tokens | Input tokens | Remaining context |
|---|---:|---:|---:|
| OUT-01 | 128 | 28,672 | 3,968 |
| OUT-02 | 512 | 28,672 | 3,584 |
| OUT-03 | 1,024 | 28,672 | 3,072 |
| OUT-04 | 2,048 | 28,672 | 2,048 |

The remaining context calculation subtracts evaluated input
and requested output from the configured context capacity.

### Execution order

The experiment varied the order of the four configurations
across three rounds.

| Cycle | Round | Test | Output tokens |
|---:|---:|---|---:|
| 1 | 1 | OUT-01 | 128 |
| 2 | 1 | OUT-02 | 512 |
| 3 | 1 | OUT-03 | 1,024 |
| 4 | 1 | OUT-04 | 2,048 |
| 5 | 2 | OUT-04 | 2,048 |
| 6 | 2 | OUT-03 | 1,024 |
| 7 | 2 | OUT-02 | 512 |
| 8 | 2 | OUT-01 | 128 |
| 9 | 3 | OUT-03 | 1,024 |
| 10 | 3 | OUT-01 | 128 |
| 11 | 3 | OUT-04 | 2,048 |
| 12 | 3 | OUT-02 | 512 |

Each round contained all four output lengths.

The schedule reduced dependence on a single ascending
execution order. It was a predetermined sequence rather
than a randomized experimental design.

### Measurement procedure

1. Observe the initial system baseline for 120 seconds.
2. Start a fresh local inference server.
3. Observe loaded idle memory for 15 seconds.
4. Submit the selected synthetic request.
5. Record prompt processing and generation timings.
6. Validate token counts and response integrity.
7. Stop the server.
8. Observe system recovery for 60 seconds.
9. Repeat for all twelve cycles.
10. Observe final system recovery for five minutes.

Server RSS was sampled approximately once per second.
System memory was sampled approximately every five seconds.

The completed experiment collected 839 server RSS samples
and 397 system memory samples.

### Execution time definition

Engine execution time includes prompt processing and
token generation.

It excludes model startup, monitoring preparation,
network overhead, recovery intervals and external
document processing.

## Measured output performance

![Reference and measured engine execution times for four output lengths](output-latency.svg)

The chart compares the original reference times with
the medians from the twelve new measurements.

The 128-token reference came from the earlier MEM-07
measurement. The other three reference times were
estimates prepared before OUTPUT-01.

### Group medians

| Output tokens | Prompt seconds | Generation seconds | Engine seconds | Generation t/s |
|---:|---:|---:|---:|---:|
| 128 | 28.3346 | 3.4571 | 31.7917 | 36.7360 |
| 512 | 28.2935 | 13.9669 | 42.2600 | 36.5864 |
| 1,024 | 28.3224 | 28.0354 | 56.3460 | 36.4896 |
| 2,048 | 28.3034 | 56.3042 | 84.6076 | 36.3560 |

Prompt time, generation time and engine time are
independently calculated group medians. Their rounded
components may not sum to the displayed engine median.

The [aggregate measurement dataset](measurements/output-scaling.csv)
provides additional timing precision.

## Individual measurements

| Cycle | Output tokens | Engine seconds | Peak sampled RSS MiB |
|---:|---:|---:|---:|
| 1 | 128 | 31.7556 | 4063.281 |
| 2 | 512 | 42.2704 | 4062.734 |
| 3 | 1,024 | 56.3851 | 4063.531 |
| 4 | 2,048 | 84.5864 | 4063.406 |
| 5 | 2,048 | 84.6076 | 4063.984 |
| 6 | 1,024 | 56.3377 | 4062.562 |
| 7 | 512 | 42.2600 | 4063.516 |
| 8 | 128 | 31.8019 | 4061.391 |
| 9 | 1,024 | 56.3460 | 4062.688 |
| 10 | 128 | 31.7917 | 4063.781 |
| 11 | 2,048 | 84.6309 | 4064.000 |
| 12 | 512 | 42.2450 | 4063.297 |

All twelve requests evaluated the complete input and
generated the requested number of output tokens.

No request reused cached prompt tokens or reported
context truncation.

## Measurement consistency

The coefficient of variation uses population standard deviation
divided by arithmetic mean and multiplied by 100.

The three observations for each output length describe the
measured runs. They provide limited evidence about variability
across other workloads or environments.

The coefficient of variation expresses population standard
deviation as a percentage of the group mean.

| Output tokens | Engine time CV | Median generation t/s |
|---:|---:|---:|
| 128 | 0.0624% | 36.7360 |
| 512 | 0.0247% | 36.5864 |
| 1,024 | 0.0367% | 36.4896 |
| 2,048 | 0.0215% | 36.3560 |

The largest observed group timing coefficient of variation
was approximately 0.0624%.

The measurements were highly consistent within this experiment.
Three repetitions per configuration provide limited evidence
about variability across different days, system conditions
or software versions.

## Reference estimate evaluation

The original longer-output estimates used the measured prompt
processing time and generation rate from MEM-07.

Estimated seconds = prompt seconds + (requested output tokens - 1) / generation tokens per second.

The subtraction of one follows the engine timing convention.
The 128-token reference was a direct measurement.

The [calculation methods](measurements/README.md)
explain how to reproduce the other estimated operating catalog
entries from the public context dataset.

The earlier operating profile estimates assumed that
generation throughput remained approximately constant
as responses became longer.

| Output tokens | Reference seconds | Measured median seconds | Difference |
|---:|---:|---:|---:|
| 128 | 31.8104 | 31.7917 | -0.0588% |
| 512 | 42.2390 | 42.2600 | +0.0498% |
| 1,024 | 56.1440 | 56.3460 | +0.3598% |
| 2,048 | 83.9550 | 84.6076 | +0.7774% |

### Aggregate estimation results

| Measurement | Result |
|---|---:|
| Reference total engine time | 642.4452 s |
| Actual total engine time | 645.0184 s |
| Difference | +2.5732 s |
| Relative difference | +0.4005% |
| Mean absolute error across twelve cycles | 0.2281 s |
| Mean absolute percentage error | 0.3221% |
| Mean absolute percentage error for estimated lengths only | 0.4008% |
| Maximum individual absolute percentage error | 0.8051% |
| Maximum absolute group median error | 0.7774% |

All measured group medians were within 1% of their
respective reference values.

The estimates became slightly more optimistic as output
length increased.

The results support the previous estimation method within
the tested conditions.

## Output timing model

Ordinary least squares regression was applied to all
twelve individual engine execution measurements.

```text
Engine seconds ≈ 28.2060
               + (27.5275 / 1000) × generated tokens
```

This equation applies to the tested 28,672-token input
and 32,768-token context configuration.

| Regression metric | Result |
|---|---:|
| Individual observations | 12 |
| Distinct output lengths | 4 |
| Minimum output length | 128 tokens |
| Maximum output length | 2,048 tokens |
| Fitted intercept | 28.2060 seconds |
| Additional time per output token | 27.5275 ms |
| Implied marginal throughput | 36.3274 tokens/s |
| R² | 0.999995 |
| In-sample mean absolute error | 0.0398 seconds |
| Maximum in-sample absolute error | 0.0723 seconds |

The fitted intercept approximates the fixed portion of
execution time for this workload.

The slope represents the observed additional engine time
associated with each additional generated token.

The regression was evaluated against the observations
used to fit it. Independent validation remains outstanding.

Do not apply the equation directly to different input
lengths, models, context sizes or concurrent workloads.

## Time distribution

Prompt evaluation accounted for a substantial portion
of total execution time, especially for shorter responses.

| Output tokens | Approximate prompt share | Approximate generation share |
|---:|---:|---:|
| 128 | 89% | 11% |
| 512 | 67% | 33% |
| 1,024 | 50% | 50% |
| 2,048 | 33% | 67% |

At approximately 1,024 output tokens, prompt processing
and generation required similar amounts of time.

This relationship reflects the fixed input length in
this experiment.

## Memory consumption

| Output tokens | Median peak RSS MiB | Maximum sampled RSS MiB | VMMap footprint after inference |
|---:|---:|---:|---:|
| 128 | 4063.2812 | 4063.7812 | ~1.4 GiB |
| 512 | 4063.2969 | 4063.5156 | ~1.4 GiB |
| 1,024 | 4062.6875 | 4063.5312 | ~1.4 GiB |
| 2,048 | 4063.9844 | 4064.0000 | ~1.4 GiB |

### Physical footprint measurement precision

The monitoring script collected physical footprint using
`vmmap -summary` after model loading and after inference.

All twelve loaded observations displayed 1.2G. All twelve
post-inference observations displayed 1.4G.

The monitoring script interpreted G using a binary multiplier
of 1,024 MiB per GiB. Converting 1.4G produced 1,433.6 MiB.
The conversion did not increase measurement precision.

The original output displayed one decimal place in G units.
A displayed increment of 0.1 GiB corresponds to approximately
102.4 MiB under this conversion.

The extraction function captured the current physical
footprint. VMMap also reported a separate peak footprint.
Both fields displayed the same value at each corresponding
observation in these experiments.

The available records cannot resolve smaller differences
between output configurations. Identical displayed footprint
values do not establish identical underlying memory use.

The sampled server RSS measurements below come from a
different measurement source and retain their recorded
precision.

### Overall sampled RSS statistics

| Measurement | Result |
|---|---:|
| Minimum cycle peak | 4061.3906 MiB |
| Maximum cycle peak | 4064.0000 MiB |
| Median cycle peak | 4063.3516 MiB |
| Peak measurement range | 2.6094 MiB |
| Population standard deviation | 0.7081 MiB |
| Coefficient of variation | 0.0174% |

The median peak RSS difference between the shortest and
longest output configurations was approximately 0.7032 MiB.

Increasing output length within the existing context produced
little change in sampled resident memory.

The fixed context and KV allocation are important conditions
when interpreting this observation.

## Memory recovery

The final recovery interval lasted approximately five minutes.

| Measurement | Baseline | Final recovery | Difference |
|---|---:|---:|---:|
| Wired memory MiB | 1841.625 | 1837.578 | -4.047 |
| Free memory MiB | 2383.422 | 2391.750 | +8.328 |
| Compressor MiB | 356.625 | 356.453 | -0.172 |
| Memory pressure free indicator | 92% | 92% | 0 percentage points |

Additional observations included:

- Maximum recorded swap usage of zero.
- No new swap-ins.
- No new swap-outs.
- No new page-outs.
- Twelve successful server shutdowns.
- An unchanged recorded display configuration.

The final wired memory measurement remained close to
the initial baseline.

## Practical implications for document processing

The experiment provides initial timing guidance for
future document workloads.

| Proposed deliverable | Output budget | Measured median engine time |
|---|---:|---:|
| Short classification or extraction | 128 tokens | 31.79 s |
| Concise summary | 512 tokens | 42.26 s |
| Structured document analysis | 1,024 tokens | 56.35 s |
| Detailed report draft | 2,048 tokens | 84.61 s |

These examples describe potential output budgets.
The experiments did not evaluate the quality of those
deliverables.

The time required to convert documents, construct prompts,
retrieve source material, validate citations and review
generated results would add to the measured engine time.

### Selecting an output budget

Choose the response length according to the information
that must be returned.

For example, a structured extraction may require fewer
tokens than a narrative report containing supporting
evidence and detailed explanations.

Reserve enough context for the complete input, instructions,
citations and expected response.

### Repeated document processing

The fixed input required approximately 28.3 seconds of
prompt processing during each request.

Future research should compare several independent
document requests with a consolidated request that
produces multiple structured outputs.

Prompt caching should be evaluated separately because
it was deliberately disabled in this experiment.

## Acceptance results

All fourteen predefined acceptance criteria passed.

| Criterion | Result |
|---|---|
| Twelve successful cycles | PASS |
| All requests accepted | PASS |
| Three repetitions per output length | PASS |
| Independent server processes | PASS |
| Zero cached prompt tokens | PASS |
| Zero truncations | PASS |
| Zero observed swap usage | PASS |
| Zero swap activity | PASS |
| All servers stopped | PASS |
| Display configuration unchanged | PASS |
| Cycle recovery completed | PASS |
| Final recovery completed | PASS |
| Input token total verified | PASS |
| Output token total verified | PASS |

### Additional review indicators

| Review indicator | Result |
|---|---|
| Reference estimation error | Clear |
| Generation throughput decline | Clear |
| Engine time variation | Clear |
| Generation throughput variation | Clear |
| Final wired memory growth | Clear |
| Incomplete footprint extraction | Clear |

Research disposition

`PASS_OUTPUT_SCALING_VALIDATION`

## Reproduce the published chart

From the repository root, run

```bash
python3 scripts/build_memory_charts.py
python3 scripts/build_memory_charts.py --check
```

The chart generator reads the aggregate output dataset
and produces the SVG included in this report.

- [Output scaling dataset](measurements/output-scaling.csv)
- [Research chart generator](../scripts/build_memory_charts.py)

The individual measurements displayed in this report are
rounded. Small differences may occur when recalculating
statistics from displayed values.

## Timing estimates and cross-experiment variability

The output scaling experiment evaluated the agreement between
reference timing estimates and controlled measurements.

Its estimates-only mean absolute percentage error was
approximately 0.40%. The mean absolute percentage error across
all twelve cycles, including the 128-token reference group,
was approximately 0.32%.

A separate retrospective comparison examined 71 requests with
identical 28,672-token inputs and 128 generated tokens across
four experiments.

The coefficient of variation across the four experiment
median engine times was 0.259%.
The complete sustained workload had a within-experiment engine
time coefficient of variation of 0.696%.

These results show that observed timing variability is relevant
when interpreting small differences between estimated and
measured execution times.

Mean absolute percentage error and coefficient of variation
measure different properties. Their numerical similarity
does not establish a measurement noise floor.

The available evidence supports approximate timing estimates
for the tested configuration. It does not establish a general
prediction error bound for future documents, operating
conditions or server sessions.

See the [cross-experiment analysis](stability-results.md)
for the comparison method, individual experiment aggregates
and limitations.

## Research limitations

- One model architecture and quantization.
- One hardware configuration.
- One configured context size.
- One fixed synthetic input sequence.
- Four distinct output lengths.
- Three repetitions per output length.
- Forced output lengths.
- One parallel request slot.
- Prompt cache reuse disabled.
- No application accuracy evaluation.
- No independent validation of the fitted timing model.
- No conclusions about response lengths beyond 2,048 tokens.

## Related research

- [Memory and context scaling](memory-results.md)
- [Sustained inference and recovery](stability-results.md)
- [Earlier M6 inference benchmarks](benchmark-results.md)
- [Project management extraction evaluation](pm-evaluation-results.md)
- [Project roadmap](../ROADMAP.md)
