# First-session troubleshooting

| Observation | Action and outcome |
|---|---|
| Update Later could not bypass Update Required | Completed the update on power and Ethernet. After reboot repeated country selection. Desktop checks confirmed the installed build |
| Wired USB-A keyboard and mouse needed USB-C connectivity | Used a hub. The display and both inputs worked. Windows retained SSH access to the other machine |
| SSH host public file initially missing | After enabling Remote Login, initiated ssh localhost at the Mac console and canceled at the trust prompt. The files appeared. Compared the public fingerprint locally before accepting the Windows connection |
| Several Ethernet adapters appeared | Checked the default route and active link separately. The built-in adapter supported 10 Gb/s and negotiated 1 Gb/s |

If the host identity differs, stop and verify the target locally. Preserve existing known hosts and keys. After a cold start, unlock FileVault locally before troubleshooting SSH.
