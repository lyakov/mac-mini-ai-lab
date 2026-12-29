## 13. Daily operation and recovery

| Symptom | First response |
|---|---|
| AI-LAB missing or mounted with a suffix | Stop jobs, unlock it and verify the actual mount. Never write to a substitute directory. |
| SSD disconnects under load | Stop writes, verify backups, try a direct rear connection and another certified cable. |
| Server unreachable | Check foreground log, port and health endpoint on the Mac. |
| Slow generation | Confirm Metal offload, close competing apps and compare context and swap with baseline. |
| Incorrect notes | Check extraction, source lines and truncation before switching models. |
| Regression after update | Preserve failing logs, rerun the reference prompt and restore the previous tested configuration where available. |

At each session start, power on locally, unlock FileVault, sign in using the standard research account, check whether Keychain unlocked AI-LAB and verify the mount with `diskutil info /Volumes/AI-LAB` before starting the section 8 server. Test its health locally, then open the Windows tunnel if needed. Do not rely on SSH to unlock a cold boot. At shutdown close the tunnel, stop servers, save results, eject the SSD and wait for Finder confirmation before unplugging. Choose Apple menu → Shut Down. Before upgrades record tool versions, model hashes and settings. Change one component at a time and repeat sections 8–9. A Git checkout restores tracked files only. Store required installers or build references separately. Recheck backups monthly.

### 13A. Browser, Terminal and API access

Use Open WebUI for daily conversations, Terminal for controlled experiments and the engine API for scripts. Finish the direct benchmark first. Stop Open WebUI during speed tests to avoid background requests. Run using the standard research account. Keep one engine active at a time on 127.0.0.1:8080. Reserve 3000 for Open WebUI.

**Terminal.** Use the section 8 server or stop it and use llama-cli -m "$MODEL" -c 4096 -cnv for a direct conversation. Exit with Control-C. For a direct MLX prompt use section 10A. Stop direct sessions before loading a server again.

**Start an engine.** Use section 8 for llama.cpp. To switch, stop it with Control-C, confirm port 8080 is free and start MLX in its place. Check mlx_lm.server --help inside its environment if flags differ. Use the local model prepared in section 10A.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB/models/mlx
  test -f baseline/config.json
  export HF_HOME="$PWD/hf-cache"
  source "$HOME/.venvs/mini-mlx/bin/activate"
  mlx_lm.server --model "$PWD/baseline" --host 127.0.0.1 --port 8080
)
~~~

**API check.** In another Terminal window run the following. Read the exact model ID from the response. Replace MODEL_ID in the second command before running it. Use the ID served by the active engine. Avoid submitting an arbitrary model name.

~~~sh
curl -fsS http://127.0.0.1:8080/v1/models
curl -fsS http://127.0.0.1:8080/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"MODEL_ID","messages":[{"role":"user","content":"Friday was proposed. Approval is pending. Is Friday confirmed?"}],"max_tokens":256,"stream":false}'
~~~

Check for a response under choices with a message saying approval remains pending. These endpoints talk directly to the engine and bypass the WebUI login. Keep them on loopback. Other local users may be able to reach them. Use only synthetic data during validation.

**One-time browser setup.** Install [Open WebUI](https://docs.openwebui.com/) separately from MLX. Keep private chat history outside Git in the encrypted home directory. Check free space first.

~~~sh
(
  set -e
  umask 077
  mkdir -p "$HOME/.venvs" "$HOME/.local/share/mini-webui"
  ENV="$HOME/.venvs/mini-webui"
  if [ ! -d "$ENV" ]; then uv venv --python 3.12 "$ENV"; fi
  source "$ENV/bin/activate"
  uv pip install open-webui
  uv pip show open-webui
  open-webui serve --help
)
~~~

**Each session.** Start the engine first. In a separate window run the following and leave it open. First startup may download additional components.

~~~sh
(
  set -e
  umask 077
  source "$HOME/.venvs/mini-webui/bin/activate"
  export DATA_DIR="$HOME/.local/share/mini-webui"
  open-webui serve --host 127.0.0.1 --port 3000
)
~~~

1. Open http://127.0.0.1:3000 on the Mac. Create the first local administrator account with a unique password. Keep authentication on and disable further signups in admin settings.
2. Under Admin Panel → Settings → Connections add an OpenAI-compatible connection to http://127.0.0.1:8080/v1. Use no authentication for this loopback test if offered. If a key field is mandatory use a dummy value such as local-only for these unkeyed servers. No cloud account or real cloud key is needed.
3. Save, refresh models and choose the ID verified above. Repeat the approval prompt in a new chat. Check the active server log for the request. After switching engines refresh the list and open a new chat.
4. Check listeners with lsof -nP -iTCP:3000 -iTCP:8080 -sTCP:LISTEN. Expect 127.0.0.1 for both. Stop any lab service listening on all interfaces and review its startup flags. If the browser works but models are missing, retest /v1/models and check for a duplicated /v1 suffix.
5. Stop the UI with Control-C before stopping the engine. Back up the private data directory only while the UI is stopped. Record tested software versions before upgrades.

References: [Open WebUI and llama.cpp](https://docs.openwebui.com/alternatives/llama-cpp/) and [MLX-LM server](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/SERVER.md). The MLX server is for local experiments.

### 13B. Windows workstation

Keep both services on loopback. After deliberately enabling Remote Login for the standard research account only and verifying the host fingerprint, use a separate local port in Windows PowerShell. Replace USER and MAC_HOST with your actual values.

~~~powershell
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:3300:127.0.0.1:3000 -L 127.0.0.1:8181:127.0.0.1:8080 USER@MAC_HOST
~~~

Leave PowerShell open. Use http://127.0.0.1:3300 for Open WebUI. In a second PowerShell window run Invoke-RestMethod http://127.0.0.1:8181/v1/models for the API. For an interactive shell use ssh USER@MAC_HOST. Omit the 8181 forward when only the browser is needed. Control-C closes the tunnel. Disable Remote Login when no longer needed. Do not forward router ports.

### 13C. Custom AI research dashboard

**Status: planned.** Capture the section 9 baseline before building the dashboard. Run the collector using the standard research account only during research sessions. Keep the existing TrashCan AI installation unchanged.

#### Establish the reference readings

1. Open Activity Monitor. At idle, record CPU use, memory pressure, swap and disk activity. Note whether GPU History is available. Record free space on both volumes with df -h / /Volumes/AI-LAB after confirming the SSD is mounted.
2. Repeat during a fixed prompt and after unloading the model. Record the time, model, engine, context setting and workload. Confirm each proposed source works as the standard user. A graph visible in Activity Monitor does not establish programmatic access.
3. For each field document its source, unit, sampling interval, permissions and last successful reading. Mark missing fields unavailable and old samples stale. Never substitute zero. Keep the dashboard unprivileged.

#### Build in three stages

| Stage | Implementation | Acceptance check |
|---|---|---|
| 1. System | Build a read-only local web page and a collector. Start with 5-second samples for CPU, memory, swap and disk activity. Check capacity once per minute. | Compare the same time windows against Activity Monitor. Verify that disconnecting an ejected SSD displays offline. |
| 2. Inference | Add separate llama.cpp and MLX-LM adapters. Show engine, model, configured context, reported tokens used, first visible token latency, total duration and generation rate where available. | Replay one known request per engine. Compare with client timings and engine counters. If streaming is off, leave first-token latency unavailable unless reported by the engine. |
| 3. History | Store numeric samples and run metadata in a private local SQLite database. Start with a rolling 24-hour view and export reviewed summaries by run ID. | Restart the dashboard and confirm history persists. Show gaps during shutdown. Import sanitized TrashCan AI results only when definitions and units match. |

Add GPU load, temperature, fan speed and power estimates individually after validating their sources. Label the sensor and scope. Keep chip power separate from wall power. For cross-machine energy tests use the same external meter. Keep configured context capacity separate from actual usage.

#### Access and privacy

Proposed Mac endpoint: http://127.0.0.1:8090. After the dashboard exists, add the following forwarding option before USER@MAC_HOST in section 13B. Use http://127.0.0.1:8190 on Windows to avoid colliding with the Mac Pro dashboard.

~~~text
-L 127.0.0.1:8190:127.0.0.1:8090
~~~

Keep the database outside Git. Allow only approved numeric fields and short identifiers. Exclude prompts, answers, file paths, headers, credentials and raw logs. Test with a distinctive synthetic phrase and confirm it never appears in storage or exports.

#### Measure monitoring overhead

Run the same section 9 benchmark with the dashboard off, then on with one browser connected. Reverse the order for the next pair. Keep the model hash, engine, power settings and other workloads fixed. Warm up consistently. Compare prompt and generation rates separately.

Overhead (%) = 100 × (off rate − on rate) / off rate. Use median rates from repeated runs with a positive off rate. Report variation alongside the difference. If the slowdown consistently exceeds normal variation, increase the sampling interval and retest. Preserve the unmonitored baseline.

### Daily storage check

Confirm AI-LAB is mounted at the expected path, external, encrypted, unlocked and writable. Check `ls -ld /Volumes/AI-LAB/runs` and `ls /Volumes/AI-LAB` from your working session. Disk numbers changed after restart during validation. If SSH reports “Operation not permitted” while local access works, use the local console and review the remote access exception with the administrator. Check `tmutil destinationinfo`, `tmutil status` and `tmutil latestbackup` before disconnecting storage. Wait for copying to finish. See the [recovery test](../docs/backup-results.md) for coverage and limits.

### Before an experimental engine trial

Section 10C remains planned. Keep the existing server configuration intact. Before testing, check the external volume identity, available space, active processes and listeners. Confirm that the candidate can operate on loopback with updates pinned and large files on AI-LAB. Stop if any check fails. See the [engine evaluation procedure](../docs/engine-evaluation.md) for isolation and rollback.

### Remote benchmark recovery · Linux Mac Pro only

On 26 December the chat router and its worker belonged to llama-server.service. The CPU embedding service was independent. Confirm ownership with `systemctl show llama-server.service -p MainPID -p ControlGroup`. Coordinate the interruption and check `ss -Htn state established '( sport = :8080 )'`. Defer if requests or other users are active. Leave SSH, networking, embeddings, cooling, sensors and monitoring running. Avoid a remote reboot.

1. Confirm the router is active and the timer name unused. From a privileged maintenance session schedule `sudo systemd-run --unit=trashcan-benchmark-recovery --on-active=30m /usr/bin/systemctl start llama-server.service`. Verify the deadline with `systemctl list-timers --all`. Abort if the fallback is missing.
2. Run `sudo systemctl stop llama-server.service`. Confirm inactive status and inspect `/opt/llama.cpp/bin/llama-bench --list-devices`. Available VRAM increased from 1,925/2,069 to 5,550/6,128 MiB. Keep each run under three minutes and allow at least five minutes before the timer deadline when starting a run.
3. On completion or failure, run `sudo systemctl start llama-server.service`. Retry `curl -fsS --max-time 3 http://127.0.0.1:8080/health` during startup. After a healthy response, cancel the fallback with `sudo systemctl stop trashcan-benchmark-recovery.timer` and verify timer status. If recovery fails, leave the fallback armed and check the service journal privately.
4. Observed recovery passed after one initial connection refusal. Timer cancellation was requested but not independently verified. Router health alone does not confirm a loaded model or a successful chat response.

### Preserve the December PM checkpoint

On the original mini, verify the encrypted research volume is mounted. Run `python3 scripts/archive_pm.py` once from the repository root. The tool compares the published cases with the local originals, verifies eight manifests and the context report, then writes a private archive and scorecard under `~/pm-archive-v0.7.0`. Check with `(cd ~/pm-archive-v0.7.0 && shasum -a 256 -c checksums.sha256)`. Treat the archive as private. Verify backup coverage separately. An existing output directory stops the tool.

### Reviewing action registers

Reject malformed JSON before importing a register. Preserve the original response and label any recovered copy for diagnosis. Check each owner and deadline against the notes, including changes on later lines. Keep automatic updates disabled. Run `python3 scripts/check_advanced.py` from the repository root to verify published totals.

### 13D. Choose a context and check recovery

Use the 4K configuration for installation verification. Follow Section 8A to restart the server with the provisional 32K document research profile. Confirm that the previous process has exited before starting another server.

#### Select an operating profile

Count the complete prompt, including instructions, history and formatting.
Add the output budget and leave room for revisions. Choose the smallest
[operating profile](../docs/operating-profiles.md) that fits. At 32K,
28,672 input tokens plus 2,048 output tokens leave 2,048 tokens free.
The guide marks estimates and flags combinations with no reserve.

#### Check memory recovery

Record memory conditions before loading the model, during
inference and after stopping the server. Keep the display
configuration stable and record other system activity.

~~~sh
sysctl -n hw.pagesize
vm_stat
sysctl vm.swapusage
memory_pressure | tail -1
~~~

The memory categories reported by vm_stat use page counts.
Obtain the actual page size from the system before converting
these counts to MiB.

**Memory in MiB = page count × page size in bytes / 1,048,576.**

The research system reported a page size of 16,384 bytes.
Another system may use a different page size.

For example, 65,536 pages at 16,384 bytes per page represent
1,024 MiB.

Use consistent sampling intervals when comparing baseline
and recovery periods. Record wired memory, compressed memory,
swap usage and changes in paging counters.

The memory_pressure percentage is a system indicator. It does
not directly represent unused physical RAM.

Server resident memory, physical footprint and system-wide
wired memory describe different measurements. Do not add them
together or treat them as interchangeable.

Confirm that the inference process has exited and released
its listening port before evaluating post-shutdown recovery.
Observe recovery for five minutes. Compare wired memory and
changes in swap counters with the initial baseline.

A single elevated memory reading is insufficient to establish
a memory leak. Investigate persistent growth across repeated
controlled loading and shutdown cycles.

#### Interpret the research measurements

The [stability study](../docs/stability-results.md) covers
57 consecutive requests and ten independent server restart
cycles.

During the sustained experiment, median system-wide wired
memory in the final recovery minute remained 416.17 MiB
above the initial baseline.

The later recovery experiment used a 256 MiB review threshold.
The sustained experiment did not use that threshold as an
original acceptance criterion.

Display activity may have contributed to the observation.
The cause remains undetermined. The ten subsequent recovery
cycles passed their predefined criteria but do not resolve
the earlier observation.

#### Review generated project information

Verify names, dates and decisions against the source before
using any generated project update.
