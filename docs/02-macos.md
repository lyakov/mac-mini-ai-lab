## 2. Boot the Mac by itself

1. Leave the enclosure disconnected. Set the Mac on a hard surface with clear airflow. Connect display, keyboard, mouse, optional Ethernet and power. Select the right display input and press the Mac power button.
2. In Setup Assistant choose language, region, keyboard and network. For a clean research baseline skip migration. Create labadmin as the local administrator. Skip Apple Account sign-in. In System Settings → Users & Groups → Add User create alex as Standard with a separate password. Use alex for research.
3. Open Apple menu → About This Mac. Check chip and memory. In System Settings → General → Storage confirm the internal capacity class. Available space will be smaller.
4. Open General → Software Update. Apply stable updates, restart and record the resulting version. Avoid beta releases during a benchmark series.
5. Review Privacy & Security → FileVault. Enable it and secure the recovery method separately. In Network → Firewall enable the firewall. In General → Sharing leave Remote Login, Screen Sharing and File Sharing off unless you need them.
6. In FileVault, use Enable Users if shown to allow alex to unlock the startup disk. Keep the personal recovery key offline. Restart and test that alex can unlock and log in locally before relying on remote access. See [Apple FileVault help](https://support.apple.com/en-bh/guide/mac-help/mh11785/mac).
7. As alex, open Terminal with Spotlight. Run these read-only checks.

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
