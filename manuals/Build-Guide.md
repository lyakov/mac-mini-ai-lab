# Mac Mini AI Lab | Build Guide

For a new build start at section 1. For the current research sequence, see the [roadmap](../ROADMAP.md). Stop before erasing if the device identity is unclear.

Generated from numbered chapters in docs/. Section numbers are shared across manuals.

## Contents

- [Overview](#overview)
- [1. Inspect before opening](#1-inspect-before-opening)
- [2. Boot the Mac by itself](#2-boot-the-mac-by-itself)
- [3. Assemble the OWC Express 1M2](#3-assemble-the-owc-express-1m2)
- [4. Identify, format and validate the SSD](#4-identify-format-and-validate-the-ssd)
- [5. Organize storage and recovery](#5-organize-storage-and-recovery)
- [6. Install the minimum toolchain](#6-install-the-minimum-toolchain)
- [7. Clone and sync the existing GitHub repository](#7-clone-and-sync-the-existing-github-repository)
- [8. Run the first local model](#8-run-the-first-local-model)
- [9. Capture the first benchmark](#9-capture-the-first-benchmark)
- [10. Compare with TrashCan AI](#10-compare-with-trashcan-ai)
- [13. Daily operation and recovery](#13-daily-operation-and-recovery)

## Overview

Phase 6 progress • 28 December 2026

The Mac mini M6 passed initial startup, account and remote access checks. It has 32 GiB of unified memory, a nominal 512 GB SSD and a 10 Gb Ethernet port operating at 1 Gb/s. The Samsung 990 PRO 2 TB in the OWC Express 1M2 passed storage validation. Median sequential reads reached 6,823 MB/s internally and 3,854 MB/s externally. Wired TCP throughput reached 932–943 Mbps. Windows recorded 7,482 receive discards during the test window. The temporary firewall exception was removed. Phase 5 is complete. Step 6.13 matched the short 4B throughput tests. Step 6.14.10 records a conditional pass on five synthetic holdouts. Steps 6.14.11 and 6.14.12 recorded 18 strict passes across 33 advanced cases. Step 6.15 measured context capacity, sustained performance, recovery and output timing across 89 synthetic requests. See the [operating profiles](../docs/operating-profiles.md). Section 5B passed for both SSDs on 24 December 2026. Three API trials are recorded in section 8. Section 9 covers the completed M6 benchmark.

**Operating plan:** Native macOS, powered on for research sessions. Work directly on the Mac or through an SSH tunnel from Windows. Establish the llama.cpp baseline before installing MLX-LM. Keep real usernames and host details out of public logs. Account names here are examples.

## 1. Inspect before opening

1. Set aside a clean, dry, static-safe work surface, screw dish, display, matching video cable, keyboard and mouse. Wired USB devices may require a USB-C adapter. Have internet access available. Keep the packaging until testing is complete.
2. Compare the Mac order with its label. Keep serial numbers, invoices and photos of barcodes private.
3. Check the Samsung box. If it says **with Heatsink**, pause assembly. Confirm fit with OWC or exchange for the bare version. Do not pry off a factory heatsink or force the lid. You can still set up the Mac.
4. Confirm the enclosure says **Express 1M2**. For an 80G or other variant, use its own illustrated manual. Inspect for damage and check the supplied cable, driver, fasteners and rubber foot against the insert.
5. Identify the dedicated backup drive separately from both SSDs. Start with synthetic inputs and replaceable software. Follow section 5 before introducing unique data.

## 2. Boot the Mac by itself

1. Leave the enclosure disconnected. Set the Mac on a hard surface with clear airflow. Connect display, keyboard, mouse, optional Ethernet and power. Select the right display input and press the Mac power button.
2. In Setup Assistant choose language, region, keyboard and network. For a clean research baseline skip migration. Create a local administrator account. Skip Apple Account sign-in. In System Settings → Users & Groups → Add User, create a separate account for research. Choose Standard and set a different password.
3. Open Apple menu → About This Mac. Check chip and memory. In System Settings → General → Storage confirm the internal capacity class. Available space will be smaller.
4. Open General → Software Update. Apply stable updates, restart and record the resulting version. Avoid beta releases during a benchmark series.
5. Review Privacy & Security → FileVault. Enable it and secure the recovery method separately. In Network → Firewall enable the firewall. In General → Sharing leave Remote Login, Screen Sharing and File Sharing off unless you need them.
6. In FileVault, use Enable Users if shown to allow the standard research account to unlock the startup disk. Keep the personal recovery key offline. Restart and test that the standard research account can unlock and log in locally before relying on remote access. See [Apple FileVault help](https://support.apple.com/en-bh/guide/mac-help/mh11785/mac).
7. Using the standard research account, open Terminal with Spotlight. Run these read-only checks.

~~~sh
sw_vers
uname -m
sysctl -n machdep.cpu.brand_string
sysctl -n hw.memsize
df -h /
diskutil list external physical
~~~

Expect arm64 and approximately 34,359,738,368 bytes for 32 GiB. Record the macOS build and free space. If the architecture shows x86_64, check whether Terminal is running through Rosetta before installing tools. Check Ethernet hardware in System Information and negotiated speed in Network → Ethernet → Details → Hardware if shown. A negotiated 1 Gb/s link alone does not establish the adapter's maximum capability.

**Pass** when the Mac restarts reliably, input and networking work, and the configuration matches the order. For a blank screen check input, cable and a direct display connection before adding accessories.

### 2A. Actual setup sequence on 21 December 2026

Setup Assistant required an update before account creation. After restarting, the Mac returned to country selection. Select the region again and continue. This build used US English, New York time, no migration and no Apple Account. The original factory OS version was not recorded.

1. Create the local administrator first. Enable FileVault and keep the recovery key offline. After reaching the desktop, verify the system locally using the commands below. The example account names in this guide can be changed.
2. In this build, Ethernet was the built-in port. Check supported modes separately from the current link and default route. Keep identifying output private.

~~~sh
sw_vers
fdesetup status
diskutil list internal physical
networksetup -listvalidmedia Ethernet
networksetup -getmedia Ethernet
route -n get default | grep interface
~~~

3. Choose a unique computer name and local hostname. From the administrator account verify the configured values with these commands.

~~~sh
scutil --get ComputerName
scutil --get LocalHostName
scutil --get HostName
~~~

4. Create the standard research account under Users & Groups. As administrator run `sudo fdesetup list` locally. Confirm both accounts are listed. If needed, use FileVault’s Enable Users option. Restart and select the standard account at disk unlock. Check the desktop session.

~~~sh
whoami
dseditgroup -o checkmember -m "$USER" admin
echo "$HOME"
hostname
~~~

The research account should report no membership in admin. Keep the administrator account available for maintenance.

### 2B. Windows SSH access

1. Enable Network → Firewall. Leave Block all incoming connections off for Remote Login. This build enabled stealth mode and built-in software access and disabled automatic permission for downloaded signed apps.
2. In General → Sharing → Remote Login, restrict access to the standard research user and start with remote full disk access disabled (see section 4 for the lab exception). Keep access on the local network.
3. At the Mac console run `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`. On this machine the file appeared after an initial `ssh localhost` connection. Cancel at the trust prompt and repeat the fingerprint check. Keep the result local.
4. In Windows PowerShell replace USER and MAC_HOST with the research username and the current local IP address of the Mac. Run `ssh USER@MAC_HOST` and compare the ED25519 fingerprint with the Mac console before accepting. Stop on mismatch. Keep this session open.
5. From another PowerShell window check for an existing key with `Get-ChildItem "$HOME/.ssh"`. If the dedicated key already exists, do not overwrite it. Otherwise create it with a passphrase. Transfer only the public file once.

~~~powershell
ssh-keygen -t ed25519 -a 100 -f "$HOME/.ssh/id_ed25519_mini"
Get-Content "$HOME/.ssh/id_ed25519_mini.pub" | ssh USER@MAC_HOST 'umask 077; mkdir -p ~/.ssh && chmod 700 ~/.ssh && tr -d "\\r" >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys'
ssh -i "$HOME/.ssh/id_ed25519_mini" -o IdentitiesOnly=yes -o PreferredAuthentications=publickey USER@MAC_HOST
~~~

6. Back up the Windows SSH config. Add the following entry once, substituting the same values. Preserve existing entries and place this block before any broad wildcard defaults.

~~~text
Host mini
    HostName MAC_HOST
    User USER
    IdentityFile ~/.ssh/id_ed25519_mini
    IdentitiesOnly yes
    ServerAliveInterval 60
    ServerAliveCountMax 5
~~~

7. Verify `ssh mini hostname` and `ssh mini whoami` from Windows. Check `ssh trashcan hostname` if that alias exists. Confirm each result locally before closing the original session. A successful key login does not establish that password login is disabled.

## 3. Assemble the OWC Express 1M2

Use [OWC’s illustrated manual, sections 2.1–2.3](https://eshop.macsales.com/manuals/owc-express-1m2-support-manual) beside these steps. Keep the enclosure disconnected from power and data. Handle the SSD by its edges.

1. Lay the enclosure upside down. Remove the two exposed case screws if installed. Some kits bag them separately.
2. Slide the bottom tray away from the rubber foot and lift it clear. Identify the M.2 connector and the 2280 retention point. Keep the small drive screw separate from the case screws.
3. Match the notch to the connector. Insert the SSD at a shallow angle until fully seated. Lower it gently. The end cutout should line up with the 2280 mount without bending.
4. Secure with the drive screw until snug. If the board bows or the screw does not line up, stop and reseat it.
5. Leave the Samsung label intact. Check the thermal pad on the lid. Remove only clearly identified disposable protective film per the supplied instructions. If uncertain, check the insert before closing.
6. Align the pad over the SSD, slide the tray and cover together and press gently to establish contact. Refit the case screws. Fit the adhesive rubber foot over the screw recess as illustrated.
7. Connect directly with the supplied USB4 cable to a **rear Thunderbolt port**. The [M6 specifications](https://support.apple.com/en-us/128108) list slower front USB ports. Avoid hubs during testing. Keep the cooling fins exposed.

If the Mac reports an unreadable disk, choose Ignore and identify it in Disk Utility. If absent, check the cable and another rear port. Disconnect before reopening. Do not attempt a firmware update unless Samsung explicitly supports your drive, host and connection method.

### Installed configuration

The bare 2 TB Samsung 990 PRO seated label up at the 2280 post. The OWC Express 1M2 lid had a long purple pad and a smaller blue pad. Leave both pads in place. With the enclosure closed, use the supplied cable directly to a rear port. Run `system_profiler SPThunderboltDataType SPNVMeDataType` and check the enclosure link and SSD separately. Keep raw output private.

## 4. Identify, format and validate the SSD

**Erasing destroys the selected disk’s contents.** Disconnect unrelated external disks. Compare this list with section 2.

~~~sh
diskutil list external physical
~~~

1. Using the standard research account, open Disk Utility → View → Show All Devices. Find the newly added external physical device around 2 TB. The bridge may supply its name. If unsure, eject and disconnect, compare the list, reconnect and repeat. Stop if any existing data is unexpected.
2. Select that external parent device. Never select the internal Apple SSD, Macintosh HD or a device identified by a copied disk number.
3. For Mac-only use choose Erase → name **AI-LAB** → **APFS (Encrypted)** → **GUID Partition Map**. Authenticate administrative changes with the administrator account if prompted. Save the external password separately from the FileVault recovery key. Verify that the standard research account can unlock and write to the volume. For direct Windows disk access reconsider the format before erasing. Windows access through an application does not require Windows-readable storage.
4. Confirm the device and capacity again, then erase. If Scheme is missing, check that the physical device is selected. See [Apple Disk Utility](https://support.apple.com/en-asia/guide/disk-utility/dsku365552c7/mac).
5. Verify the mounted volume and inspect System Information → Thunderbolt/USB4 for the enclosure and link. Link speed and file throughput are different measurements.

~~~sh
LAB=/Volumes/AI-LAB
diskutil info "$LAB"
df -h "$LAB"
~~~

Confirm the exact mount point, external location and expected capacity before writing. Never create a missing mount point with sudo. On a fresh volume with at least 5 GB free, run this temporary test.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB
  test "$(stat -f %d .)" != "$(stat -f %d /Volumes)"
  probe=$(mktemp -d ./check.XXXXXXXX)
  cd "$probe"
  pwd
  time dd if=/dev/urandom of=sample.bin bs=1m count=1024
  shasum -a 256 sample.bin > sample.sha256
  shasum -a 256 -c sample.sha256
)
~~~

Save the printed check directory and the digest from `cat sample.sha256` separately from the SSD. Eject from Finder, reconnect, unlock and open that directory in Finder. Type cd followed by a space in Terminal, drag the directory into Terminal and press Return. Run the checksum again.

~~~sh
shasum -a 256 -c sample.sha256
~~~

Expect `sample.bin: OK`. Compare `shasum -a 256 sample.bin` with the separate digest. Leave the SSD connected, restart, sign in locally and verify the mount again. Return to the same directory and repeat both checks. After both passes, leave the directory and delete only the generated test folder. After sleep and wake, verify the mount and repeat a temporary write, read and delete test. On errors keep the original test file, change one cable or port at a time and retest before storing unique data. Random generation and caching affect this test. Use a dedicated disk benchmark with the external target explicitly selected for throughput measurements. Record tool, test size, encryption, port and three runs.

### Unlock and remote access

On reconnect the drive requested its password. The operator chose to remember it in the research account’s Keychain and kept the volume encrypted. Verify the password is stored independently. After restart, the volume unlocked automatically following local login. Access before login remains untested.

Start with Remote Login limited to the research account. Compare `ls -la /Volumes/AI-LAB` locally and from a fresh SSH session. If only SSH fails, see the lab exception below before changing permissions.

On this host the operator enabled [Allow full disk access for remote users](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/27/mac/27) in General → Sharing → Remote Login. This broadens access beyond AI-LAB. Keep the user list restricted. To reverse the exception, switch that option off, reconnect and repeat the test. Use local Terminal if SSH access fails. A narrower solution remains unverified.

## 5. Organize storage and recovery

The existing lab already has all 16 directories. For a new build, verify the external mount and compare its volume UUID with your private record before creating directories. Stop on a mismatch.

~~~sh
LAB=/Volumes/AI-LAB
diskutil info "$LAB"
~~~

After confirming the volume, run in the same shell.

~~~sh
(
  set -e
  cd "$LAB"
  test "$(stat -f %d .)" != "$(stat -f %d /Volumes)"
  mkdir -p models/{gguf,mlx,embeddings} datasets/{synthetic,public,private}
  mkdir -p documents/{inbox,originals,markdown,reviewed} indexes runs exports
)
~~~

Keep code internally and research files on AI-LAB. Store recovery passwords separately. The [December recovery test](../docs/backup-results.md) covered files on both SSDs.

### 5A. Set up a dedicated backup disk once

The lab uses an 8 TB Seagate on the USB 3 branch of the Anker hub. Keep AI-LAB attached separately. For a new build, identify the physical backup disk by capacity and model with `diskutil list external physical` and Disk Utility → View → Show All Devices. Stop if identification or permission to erase is uncertain. Formatting destroys existing data. Never format a source disk or repeat setup on an existing backup.

For the approved empty target, the lab used GUID Partition Map and encrypted APFS. In System Settings → General → Time Machine, add TM-M6 with encryption enabled. Save the password away from the Mac. Check Options for exclusions and the desired schedule. Unlock both sources, pause database writers and choose Back Up Now.

~~~sh
tmutil destinationinfo
tmutil status
tmutil isexcluded "$HOME" "$HOME/Projects/mac-mini-ai-lab" /Volumes/AI-LAB /Volumes/AI-LAB/{models,documents,datasets,indexes,runs,exports}
tmutil listbackups
~~~

Use the current mount point from destinationinfo with `diskutil info`. Confirm encryption and the Backup role with `diskutil apfs list`. Record the new volume identity privately. An idle session alone cannot establish success.

### 5B. Verify recovery from each source

1. Create distinct disposable files under home and AI-LAB/runs. Save each SHA-256 separately with `shasum -a 256`. Check inclusion for each file.
2. Run `tmutil startbackup -b -d "$id"` using the destination ID from destinationinfo. Run `tmutil listbackups -m` and select the completed snapshot containing both files. Pin its full path in BACKUP. Inspect Data/Users and AI-LAB. Verify both snapshot hashes before moving either test file.
3. Preserve each test file under an unused .original name. For each restore, set src to the exact snapshot file and dst to the original absolute path. Check the source volume identity and destination parent before running this block in macOS Terminal.

~~~sh
(
  set -e
  test -n "$src" && test -n "$dst" || exit 1
  test -f "$src"
  test -f "$dst.original"
  test ! -e "$dst"
  test ! -L "$dst"
  tmutil restore -v "$src" "$dst"
  stat -f %z "$dst"
  shasum -a 256 "$dst" "$dst.original"
  cmp "$dst" "$dst.original"
)
~~~

Require both sizes, saved hashes and byte comparisons to match. On failure preserve all evidence. After success remove only the disposable files and checksum record. Retain snapshots. Repeat monthly and after storage changes. Keep an independent copy of irreplaceable files.

## 6. Install the minimum toolchain

The lab installed Command Line Tools, Homebrew and fio early for the storage tests. Skip completed installations. The dedicated GitHub key, local clone and tool installation have been verified. The Mac has not yet pushed a commit.

Sign in with the administrator account. Use this account alone to maintain Homebrew. Run the following and finish the installer before continuing. If already installed, verify the path.

~~~sh
xcode-select --install
~~~

~~~sh
xcode-select -p
git --version
~~~

After Phase 5.1, switch to the standard account for section 7 (Phases 5.2–5.4). Return here using the administrator account after verifying the clone and ignore rules.

### Phase 5.5 · Homebrew and development tools

Get the current installation command directly from [Homebrew](https://brew.sh/). Review it and run it in Terminal. Follow its printed Next steps for your shell, then reopen Terminal. On native Apple Silicon expect /opt/homebrew.

~~~sh
brew --prefix
brew install llama.cpp uv gh
brew list --versions llama.cpp
llama-cli --version
llama-bench --help
llama-server --help
~~~

Save the version and confirm the flags below exist in this build. If tools are missing check the installer’s shell setup and brew info llama.cpp. Avoid installing multiple model managers before the baseline. Install optional tmux using the administrator account if needed. Never run sudo brew or give the standard research account write access to the Homebrew installation. See [Homebrew permissions](https://docs.brew.sh/FAQ).

Sign out and return to the standard research account. Run the following in Terminal. If the tools are missing in new windows, add the export line once to ~/.zprofile under the standard research account.

~~~sh
export PATH="/opt/homebrew/bin:$PATH"
command -v llama-cli llama-server llama-bench uv gh
llama-cli --version
~~~

Run the remaining research commands using the standard research account. If a binary fails, check its path and have the administrator repair the installation.

## 7. Clone and sync the existing GitHub repository

Complete Phase 5.1 in section 6 first. Run these steps as the standard research user on the Mac mini. The clone belongs on the internal SSD at `~/Projects/mac-mini-ai-lab`. Keep model files, datasets, documents and raw runs on `/Volumes/AI-LAB`.

### Phase 5.2 · GitHub identity

Check `whoami` and `git --version`. Use a dedicated, passphrase-protected GitHub key. Keep Windows administration keys separate. If either key file already exists, stop and inspect it before continuing.

~~~sh
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_github_lab -C "lab-github"
~~~

Register only the .pub file in GitHub Settings → SSH and GPG keys. Add this entry once to ~/.ssh/config, preserving existing entries.

~~~text
Host github-lab
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github_lab
    IdentitiesOnly yes
~~~

Test with `ssh -T github-lab`. Compare any first-use fingerprint with [GitHub’s published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints). Continue only when GitHub identifies the intended account.

### Phase 5.3 · Clone and verify

If the destination exists, inspect its contents and remote first. Preserve any local work. For a fresh clone run the following.

~~~sh
(
  set -e
  mkdir -p "$HOME/Projects"
  cd "$HOME/Projects"
  test ! -e mac-mini-ai-lab
  git clone git@github-lab:lyakov/mac-mini-ai-lab.git
  cd mac-mini-ai-lab
  git remote -v
  git status -sb
  git log -1 --oneline
)
~~~

Expect a clean main tracking origin/main and the latest published commit. Check the repository-local author name and email before committing. Choose a public-safe address.

### Phase 5.4 · Safeguards and session workflow

Inside the clone set repository-local identity with your chosen public name and GitHub-provided noreply address. Verify both with Git before publishing. Keep the output private.

~~~sh
git config --local user.name "YOUR PUBLIC NAME"
git config --local user.email "YOUR GITHUB NOREPLY ADDRESS"
git config --local user.useConfigOnly true
git config --local pull.ff only
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
~~~

Replace the two placeholders before running the commands. A successful fetch tests read access. Verify push access separately at an approved checkpoint.

From the clone, inspect .gitignore and run `git check-ignore -v .env sample.key sample.gguf runs/test.txt`. Expect all four examples to match. Keep recovery material and private data outside the clone. Return to section 6 for Phase 5.5.

At each session start, enter the clone and run `git status -sb`. If work is pending, preserve it and inspect the branch first. With a clean tree, run `git switch main` followed by `git pull --ff-only`. Stop on divergence. Create one topic branch per issue.

Review `git status` and `git diff`. Stage only named files with `git add -- <path>` after substituting the reviewed path. Inspect `git diff --cached`, run the checks and commit locally. At approved checkpoints run `git push -u origin HEAD` from the topic branch and verify the published commit. Keep commits and pushes manual.

Create milestones for hardware, inference, comparison, document workflow and recovery. For each issue record objective, inputs, exact procedure, expected result, measured result, evidence and remaining risks. Keep decisions in numbered records with date, alternatives and reason. Do not edit TrashCan AI to track this build.

### 7A. AI-assisted development and independent review

The project owner controls scope, hardware changes, acceptance and publication. The three AI roles can work in sequence. The suggested tools below are interchangeable. Use a fresh reviewer session with access to the exact change and its base revision.

| Role | Suggested assignment | Output |
|---|---|---|
| Architect | Codex | Issue with expected behavior, constraints, acceptance tests and rollback |
| Developer | Claude Code | Focused change on a task branch, tests, updated documentation and evidence |
| Independent reviewer | Separate Codex session or another available assistant | Independent test results, findings by severity and a recommendation tied to a commit |

**First trial issue:** Verify that a missing AI-LAB volume stops a benchmark before any write. Use a simulated missing path and a temporary test directory. Do not disconnect a busy drive. The reviewer should also test a path that exists on the internal disk. A directory name alone cannot prove that the external volume is mounted.

#### Repository instructions

Use the following as the starting text for AGENTS.md at the repository root.

~~~markdown
# Mac Mini AI Lab working agreement

- Read the task, relevant guide sections and latest handoff. Confirm the branch and working tree before editing. Preserve unrelated changes.
- Work on one issue per branch. Keep the TrashCan AI repository unchanged.
- Use native macOS and standard-user permissions for routine work. Keep services on loopback. Never change disk formatting, encryption or account permissions as part of automated tests.
- Use synthetic fixtures. Keep secrets, raw chat logs, private documents and machine identifiers out of commits, prompts, public issues and handoffs.
- Record each check as passed, failed or untested. Include the command, environment and observed outcome. Syntax checks alone cannot verify M6 behavior.
- The implementation author cannot sign off on the same change. The reviewer reports findings without editing the submitted branch. Return defects to the developer, then review the revised commit.
- Leave merge, publication and physical hardware decisions to the project owner unless explicitly delegated.
~~~

#### Review and handoff

1. The architect writes acceptance cases before implementation. Include one failure case and identify tests requiring the Mac.
2. The developer records the base and proposed commit IDs, changed files, commands run and known gaps. Keep unpublished changes local until authorized.
3. The reviewer compares the commits, checks the tests against the original issue and independently reruns safe checks in a clean checkout when available. Include an additional edge case. If access is limited, state exactly what was inspected. Never report a test as passed solely from another agent’s summary.
4. The project owner runs outstanding hardware checks. The reviewer records unresolved risks and recommends acceptance, revision or further testing. Recheck after changes and record the final decision.
5. Save a sanitized handoff in docs/handoffs/ using a date and issue number. Keep private evidence outside Git. Start the next session by comparing the recorded revision with the current working tree.

~~~markdown
# Handoff for issue <number>
- Objective and acceptance criteria
- Current role and next role
- Branch, base commit, reviewed commit and uncommitted changes
- Decisions and reasons
- Files changed and safe reproduction steps
- Checks run, environment and observed results
- Independent findings and outstanding M6 checks
- Risks and rollback procedure
- Owner decision and publication status
- Next action
~~~

## 8. Run the first local model

Start with Qwen3.5-4B to overlap with the TrashCan fast tier. For a matched comparison use the exact original GGUF and SHA-256 if available. Otherwise choose a single text model Q4_K_M GGUF from [Unsloth’s model files](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main). Avoid projector files and split sets for this test. Record repository, revision, original name, license and published hash. Save the file under AI-LAB/models/gguf and preserve the source filename.

~~~sh
LAB=/Volumes/AI-LAB
MODEL="$LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf"
ls -lh "$MODEL"
shasum -a 256 "$MODEL"
~~~

Compare with the published hash or the source machine. Stop on mismatch. Close other AI apps. Open Activity Monitor → Memory and note pressure and swap. Use the following 4K configuration for the initial installation test. It verifies basic inference. Section 8A describes the provisional 32K research configuration.

In Terminal run the server in the foreground.

~~~sh
llama-server -m "$MODEL" -c 4096 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

Look for Metal initialization and actual layer offload in the log. Open http://127.0.0.1:8080 on the Mac. If occupied, use 8181 in both places. Keep the service local. To verify readiness from another Terminal window run curl -fsS http://127.0.0.1:8080/health.

Use this synthetic test in a new chat.

> [01] Maya proposed a Friday rollout. [02] Leon said approval was still pending. [03] Maya agreed to send the test results by Thursday. Return a decision, an action with owner and due date, and an open question. Cite line numbers. Do not infer missing facts.

**Pass:** Friday remains a proposal, approval is pending, Maya owns the Thursday action and each claim points to supporting lines. Save the response, elapsed time and model settings. For a separate offline test, work at the physical console before disconnecting networking. Restore networking afterward. Stop with Control-C in the server window before benchmarking.

If loading fails, check the mount, hash, available memory and support for the model architecture. If memory pressure persists, stop other runtimes and reduce context before changing models. Never disable macOS memory protections to force a model to fit.

### 8A. Start the 32K document research profile

The 4K installation test confirms that the inference engine can load
the model and answer a request. The provisional document research
profile uses a 32,768-token context. Changing profiles requires
restarting the server.

**1. Stop the existing foreground server.**

Press Ctrl-C in the terminal running the installation test.
Check for a remaining process and a listener on port 8080.

~~~sh
pgrep -fl llama-server
lsof -nP -iTCP:8080 -sTCP:LISTEN
~~~

Neither command should display a matching server or listener.
A nonzero exit status is expected when there are no matches.
Investigate any remaining process before proceeding. Do not
terminate an unrelated process.

**2. Verify the model.**

Set MODEL to the full path of the research model. Adjust the
example path if the model is stored elsewhere.

~~~sh
MODEL="/Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf"
test -r "$MODEL" && shasum -a 256 "$MODEL"
~~~

Confirm that the file is readable and that its SHA-256 matches
the approved model checksum before starting the server.

**3. Start the 32K research configuration.**

Run this command in the foreground.

~~~sh
llama-server -m "$MODEL" -c 32768 -ngl 99 -t 2 -np 1 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

The research configuration uses two CPU threads, one parallel
slot, GPU offload and a loopback-only listener. The GPU layer
request of 99 allows all available model layers to be offloaded.

Inspect the startup log. The reference experiment reported
33 of 33 layers offloaded, Flash Attention enabled, a context
of 32,768 tokens and one parallel slot. Flash Attention was
reported by the engine without an explicit command-line override.

Different engine builds or models may produce different results.
Investigate configuration differences before comparing measurements.

**4. Verify readiness.**

Open another terminal and check the local health endpoint.

~~~sh
curl -fsS http://127.0.0.1:8080/health
~~~

Confirm a successful response before submitting a workload.

**5. Stop and verify shutdown.**

Press Ctrl-C in the server terminal when testing is complete.
Repeat the process and port checks from step 1. Confirm that
the server has exited and released port 8080.

The 32K profile is provisional. Its performance was measured
with synthetic inputs. Application accuracy requires separate
evaluation.

### Observed on 23 December 2026

The verified Qwen3.5-4B Q4_K_M model loaded with 33/33 layers on Metal and Flash Attention enabled. The health endpoint returned OK. Three synthetic API requests exposed different failure modes.

| Test | Generation speed | Outcome |
|---|---:|---|
| General, thinking off | 47.96 tok/s | Invented a move from Friday to Thursday |
| General, thinking on | 48.27 tok/s | Reached 2,048 tokens with no final answer |
| Structured, thinking off | 48.71 tok/s | Corrected the decision and action but omitted citations |

Check the finish reason, final answer, facts and citations separately. Flag empty or truncated responses. When only extracting explicit facts, separate unresolved issues from questions that were actually asked. These requests do not establish a hardware speedup.

## 9. Capture the first benchmark

Step 6.11 passed. See docs/benchmark-results.md for all results. The five-repeat baseline averaged 1,380.78 input and 49.70 generated tokens/s. Stop the lab server with Control-C in its terminal. Confirm it stopped with `pgrep -x llama-server`, inspect `llama-bench --help` and record memory and swap before starting. Check [llama-bench options](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench). Run one warm-up, then five repetitions. The unique directory prevents overwriting prior results.

~~~sh
(
  set -e
  MODEL=/Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf
  test -f "$MODEL"
  test "$(stat -f %d "$MODEL")" != "$(stat -f %d /Volumes)"
  test "$(stat -f %d "$MODEL")" = "$(stat -f %d /Volumes/AI-LAB/runs)"
  echo "00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4  $MODEL" | shasum -a 256 -c -
  RUN=$(mktemp -d /Volumes/AI-LAB/runs/bench.XXXXXXXX)
  echo "$RUN"
  date -u > "$RUN/system.txt"
  sw_vers >> "$RUN/system.txt"
  llama-cli --version >> "$RUN/system.txt" 2>&1
  shasum -a 256 "$MODEL" > "$RUN/model.sha256"
  bench() {
    llama-bench -m "$MODEL" -ngl 99 -t 2 -fa auto --offline "$@"
  }
  measure() {
    label=$1
    shift
    mkdir "$RUN/$label"
    bench "$@" -o json > "$RUN/$label/results.json" 2> "$RUN/$label/engine.log"
  }
  sysctl vm.swapusage
  bench -p 512 -n 128 -r 1
  measure baseline -p 512 -n 128 -r 5
  measure input -p 512,2048,4096,8192,16384,32768 -n 0 -r 3
  measure pilot -p 0 -n 128 -d 0,8192 -r 1
  bench -p 0 -n 128 -d 0 -r 1
  measure generation -p 0 -n 128 -d 0,2048,4096,8192,16384,32768 -r 5
  sysctl vm.swapusage
  cd "$RUN"
  python3 - <<'PYTHON'
import hashlib, json, re
from pathlib import Path
for name, count, reps in [('baseline',2,5), ('input',6,3), ('pilot',2,1), ('generation',6,5)]:
    raw = (Path(name)/'results.json').read_bytes()
    rows = json.loads(raw)
    if not isinstance(rows, list) or len(rows) != count:
        raise ValueError(name)
    for row in rows:
        rates = row['samples_ts']
        if len(rates) != reps or not all(v > 0 for v in rates) or not row['avg_ts'] > 0:
            raise ValueError(name)
        if row['build_commit'] != '7b923e60a':
            raise ValueError('Different build. Record separately.')
        print(name, row['n_prompt'], row['n_gen'], row['n_depth'], row['avg_ts'])
    print(name, hashlib.sha256(raw).hexdigest())
    for line in (Path(name)/'engine.log').read_text().splitlines():
        if re.search('error|warning|failed|fatal', line, re.I):
            print('Review', name, line)
PYTHON

)
~~~

Read pp512 as prompt processing and tg128 as generation. Record tokens/second and variation separately. Inspect the log for backend and failures. These synthetic speeds do not measure time to first token or answer accuracy. For interactive testing separately record wall time to first visible answer and final answer, including reasoning delays. Keep raw logs private.

### Step 6.13 · Two-Mac reference

[Results and chart](../docs/cross-platform.md) · Five repetitions per workload, using the same GGUF, two CPU threads, 99 requested GPU layers and batches of 2048/512. Both workloads passed validation on all four configurations.

| System | Split / Flash Attention | pp512 tok/s | tg128 tok/s |
|---|---|---:|---:|
| Mac Pro Vulkan b13120 | Layer / off | 273.32 | 27.60 |
| Mac Pro Vulkan b13120 | Layer / on | 267.25 | 26.10 |
| Mac Pro Vulkan b13120 | Tensor / on | 448.23 | 29.06 |
| M6 Metal b13368 | Layer / auto | 1,366.30 | 49.28 |

Use the M6 for prompt-heavy trials. Keep tensor splitting with Flash Attention for the dual-GPU 4B reference. Builds differ.

### 9C. Audit structured meeting records

Run `python3 scripts/check_pm.py` from the repository root. Compare the three rows with [the recorded results](../docs/pm-evaluation-results.md). The script checks saved synthetic examples offline. It cannot judge meaning.

On the five holdout cases, PM-01G captured all 30 field meanings. Four records met every citation rule. In H-03 the task had no named owner. The answer correctly left ownership unknown but cited the task as proof. Review missing owners and dates against the full source. Keep assignments out of project systems until a person confirms them.

### 9D. Check multiple assignments

The [advanced evaluation](../docs/releases/v0.8.0.md) found two missing owners in 18 holdout assignments. Check named teams and trace each revised deadline back to its original assignment. For disagreements, preserve both reports. For reversals, cite the original and final decisions. Review the whole record before using any field.

### 9E. Compare context size and response time

The installation test in Section 8 starts a 4K server. For the 32K research measurements, stop that server and follow Section 8A. Verify the configured context and the available parallel slot before benchmarking. A 4K server cannot accept the 28,672-token reference input.

For Qwen3.5-4B Q4_K_M on the 32 GiB M6, start with 32K for document trials.
With 28,672 input tokens, median engine time was 31.79 seconds for 128 output
tokens and 84.61 seconds for 2,048. Each median covers three fresh server runs.
The 256K trial took 796.48 seconds for 229,376 input tokens and 128 output
tokens. Both input length and context changed across the scaling trials.

Record model build, input and output counts, cache reuse, peak server RSS,
system swap and engine time. Keep startup time and document preparation
separate. Compare equivalent workloads before drawing conclusions.

See [memory measurements](../docs/memory-results.md) and
[output timing](../docs/output-scaling.md). From the repository root,
run `python3 scripts/build_memory_charts.py --check` to verify the charts
against the published CSV files. This check runs no inference.

#### Verify the published research datasets

From the repository root, run the dataset validator.

~~~sh
python3 scripts/validate_memory_data.py --check
~~~

The validator checks the four public CSV datasets, their
measurement relationships, operating profiles, timing estimates
and selected values in the documentation. It also checks chart
reproducibility without starting an inference server.

Consult the [research data dictionary](../docs/measurements/README.md)
for field definitions and calculation methods. Review the
[validation record](../docs/releases/v0.9.0-validation.md)
for the documented test results and limitations.

## 10. Compare with TrashCan AI

[Step 6.13](../docs/cross-platform.md) completed the synthetic 4B comparison on 26 December. The 9B, long-context and interactive comparisons remain separate work.

The supplied 20 December project summary reports the following historical results. The original quantization, prompts and test parameters must be recovered before claiming a matched comparison.

| Mac Pro 2013 tier | Reading tok/s | Writing tok/s |
|---|---:|---:|
| Qwen3.5-4B fast | 450 | 28.1 |
| Qwen3.5-9B code | 253 | 24.2 |
| Qwen3.6-35B-A3B quality | 86 | 14.8 |

Check [TrashCan AI](https://github.com/lyakov/trashcan-ai) docs/benchmarks.md and docs/compare before testing. Record the legacy b13120 build and the Mac build separately. Match GGUF hash, prompt, template, context, generation cap, reasoning mode, sampling and repetitions. Document platform-specific offload. Run identical new tests on both machines if old settings are incomplete. Report unmatched trials separately.

1. For future task comparisons, match the 4B prompts first, then the 9B coding task.
2. For the historical 5,360-token workload increase context to at least 8,192 on both systems, verify actual token counts and leave output room. Check for truncation.
3. Try larger models only after measuring memory headroom. Weights, cache, runtime, OS and other applications share memory. Stop if pressure stays yellow or red or swap grows through repeated runs.
4. Compare cold startup separately from warm responses. For power comparisons use the same wall meter and workload on both machines. Do not compare an internal sensor directly with wall power.
5. Add MLX as a separate experiment. Different formats or quantizations make this a comparison of complete configurations. Install a second frontend only for a specific workflow question.

### 10A. Second engine, MLX-LM

After saving section 9 results, stop llama-server. Using the standard research account, create an isolated environment on the internal SSD. Keep downloaded weights on the unlocked external volume. If the environment already exists, reuse it and record changes before upgrading.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB/models/mlx
  export HF_HOME="$PWD/hf-cache"
  ENV="$HOME/.venvs/mini-mlx"
  mkdir -p "$HOME/.venvs"
  if [ ! -d "$ENV" ]; then uv venv --python 3.12 "$ENV"; fi
  source "$ENV/bin/activate"
  uv pip install mlx-lm
  uv pip freeze
  mlx_lm.generate --help
)
~~~

Save the package list with the run. Check [MLX-LM](https://github.com/ml-explore/mlx-lm) and the model card for architecture support. Choose an MLX conversion of the same Qwen3.5-4B instruction model and record its source revision, quantization and tokenizer. Place the complete model directory, including tokenizer and configuration, at /Volumes/AI-LAB/models/mlx/baseline. The GGUF from section 8 is a separate artifact.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB/models/mlx
  export HF_HOME="$PWD/hf-cache"
  source "$HOME/.venvs/mini-mlx/bin/activate"
  test -f baseline/config.json
  mlx_lm.generate --model "$PWD/baseline" --max-tokens 256 --prompt "Maya proposed Friday. Leon says approval is pending. Is the rollout approved? Cite the evidence."
)
~~~

Expect a pending decision. If unsupported, record the error and retain the working llama.cpp baseline. To compare, repeat this exact prompt and the section 8 attribution test in both engines, with matched output caps and reasoning settings. Record one warm-up and five measured trials per engine. Compare median end-to-end time, accuracy, peak memory and swap change. Keep synthetic llama-bench results separate. If quantization or templates differ, report the difference alongside the results. No default engine change until the comparison is complete.

### 10B. Select models by workload

Start with one loaded generation model at a time on the 32 GB Mac. A tier describes a job. One model can cover several jobs. Start with the section 8 baseline for Fast and General, then add candidates only where tests show a gap. No model has passed these tests on this Mac yet.

| Tier | Trial using synthetic inputs | Evidence for selection |
|---|---|---|
| Fast | Clean ten emails with repeated signatures and quoted replies | Preserve every unique action and date. Compare time per message. |
| General | Produce notes from the ten meetings in section 11 | Compare missed actions, wrong owners and editing time. |
| Code | Write a Markdown exporter for sample messages | Review before running in a disposable folder. Test duplicates, missing subjects and Unicode. Verify originals stay unchanged. |
| Quality | Reconcile conflicting dates in a transcript and a later email | Cite the latest confirmed decision and flag unresolved conflicts. Reject invented approvals. |
| Vision | Extract a table from a scan with one obscured cell | Count exact cell matches and check that the unreadable value stays unknown. Verify image support in the chosen runtime. |
| Embeddings | Run the retrieval experiment in section 12 | Score top-five retrieval on answerable questions. Score abstention separately for the full pipeline. |

Before downloading, check the model card, license, exact runtime support and published benchmarks for the intended task. Record each candidate in docs/model-catalog.md with its tier, revision, format, hash, runtime, tested context, peak memory, elapsed time, errors and decision. Keep weights outside Git.

Choose the fastest candidate that meets the task’s accuracy requirements without sustained memory pressure. If a specialist adds no repeatable benefit over the current model, keep the existing model for both roles. For retrieval, repeat the memory test with the embedding and answering components running together before enabling concurrent use.

### 10C. Evaluate larger models on the 32 GB M6

**Planned and untested.** Complete 6.14–6.15, 10A and 10B first. Keep llama.cpp as the reference. Evaluate [Magnitude](../docs/magnitude.md) first and [Strata](../docs/strata.md) second. Run one engine at a time on synthetic inputs. Do not change the Mac Pro setup.

Use the [evaluation plan](../docs/engine-evaluation.md) to separate identical-file tests from comparisons of different packages. Check [PM accuracy](../docs/pm-evaluation.md) before ranking speed. Report failed or unsupported cases in the [comparison record](../docs/engine-comparison.md).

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
