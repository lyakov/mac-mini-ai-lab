# Mac Mini AI Lab

A native macOS research workstation for local inference, document workflows and comparisons with [TrashCan AI](https://github.com/lyakov/trashcan-ai). The Mac now boots into an encrypted local account and accepts key-based SSH from Windows.

**Planned research** · [Magnitude and Strata evaluation](docs/engine-evaluation.md) follows the matched baseline and MLX-LM checks. Both engines remain untested on this Mac.

**[v0.8.0 · Advanced PM extraction](docs/releases/v0.8.0.md)** · 18 of 33 synthetic meetings passed strict review. Verify owners whenever deadlines change.

**[v0.7.0 · Structured PM extraction and holdout evaluation](docs/releases/v0.7.0.md)** · Qwen got all 30 field meanings right on five short synthetic holdout records. Four records met every citation rule. [Inspect the exception](docs/pm-holdout-results.md) or [recalculate the scores](docs/pm-evaluation-results.md).

## Phase 6 progress · 27 December 2026

Phases 0–5 are complete. The encrypted 2 TB AI-LAB volume passed reconnect, restart and sleep/wake checks. Wired TCP tests reached 932–943 Mbps. Windows receive discards remain under investigation. Both SSDs passed three sequential read and write trials each. [Compare the results](docs/hardware.md).

Qwen3.5-4B ran on the M6 with all 33 layers on Metal. In [three synthetic meeting-note tests](docs/inference-results.md), one answer invented a schedule change, one stopped at the token limit and one corrected the decision but omitted citations. No trial met all requirements.

[M6 benchmark results and charts](docs/benchmark-results.md) · Five repetitions averaged **1,380.78 tokens/s** for prompt processing and **49.70 tokens/s** for generation. At 32K depth, generation averaged **35.51 tokens/s**.

**[v0.5.0 · Verified Backup and Recovery](docs/backup-results.md)**. Both SSDs passed file restores from encrypted Time Machine storage. Each recovered file matched its original byte for byte.

**[ThinkPad evaluation closed](docs/thinkpad-results.md)** · An 8,192-token prompt took 595.94 seconds on the laptop and 6.44 seconds on the M6. Keep the ThinkPad as a remote client.

**[v0.6.0 · Cross-Platform Inference Benchmark](docs/releases/v0.6.0.md)** · On identical Qwen3.5-4B weights, the M6 processed prompts 3.05× as fast and generated tokens 1.70× as fast as the best Mac Pro run. [See the chart and results](docs/cross-platform.md).

**[Resume at Step 6.15, peak memory](docs/handoffs/2026-12-27.md).** Remote Full Disk Access remains under review.

[Hardware](docs/hardware.md) · [Build log](docs/build-log.md) · [Decisions](docs/decisions.md) · [Troubleshooting](docs/troubleshooting.md) · [Roadmap](ROADMAP.md) · [Changes](CHANGELOG.md) · [Contributor instructions](AGENTS.md)

Start with [Build Guide](manuals/Build-Guide.md). For daily work use the [User Manual](manuals/User-Manual.md). For recovery and maintenance see the [Administrator Manual](manuals/Administrator-Manual.md).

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
