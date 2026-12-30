# Build log

## 21 December 2026 · Phases 0–2

- Initialized the public MIT repository with numbered chapters and three generated manuals.
- Moved the Dell display and wired input devices to the mini. TrashCan stayed reachable over SSH from Windows after its local peripherals were removed.
- Completed the required update and repeated region selection. Verified the [hardware baseline](hardware.md) using local checks.
- Recorded the recovery key privately. Verified both FileVault users and restarted into the standard account. Confirmed its home directory, hostname and absence from the admin group.
- Enabled the firewall and restricted Remote Login to the research account. Verified the host, connected from Windows and tested a dedicated SSH key with public-key authentication only. The two Windows aliases returned their expected hostnames. The mini returned the expected user.

Stopped before external storage assembly. [Resume Phase 3](handoffs/2026-12-21.md).

## 22 December 2026 · Phase 3 complete

Operator results on macOS 27.3.1, local console and Windows SSH using a standard account.

| Check | Observed result |
|---|---|
| `system_profiler SPThunderboltDataType SPNVMeDataType` | Passed. USB4 40 Gb/s, Samsung NVMe x4, TRIM and SMART verified |
| `diskutil list external`, `diskutil info /Volumes/AI-LAB` | Passed. GUID, 2 TB encrypted APFS, unlocked and writable |
| SSH `ls`, `mkdir`, temporary file and `grep -qx` | Initially denied. Passed after the [remote access change](troubleshooting.md) and reconnect |
| `dd if=/dev/urandom of=integrity-test.bin bs=1m count=1024` | Generated 1 GiB in a temporary directory. Random generation time excluded from performance results |
| `diskutil eject /Volumes/AI-LAB`, physical reconnect, password unlock | Passed. Same volume UUID. Stored SHA-256 check and separate digest matched |
| Restart with SSD attached, local login, fresh SSH | Passed. Auto-unlocked after login. `shasum -a 256 -c checksum.sha256` returned OK and the independent digest matched again |
| Cleanup, `df -h`, section 5 directory listing | Passed. Temporary files removed, 1.8 TiB available, 16 expected directories |
| Sleep and wake, `diskutil info`, temporary file under runs | Passed. Mounted and unlocked. Verified contents and deleted file over SSH |

Untested: unattended unlock, sustained performance, backup and restore. [Resume Phase 4](handoffs/2026-12-22.md).

## 23 December 2026 · Steps 39–42.4

- Passed CPU, GPU, idle memory and storage inventory. See [measurements and method](hardware.md).
- Installed Command Line Tools and Homebrew before the clone to run fio. The administrator verified `xcode-select -p`, `git --version` (Apple Git 2.54.0), `clang --version` (21.0.0), `brew --version` (7.0.22), disabled analytics and received a clean `brew doctor` result. The standard account verified `fio --version` (3.43) over SSH.
- Passed all sequential trials and cleanup. The encrypted external volume remained on the direct 40 Gb/s USB4 connection.
- Backup candidate under evaluation on Windows. The 8 TB Seagate passed its short self-test. SeaTools reported a historical airflow temperature failure and a recorded maximum of 61°C. At the break, the Long Generic Test was 16% complete. The latest reading was 47°C with zero reported read or uncorrectable errors. No backup or restore has been verified.

[Resume at Step 43.1](handoffs/2026-12-23.md).

## 23 December 2026 · Steps 43–44

[Wired throughput](hardware.md) passed in both directions after correcting the [iperf3 application rule](troubleshooting.md). Firewall restoration passed. Windows receive discards remain open.

The 8 TB SeaTools Long Generic Test reached 26%. Five-minute samples from 09:09 to 12:14 ranged from 45 to 47°C. Read errors and uncorrectable errors stayed at zero. All samples from 11:14 through 12:14 were 46°C. Qualification, Time Machine and restore testing remain pending.

[Resume at Phase 5.2](handoffs/2026-12-23.md).

## 23 December 2026 · Phase 5 complete

- Verified the dedicated Ed25519 key, SSH host fingerprint and account with `ssh -T github-lab`. The internal SSD clone tracked main. All 11 ignore examples matched. `git fsck --full` checked 125 objects without errors.
- Confirmed repository-local author and committer with a GitHub noreply address, explicit identity and fast-forward-only pulls. A clean `git fetch origin --prune` and `git pull --ff-only` left HEAD and origin/main at 4ef5a6e. Mac-originated push access remains untested.
- The administrator installed llama.cpp 1.2.0, ggml 1.3.0, libomp 23.1.8, uv 0.14.0 and gh 2.108.0. Homebrew doctor passed. The research account confirmed native arm64 binaries for llama-cli, llama-bench, llama-server, uv and gh. GitHub CLI authentication was not tested.

## 23 December 2026 · Steps 6.1–6.10

The source and destination model hashes matched. Metal offload and server health passed. [Three inference trials](inference-results.md) completed with no fully compliant answer. Offline operation remains untested. The server stopped before benchmarking.

The 8 TB SeaTools Long Generic Test reached 34%. Monitoring from 09:09 through 13:39 showed 45–47°C, last 46°C, with zero reported read and uncorrectable errors. The historical temperature warning remains relevant. Drive qualification, Time Machine and restore checks are pending.

## 23 December 2026 · Steps 6.11–6.12

The mini synchronized to e9423fa. [Controlled tests](benchmark-results.md) passed artifact checks on four JSON arrays. Python replaced a failed plutil check. Peak memory and matched testing remain open.

At 16:14 local time SeaTools was at 47%. Monitoring since 09:09 showed 45–47°C, latest 46°C, with both reported error counters still zero. The long test remains incomplete.

## 24 December 2026 · Backup and recovery

The Seagate passed both SeaTools tests. Moving to USB 3 allowed a verified 190.89 MB/s cold read. Encrypted Time Machine covered both sources. Five snapshot hashes and two byte comparisons passed. Test files were removed. [Evidence](backup-results.md) · [Resume Step 6.13](handoffs/2026-12-24.md).

## 25–26 December 2026 · Remote access and laptop testing

Verified the model after travel and tested SSH to both hosts. Closed the [ThinkPad evaluation](thinkpad-results.md) after 110 samples. [Resume at Step 6.13](handoffs/2026-12-26.md).

## 26 December 2026 · Step 6.13 complete

[Four runs](cross-platform.md) passed with 40 samples. Chat health recovered. M6 reference rates were within 1.1% of 23 December. [Step 6.14 handoff](handoffs/2026-12-26.md).

## 26 December 2026 · Step 6.14.10

Eight pilot executions on one fixture, five D development requests, five G development requests and five G holdouts. The [holdout](pm-holdout-results.md) recovered 27/27 required links with one extra. Candidate, source files and 23 batch artifacts verified on the M6. No rerun. Archive execution on the original hardware awaits confirmation.

## 27 December 2026 · Steps 6.14.11 and 6.14.12

Mac mini M6, macOS 27.3.1. Five synthetic experiments completed. The operator verified 225 archived files against originals and passed `shasum -a 256 -c checksums.sha256` in the private archive. Independent restore remains untested. See the [results](releases/v0.8.0.md).

## 27 December 2026 · Step 6.15 memory evaluation

Completed the memory monitoring calibration, model loading evaluation and ten context experiments using Qwen3.5-4B-Q4_K_M on the Apple M6.

The context evaluation covered 4,096 through 262,144 tokens. The largest request processed 229,376 input tokens and generated 128 tokens. Peak server RSS reached 11.49 GiB.

The fixed 4K experiments increased input length sevenfold. Peak RSS increased by 59.36 MiB.

See the [memory results](memory-results.md) and [aggregate measurements](measurements/context-scaling.csv).

## 27 December 2026 · Sustained inference and recovery

Completed 57 consecutive requests at 32K over 1,826.7065 seconds. Median prompt throughput declined 0.44% and median generation throughput declined 1.84% between the first and final five-minute windows.

All 540 thermal pressure observations were nominal. The telemetry audit identified differences between duplicate GPU power readings. The integrated energy estimates differed by approximately 0.000419%.

A display connection change may have affected recovery measurements. The evidence did not establish a cause for the late workload slowdown.

Completed a separate recovery experiment with ten independent server processes. All ten completed successfully. Final median wired memory was 5.71 MiB below baseline.

See the [stability and recovery results](stability-results.md).

## 28 December 2026 · Output scaling and operating profiles

Completed twelve independent requests using 28,672 input tokens at 32K. Tested output lengths of 128, 512, 1,024 and 2,048 tokens three times each.

Median engine times were 31.79, 42.26, 56.35 and 84.61 seconds respectively. All twelve requests passed the execution criteria.

The twelve measured cycle peaks ranged from 4,061.39 to 4,064.00 MiB RSS. Final median wired memory was 4.05 MiB below baseline.

Prepared seven operating profiles. The timing catalog contains four repeated measurements, six single observations, fifteen estimates and three combinations that exceed the configured context.

See the [output scaling results](output-scaling.md) and [operating profiles](operating-profiles.md).

## 28 December 2026 · Research preservation

Consolidated nine research collections containing 926 files and 37,183,177 bytes.

Created a private compressed archive. Restored the archive into an isolated directory and compared all 926 restored files with their originals.

Verified 52 nested checksum manifests containing 1,706 references using Python and macOS checksum utilities. Corrected a manifest working-directory interpretation issue and resolved all eleven initially ambiguous references.

The archive passed integrity, restoration and usability checks. A separate offline backup remains pending.

The earlier project management research archive has its own preservation history.

## 28 December 2026 · Research documentation

Prepared four research documents, four aggregate datasets, three SVG charts and a reproducible chart generator.

Updated the numbered source chapters and regenerated all three manuals. Reorganized the README to distinguish system performance from project management extraction accuracy.

The release candidate contains aggregate measurements.
Private research records remain outside the repository.

The second independent review requested changes to `9dfd56b`.
A clean checkout passed all three verification commands and the
whitespace check. All 32 changed files matched the committed bytes.
A human reviewer approved the three charts. See the
[validation record](releases/v0.9.0-validation.md).

## 28 December 2026 · Research validation and review corrections

The initial independent review identified documentation, measurement
reporting, reproducibility and release validation issues.

The corrected candidate includes additional research disclosures,
a public measurement dictionary, revised operating instructions,
stronger generator checks and a research data validator.

The [release validation record](releases/v0.9.0-validation.md)
contains detailed verification results.

### Research reporting corrections

- Preserved the qualified sustained recovery observation of
  416.17 MiB above baseline.
- Distinguished the separate 256 MiB recovery review threshold.
- Clarified the distinction between resident memory and physical
  footprint.
- Documented measurement precision, timing formulas and context
  utilization.
- Distinguished measured timings from estimated timings.
- Clarified the limits of swap observations and memory leak
  detection.
- Added memory component analysis and a comparison of 71 equivalent
  request configurations across four experiment groups.
- Preserved the provisional status of the 32K operating profile.

The original experimental measurements remained unchanged.

### Reproducibility improvements

The manual generator now reports missing and stale outputs,
validates source chapters and supports read-only verification.

The chart generator validates measurement relationships, chart
ranges and generated descriptions.

The research validator reconciles four public datasets containing
49 records and 59 documented fields.

| Test exercise | Passed | Failed |
|---|---:|---:|
| Manual generator | 18 | 0 |
| Chart generator | 32 | 0 |
| Research validator negative tests | 22 | 0 |
| Native Windows compatibility | 34 | 0 |
| Total | 106 | 0 |

The macOS checks used Python 3.9.6 on arm64.

Windows testing used native Python 3.11.0 and 3.14.3. Both versions
reproduced the three manuals and three research charts byte for byte.

The Windows exercise used a separate verified package containing
58 files. All source files remained unchanged.

### Publication and preservation checks

The automated documentation inspection found no missing internal
destinations in the candidate examined.

Four storage-path matches were reviewed and confirmed as copies of
the same benchmark temporary-directory template.

The context and output CSV exports matched their original
engineering sources byte for byte.

The research archive contains 926 files across nine collections.
The independent restoration and corrected usability review passed.

The original archive and preservation certificate were reverified.

### Release disposition

Engineering checks passed within their documented scope.

Subsequent corrections expanded the release scope to 38 files.
The next commit requires its own clean checkout, inventory check,
verification and independent review. Release authorization remains pending.

External URL availability remains untested. The offline research
backup remains pending.

No additional model inference was required for these documentation
and reproducibility checks.

## 30 December 2026 · ThinkPad 32 GB retest and model tests

Installed a second 16 GB module on 29 December. Windows detected both modules at 3200, one per channel. The owner reported that the memory diagnostic passed.

Repeated selected baseline tests with the same model hash, engine build and arguments. All nine runs passed. Tested three larger models and compared two of them on synthetic meeting notes and one programming task. See the [retest](thinkpad-results.md#after-memory-delivery) and [model tests](thinkpad-local-models.md).

Three GPU configurations failed to load. Their logs have not been reviewed. Raw results remain on the laptop.
