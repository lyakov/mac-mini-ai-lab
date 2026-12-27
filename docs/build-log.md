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
