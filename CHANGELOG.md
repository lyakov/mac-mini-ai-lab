# Changelog

## ThinkPad memory upgrade and local model tests · 30 December 2026

- Recorded the [32 GB installation and retest](docs/thinkpad-results.md#after-memory-delivery) against the 16 GB baseline. The original 110 measurements are unchanged.
- Added [larger model tests](docs/thinkpad-local-models.md) covering Gemma 4 12B, Gemma 4 26B A4B and Qwen4-35B-A3B, with synthetic meeting notes and one programming task.
- Added the [programming task scoring script](scripts/check_portfolio.py) with 28 synthetic cases. The recorded results used the first 18.
- Updated the roadmap, decisions and build log. No M6 measurements changed.

## v0.9.0 · Memory, stability and output scaling · Unreleased

[Release notes](docs/releases/v0.9.0.md) · [Research handoff](docs/handoffs/2026-12-28.md)

### Added

- [Memory and context evaluation](docs/memory-results.md) covering ten experiments from 4K through 256K.
- [Sustained inference and recovery evaluation](docs/stability-results.md) covering 57 consecutive requests and ten independent loading cycles.
- [Output scaling evaluation](docs/output-scaling.md) covering four output lengths and twelve independent server processes.
- [Operating guide](docs/operating-profiles.md) covering seven context profiles and 28 timing combinations.
- Four aggregate CSV datasets and three reproducible SVG charts.
- A dependency-free Python chart generator with a verification mode.
- A [research dataset validator](scripts/validate_memory_data.py) covering the four public CSV datasets and selected documentation values.
- A [research data dictionary](docs/measurements/README.md) documenting 59 fields across four datasets.
- A [release validation record](docs/releases/v0.9.0-validation.md) documenting automated checks and cross-platform compatibility testing.
- Repository [file attributes](.gitattributes) for reproducible SVG line endings.
- [Section 8A](docs/08-inference.md) with instructions for starting the provisional 32K research configuration.

### Updated

- Reorganized the README around measured findings and practical operating limits.
- Updated the overview, benchmark, operations and release chapters.
- Regenerated the Build Guide, User Manual and Administrator Manual.
- Recorded the provisional 32K operating recommendation and research limitations.

### Research findings

- Completed 89 accepted synthetic inference requests with 2,723,840 input tokens and 20,992 generated tokens.
- Completed a 262,144-token context experiment with 11.49 GiB peak server RSS.
- Measured median engine times from 31.79 to 84.61 seconds at 32K with 28,672 input tokens and outputs from 128 through 2,048 tokens.
- Recorded zero swap usage at the observed checkpoints. The context experiments used discrete observations. The stability experiments also monitored paging counters.
- Verified independent restoration of the private research archive.

### Limitations

During sustained-test recovery, median wired memory remained 416.17 MiB above baseline. This exceeded the 256 MiB review threshold used in the later recovery experiment. The cause remains undetermined. Display activity is one possible contributing factor.

Requests 52–56 experienced a temporary slowdown and accounted for five of the nine requests in the final comparison window. Excluding them in a post hoc sensitivity analysis reduced the observed generation throughput decline from 1.8418% to 0.0490%. The original acceptance results remain unchanged. Request 57 returned close to earlier performance levels. The cause of the slowdown remains undetermined.

The separate ten-cycle recovery experiment ended with median wired memory 5.71 MiB below baseline.

The memory and performance experiments did not evaluate application accuracy. The operating recommendation remains provisional.

## v0.8.0 · Advanced PM extraction · Tagged release

[Research results](docs/releases/v0.8.0.md) cover 33 synthetic meetings, an independent action holdout and offline aggregate checks.

## v0.7.0 · Structured PM extraction and holdout evaluation · 26 December 2026

[Release notes](docs/releases/v0.7.0.md) · Added the frozen PM-01G request, ten synthetic cases, offline scoring, a local archive tool and updated manuals. Four of five holdout records passed strict review. H-03 attached an extra citation to an absent owner.

## v0.6.0 · Cross-Platform Inference Benchmark · Prepared 26 December 2026

[Release notes](docs/releases/v0.6.0.md) · Added 40 measurements, comparison charts, repeatability checks, four result hashes and the chat recovery procedure. [Step 6.14 is next](docs/handoffs/2026-12-26.md).

Closed the [ThinkPad evaluation](docs/thinkpad-results.md) after 110 measurements. Recorded remote access checks and the [session handoff](docs/handoffs/2026-12-26.md).

Added the [Section 10C research plan](docs/engine-evaluation.md), model catalog, PM accuracy targets and scoring procedure. Updated all three manuals.

## v0.5.0 · Verified Backup and Recovery · 24 December 2026

Verified [file recovery](docs/backup-results.md) from both SSDs, documented the USB connection change and added a repeatable restore procedure to the manuals.

Completed Phase 5 and recorded Steps 6.1–6.10. Added [model verification, Metal diagnostics and three extraction tests](docs/inference-results.md). Updated the manuals and backup drive observation. Published [Steps 6.11–6.12](docs/benchmark-results.md) with scaling charts, timing estimates, a separate pilot anomaly and validation instructions.

## v0.4.0 · 23 December 2026

Recorded the M6 idle baseline, development tools, 12 SSD trials and cleanup. Recorded four LAN tests, firewall restoration and Windows receive discards. Updated the backup drive assessment and Phase 5 handoff.

## Planning update · 22 December 2026

Replaced new-repository instructions with the planned Phase 5 clone and manual synchronization workflow. Mac setup remains pending.

## v0.3.0 · 22 December 2026

Completed Phase 3. Recorded SSD assembly, encrypted storage validation and the SSH access exception. Updated all three manuals and added a [Phase 4 handoff](docs/handoffs/2026-12-22.md). Backup recovery, performance and inference remain untested.

## v0.2.0 · 21 December 2026

Recorded the first verified Mac configuration and Windows SSH tests. Added the hardware inventory, decisions, troubleshooting, contributor instructions, roadmap and Phase 3 handoff. Updated the setup sequence and regenerated all three manuals. This milestone covers host setup. External storage, backups and inference remain untested.
