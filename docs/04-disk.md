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
