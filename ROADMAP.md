# Mac Mini AI Lab roadmap

| Phase | Scope | State |
|---|---|---|
| 0 | Repository and initial documentation | Complete |
| 1 | Mac inspection, peripheral transfer and startup | Complete |
| 2 | Local accounts, encryption, network and Windows access | Complete |
| 3 | [External SSD assembly, formatting and validation](docs/handoffs/2026-12-21.md) | Complete |
| 4 | [Hardware, storage and network baseline](docs/handoffs/2026-12-23.md) | Complete. Windows receive discards open |
| 5.1 | [Xcode Command Line Tools](docs/06-tools.md) | Complete |
| 5.2 | [Git identity and dedicated GitHub SSH key](docs/07-repository.md) | Complete |
| 5.3 | Clone the existing repository to ~/Projects/mac-mini-ai-lab and verify origin | Complete |
| 5.4 | Check ignore rules and manual synchronization | Complete |
| 5.5 | Homebrew and development tools | Complete |
| 5B | [Encrypted Time Machine recovery](docs/backup-results.md) | Passed for both SSDs. Automatic schedule unverified |
| 6 | [Local inference](docs/inference-results.md) | Through 6.14.12 recorded. [6.15 next](docs/handoffs/2026-12-27.md) |
| 6.11–6.12 | [4B benchmarks and publication](docs/benchmark-results.md) | Complete |
| 6.13 | [Two-Mac 4B throughput](docs/cross-platform.md) | Complete |
| 6.14.10 | [Structured PM extraction](docs/pm-evaluation-results.md) | Conditional research pass. H-03 remains open |
| 6.14.11 | Reversals, conflicting statements, unrelated dates and multiple assignments | Evaluated under research conditions |
| 6.14.12 | [Action holdout and archive](docs/releases/v0.8.0.md) | 7/10 strict. Human review required |
| 6.15 | Peak memory | Pending |
| 7–8 | Model selection and controlled benchmarks | Pending |
| 10A–10C (guide) | [MLX-LM, workload selection, Magnitude and Strata](docs/engine-evaluation.md) | Planned after 6.13–6.15. No engine change |
| 9–11 | Document pipeline, retrieval and PM workflows | Pending |
| 12–13 | Automation, comparison and publication | Pending |

[ThinkPad evaluation](docs/thinkpad-results.md) closed for the original 16 GB configuration. Memory ordered. [Installation, clean Windows 11 setup and retest](docs/thinkpad-results.md#after-memory-delivery) await delivery.

Phase numbers track milestones. Chapter numbers identify procedures. Before retaining unique data, verify backup and restore coverage.
