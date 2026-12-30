# Decisions · 22 December 2026

| Decision | Reason |
|---|---|
| Separate public MIT repository, numbered source chapters and generated manuals | Keep the Mac build reproducible without changing TrashCan AI |
| Native macOS, on demand, local console plus Windows SSH | Support interactive setup and remote experiments without a persistent server |
| Local administrator and separate standard user, no Apple Account | Separate maintenance from daily work and keep research out of cloud sync |
| FileVault and APFS encryption for AI-LAB | Protect both storage devices. Retain recovery information separately |
| Dedicate the 8 TB Seagate to Time Machine | Both restores passed. Monitor the historical temperature warning and maintain another independent copy |
| Start with llama.cpp, then MLX-LM | Establish cross-machine comparisons before testing a second runtime |
| Fast, general, code, quality, vision and embedding roles | Choose models by measured workload. One model can fill multiple roles |
| Terminal, API and native Open WebUI, dashboard after baseline | Measure monitoring overhead separately |
| Architecture, implementation and independent review | Require reproducible checks and owner approval for publication |

## Phase 3 exceptions and follow-up

- Remember the SSD password in the local research account’s Keychain for interactive sessions. Anyone using the unlocked session may reach mounted data. Keep an independent password copy.
- Remote Full Disk Access remains enabled provisionally for the sole permitted research account. Review the broader exposure and the earlier folder grant before introducing sensitive data. Retest with the broad setting disabled during a planned review.
- Identify storage by mount point and privately recorded UUID. Device numbers changed after restart.

## Phase 5 repository plan

Clone the existing GitHub history under ~/Projects on the internal SSD. Use a dedicated Mac-to-GitHub key and manual fast-forward pulls. Publish only reviewed changes at approved checkpoints. The external SSD holds working data separately.

## 24 December 2026 · Engine research scope

Keep llama.cpp as the default. After 6.13–6.15 and 10A–10B, evaluate Magnitude then Strata on the M6 only. [Section 10C](engine-evaluation.md) authorizes planning only. Record any later adoption decision by workload with evidence, failures and rollback instructions. Preserve the verified recovery milestone.

## 26 December 2026 · Laptop evaluation closed

Alex stopped [ThinkPad inference testing](thinkpad-results.md) after the 8K prompt took nearly ten minutes. Keep remote access and resume Step 6.13. The initial decision to defer a purchase was superseded later that day.

## 26 December 2026 · ThinkPad memory ordered

Alex ordered memory for everyday use regardless of local inference performance. After delivery, install and test the memory, then perform a clean Windows 11 installation and retest. Capacity and part number await confirmation. [Preserve the baseline and recovery material](thinkpad-results.md#after-memory-delivery) before reinstalling. Step 6.13 continues independently.

## 26 December 2026 · Reference configurations

Keep Metal auto on the M6 and Vulkan tensor split with Flash Attention on the Mac Pro for [4B throughput](cross-platform.md). Preserve installed builds. Test citation reliability separately before selecting a PM workflow.

## 26 December 2026 · PM-01G

Freeze G for short single-action extraction research. Keep raw output intact and send unsupported attributions to human review. Skip mandatory same-model rewriting because F2 removed evidence. Reserve fresh unseen cases before revising the prompt. The original holdout remains closed.

## 27 December 2026 · Separate action extraction

Keep PM-01G frozen for meeting decisions. Evaluate multiple assignments separately with PM-02A. Keep malformed output failures in strict scoring and record diagnostic recovery separately. Require human review before any project update.

## 28 December 2026 · Provisional context selection

Use 32,768 tokens as the initial context for routine document experiments with the tested Qwen3.5-4B configuration.

The measured context experiments provide a capacity and latency
comparison for this provisional recommendation.

| Context | Tested input | Peak RSS | Engine time |
|---|---:|---:|---:|
| 16K | 14,336 | 3.44 GiB | 15.03 seconds |
| 32K | 28,672 | 3.98 GiB | 31.81 seconds |
| 64K | 57,344 | 5.06 GiB | 80.11 seconds |

Each row represents one synthetic experiment with 128 generated
tokens. Prompt length and context capacity increased together.

The provisional recommendation balances input capacity and
processing time. Among the tested configurations, 32K was
the largest context that completed the 87.5% input utilization
experiment with 128 generated tokens in under one minute.

The 16K experiment completed in 15.03 seconds. The 32K
experiment completed in 31.81 seconds and accommodated
twice the input. The 64K experiment required 80.11 seconds.

The one-minute comparison is a retrospective engineering
judgment. It was not a predefined experimental acceptance
criterion or a measured user requirement.

The reference input of 28,672 tokens was derived from
87.5% of the selected 32,768-token context. It does not
represent an independently established document size
requirement.

The follow-up experiments evaluated the selected configuration.
Their existence alone does not establish that 32K is the best
choice for project management work.

Actual workflow token counts, acceptable waiting times and
application accuracy remain subjects for future evaluation.

See the [operating profiles](operating-profiles.md) and
[research data dictionary](measurements/README.md).

The 32K configuration completed sustained inference, repeated server loading and output scaling experiments. A request with 28,672 input tokens and 128 generated tokens had a median engine time of 31.79 seconds across three independent output scaling trials.

Use smaller contexts for shorter inputs when response time matters. Reserve larger contexts for workloads that justify additional processing time.

This recommendation applies to the tested configuration. The server configuration remains unchanged.

See the [operating guide](operating-profiles.md).

## 28 December 2026 · Memory measurement interpretation

Report resident process memory, physical footprint, wired memory, compressed memory and swap activity separately.

Keep sampled peaks distinct from lifetime peaks. Treat residual memory growth as a reason for investigation. Require additional evidence before identifying a memory leak.

The context growth regression describes the observed experiments. It has no independent prediction validation.

See the [memory evaluation](memory-results.md).

## 28 December 2026 · Performance and accuracy

Evaluate inference performance separately from application accuracy.

The 89 accepted synthetic performance requests establish execution behavior for the tested conditions. They do not establish factual accuracy, citation quality or suitability for unattended project updates.

Keep human review in place for project management records. Test longer documents against known answers before expanding the workflow.

## 28 December 2026 · Timing estimates

Prefer repeated measurements when available. Identify single observations and estimates explicitly.

Reject input and output combinations that exceed context capacity. Flag combinations that consume the entire available context because additional instructions or formatting may require more tokens.

Treat the output timing regression as an in-sample description of the tested 32K workload.

See the [output scaling evaluation](output-scaling.md).

## 28 December 2026 · Recovery and telemetry

Retain the sustained recovery qualification. Median system-wide wired memory during the final recovery minute remained 416.17 MiB above baseline.

The later recovery experiment used a 256 MiB review threshold. This comparison provides context for the observation. The threshold was not an original acceptance criterion for the sustained experiment.

Display activity may have contributed to the result. The cause remains undetermined.

Use the independent ten-cycle experiment as additional recovery evidence. Keep the original sustained observations available for review.

Report processor energy estimates separately from whole-system electricity consumption. Preserve the telemetry consistency findings and avoid attributing a slowdown to thermal conditions without supporting evidence.

See the [stability report](stability-results.md).

## 28 December 2026 · Research publication and preservation

Publish aggregate measurements, methods, limitations and reproducible charts.

Keep raw prompts, responses, system logs, machine identifiers, private filesystem paths and complete research archives outside the public repository.

Retain the verified private archive and restoration evidence. Complete and verify an offline backup separately.

## 30 December 2026 · ThinkPad local inference after the memory upgrade

Alex closed the ThinkPad investigation after the [32 GB retest](thinkpad-results.md#after-memory-delivery) and [larger model tests](thinkpad-local-models.md). Two models reportedly passed the 28 test cases then in use for one small programming task, but each took about eight minutes. The generated code was not independently reviewed.

Keep the M6 as the primary machine for document work. Gemma 4 26B A4B on the CPU is available on the laptop for short offline notes. This is a practical choice based on shorter answers and lower latency in three short synthetic cases. The comparison of answer quality was inconclusive. Keep human review in place.

The clean Windows 11 installation planned on 26 December has not been performed.
