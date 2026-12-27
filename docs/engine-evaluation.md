# Section 10C · Can SSD streaming improve PM work on a 32 GB Mac?

**Planned, untested.** The next lab task is [Step 6.14.11](handoffs/2026-12-26.md). After the [matched comparison](cross-platform.md), finish citation checks and peak-memory measurements, then [MLX-LM and workload selection](10-comparison.md). No installation or deployment is part of this plan.

| Step | Work | Evidence to retain |
|---|---|---|
| 10C.1 | Check engine and model licenses, supported architectures and CLI releases | Source links, revisions and restrictions |
| 10C.2 | Estimate weights, auxiliary files, conversion space, context and memory | [Model catalog](model-catalog.md) and measured free space |
| 10C.3 | Review installers, privacy and removal | Verified paths, settings and rollback plan |
| 10C.4–6 | [Magnitude](magnitude.md) | Isolated setup, compatibility check, benchmark |
| 10C.7–9 | [Strata](strata.md) | Repeat separately with package details |
| 10C.10 | [PM evaluation](pm-evaluation.md) | Evidence checks per case and trial |
| 10C.11 | Repeat the longest supported workflow for one hour | Memory, disk reads, failures and throughput over time |
| 10C.12 | [Compare results](engine-comparison.md) | Record recommendation and limitations in [decisions](decisions.md) |

## Preflight for a later approved trial

Use the standard account. Verify AI-LAB against its private volume UUID with `diskutil info /Volumes/AI-LAB`. Check free space on both devices. Reserve separate models/magnitude and models/strata folders and unique runs/engines directories on AI-LAB. Keep large caches, draft models, projectors, conversions and raw logs there. Permit small configuration and executable files internally. Compare directory sizes before and after. Stop if the external volume disappears or paths fall back to home.

Inspect the pinned installer and verify release integrity before execution. Record the binary hash, update policy and existing settings. Stop other inference processes. Check `lsof -nP -iTCP -sTCP:LISTEN` before and during service. Require 127.0.0.1 only. Test an offline restart and full completion separately from a connected run monitoring process connections and network traffic. Include startup and idle time. Investigate any outbound attempt. Reject unexplained traffic or prompt transmission. Keep credentials and private data out of tests.

## Two distinct comparisons

1. **Controlled.** Match the exact GGUF SHA-256, tokenizer, template, context, prompt, reasoning mode, sampling, output cap and storage. Disable unmatched acceleration features where possible. If parity fails, mark the pair unsupported.
2. **Practical.** Use each engine’s best stable package for identical tasks. Disclose quantization, drafts, vision components and caching. Attribute differences to the entire configuration. Include MLX conversions here.

Record OS, hardware, engine build, command, model revision and hashes. Separate initial compilation from cold startup. Time one warm-up then five trials per case at temperature zero with a fixed seed where supported. Rotate engine order between rounds. Separate repeated prefixes from fresh prompts. Use streaming to time the first visible token, and separate nonstreaming trials for final answers. Record actual input and output tokens, finish reason, generation rate and wall time. Start small, then try 16K and 32K with output room. Verify the last required evidence survives.

Sample memory pressure, process memory, `vm_stat`, `sysctl vm.swapusage` and disk activity during each run. Count unified memory once. Require no swap growth or sustained yellow/red pressure. Stop on red pressure, disconnects or repeated failures. Compare physical reads and internal writes with an idle baseline. The [sequential SSD results](hardware.md) cannot predict expert access. For a separate storage study use disposable test files, read-only random I/O at 4 KiB, 64 KiB and 1 MiB, queue depths 1, 4 and 16, and p95/p99 latency. Report internal and external results separately.

After each engine, stop its service, confirm listeners closed, restore prior settings and verify the llama.cpp reference prompt. Preserve results. Remove only verified trial artifacts. Leave TrashCan AI unchanged.
