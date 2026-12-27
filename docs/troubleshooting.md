# First-session troubleshooting

| Observation | Action and outcome |
|---|---|
| Update Later could not bypass Update Required | Completed the update on power and Ethernet. After reboot repeated country selection. Desktop checks confirmed the installed build |
| Wired USB-A keyboard and mouse needed USB-C connectivity | Used a hub. The display and both inputs worked. Windows retained SSH access to the other machine |
| SSH host public file initially missing | After enabling Remote Login, initiated ssh localhost at the Mac console and canceled at the trust prompt. The files appeared. Compared the public fingerprint locally before accepting the Windows connection |
| Several Ethernet adapters appeared | Checked the default route and active link separately. The built-in adapter supported 10 Gb/s and negotiated 1 Gb/s |

If the host identity differs, stop and verify the target locally. Preserve existing known hosts and keys. After a cold start, unlock FileVault locally before troubleshooting SSH.

## SSH cannot list the encrypted SSD · 22 December 2026

1. **Failed over SSH.** The standard account received `Operation not permitted` from both `ls -la /Volumes/AI-LAB` and `mkdir /Volumes/AI-LAB/ssh-test`. The volume was mounted, unlocked and writable.
2. **Passed locally.** After the Terminal privacy prompt, the same account created a directory. Granting AI-LAB access to `sshd-keygen-wrapper` in Files & Folders did not resolve the SSH listing error. The administrator’s TCC log stream showed no matching events during the attempt. Process attribution remains unknown.
3. **Passed after the change.** With Remote Login restricted to the research account, enabling remote Full Disk Access and reconnecting allowed listing, directory creation and a temporary file write, content check and deletion without sudo. The earlier folder grant may still be present.
4. **Review pending.** Follow [section 4](04-disk.md) for rollback. The result establishes a working configuration. It does not establish the minimum permission required. Avoid reformatting or recursive permission changes for this symptom.

## iperf3 control socket closes before parameter exchange

Loopback worked while both local and remote connections to the Ethernet address failed. The Homebrew symlink appeared permitted. The firewall registry and logs showed the actual executable was blocked. Check the resolved path as the administrator.

~~~sh
APP=$(realpath /opt/homebrew/bin/iperf3)
FW=/usr/libexec/ApplicationFirewall/socketfilterfw
sudo "$FW" --getappblocked "$APP"
sudo "$FW" --listapps | grep -i -A 1 iperf
~~~

Record the original rule. In this test the administrator temporarily ran `sudo "$FW" --unblockapp "$APP"` for the blocked executable. The standard user started `iperf3 -s -4 -B <Mac-LAN-IP> -p 5201` on the trusted LAN. All four tests succeeded. After Ctrl+C the administrator restored the original block with `sudo "$FW" --blockapp "$APP"`. The resolved path showed blocked, `sudo "$FW" --getglobalstate` showed enabled and `sudo lsof -nP -iTCP:5201 -sTCP:LISTEN` showed no listener.

## Model transfer completed but the report failed

PowerShell treated two throughput labels differing only by capitalization as duplicate keys. Use `MegabytesPerSecond` and `MegabitsPerSecond`. Capture `$LASTEXITCODE` immediately after SCP. Check the staged file before repeating a transfer.

A Windows PowerShell prompt also received macOS shell commands. The printed success messages were invalid. Connect with `ssh mini` and verify `uname -s` returns Darwin before checking the file size and SHA-256 on the Mac. Rename the temporary file only after both match and the destination is absent.

## Model loaded but GPU placement was unclear

Device discovery alone did not prove offloading. Restarting the loopback server with `-lv 4` showed all layers on Metal. Restricting browser origins with `--cors-origins localhost` cleared the original warning. This setting does not provide API authentication. Keep the listener on loopback.

## Time Machine path missing

Use `tmutil destinationinfo` for the current mount. The lab saw a space and a numeric suffix after setup. Quote the path. Do not rename it or recreate the volume. If the latest snapshot path is absent, run `tmutil latestbackup -m` to mount it and inspect the returned directory. For older restores use `tmutil listbackups -m` and verify the timestamp. If transfers are slow, inspect `ioreg -p IOUSB -w0` for the storage device itself. Eject safely before changing adapters.

## PM-01 audit

- If exact text fails, review meaning and evidence separately. H-05 preserved the question in indirect speech.
- If coverage passes, check extra citations too. In H-03 line 43 gives a deadline but says nothing about ownership.
- If archive verification fails, preserve the originals and inspect the named file. Check the volume and the selected checkpoint. Do not regenerate a manifest to clear an error or rerun the holdout.
