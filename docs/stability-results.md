# Sustained inference and memory recovery

Mac Mini AI Lab | December 2026

Research series SUSTAIN-01 and RECOVERY-01

## Executive summary

Can a local language model maintain consistent performance
during sustained use? Does repeatedly loading and unloading
the model leave progressively more memory allocated?

Two controlled experiments examined these questions on a
Mac mini with an Apple M6 processor and 32 GiB of unified memory.

The sustained experiment completed 57 consecutive requests
over approximately 30 minutes and 27 seconds.

Prompt processing throughput declined by 0.44%.
Generation throughput declined by 1.84%.
Both remained within the predefined 10% evaluation limits.

Five of the nine requests in the final comparison window
experienced a temporary slowdown. An exploratory comparison
excluding these requests found a 0.0490% decline in
generation throughput. The original acceptance results
remain unchanged.

During sustained-test recovery, median wired memory remained
416.17 MiB above the initial baseline. The separate recovery
experiment used a 256 MiB review threshold. That threshold
was not an original acceptance criterion for the sustained
experiment. The cause of the elevated wired memory remains
undetermined.

A separate recovery experiment completed ten independent
model loading, inference and shutdown cycles. Final recovered
wired memory was approximately 5.71 MiB below its initial
baseline.

Neither experiment recorded swap activity.

The results support continued single-user workload testing
with the 32K operating profile. Longer unattended operation,
concurrent requests and application-level accuracy require
additional evaluation.

## Research summary

| Measurement | SUSTAIN-01 | RECOVERY-01 |
|---|---:|---:|
| Model loads | 1 | 10 |
| Successful requests | 57 | 10 |
| Input tokens per request | 28,672 | 28,672 |
| Output tokens per request | 128 | 128 |
| Total input tokens | 1,634,304 | 286,720 |
| Total generated tokens | 7,296 | 1,280 |
| Cached prompt tokens | 0 | 0 |
| Observed swap usage | 0 MiB | 0 MiB |
| Server shutdown | Successful | Successful |
| Final recovery observation | 300 seconds | 300 seconds |

The combined experiments evaluated 67 requests across
11 server loads.

## Test configuration

The [research data dictionary](measurements/README.md)
documents the monitoring commands, sampling intervals,
request settings and recovery acceptance criteria.

The sustained and repeated loading experiments used identical
28,672-token input arrays. The output scaling experiment used
the same input sequence.

The request configuration disabled prompt caching and streaming,
set temperature to zero and used seed 42. End-of-sequence handling
was overridden to obtain the requested output length.

Process RSS was sampled at one-second intervals. System memory
was sampled at five-second intervals.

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
| Configured context | 32,768 tokens |
| Evaluated input | 28,672 tokens |
| Generated output | 128 tokens |
| CPU threads | 2 |
| Parallel request slots | 1 |
| Temperature | 0 |
| Seed | 42 |
| Prompt cache reuse | Disabled |
| Input material | Synthetic |

Both experiments reused the same synthetic request as the
32K context reference measurement in MEM-07.

The server was required to evaluate the full input for every
request.

An identical request was intentional. It reduced variation
between measurements and allowed comparison over time.

## Experiment 1. Sustained inference

### Objective

Measure throughput stability, resident memory behavior,
thermal pressure and processor power during continuous
inference.

### Procedure

1. Observe the idle system for 60 seconds.
2. Start one model server.
3. Observe the loaded model for 30 seconds.
4. Submit identical requests sequentially for at least 30 minutes.
5. Allow the final request to finish.
6. Stop the inference server.
7. Observe system recovery for five minutes.

The experiment collected server RSS every second and
system memory measurements every five seconds.

A separate power monitoring process collected CPU power,
GPU power, GPU activity, operating frequencies and thermal
pressure at approximately five-second intervals.

### Acceptance criteria

| Criterion | Required result |
|---|---|
| Sustained workload | At least 1,800 seconds |
| Prompt throughput decline | No more than 10% |
| Generation throughput decline | No more than 10% |
| Failed requests | 0 |
| Truncated requests | 0 |
| Cached prompt tokens | 0 |
| New swap activity | 0 |
| Server shutdown | Successful |
| Recovery observation | Complete |

Median active RSS growth of 256 MiB or more was designated
for additional review.

### Execution results

| Measurement | Result |
|---|---:|
| Workload duration | 1,826.71 seconds |
| Completed requests | 57 |
| Accepted requests | 57 |
| Failed requests | 0 |
| Cached prompt tokens | 0 |
| Truncated requests | 0 |
| Server RSS samples | 1,859 |
| Active RSS samples | 1,827 |
| System memory samples | 444 |
| Thermal telemetry samples | 540 |
| Final recovery | 300.008 seconds |

## Sustained performance

The following table groups requests according to their
start time within the workload.

| Minutes | Requests | Prompt t/s | Generation t/s | Median seconds | Median RSS MiB |
|---|---:|---:|---:|---:|---:|
| 0–5 | 10 | 1005.604 | 36.599 | 31.988 | 3965.859 |
| 5–10 | 9 | 1005.909 | 36.599 | 31.979 | 3965.875 |
| 10–15 | 10 | 1006.029 | 36.598 | 31.974 | 3965.875 |
| 15–20 | 9 | 1005.989 | 36.585 | 31.977 | 3965.891 |
| 20–25 | 9 | 1006.060 | 36.591 | 31.975 | 3965.891 |
| 25–30 | 10 | 1002.695 | 36.242 | 32.106 | 3965.891 |

### First and final five-minute comparison

The predefined acceptance method compared the first and
last 300 seconds of the actual workload.

Because the final request extended the workload beyond
30 minutes, the final comparison window differs slightly
from the fixed 25–30 minute reporting interval.

| Measurement | First 300 s | Last 300 s | Change |
|---|---:|---:|---:|
| Requests assigned | 10 | 9 | |
| Prompt processing t/s | 1005.6045 | 1001.1325 | -0.4447% |
| Generation t/s | 36.5987 | 35.9246 | -1.8418% |
| Median active RSS MiB | 3965.8594 | 3965.8906 | +0.0312 MiB |

Both throughput measurements remained within the predefined
acceptance limits.

### Sensitivity of sustained throughput measurements

The original acceptance comparison assigned requests to
measurement windows using their start times.

The first 300 seconds contained requests 1–10. The final
300 seconds began approximately 1,526.71 seconds into the
workload and contained requests 49–57.

Five of the nine requests in the final window exhibited
a temporary slowdown. Requests 52–56 represented 55.56%
of that comparison group and substantially influenced
its median throughput.

A post hoc sensitivity analysis examined the same measurements
with those five requests excluded from the final window.
The original acceptance comparison remains the primary result.

#### Median performance by observation group

| Observation group | Requests | Prompt tokens/s | Generation tokens/s | Request elapsed seconds |
|---|---:|---:|---:|---:|
| First 300 seconds, requests 1–10 | 10 | 1,005.60 | 36.599 | 31.988 |
| Final 300 seconds, requests 49–57 | 9 | 1,001.13 | 35.925 | 32.185 |
| Final window excluding requests 52–56 | 4 | 1,006.05 | 36.581 | 31.976 |
| Requests 42–51 | 10 | 1,006.08 | 36.592 | 31.974 |
| Requests 52–56 | 5 | 979.23 | 35.908 | 32.820 |
| Request 57 | 1 | 1,004.26 | 36.574 | 32.027 |

Request elapsed time includes request-handling overhead.
Engine time is reported separately in the cross-experiment
analysis.

#### Throughput changes relative to the initial window

| Comparison with first 300 seconds | Prompt throughput change | Generation throughput change |
|---|---:|---:|
| Final 300 seconds, requests 49–57 | -0.4447% | -1.8418% |
| Final window excluding requests 52–56 | +0.0441% | -0.0490% |
| Requests 42–51 | +0.0472% | -0.0177% |
| Requests 52–56 | -2.6228% | -1.8867% |
| Request 57 | -0.1339% | -0.0672% |

Positive values indicate higher throughput. Negative values
indicate lower throughput. Percentage changes use the
underlying measurements before display rounding.

The original comparison measured a 0.4447% decline in prompt
processing throughput and a 1.8418% decline in generation
throughput.

Excluding requests 52–56 produced a 0.0441% increase in
prompt processing throughput and a 0.0490% decline in
generation throughput.

An additional equal-count comparison between requests
1–10 and 42–51 found a 0.0472% increase in prompt processing
throughput and a 0.0177% decline in generation throughput.

The observed slowdown was concentrated near the end of
this workload. The measurements provide limited evidence
of gradual performance degradation before request 52.

#### Interpretation and limitations

The adjusted final group contains four nonconsecutive
requests, numbered 49, 50, 51 and 57. Excluding observations
after examining the results introduces selection bias.

The equal-count comparison covers a period before the
slowdown and cannot characterize subsequent performance.

Request 57 returned close to earlier throughput levels.
A single request cannot establish sustained recovery.

The cause of the slowdown remains undetermined. The
available measurements do not establish thermal throttling,
display activity or another specific cause.

The original acceptance results and all 57 observations
remain unchanged. Longer experiments would help characterize
the frequency, duration and recovery behavior of similar events.

### Complete workload statistics

| Measurement | Minimum | Median | Maximum | CV |
|---|---:|---:|---:|---:|
| Prompt processing t/s | 977.643 | 1005.957 | 1006.944 | 0.6974% |
| Generation t/s | 35.613 | 36.592 | 36.716 | 0.5912% |
| Request duration s | 31.950 | 31.979 | 32.898 | 0.6953% |

CV is the population standard deviation divided by the mean,
expressed as a percentage.

Request duration measures elapsed time around the inference
request, including request-handling overhead. Its coefficient
of variation was 0.6953% across the 57 sustained requests.

Engine time is the sum of the reported prompt processing and
generation times. Its coefficient of variation was 0.6959%
for the same requests. The cross-experiment analysis uses
this engine-time measurement.

The two coefficients describe different timing measurements
and can differ slightly.

The observations show relatively small variation during
this particular workload.

## Sustained memory behavior

| Measurement | Result |
|---|---:|
| Minimum active RSS | 3903.422 MiB |
| Median active RSS | 3965.891 MiB |
| Maximum sampled active RSS | 4066.422 MiB |
| Maximum sampled active RSS | 3.9711 GiB |
| Median RSS growth | 0.0312 MiB |
| Maximum observed swap | 0 MiB |
| New swap-ins | 0 |
| New swap-outs | 0 |
| New page-outs | 0 |

The median resident memory measurement remained effectively
constant across the first and final comparison windows.

The experiment found no progressive server RSS growth of
operational significance during the observed interval.

Longer testing would be required to investigate low-rate
memory accumulation.

## Processor power and thermal behavior

The power monitoring session collected 540 samples over
approximately 45 minutes.

The monitoring period started before the experiment and
continued after its completion. A total of 366 sampling
intervals overlapped sustained inference.

Power measurements came from the macOS powermetrics utility.

### Sustained inference measurements

| Measurement | Result |
|---|---:|
| Average estimated CPU power | 2.421 W |
| Average estimated GPU power | 18.914 W |
| Average estimated combined processor power | 21.334 W |
| Average GPU active residency | 99.840% |
| Average active GPU frequency | 1709.22 MHz |
| Maximum reported active GPU frequency | 1735 MHz |
| Estimated processor energy | 10.83 Wh |
| Estimated GPU energy | 9.5972 Wh |
| GPU share of estimated processor energy | 88.65% |
| Nominal thermal pressure samples | 540 of 540 |

The reported combined processor power covers CPU, GPU
and neural engine estimates.

Total electrical consumption at the wall was not measured.
Storage, other components and power supply losses are outside
these processor energy estimates.

### Five-minute power observations

| Minutes | CPU W | GPU W | Combined W | GPU MHz | GPU active |
|---|---:|---:|---:|---:|---:|
| 0–5 | 2.412 | 18.922 | 21.335 | 1708.5 | 99.55% |
| 5–10 | 2.429 | 19.017 | 21.445 | 1710.5 | 99.96% |
| 10–15 | 2.408 | 18.889 | 21.297 | 1707.9 | 99.96% |
| 15–20 | 2.454 | 19.002 | 21.457 | 1710.6 | 99.96% |
| 20–25 | 2.406 | 18.974 | 21.380 | 1710.0 | 99.96% |
| 25–30 | 2.429 | 18.727 | 21.156 | 1708.3 | 99.96% |

Average processor power remained relatively consistent
across the observed five-minute intervals.

### Estimated energy efficiency

| Measurement | Result |
|---|---:|
| Estimated processor energy per request | 0.1899 Wh |
| Estimated processor energy per request | 683.72 J |
| Estimated Wh per million input tokens | 6.624 Wh |
| Input tokens per estimated processor joule | 41.94 |

The energy calculation includes generation of 128 output
tokens per request. Idle processor power was not subtracted.

Different input lengths, output lengths and model configurations
will change these measurements.

## Telemetry consistency review

The raw telemetry contained two GPU power readings per
sampling interval.

The two readings differed in 289 of 540 samples.
Most differences were small. Twelve differences exceeded
1,000 mW.

The first GPU reading agreed with the reported combined
processor power calculation within 1 mW for all 540 samples.

The second GPU reading produced occasional larger residuals.

| GPU energy calculation | Estimated energy |
|---|---:|
| First GPU reading | 9.5971649 Wh |
| Second GPU reading | 9.5971247 Wh |
| Relative difference | Below 0.001% |

The integrated energy estimate was largely insensitive
to the choice of GPU reading.

Individual peak power readings require additional caution.

For example, one interval reported combined processor
power of 43.284 W. The preceding interval reported 3.178 W
despite high GPU activity in both intervals.

The available evidence does not establish whether these
individual excursions represent actual transient power
changes or measurement accounting behavior.

Use sustained averages for comparisons and retain the
raw peak readings as qualified observations.

## Investigation of late workload slowdown

Requests 52 through 56 showed a temporary decline in
throughput.

| Measurement | Requests 1–51 | Requests 52–56 | Request 57 |
|---|---:|---:|---:|
| Prompt t/s | 1005.978 | 979.229 | 1004.258 |
| Generation t/s | 36.593 | 35.908 | 36.574 |
| Request seconds | 31.977 | 32.820 | 32.027 |
| Combined processor W | 21.364 | 21.084 | 20.897 |
| GPU MHz | 1709.7 | 1711.3 | 1706.4 |

Performance returned close to its earlier level during
the final request.

Thermal pressure remained nominal. The slowdown interval
did not show a corresponding sustained decline in average
GPU frequency.

The cause remains undetermined.

The measurements do not provide sufficient evidence to
attribute the slowdown to thermal throttling.

## Sustained recovery qualification

A display connection change was reported during the latter
part of the overall monitoring session.

The original recovery analysis showed an increase in
wired memory during the final recovery minute.

| Measurement | Wired memory |
|---|---:|
| Initial baseline median | 1704.945 MiB |
| Earlier recovery comparison median | 1787.250 MiB |
| Original final recovery median | 2121.117 MiB |
| Original final difference | +416.172 MiB |

The timing of the reported display activity overlapped
part of the recovery observation.

Power and memory measurements also showed activity before
the estimated display event boundary. The available evidence
cannot establish a precise causal relationship.

The original measurements remain preserved. The sustained
experiment passed its performance and memory acceptance
criteria with a qualification on recovery interpretation.

A separate controlled experiment examined repeated loading
and recovery with the display configuration held stable.

## Experiment 2. Repeated loading and recovery

### Objective

Determine whether successive model loading and shutdown
cycles produce measurable accumulation of resident or
system wired memory.

### Procedure

1. Observe the idle system for 120 seconds.
2. Start a fresh inference server.
3. Observe the loaded model for 15 seconds.
4. Execute one complete synthetic request.
5. Stop the server and confirm termination.
6. Observe recovery for 60 seconds.
7. Repeat until ten cycles are complete.
8. Observe final recovery for 300 seconds.

The physical monitor had been disconnected before the
experiment.

macOS continued to report one sleeping online display.
Core Graphics reported zero active displays during
the preliminary verification.

The recorded display configuration remained unchanged
throughout the controlled experiment.

### Execution results

| Measurement | Result |
|---|---:|
| Planned cycles | 10 |
| Completed cycles | 10 |
| Accepted cycles | 10 |
| Independent server processes | 10 |
| Successful shutdowns | 10 |
| Cached tokens | 0 |
| RSS samples | 482 |
| System memory samples | 301 |
| Final recovery duration | 300.0102 seconds |
| Acceptance criteria passed | 13 |
| Memory review flags | 0 |

### Individual throughput measurements

| Cycle | Prompt t/s | Generation t/s |
|---|---:|---:|
| 1 | 1012.884 | 36.860 |
| 2 | 1013.126 | 36.731 |
| 3 | 1013.245 | 36.733 |
| 4 | 1012.780 | 36.717 |
| 5 | 1014.191 | 36.744 |
| 6 | 1012.172 | 36.706 |
| 7 | 1011.845 | 36.762 |
| 8 | 1012.812 | 36.774 |
| 9 | 1012.437 | 36.736 |
| 10 | 1013.200 | 36.692 |

All ten server processes completed their requests and
terminated successfully.

## Recovery analysis

The [recovery acceptance criteria](measurements/README.md)
list all thirteen technical checks and the three separate memory
review thresholds.

All thirteen acceptance checks passed. None of the memory review
flags was raised.

The repeated loading experiment evaluates ten independent server
lifecycles. Its results do not resolve the qualified recovery
measurement from the separate sustained experiment.

The analysis compared median measurements from the first
three cycles with the last three cycles.

Cycle recovery used the median of the final 30 seconds
of each recovery interval.

Final system recovery used the median of the final
60 seconds of the five-minute observation.

| Measurement | Observed change | Review threshold |
|---|---:|---:|
| Peak sampled RSS | -2.0938 MiB | +128 MiB |
| Recovered wired memory | -6.484 MiB | +256 MiB |
| Final wired memory versus baseline | -5.71 MiB | +256 MiB |

All three memory review flags remained clear.

The negative differences are small relative to normal
system memory variation. They provide no evidence of
progressive memory accumulation across the tested cycles.

The results do not rule out memory leaks under longer,
larger or different workloads.

## Operational recommendations

### Repeated interactive requests

Keeping one server loaded is a reasonable starting point
for repeated requests at the tested 32K configuration.

The sustained test completed 57 sequential requests with
stable resident memory.

### Periodic loading and unloading

The ten-cycle experiment supports loading a model when
needed and stopping it when a workload finishes.

Production use would require additional testing of failure
recovery, concurrent access and longer operating periods.

### Monitoring

For future workload evaluations, collect the following
measurements separately.

- Server resident memory.
- Physical memory footprint.
- System wired memory.
- Compressor activity.
- Swap usage and swap activity.
- Prompt processing throughput.
- Generation throughput.
- Thermal pressure.
- Estimated processor power where available.

Record display changes, concurrent applications and other
operator activity that may influence system measurements.

### Context selection

Use the 32K profile as a provisional starting point for
future document workload evaluation.

The stability evidence applies to the tested model,
request size, output length and single-request configuration.

## Cross-experiment performance consistency

Four experiments included requests with identical input token
arrays, 28,672 input tokens, 128 generated tokens and a
32,768-token context.

This retrospective analysis compares 71 accepted requests
using the original response timing measurements.

It includes the single MEM-07 observation, all 57 SUSTAIN-01
requests, all ten RECOVERY-01 cycles and the three 128-token
OUTPUT-01 cycles.

The other nine OUTPUT-01 requests used different output lengths
and are excluded from this comparison.

### Comparable workload and timing definitions

The four request configurations used temperature zero, seed 42,
disabled streaming, disabled prompt caching and an override of
end-of-sequence termination.

The recorded model filename and inspected server options matched.
The three later experiment protocols recorded matching model
checksums and engine versions. The same independent identity
check was unavailable for MEM-07 in this comparison.

Each observation uses the sum of the original engine-reported
prompt and generation times. Startup, shutdown, scheduled idle
time and recovery periods are excluded.

See the [research data dictionary](measurements/README.md)
for measurement definitions and calculation conventions.

### Median performance

| Experiment | Requests | Prompt tokens/s | Generation tokens/s | Engine seconds |
|---|---:|---:|---:|---:|
| MEM-07 | 1 | 1,010.96 | 36.821 | 31.810 |
| SUSTAIN-01 | 57 | 1,005.96 | 36.592 | 31.974 |
| RECOVERY-01 | 10 | 1,012.85 | 36.735 | 31.761 |
| OUTPUT-01 | 3 | 1,011.91 | 36.736 | 31.792 |

The difference between the shortest and longest experiment
median engine times was approximately
0.213 seconds.

The combined median engine time across all 71 observations was
31.970 seconds. SUSTAIN-01 contributes
57 observations and therefore has substantial influence on the
combined result.

### Variation within and between experiments

The coefficient of variation uses population standard deviation
divided by arithmetic mean and multiplied by 100.

The final row calculates this statistic across the four
experiment medians, giving each experiment equal weight.

| Experiment | Prompt CV | Generation CV | Engine time CV |
|---|---:|---:|---:|
| MEM-07 | N/A | N/A | N/A |
| SUSTAIN-01 | 0.6974% | 0.5912% | 0.6959% |
| RECOVERY-01 | 0.0608% | 0.1210% | 0.0553% |
| OUTPUT-01 | 0.0538% | 0.1338% | 0.0624% |
| Four experiment medians | 0.2633% | 0.2242% | 0.2594% |

MEM-07 contains a single observation and cannot provide a
within-experiment variability estimate.

For all three metrics, variation across the four experiment
medians exceeded the within-experiment variation observed in
RECOVERY-01 and the comparable OUTPUT-01 requests.

The complete SUSTAIN-01 workload exhibited greater internal
variation than the variation across the four experiment medians.

These descriptive comparisons use different sample sizes and
aggregation levels. They do not establish a general relationship
between within-session and between-session variability.

### Retrospective analysis of requests 52–56

The earlier sustained workload investigation identified a
temporary performance decline during requests 52–56.

The following comparison retains the complete experiment as
the primary result and examines the previously identified
interval separately.

| Observation group | Requests | Prompt tokens/s | Generation tokens/s | Engine seconds |
|---|---:|---:|---:|---:|
| Requests 1–51 | 51 | 1,005.98 | 36.593 | 31.973 |
| Requests 52–56 | 5 | 979.23 | 35.908 | 32.815 |
| Request 57 | 1 | 1,004.26 | 36.574 | 32.023 |

Median engine time during requests 52–56 increased by
2.63% relative to requests 1–51.

Request 57 completed within 0.16% of the
earlier median engine time.

The complete sustained workload had an engine time coefficient
of variation of 0.6959%. Recalculating it without requests
52–56 produced 0.0926%, a relative reduction of
approximately 86.7%.

The five requests materially influenced the variability
measurement. This sensitivity calculation is retrospective.
All 57 requests remain included in the original experiment
results and acceptance evaluation.

The cause of the slowdown remains undetermined.

### Continuous and independently loaded servers

RECOVERY-01 and the three comparable OUTPUT-01 cycles supplied
13 observations from independently started servers.

Their combined median engine time was
31.763 seconds. The continuous
SUSTAIN-01 server had a median engine time of
31.974 seconds.

The observed difference was approximately
0.67%.

This comparison excludes server startup and shutdown costs.
The experiments occurred under different operating conditions
and did not randomize server lifecycle assignments.

The measurements cannot establish that restarting the server
improves performance.

### Comparison with the original MEM-07 reference

MEM-07 recorded an engine time of 31.810 seconds.

Each subsequent comparable request was evaluated against this
single reference using its absolute percentage difference.

| Experiment | Within 1% | Outside 1% |
|---|---:|---:|
| SUSTAIN-01 | 51 | 6 |
| RECOVERY-01 | 10 | 0 |
| OUTPUT-01 | 3 | 0 |
| **Total** | **64** | **6** |

Of the 70 subsequent comparable requests, 64
(91.43%) completed within 1% of the original
MEM-07 engine time.

The maximum absolute deviation was 3.41%.

The 1% comparison is descriptive. It was not an original
acceptance criterion for all four experiments and does not
establish a guaranteed processing time.

### Interpretation and limitations

The observed performance was relatively consistent for the
tested synthetic workload. The independently loaded server
experiments showed particularly small variation.

The experiment groups differ in size, execution schedule,
server lifecycle and surrounding activity. The observations
from one continuously running server also share process history.

The research did not include enough independently repeated
sessions under randomized conditions to estimate a distinct
session effect.

A future evaluation should repeat the same workloads on
multiple days, alternate continuous and independent server
conditions and record environmental activity consistently.

The original response-level measurements remain in the private
research archive. This report provides aggregate results.

## Research limitations

### What repeated server loading can establish

RECOVERY-01 started a fresh inference server for each of its
ten cycles. Each server exited before the next cycle began.

Process RSS therefore could not accumulate within the same
server process across cycles. The comparison of peak RSS
between cycles evaluates the consistency of independently
started processes.

System-wide wired memory after shutdown provides a separate
indicator of memory retained across server lifecycles.
Other operating system activity can influence this measurement.

The protocol defined a 128 MiB review threshold for sampled
peak RSS growth and 256 MiB review thresholds for recovered
wired memory growth and final wired memory above baseline.

These values are review thresholds. They do not establish a
minimum detectable leak rate or a statistical confidence bound.

A small persistent increase may remain below the thresholds
during ten cycles. Sampling intervals, background activity
and the limited observation period also restrict detection.

SUSTAIN-01 provides separate evidence from one continuously
running server. Its duration and workload limit the conclusions
that can be drawn about longer operation.

A longer continuous inference experiment, additional repeated
loading cycles and extended post-shutdown observation would
provide stronger evidence about slow memory growth.

The completed experiments do not rule out memory leaks.

- One sustained inference experiment.
- Ten repeated loading cycles.
- One model and quantization.
- Identical synthetic prompts.
- Fixed input and output lengths.
- One parallel request slot.
- Processor power estimates only.
- No direct temperature measurements.
- No independent wall power measurements.
- Qualified recovery observations in SUSTAIN-01.
- No overnight or multi-day endurance test.
- No application accuracy evaluation.
- No concurrent multi-user evaluation.

## Research dispositions

| Experiment | Disposition |
|---|---|
| SUSTAIN-01 | PASS_SUSTAINED_INFERENCE_WITH_QUALIFIED_RECOVERY |
| RECOVERY-01 | PASS_REPEATED_LOADING_AND_RECOVERY |

Both experiments support continued research with the
tested 32K configuration.

## Related research

- [Memory and context scaling](memory-results.md)
- [Context measurement dataset](measurements/context-scaling.csv)
- [Earlier M6 benchmarks](benchmark-results.md)
- [Cross-platform comparison](cross-platform.md)
- [Project management extraction evaluation](pm-evaluation-results.md)
- [Project roadmap](../ROADMAP.md)
