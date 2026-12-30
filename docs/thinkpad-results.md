# ThinkPad P14s 16 GB baseline · Closed 26 December 2026

**Update, 30 December 2026.** The laptop now has 32 GB. See the [32 GB retest](#after-memory-delivery) and the [larger model tests](thinkpad-local-models.md). The 16 GB record below is unchanged.

Alex ended the laptop evaluation after TP-05.1. Use the ThinkPad for SSH access to the lab. The M6 remains the primary machine for document work. At 8,192 tokens the laptop spent almost ten minutes reading one prompt before any response generation. Short prompts were usable. This decision applies to this configuration and workload.

## Test environment

ThinkPad P14s Gen 2 AMD, Ryzen 7 PRO 5850U (8 cores, 16 logical processors), integrated Radeon PRO Graphics, Windows 11 Pro build 26300, PowerShell 5.1, Balanced plan. Healthy 512 GB NVMe, 73.57 GiB free after transfer. Windows reported one populated memory device, 16 GiB DDR4-3200, 11.83 GiB usable and about 4.2 GiB hardware reserved. The 4 GB dedicated GPU allocation comes from physical RAM. Shared memory adds no physical capacity.

Portable CPU and Vulkan x64 archives passed SHA-256 verification against the release digests. Both reported llama.cpp b13368, commit `7b923e60a`, matching the M6. CPU selected ggml-cpu-haswell. Vulkan identified the Radeon with FP16 support, driver 31.0.21924.4004 and API 1.3.260. Missing Epic overlay manifests appeared in vulkaninfo but did not prevent enumeration or benchmarking. The reported 2 GiB individual allocation limit did not prevent full layer offload.

The M6 copy of Qwen3.5-4B-Q4_K_M.gguf matched all 2,740,937,888 bytes by size and SHA-256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`. SCP took 59.73 s at 45.89 MB/s (367.1 Mbps).

## Throughput

110 timed samples excluding separate warm-ups. Rates are mean tokens per second. Each row below covers separate 512-token prompt and 128-token generation tests. Repetitions apply to each test. Full means 99 requested, with 33/33 layers confirmed in the verbose Vulkan warm-up.

| Test | Backend | GPU layers | Threads | Reps | Prompt | Generation |
|---|---|---:|---:|---:|---:|---:|
| TP-01 | CPU | 0 | 8 | 5 | 51.942 | 6.038 |
| TP-02 | Vulkan | Full | 8 | 5 | 73.614 | 6.992 |
| TP-03 | Vulkan | 8 | 8 | 3 | 56.162 | 3.716 |
| TP-03 | Vulkan | 16 | 8 | 3 | 61.065 | 3.961 |
| TP-03 | Vulkan | 24 | 8 | 3 | 66.317 | 4.523 |
| TP-04.1 | CPU | 0 | 2 | 3 | 27.355 | 7.086 |
| TP-04.1 | CPU | 0 | 4 | 3 | 42.252 | 6.986 |
| TP-04.1 | CPU | 0 | 6 | 3 | 48.886 | 6.623 |
| TP-04.1 | CPU | 0 | 8 | 3 | 52.724 | 6.141 |
| TP-04.1 | CPU | 0 | 16 | 3 | 50.931 | 5.259 |
| TP-04.2 | Vulkan | Full | 2 | 3 | 73.782 | 7.377 |
| TP-04.2 | Vulkan | Full | 4 | 3 | 75.191 | 7.343 |
| TP-04.2 | Vulkan | Full | 6 | 3 | 75.262 | 7.366 |
| TP-04.2 | Vulkan | Full | 8 | 3 | 74.048 | 7.359 |
| TP-04.2 | Vulkan | Full | 16 | 3 | 73.783 | 7.292 |

- TP-01 recovered. PowerShell reported a blank exit code and a later wrapper counted the JSON array as one object. Raw JSON contained both expected CPU workloads with five samples each and a clean engine log. Exit status remains unknown. Observed working set reached 4.07 GiB and available RAM fell to 1.203 GiB.
- TP-02 passed. Full Vulkan improved eight-thread prompt throughput by 41.7% and generation by 15.8%. The PowerShell NativeCommandError label surrounded backend loading messages. Exit code was zero. GPU compute reached 99% at 57 °C with 3.0 GB dedicated and 0.6 GB shared in the capture.
- TP-03 and TP-04 passed. All partial splits slowed generation below CPU-only. CPU prompt processing peaked at eight threads and generation at two. Vulkan varied little across thread counts. Six threads gave the fastest observed Vulkan prompt rate and nearly the fastest generation.

## TP-05.1 · Prompt length

Passed all four sizes in 57.36 minutes including warm-ups and cooling. Three samples each. Times below are means per prompt. [M6 measurements](benchmark-results.md) used Metal and two CPU threads.

| Tokens | ThinkPad tok/s | Variation | ThinkPad seconds | M6 seconds |
|---:|---:|---:|---:|---:|
| 512 | 73.077 | 1.97% | 7.01 | 0.37 |
| 2,048 | 36.606 | 0.41% | 55.95 | 1.49 |
| 4,096 | 23.475 | 1.04% | 174.50 | 3.07 |
| 8,192 | 13.746 | 0.48% | 595.94 | 6.44 |

Throughput fell 81.2% from 512 to 8,192 tokens. Both Task Manager captures were at **4,096 tokens**. GPU use was 98–100% at 59–60 °C, CPU 6–10%, RAM 67–69% and disk activity 0–1%. GPU memory reached 3.6 GB dedicated and 0.7 GB shared in the GPU capture. Page file use started at 196 MB and ended at 199 MB. Peak paging and 8K memory use remain unknown.

The tests do not isolate memory bandwidth, compute, thermals or attention implementation. CPU long prompts, forced Flash Attention, 16K/32K, generation depth, sustained testing, and PM accuracy remain untested.

## After memory delivery

The memory was installed on 29 December 2026 and retested on 30 December. Windows was not reinstalled between the two sets of measurements. The 110 measurements above remain the original baseline.

### Installation

| Item | Result |
|---|---|
| Added module | Kingston KCP432SS8/16, 16 GB DDR4-3200 SO-DIMM |
| Detected memory | Two 16 GiB devices, one per channel, both configured at 3200 |
| Usable by Windows | 27.83 GiB, up from 11.83 GiB |
| Hardware reserved | 4.17 GiB |
| Memory diagnostic | Passed, reported by the owner. No log was captured |

### 32 GB retest

Same model hash, llama.cpp build b13368, Windows build, graphics driver, power plan and arguments as the baseline. Rates are mean tokens per second. All nine runs, including two warm-ups, passed the script's checks for exit code, sample count and build.

| Backend | GPU layers | Threads | Reps | Test | 16 GB | 32 GB | Std dev (32 GB) | Change |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| CPU | 0 | 8 | 5 | pp512 | 51.942 | 47.06 | 3.38 | -9.4% |
| CPU | 0 | 8 | 5 | tg128 | 6.038 | 10.36 | 0.16 | +71.6% |
| CPU | 0 | 2 | 3 | pp512 | 27.355 | 24.35 | 0.80 | -11.0% |
| CPU | 0 | 2 | 3 | tg128 | 7.086 | 7.53 | 0.27 | +6.3% |
| Vulkan | Full | 8 | 5 | pp512 | 73.614 | 69.27 | 4.60 | -5.9% |
| Vulkan | Full | 8 | 5 | tg128 | 6.992 | 10.22 | 0.27 | +46.1% |
| Vulkan | Full | 6 | 3 | pp512 | 75.262 | 70.62 | 3.51 | -6.2% |
| Vulkan | Full | 6 | 3 | tg128 | 7.366 | 10.48 | 0.08 | +42.3% |
| Vulkan | Full | 6 | 3 | Prompt only, 512 | 73.077 | 63.68 | 0.69 | -12.9% |
| Vulkan | Full | 6 | 3 | Prompt only, 2,048 | 36.606 | 41.80 | 2.85 | +14.2% |
| Vulkan | Full | 6 | 3 | Prompt only, 4,096 | 23.475 | 32.65 | 1.03 | +39.1% |

- Generation improved in every test, by 42% to 72% in three of the four. A 4,096-token prompt now takes about 125 seconds instead of 174.
- All 512-token prompt rates were lower. The cause is unknown. Two Vulkan runs with the same settings differed by about 10% on the same day.
- About 11 GiB of memory was in use by other programs at the start. Background activity may have affected the results.
- The retest cannot separate the effect of added capacity from the second memory channel.
- The 8,192-token test was not repeated. Peak memory use was not captured reliably.

### Open items

The planned clean Windows 11 installation has not been performed. If it goes ahead, secure recovery keys and SSH access first, then record OS, driver and power settings and repeat the retest. Report its effect separately from the memory change. A separate bandwidth test was not run.

## Command record

Use the corresponding portable executable. Substitute the table values for each row. Keep raw logs and model files local.

~~~powershell
& $Bench -m $Model -ngl $Layers -t $Threads -p 512 -n 128 -b 2048 -ub 512 -r $Reps -o json
& $VulkanBench -m $Model -ngl 99 -t 6 -p $Tokens -n 0 -b 2048 -ub 512 -r 3 -o json
~~~

Separate eight-thread warm-ups used one repetition with Markdown output. CPU measured 52.12 / 6.07 tok/s and Vulkan measured 75.31 / 7.30 tok/s. The Vulkan warm-up used verbose logging.
