# Qwen3.5-4B on two Macs · 26 December 2026

The M6 processed the prompt **3.05×** as fast as the fastest Mac Pro configuration and generated tokens **1.70×** as fast. On the Mac Pro, tensor splitting with Flash Attention led both tests. These results apply to the short synthetic workloads below.

![Prompt and generation rates in tokens per second for four configurations. Exact means and standard deviations follow.](cross-platform.svg)

## Results

Five repetitions per cell. Each cell shows the mean and standard deviation in tokens/s. pp512 measures processing 512 input tokens. tg128 measures generating 128 tokens in a separate test at depth zero.

| Run | Backend | GPU split | Flash Attention | pp512 | tg128 |
|---|---|---|---|---:|---:|
| TC-01 | Vulkan | Layer | Off | 273.322 ± 0.036 | 27.603 ± 0.025 |
| TC-02 | Vulkan | Layer | On | 267.246 ± 0.122 | 26.099 ± 0.064 |
| TC-03 | Vulkan | Tensor | On | 448.226 ± 0.354 | 29.058 ± 0.407 |
| M6-01 | Metal + BLAS | Default layer | Auto | 1,366.304 ± 1.682 | 49.281 ± 0.082 |

With layer splitting, enabling Flash Attention reduced prompt throughput 2.2% and generation 5.4%. Holding Flash Attention on and switching to tensor splitting increased throughput 67.7% and 11.3% respectively. Tensor mode with Flash Attention off was untested. Auto on the M6 records a requested setting, not a confirmed kernel.

At the measured rates, 128 generated tokens took about 2.60 seconds on M6 and 4.40 seconds on TC-03. These estimates exclude prompt processing, model loading and network time. The tests do not measure time to first answer, long-document performance, energy use or accuracy.

## Reproduce the comparison

See [hardware](hardware.md) and [service preparation and recovery](13-operations.md). Verify Qwen3.5-4B-Q4_K_M.gguf, 2,740,937,888 bytes, SHA-256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`. Use sha256sum on Linux or shasum -a 256 on macOS. Stop on a mismatch. Use a new private results directory outside Git.

Set BENCH to /opt/llama.cpp/bin/llama-bench on Linux or /opt/homebrew/bin/llama-bench on macOS. MODEL points to /srv/llm/models/fast.gguf or /Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf respectively. Use the table settings in lowercase and set RUN to the test ID. For M6 omit the split option to reproduce the default. The Mac Pro had one separate layer/off warm-up before TC-01 and 20 seconds between configurations. The M6 had one separate auto warm-up. Both used one repetition and Markdown for warm-up. Built-in warm-up remained enabled.

~~~bash
# Bash, from the new results directory after preflight
common=(-m "$MODEL" -ngl 99 -t 2 -p 512 -n 128 -b 2048 -ub 512)
# Linux, run once per configuration with SPLIT and FA from the table
"$BENCH" "${common[@]}" -sm "$SPLIT" -fa "$FA" -r 5 -o json > "$RUN.json" 2> "$RUN.log"
# macOS, run separately on the mini
"$BENCH" "${common[@]}" -fa auto -r 5 -o json > results.json 2> engine.log
~~~

All four runs passed the local validation scripts. Each returned one prompt and one generation record, five positive finite samples each, 40 total excluding warm-ups. Both systems requested 99 GPU layers and two CPU threads. The GGUF and workloads matched. Different builds, platforms and GPU settings prevent attribution to hardware alone.

## Repeatability

Changes use the earlier rate as denominator. The [December 23 M6 baseline](benchmark-results.md) and [Mac Pro records](https://github.com/lyakov/trashcan-ai/blob/main/docs/benchmarks.md) remain separate from this run.

| Reference | Earlier pp512 | New pp512 | Change | Earlier tg128 | New tg128 | Change |
|---|---:|---:|---:|---:|---:|---:|
| Mac Pro layer/off | 273.44 | 273.322 | −0.04% | 27.64 | 27.603 | −0.13% |
| Mac Pro tensor/on | 450.18 | 448.226 | −0.43% | 28.14 | 29.058 | +3.26% |
| M6 auto | 1,380.783 | 1,366.304 | −1.05% | 49.705 | 49.281 | −0.85% |

Linux reported 57 GiB available and 162 MiB swap used after each configuration. GPU readings after TC-01, TC-02 and TC-03 were 41/44, 45/48 and 48/52 °C. M6 reported zero swap and 74 MB compressed before and after, with no matching warnings or errors in the engine log search. These snapshots cannot establish peaks. The 15-second M6 formal run excludes the separate warm-up.

## Result file SHA-256

Recorded from local validation output. These hashes identify the original JSON files, not the model. Raw files remain on each host.

| Run | File | SHA-256 |
|---|---|---|
| TC-01 | TC-01.json | `72fb519174297c59479a78bf17edd6596e677488763e34b4339676477b43ee65` |
| TC-02 | TC-02.json | `bc04e0974a5866241267ba1f1cecb5fa061de738f264f4bece221bad7feec5d9` |
| TC-03 | TC-03.json | `a196116d312300c155f22426366f54d790dc72b8376e7d13ba8235694b2722a0` |
| M6-01 | results.json | `b6de99d6b883ef76113807219064c0e63194d4bbc7cab4214a9f0bd4b41df309` |
