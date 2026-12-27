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
