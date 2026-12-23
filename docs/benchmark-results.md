# How much does a longer input cost on the M6?

23 December 2026 · Qwen3.5-4B-Q4_K_M · llama.cpp 1.2.0, build 13368 (7b923e60a)

At 16,384 tokens, the M6 processed the input in 14.21 seconds and generated 41.46 tokens/s in a separate test at that depth. Doubling the input to 32,768 added 20.05 seconds of processing and reduced generation to 35.51 tokens/s. Start PM experiments at 16K total context and reserve space for instructions and output. The [first three extraction trials](inference-results.md) all missed at least one requirement. Accuracy at long context remains untested.

![Prompt processing falls from 1,379 to 957 tokens per second. Generation falls from 49.60 to 35.51.](m6-scaling.svg)

## Measured throughput

Apple M6, 32 GB unified memory, 12 GPU cores, macOS 27.3.1 arm64, Metal and BLAS. Local GGUF on encrypted USB4 SSD. Two CPU threads, 99 GPU layers requested, automatic Flash Attention, f16 K/V, batch 2048 and microbatch 512. Rates are means ± reported standard deviation in tokens/s. Times are mean durations for each separate test.

The five-repeat baseline measured **1,380.78 ± 3.03** for 512 input tokens (0.371 s) and **49.705 ± 0.022** for 128 generated tokens (2.575 s). The following sweeps used three repetitions per input size and five per generation depth. Each generation trial emitted 128 tokens after the specified depth.

| Tokens | Input rate | Input seconds | Generation rate | Generation seconds |
|---:|---:|---:|---:|---:|
| 0 | — | — | 49.597 ± 0.019 | 2.581 |
| 512 | 1,379.18 ± 2.06 | 0.371 | — | — |
| 2,048 | 1,370.43 ± 1.02 | 1.494 | 48.203 ± 0.451 | 2.656 |
| 4,096 | 1,335.69 ± 0.17 | 3.067 | 47.269 ± 0.013 | 2.708 |
| 8,192 | 1,271.21 ± 0.49 | 6.444 | 45.092 ± 0.014 | 2.839 |
| 16,384 | 1,153.33 ± 0.33 | 14.206 | 41.460 ± 0.035 | 3.087 |
| 32,768 | 956.64 ± 0.88 | 34.253 | 35.510 ± 0.044 | 3.605 |

The single-repeat depth check returned 32.774 tokens/s at zero and 44.371 at 8,192. The low zero-depth reading remains unexplained. After a separate 49.58 warm-up the five zero-depth results ranged from 49.574 to 49.623. Keep both pilot observations separate from the 58 formal measurements. The 2,048-depth mean includes the slower first reading of 47.398.

Swap counters stayed at zero. Before and after snapshots showed zero compressed memory. Peak usage was unmeasured. The earlier 4,096-token server was stopped. These standalone tests do not expand that server's context. The [historical TrashCan figures](10-comparison.md) remain provisional until Step 6.13 matches workloads.

## Planning estimates for PM tasks

Estimated seconds equal measured input seconds plus output tokens divided by the generation rate at that depth. This assumes a constant rate beyond 128 tokens and excludes startup, parsing, template overhead and extra reasoning. Allow a larger window than the input alone.

| Synthetic scenario | Input | Output | Estimated seconds |
|---|---:|---:|---:|
| Email classification | 2,048 | 50 | 2.5 |
| Thread summary | 4,096 | 250 | 8.4 |
| Action list | 8,192 | 300 | 13.1 |
| Executive summary | 8,192 | 500 | 17.5 |
| Meeting minutes | 16,384 | 1,000 | 38.3 |
| PMO report | 16,384 | 1,500 | 50.4 |
| Transcript summary | 32,768 | 1,000 | 62.4 |
| Document analysis | 32,768 | 2,000 | 90.6 |

## Evidence and repeat procedure

[Run and validate the experiment](09-benchmark.md). Python 3.9.6 parsed four private JSON arrays with 2, 6, 2 and 6 records. All 60 sample rates were positive and the build commit matched. Searching four engine logs for error, warning, failed and fatal returned no matches. The Mac reported these SHA-256 fingerprints for the original results.json files. New runs will differ because they include timestamps and timings.

| Run | SHA-256 |
|---|---|
| Baseline | `149891cb35c39b9f29ddb4070cc6fffbb4cf8da23951547ac56598ddafb2cf78` |
| Input | `91c8a704065cab24a9053effa300e7e94676e01592cd1280929e466890ecbf53` |
| Depth pilot | `a5bf3be0e99fd8c6cb25c4048e6efb468bc7b9486e8741b47bedb98171da27b4` |
| Generation | `5b3673e2c834bf19ba72d150b9efff4116e359aa699484b2f785f6cb92764406` |
