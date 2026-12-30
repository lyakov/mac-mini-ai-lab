# Mac Mini AI Lab

Can a 32 GiB Mac mini run a local language model for everyday document analysis and project management work?

This project measures how much memory local inference consumes, how long it takes, and how reliably a model extracts information from synthetic project records.

The test platform is an Apple M6 Mac mini running native macOS with 32 GiB of unified memory. A separate [TrashCan AI](https://github.com/lyakov/trashcan-ai) project provides a comparison with a 2013 Mac Pro running Linux.

[Build Guide](manuals/Build-Guide.md) · [User Manual](manuals/User-Manual.md) · [Administrator Manual](manuals/Administrator-Manual.md) · [Roadmap](ROADMAP.md)

## Research at a glance

The memory and performance evaluation completed **89 accepted synthetic inference requests** using Qwen3.5-4B-Q4_K_M.

| Measurement | Result |
|---|---:|
| Installed unified memory | 32 GiB |
| Largest context tested | 262,144 tokens |
| Largest input processed | 229,376 tokens |
| Peak server RSS at 256K | 11.49 GiB |
| Peak server RSS at 32K | 3.98 GiB |
| Sustained inference | 57 consecutive requests |
| Independent recovery cycles | 10 of 10 passed |
| Output scaling cycles | 12 of 12 passed |
| Total input tokens | 2,723,840 |
| Total generated tokens | 20,992 |
| Swap usage at recorded observations | 0 MiB |

These measurements establish performance and memory behavior for the tested configuration. Application accuracy requires separate evaluation.

The ten context experiments recorded zero swap usage at 60
discrete checkpoints. Activity between checkpoints could have
gone undetected. The sustained and repeated loading experiments
also examined cumulative paging counters.

## How much context is practical?

The model completed a 256K context experiment using approximately 36% of installed memory as peak server RSS. Processing the request took more than 13 minutes.

At 32K, a comparable experiment completed in approximately 32 seconds.

**32K is the provisional starting point for routine document analysis.** Larger contexts remain available for workloads that can tolerate longer processing times.

![Peak server resident memory across tested context sizes](docs/context-memory.svg)

| Context | Input tokens | Peak RSS | Generation | Engine time |
|---:|---:|---:|---:|---:|
| 4K | 3,584 | 3.04 GiB | 47.42 tokens/s | 5.36 s |
| 8K | 7,168 | 3.18 GiB | 45.50 tokens/s | 8.34 s |
| 16K | 14,336 | 3.44 GiB | 42.22 tokens/s | 15.03 s |
| **32K** | **28,672** | **3.98 GiB** | **36.82 tokens/s** | **31.81 s** |
| 64K | 57,344 | 5.06 GiB | 28.18 tokens/s | 80.11 s |
| 128K | 114,688 | 7.20 GiB | 17.67 tokens/s | 239.74 s |
| 256K | 229,376 | 11.49 GiB | 8.85 tokens/s | 796.48 s |

Each row represents one experiment with 128 generated tokens and input occupying 87.5% of the configured context. Input length and context size increased together. Peak RSS measures resident process memory and differs from physical footprint.

[Memory evaluation](docs/memory-results.md) · [Throughput chart](docs/context-throughput.svg) · [Operating profiles](docs/operating-profiles.md)

## How long does a response take?

A separate experiment held the input at 28,672 tokens and varied the requested output length. Each configuration used three independent server processes.

| Generated tokens | Median engine time |
|---:|---:|
| 128 | 31.79 seconds |
| 512 | 42.26 seconds |
| 1,024 | 56.35 seconds |
| 2,048 | 84.61 seconds |

Increasing output length sixteenfold increased total engine time by a factor of 2.66. Prompt processing accounted for approximately 28 seconds per request.

These timings exclude server startup, document conversion, retrieval and human review. The benchmark forced the requested output lengths.

[Output scaling report](docs/output-scaling.md) · [Latency chart](docs/output-latency.svg) · [Timing catalog](docs/measurements/output-timing-catalog.csv)

## Sustained operation and recovery

The 32K configuration completed 57 consecutive requests over 30 minutes and 27 seconds.

| Measurement | Result |
|---|---:|
| Prompt throughput decline | 0.44% |
| Generation throughput decline | 1.84% |
| Median active RSS increase | 0.0312 MiB |
| Nominal thermal pressure samples | 540 of 540 |
| Estimated average processor power during inference | 21.33 W |

The throughput comparison uses the first and final five minutes of the workload. Thermal samples cover the full telemetry recording, including idle and recovery periods. Processor power excludes other system components and was estimated through macOS telemetry.

During the final recovery minute, median system-wide wired memory remained 416.17 MiB above the initial baseline. This exceeded the 256 MiB review threshold used in the subsequent recovery experiment. That threshold was not an original acceptance criterion for this recovery measurement.

Display activity may have influenced the observation. System activity also appeared before the estimated display event. The cause remains undetermined.

Requests 52–56 experienced a temporary slowdown and accounted for five of the nine requests in the final comparison window. An exploratory analysis excluding these requests found a 0.0441% increase in prompt throughput and a 0.0490% decline in generation throughput. The adjusted comparison contains only four observations. The original acceptance results remain unchanged.

Performance returned close to earlier levels during request 57. The cause of the slowdown remains undetermined. A single request cannot establish sustained recovery.

A separate experiment completed ten independent model loading, inference and shutdown cycles. Final median wired memory was 5.71 MiB below the initial baseline. No swap activity was observed.

[Stability and recovery report](docs/stability-results.md)

## Project management evaluation

A model can run quickly and still produce an incorrect project record.

The project evaluates meeting-note extraction using synthetic records with known answers. Tests cover decisions, action items, ownership, deadlines and supporting citations.

| Evaluation | Finding |
|---|---|
| [Initial meeting-note experiments](docs/inference-results.md) | None of three trials met every requirement |
| [Structured extraction](docs/pm-evaluation-results.md) | Established repeatable scoring against expected records |
| [Holdout evaluation](docs/pm-holdout-results.md) | All 30 field meanings captured across five cases. Four records met every citation rule |
| [Advanced extraction](docs/releases/v0.8.0.md) | 18 of 33 synthetic meetings passed strict review |

**Human review remains necessary.** Pay particular attention to action owners when deadlines change. Verify decisions and citations against the source before distributing a generated record.

The memory and throughput experiments do not establish the accuracy of long-document extraction.

## Comparing hardware

The earlier cross-platform benchmark used identical Qwen3.5-4B model weights.

The M6 processed prompts 3.05 times as fast and generated tokens 1.70 times as fast as the best recorded Mac Pro run.

| Platform | Research role |
|---|---|
| Apple M6 Mac mini | Native macOS and Metal inference, memory scaling and document workflows |
| [2013 Mac Pro](https://github.com/lyakov/trashcan-ai) | Linux inference and older hardware comparison |
| ThinkPad | Remote client. Short offline tasks after the [32 GB upgrade](docs/thinkpad-local-models.md) |

[Cross-platform comparison](docs/cross-platform.md) · [M6 benchmarks](docs/benchmark-results.md) · [ThinkPad evaluation](docs/thinkpad-results.md)

## Research reports and datasets

The repository includes aggregate measurements, research methods and reproducible charts.

| Research | Supporting data |
|---|---|
| [Memory and context scaling](docs/memory-results.md) | [10 experiments](docs/measurements/context-scaling.csv) |
| [Sustained inference and recovery](docs/stability-results.md) | 57 sustained requests and 10 recovery cycles documented in the report |
| [Output scaling](docs/output-scaling.md) | [Four output groups](docs/measurements/output-scaling.csv) |
| [Operating profiles](docs/operating-profiles.md) | [Seven profiles](docs/measurements/operating-profiles.csv) |
| Processing time scenarios | [28 timing combinations](docs/measurements/output-timing-catalog.csv) |

The timing catalog distinguishes repeated measurements, single observations, estimates and combinations that exceed the available context.

### Verify the published documentation

From the repository root, use Python 3.9 or later.

~~~sh
python3 scripts/build_memory_charts.py --check
python3 scripts/build_manuals.py --check
python3 scripts/validate_memory_data.py --check
~~~

These checks verify the generated charts, manuals and public research datasets. The dataset validator checks measurement relationships, operating profiles, timing estimates and selected published values. All three commands must complete successfully.

The checks require no third-party Python packages and do not run inference.

The [research data dictionary](docs/measurements/README.md) explains the measurement fields, formulas and experimental methods. The [v0.9.0 validation record](docs/releases/v0.9.0-validation.md) documents the test environments, verification procedures and remaining review requirements.

The [research data validator](scripts/validate_memory_data.py) can also be inspected directly.

## Build and operations

The workstation uses encrypted storage, key-based SSH access and a dedicated external SSD for research data.

Storage reconnect, restart and sleep/wake tests passed. Both SSDs passed file restoration tests from encrypted Time Machine storage.

[Hardware and storage](docs/hardware.md) · [Backup and recovery](docs/backup-results.md) · [Model catalog](docs/model-catalog.md) · [Troubleshooting](docs/troubleshooting.md)

## Research status

| Area | Status |
|---|---|
| Workstation build and storage | Complete |
| Native llama.cpp inference | Tested |
| Cross-platform comparison | Complete |
| Structured PM extraction | Evaluated with documented limitations |
| Memory and context scaling | Complete |
| Sustained inference | Passed with qualified recovery |
| Repeated loading and recovery | Passed |
| Output scaling | Passed |
| Operating profiles | Provisional |
| MLX-LM comparison | Planned |
| Magnitude and Strata | Untested on this Mac |

Future work includes comparing inference engines and evaluating document workflows against known answers. Windows receive discards and remote Full Disk Access remain under review.

[Engine evaluation plan](docs/engine-evaluation.md) · [Roadmap](ROADMAP.md) · [Build log](docs/build-log.md) · [Decisions](docs/decisions.md)

## Release history

[Research handoff · 28 December 2026](docs/handoffs/2026-12-28.md)

- [Memory, stability and output scaling, v0.9.0 (unreleased)](docs/releases/v0.9.0.md)
- [Advanced PM extraction, v0.8.0](docs/releases/v0.8.0.md)
- [Structured PM extraction and holdout evaluation, v0.7.0](docs/releases/v0.7.0.md)
- [Cross-platform inference benchmark, v0.6.0](docs/releases/v0.6.0.md)
- [Verified backup and recovery, v0.5.0](docs/backup-results.md)

[Change history](CHANGELOG.md) · [Contributor instructions](AGENTS.md)

## Source chapters

- [Overview](docs/00-overview.md)
- [1. Inspect before opening](docs/01-inspection.md)
- [2. Boot the Mac by itself](docs/02-macos.md)
- [3. Assemble the OWC Express 1M2](docs/03-assembly.md)
- [4. Identify, format and validate the SSD](docs/04-disk.md)
- [5. Organize storage and recovery](docs/05-storage.md)
- [6. Install the minimum toolchain](docs/06-tools.md)
- [7. Clone and sync the existing GitHub repository](docs/07-repository.md)
- [8. Run the first local model](docs/08-inference.md)
- [9. Capture the first benchmark](docs/09-benchmark.md)
- [10. Compare with TrashCan AI](docs/10-comparison.md)
- [11. Build the first useful PM workflow](docs/11-workflows.md)
- [12. Retrieval and automation experiments](docs/12-retrieval.md)
- [13. Daily operation and recovery](docs/13-operations.md)
- [14. Release record](docs/14-release.md)

## Updating the manuals

Edit the numbered Markdown chapters. From the repository root run the following with Python 3.9 or later. No third-party packages are required.

~~~sh
python3 scripts/build_manuals.py
python3 scripts/build_manuals.py --check
~~~

Commit the reviewed chapters and regenerated manuals together. If adding a chapter, extend the chapter range and assign it in the script. Phase 5 uses a manual Git workflow in `~/Projects/mac-mini-ai-lab` on the internal SSD. Follow section 7 after installing Command Line Tools. Review the files before publishing.

## License

The original code and documentation are available under the [MIT License](LICENSE). Third-party tools, datasets and model weights retain their own licenses.
