# Model catalog

The [4B baseline](benchmark-results.md) was measured with llama.cpp. All Magnitude and Strata combinations below remain untested. Check exact architecture support and license before acquiring weights.

| Order | Candidate | Purpose | First check |
|---|---|---|---|
| 1 | Qwen3.5-4B Q4_K_M | Reference | Reuse verified GGUF only if supported |
| 2 | Qwen3.6-35B-A3B | Historical quality comparison | Match TrashCan revision and quantization |
| 3 | Qwen4-35B-A3B | Expert streaming | Compare identical files where possible, packs separately |
| 4 | Qwen3.8-Flash-Next | Capacity study | Estimate full download, active memory and context costs |
| 5 | Meta Muse-Glimmer 1.5 30B | Vision | Confirm projector compatibility and license |

For each trial record tier, model card, immutable revision, license, format, quantization, exact bytes and SHA-256 per file, runtime build, tested context, peak memory, elapsed time, errors and decision. Keep weights and raw outputs outside Git. Link sanitized [comparison results](engine-comparison.md).
