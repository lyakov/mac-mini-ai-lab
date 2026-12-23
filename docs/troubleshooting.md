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
