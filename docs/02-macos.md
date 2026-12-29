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
