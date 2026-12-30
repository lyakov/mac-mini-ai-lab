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
| 6 | [Local inference](docs/inference-results.md) | Memory and performance research completed. Release preparation in progress |
| 6.11–6.12 | [4B benchmarks and publication](docs/benchmark-results.md) | Complete |
| 6.13 | [Two-Mac 4B throughput](docs/cross-platform.md) | Complete |
| 6.14.10 | [Structured PM extraction](docs/pm-evaluation-results.md) | Conditional research pass. H-03 remains open |
| 6.14.11 | Reversals, conflicting statements, unrelated dates and multiple assignments | Evaluated under research conditions |
| 6.14.12 | [Action holdout and archive](docs/releases/v0.8.0.md) | 7/10 strict. Human review required |
| 6.15 | [Memory and context scaling](docs/memory-results.md) | 10 experiments completed from 4K through 256K |
| 6.15.5 | [Sustained inference](docs/stability-results.md) | 57 requests passed. Recovery observations qualified |
| 6.15.6 | [Repeated loading and recovery](docs/stability-results.md) | 10 independent cycles passed |
| 6.15.7 | [Operating profiles](docs/operating-profiles.md) | Seven profiles documented. 32K provisional default |
| 6.15.7C | [Output scaling](docs/output-scaling.md) | 12 independent cycles passed |
| 6.15.7E | Research preservation | Archive and independent restoration verified. Offline backup pending |
| 6.15.7F | Research documentation | Release preparation in progress |
| 7–8 | Model selection and controlled benchmarks | Pending |
| 10A–10C (guide) | [MLX-LM, workload selection, Magnitude and Strata](docs/engine-evaluation.md) | Planned. MLX-LM comparison and workload selection precede experimental engines |
| 9–11 | Document pipeline, retrieval and PM workflows | Pending |
| 12–13 | Automation, comparison and publication | Pending |

[ThinkPad evaluation](docs/thinkpad-results.md) closed for the original 16 GB configuration. The [memory upgrade to 32 GB and retest](docs/thinkpad-results.md#after-memory-delivery) are complete. The [larger model tests](docs/thinkpad-local-models.md) are closed. The planned clean Windows 11 installation has not been performed.

## Memory research findings

The M6 completed 89 synthetic inference requests across context scaling, sustained operation, repeated server loading and output scaling.

The largest tested context was 262,144 tokens. Peak server RSS reached 11.49 GiB. Processing time increased substantially as the prompt and context grew.

Start routine document experiments at 32K. Select a smaller or larger context according to the actual input, required output and acceptable processing time.

The [operating guide](docs/operating-profiles.md) distinguishes repeated measurements, single observations and estimates.

## Remaining research priorities

- Complete documentation review and release preparation.
- Verify an offline copy of the research archive.
- Compare llama.cpp and MLX-LM using equivalent workloads where possible.
- Evaluate model selection against both performance and answer quality.
- Test document conversion, retrieval and citation accuracy.
- Extend project management evaluation to longer synthetic records.
- Evaluate Magnitude and Strata under the existing engine research plan.

Retain human review for project records. Performance measurements alone cannot establish extraction accuracy.

Phase numbers track milestones. Chapter numbers identify procedures. Before retaining unique data, verify backup and restore coverage.
