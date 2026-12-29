# Memory and context scaling

Mac Mini AI Lab | December 2026

Research series MEM-01 through MEM-10

## Executive summary

How much context can a 32 GiB Mac mini handle when running
a local 4B language model?

The largest experiment configured a 262,144-token context,
processed 229,376 synthetic input tokens and generated 128
output tokens. Peak server resident memory reached 11.49 GiB.
Engine execution took 796.48 seconds.

All ten experiments passed their validation checks.
Swap usage remained zero at all 60 recorded checkpoints.

The results support a provisional 32K context for routine
document experiments. At that setting, the model processed
28,672 input tokens and generated 128 output tokens in
31.81 seconds. Peak server RSS was 3.98 GiB.

The 256K configuration demonstrated capacity. Its execution
time makes it more suitable for planned research and batch
work than frequent interactive requests.

The experiments used synthetic data. They did not measure
factual accuracy, document comprehension or extraction quality.

## Key findings

| Measurement | Result |
|---|---:|
| Validated experiments | 10 |
| Smallest configured context | 4,096 tokens |
| Largest configured context | 262,144 tokens |
| Largest evaluated prompt | 229,376 tokens |
| Total evaluated input | 458,752 tokens |
| Total generated output | 1,280 tokens |
| Maximum peak server RSS | 11.49 GiB |
| Maximum KV cache allocation | 8.00 GiB |
| Maximum measured physical footprint | 8.89 GiB |
| Inference monitoring samples | 11,025 |
| Swap checkpoints | 60 |
| Nonzero swap checkpoints | 0 |
| Provisional default context | 32,768 tokens |

## Research questions

1. How much additional memory does a longer prompt require
   when the configured context remains fixed?
2. How does resident memory change as configured context grows?
3. How much memory does the KV cache reserve?
4. How does increasing context affect prompt processing and generation?
5. Which context sizes are practical starting points for future workloads?

## Test environment

| Component | Configuration |
|---|---|
| Computer | Mac mini |
| Processor | Apple M6 |
| Unified memory | 32 GiB |
| GPU | 12 cores |
| Inference engine | llama.cpp, llama-server |
| Engine version | 1.2.0, build 13368 |
| Engine commit | `7b923e60a` |
| Model | Qwen3.5-4B |
| Quantization | Q4_K_M |
| Model format | GGUF |
| Backend | Metal |
| GPU offload | All 33 layers |
| Flash Attention | Enabled |
| CPU threads | 2 |
| Parallel request slots | 1 |
| Temperature | 0 |
| Seed | 42 |
| Generated tokens | 128 per request |
| Prompt cache reuse | Disabled |
| Input | Synthetic records |

The experiments used a fresh server process for each
configuration. No other inference request ran concurrently
against the test server.

## Measurement definitions

The [research data dictionary](measurements/README.md)
documents the measurement tools, sampling procedures, calibration,
initial model loading, synthetic input construction and published
CSV fields.

The context experiment sampled server RSS using macOS ps and
inspected physical footprint using vmmap. The inference sampling
loop included a 0.1-second sleep between observations. Actual
sampling intervals also included command execution and scheduling
time.

The allocation calibration detected a 512.031 MiB RSS increase
for a controlled 512 MiB allocation. RSS remained elevated during
the released stage. This calibration demonstrates sensitivity to
allocation increases within that experiment.

The separate 4K model-loading experiment recorded a median
loaded idle RSS of 2,990.781 MiB and a sampled peak of 2.9212 GiB.
It included automatic model warmup and no user inference requests.

### Context size

The configured token capacity available to the inference engine.
Input tokens and generated tokens share this capacity.

### Resident set size

Resident set size, or RSS, measures resident memory associated
with the server process. The report uses lifetime peak RSS
for comparisons across context configurations.

### Physical footprint

Physical footprint is a separate macOS memory accounting
measurement. It can differ substantially from RSS.

### KV cache

The key-value cache stores attention state associated with
the configured context.

The reported allocation is an engine buffer measurement.
It overlaps with process memory accounting. Adding it to
RSS would double-count memory.

### Prompt processing

The rate at which the engine evaluates input tokens,
expressed in tokens per second.

### Generation

The measured output generation rate, expressed in tokens
per second.

Generation tokens per second = (output tokens - 1) / generation seconds.

The calculation follows the timing convention observed in the
engine measurements. A 128-token response contributes 127 token
intervals. Rounded timing fields can cause small differences when
recalculating the published rates.

### Engine execution time

The sum of reported prompt processing and generation time.
It excludes server startup, monitoring observation periods,
shutdown and recovery intervals.

## Experiment design

### Prompt occupancy and request utilization

Prompt occupancy measures input tokens divided by configured
context capacity.

The context_utilization_pct field in the published CSV includes
both input and generated output tokens.

For MEM-07, the input occupied 87.5% of the configured context.
Including the 128 generated tokens increased total request
utilization to 87.891%.

The [measurement definitions](measurements/README.md)
describe both calculations and the synthetic input procedure.

The research used two overlapping experiment groups.

| Group | Experiments | Variable |
|---|---|---|
| Fixed context | MEM-01 through MEM-04 | Input length |
| Context scaling | MEM-04 through MEM-10 | Context and input length |

MEM-04 serves as the shared reference. The two groups
contain ten distinct experiments.

The fixed-context group used a 4,096-token context.

The scaling group doubled context at each step while
holding input utilization at 87.5% of configured context.
Each experiment requested 128 output tokens.

### Measurement procedure

1. Record baseline system memory and swap.
2. Start a fresh local model server.
3. Confirm the configured context and available model.
4. Observe loaded idle memory.
5. Submit the synthetic token sequence.
6. Sample server resident memory during inference.
7. Record engine timings and token counts.
8. Capture post-inference memory.
9. Stop the server and observe recovery.
10. Validate measurements and preserve checksums.

Acceptance checks included token counts, absence of
truncation, zero cached prompt tokens and successful
measurement collection.

## Experiment 1. Fixed context, increasing input

The configured context remained at 4,096 tokens while
input increased from 512 to 3,584 tokens.

| Test | Input tokens | Peak RSS MiB | Prompt t/s | Generation t/s | Engine seconds |
|---|---:|---:|---:|---:|---:|
| MEM-01 | 512 | 3055.406 | 1257.417 | 48.969 | 3.001 |
| MEM-02 | 1024 | 3109.875 | 1315.911 | 48.700 | 3.386 |
| MEM-03 | 2048 | 3113.188 | 1343.793 | 48.164 | 4.161 |
| MEM-04 | 3584 | 3114.766 | 1338.731 | 47.421 | 5.355 |

### Findings

- Input length increased by a factor of seven.
- Peak RSS increased by approximately 59.36 MiB.
- Peak RSS increased by 1.94%.
- KV cache allocation remained at 128 MiB.
- Generation throughput declined by 3.16%.
- Prompt processing throughput increased by 6.47%.

Under this configuration, increasing the amount of input
within an existing context required relatively little
additional resident memory.

The configured context was a stronger contributor to
memory consumption across the tested configurations.

## Experiment 2. Increasing configured context

The second group increased context from 4K through 256K.

Each input occupied 87.5% of its configured context.

| Test | Context | Input | Peak RSS GiB | KV MiB | Prompt t/s | Generation t/s | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| MEM-04 | 4096 | 3584 | 3.0418 | 128 | 1338.731 | 47.421 | 5.355 |
| MEM-05 | 8192 | 7168 | 3.1769 | 256 | 1292.920 | 45.496 | 8.335 |
| MEM-06 | 16384 | 14336 | 3.4421 | 512 | 1192.198 | 42.216 | 15.033 |
| MEM-07 | 32768 | 28672 | 3.9787 | 1024 | 1010.955 | 36.821 | 31.810 |
| MEM-08 | 65536 | 57344 | 5.0558 | 2048 | 758.464 | 28.175 | 80.113 |
| MEM-09 | 131072 | 114688 | 7.1976 | 4096 | 493.180 | 17.669 | 239.736 |
| MEM-10 | 262144 | 229376 | 11.4897 | 8192 | 293.272 | 8.847 | 796.482 |

The accompanying [measurement dataset](measurements/context-scaling.csv)
contains additional precision and memory measurements.

## Memory consumption

![Peak server resident memory and KV cache allocation from 4K to 256K context](context-memory.svg)

Peak resident memory increased predictably across the
seven scaling experiments.

| Context | Peak RSS GiB | RSS as percentage of installed RAM |
|---|---:|---:|
| 4K | 3.0418 | 9.51% |
| 8K | 3.1769 | 9.93% |
| 16K | 3.4421 | 10.76% |
| 32K | 3.9787 | 12.43% |
| 64K | 5.0558 | 15.80% |
| 128K | 7.1976 | 22.49% |
| 256K | 11.4897 | 35.91% |

The percentages compare server RSS with installed unified
memory. They do not establish remaining usable memory.

macOS, other applications, graphics allocations, filesystem
caches and other system activity also consume memory.

## KV cache behavior

The measured KV buffer allocation doubled whenever
configured context doubled.

| Context | KV allocation |
|---|---:|
| 4K | 128 MiB |
| 8K | 256 MiB |
| 16K | 512 MiB |
| 32K | 1 GiB |
| 64K | 2 GiB |
| 128K | 4 GiB |
| 256K | 8 GiB |

The measured relationship for this model and configuration was

```text
KV allocation in KiB = configured context tokens × 32
```

A 32K context therefore allocated 1 GiB of KV cache.

A 256K context allocated 8 GiB.

Other model architectures, cache formats, engine versions
and parallel request settings may produce different results.

## Memory growth model

Ordinary least squares regression was applied to the seven
observations from MEM-04 through MEM-10.

```text
Peak RSS in MiB ≈ 2977.219 + (34.329 / 1024) × context tokens
```

| Regression metric | Result |
|---|---:|
| Observations | 7 |
| Minimum configured context | 4096 |
| Maximum configured context | 262144 |
| Fitted intercept | 2977.219 MiB |
| Fitted growth per context token | 34.329 KiB |
| Measured KV allocation per context token | 32 KiB |
| R² | Greater than 0.999999 |
| Mean absolute error | 1.253 MiB |
| Maximum absolute error | 2.847 MiB |

### Measured and fitted resident memory

| Context | Measured MiB | Fitted MiB | Residual MiB |
|---|---:|---:|---:|
| 4K | 3114.766 | 3114.534 | 0.232 |
| 8K | 3253.109 | 3251.850 | 1.259 |
| 16K | 3524.672 | 3526.480 | -1.808 |
| 32K | 4074.141 | 4075.741 | -1.600 |
| 64K | 5177.109 | 5174.262 | 2.847 |
| 128K | 7370.328 | 7371.305 | -0.977 |
| 256K | 11765.438 | 11765.391 | 0.047 |

The fitted relationship describes the observed measurements
closely. It has not been independently validated against
additional context sizes.

Do not use this equation to predict memory consumption
for other models or configurations without additional tests.

## Memory before and during inference

How much of the observed memory growth was already present
before the benchmark submitted a user request?

The seven context scaling experiments provide separate loaded
idle and active inference measurements. These observations allow
a comparison of memory growth across the two operating stages.

The analysis uses MEM-04 through MEM-10 from the
[context scaling dataset](measurements/context-scaling.csv).
Each experiment generated 128 tokens. The input occupied
87.5% of the configured context.

### Loaded and active resident memory

Loaded idle RSS represents resident process memory after model
loading and automatic warmup, before the measured user request.

Additional active RSS is the difference between sampled active
peak RSS and loaded idle RSS.

Active peak RSS = loaded idle RSS + additional active RSS.

| Context | KV buffer MiB | Loaded idle RSS MiB | Additional active RSS MiB | Active peak RSS MiB |
|---|---:|---:|---:|---:|
| 4K | 128 | 2,988.98 | 125.45 | 3,114.44 |
| 8K | 256 | 3,119.33 | 133.59 | 3,252.92 |
| 16K | 512 | 3,373.73 | 150.55 | 3,524.28 |
| 32K | 1,024 | 3,887.00 | 186.91 | 4,073.91 |
| 64K | 2,048 | 4,914.84 | 261.76 | 5,176.61 |
| 128K | 4,096 | 6,963.80 | 405.30 | 7,369.09 |
| 256K | 8,192 | 11,064.59 | 697.98 | 11,762.58 |

The KV buffer column reports the engine allocation. It is
provided separately for comparison. Adding it to loaded idle
RSS would risk counting the same memory twice.

### Memory growth by operating stage

Separate ordinary least squares regressions used configured
context capacity as the independent variable for each memory
measurement.

Each regression used the same seven observations and included
an intercept. The fitted slopes are expressed in KiB per
configured context token.

| Component | Fitted growth in KiB per context token |
|---|---:|
| Reported KV buffer allocation | 32.000 |
| Loaded idle RSS | 32.043 |
| Additional active RSS | 2.275 |
| Active peak RSS | 34.318 |
| Lifetime sampled peak RSS | 34.329 |

The loaded idle RSS slope accounts for approximately
**93.37% of the fitted active peak RSS growth**.
The additional active RSS slope accounts for the remaining
**6.63%**.

The percentages describe changes across the tested context
configurations. They do not describe the percentage of total
resident memory occupied by each component at an individual
context size.

Active peak RSS and lifetime sampled peak RSS use different
observation windows. The latter includes observations outside
the inference stage.

### Relationship to KV buffer allocation

The engine reported a KV buffer allocation of
32 KiB per configured context token.
The fitted loaded idle RSS growth was
32.043 KiB per configured context token.

The following table subtracts the reported KV buffer allocation
from loaded idle RSS to examine the remaining accounting
difference.

| Context | Loaded idle RSS minus KV allocation, MiB |
|---|---:|
| 4K | 2,860.98 |
| 8K | 2,863.33 |
| 16K | 2,861.73 |
| 32K | 2,863.00 |
| 64K | 2,866.84 |
| 128K | 2,867.80 |
| 256K | 2,872.59 |

Across a 64-fold increase in configured context capacity,
this difference varied by 11.61 MiB.

The close agreement between the two growth rates is consistent
with KV buffer allocation contributing substantially to the
observed loaded memory growth.

RSS includes multiple process memory categories. Subtracting
the reported KV allocation does not independently measure
model weights, runtime overhead or physical memory ownership.

### Interpretation for context selection

For the tested model and engine configuration, most of the
observed active peak RSS growth was already present before
the measured user request.

A larger configured context can therefore increase resident
memory requirements even before processing a long document.

Select a context that accommodates the complete input,
expected response and an appropriate reserve. Validate memory
and response time again when changing the model, quantization,
engine build or parallel request configuration.

### Limits of this analysis

The seven scaling experiments increased configured context
capacity and input length together.

Their constant input occupancy prevents independent estimation
of the effect of input length and configured context on active
inference memory.

The loaded idle observations precede the measured user request.
They provide evidence about memory associated with preparing
the server at each context size, including automatic warmup.

The four fixed-context experiments provide a separate input
length comparison at 4K. Additional fixed-context experiments
would be required to establish whether similar behavior occurs
at larger context capacities.

These regressions describe the observed measurements. They
have not been independently validated as predictive models.

## Resident memory and physical footprint

macOS reported different values for peak RSS and peak
physical footprint.

| Context | Peak RSS MiB | Peak footprint MiB |
|---|---:|---:|
| 4K | 3114.766 | 458.253 |
| 8K | 3253.109 | 594.706 |
| 16K | 3524.672 | 867.910 |
| 32K | 4074.141 | 1416.691 |
| 64K | 5177.109 | 2516.145 |
| 128K | 7370.328 | 4710.944 |
| 256K | 11765.438 | 9104.994 |

Keep these measurement types separate when comparing
systems or estimating capacity.

The experiment did not establish a complete attribution
of every memory allocation to model weights, buffers,
driver resources or operating system accounting.

### Difference between resident memory and physical footprint

Across all ten context experiments, the arithmetic difference
between lifetime sampled peak RSS and reported peak physical
footprint ranged from **2.594 GiB to 2.599 GiB**.

The population coefficient of variation of these ten
differences was approximately 0.056%.

The relatively stable difference may reflect how macOS accounts
for shared or file-backed memory, including memory-mapped model
weights. The available measurements do not establish which
memory regions account for the difference.

The RSS and physical footprint peaks may occur at different
times. Their difference is an accounting comparison between
two reported maxima. It does not represent a directly measured
allocation or an amount of memory available for another model.

Further investigation would require time-aligned measurements
and detailed memory region accounting.

## Inference throughput

![Prompt processing and generation throughput across seven context sizes](context-throughput.svg)

Throughput declined as configured context and input length
increased together.

| Context | Prompt speed change | Generation speed change | Engine time factor |
|---|---:|---:|---:|
| 4K | 0.00% | 0.00% | 1.00× |
| 8K | -3.42% | -4.06% | 1.56× |
| 16K | -10.95% | -10.98% | 2.81× |
| 32K | -24.48% | -22.35% | 5.94× |
| 64K | -43.34% | -40.59% | 14.96× |
| 128K | -63.16% | -62.74% | 44.77× |
| 256K | -78.09% | -81.34% | 148.73× |

All changes use MEM-04 as the reference.

At the largest configuration, input length increased
64 times while engine execution time increased approximately
149 times.

Because input length and context grew together, these
measurements cannot isolate the independent performance
cost of configuring a larger context.

## Largest completed experiment

MEM-10 exercised the largest configured context in this series.

| Measurement | Result |
|---|---:|
| Configured context | 262,144 tokens |
| Evaluated input | 229,376 tokens |
| Generated output | 128 tokens |
| Remaining context | 32,640 tokens |
| Server startup | 0.995 seconds |
| KV allocation | 8,192 MiB |
| Metal compute buffer | 335.02 MiB |
| CPU compute buffer | 276.02 MiB |
| Loaded idle RSS | 11,064.594 MiB |
| Lifetime peak RSS | 11,765.438 MiB |
| Peak physical footprint | 9,104.994 MiB |
| Prompt processing | 782.127 seconds |
| Generation | 14.355 seconds |
| Combined engine time | 796.482 seconds |
| Generation throughput | 8.847 tokens/s |
| Inference samples | 7,391 |
| Cached input tokens | 0 |
| Truncation | No |
| Swap at recorded checkpoints | 0 MiB |

Engine execution took approximately 13 minutes and
16 seconds.

This experiment demonstrated that the tested system
could process a large synthetic prompt within a configured
256K context.

It did not establish the model's ability to retrieve,
reason over or accurately summarize information throughout
that context.

## Memory pressure and swap

### Interpretation of swap observations

The context scaling experiment recorded six swap usage
checkpoints per configuration. These observations establish
the reported state at the sampled times.

A transient swap allocation could occur and disappear between
checkpoints. The context experiment therefore cannot establish
continuous zero swap activity throughout inference.

The separate sustained and recovery experiments also examined
cumulative swap-in and swap-out counters. Counter differences
can identify activity that a later swap usage reading may miss.

Future context scaling experiments should record cumulative
swap-in, swap-out and page-out counters before and after each
request, alongside the existing swap usage observations.

The [research data dictionary](measurements/README.md)
describes the six original checkpoints.

All 60 recorded swap checkpoints reported zero swap usage.

The context scaling series collected 11,025 inference
monitoring samples across ten experiments.

Low immediately unused memory can occur alongside
reclaimable memory and filesystem cache activity.
Interpret memory pressure, compressor behavior and swap
activity together.

Checkpoint observations cannot exclude every possible
transient event between samples.

Additional sustained and repeated-loading experiments
examined memory behavior over longer periods.

## Practical operating recommendations

The following workload descriptions are candidates for experiments. Application accuracy and suitability remain unvalidated for these profiles.

| Profile | Context | Proposed use |
|---|---:|---|
| Quick | 4K | Short questions and classification |
| Interactive | 8K | Short correspondence and email analysis |
| Standard | 16K | Meeting notes and structured extraction |
| Default | 32K | Routine document analysis |
| Extended | 64K | Long transcripts and combined records |
| Batch | 128K | Planned large-document processing |
| Research | 256K | Long-context capacity evaluation |

Start with the smallest context that accommodates the
input, expected response and an appropriate token reserve.

The provisional 32K default has additional sustained
inference, repeated loading and output scaling evidence.

These proposed uses require separate application-level
quality testing.

## Implications for document workflows

The results suggest several directions for further testing.

- Compare complete-document processing with smaller
  sections and retrieval.
- Preserve input capacity for instructions and citations.
- Set output budgets according to the requested deliverable.
- Measure end-to-end user waiting time separately from
  inference engine time.
- Evaluate extraction accuracy as input length increases.
- Check whether the model can distinguish missing information
  from information present in source documents.

A larger context can accommodate more source material.
Additional evidence is needed to establish whether it
improves the resulting answer.

## Reproduce the published charts

The public repository includes aggregate measurements
and a Python chart generator.

From the repository root, run

```bash
python3 scripts/build_memory_charts.py
python3 scripts/build_memory_charts.py --check
```

The generator uses the Python standard library.

The check compares regenerated SVG contents with the
published chart files.

### Published measurements

- [Context scaling measurements](measurements/context-scaling.csv)
- [Output scaling measurements](measurements/output-scaling.csv)
- [Research chart generator](../scripts/build_memory_charts.py)

Regenerating the charts verifies the presentation of
the published measurements. Repeating the inference
experiments requires the corresponding hardware, model,
engine configuration and experimental inputs.

## Research limitations

- One observation per configuration in the context series.
- One model architecture and quantization.
- One hardware configuration.
- One parallel request slot.
- Synthetic input only.
- Fixed 128-token output in the context series.
- Prompt length and configured context increased together
  during scaling.
- Memory regression evaluated on its fitting observations.
- No independent validation of memory predictions.
- No application accuracy conclusions.
- No conclusions about concurrent multi-user operation.

## Related research

- [Earlier M6 inference benchmarks](benchmark-results.md)
- [Cross-platform comparison](cross-platform.md)
- [Project management extraction evaluation](pm-evaluation-results.md)
- [Model catalog](model-catalog.md)
- [Project roadmap](../ROADMAP.md)
