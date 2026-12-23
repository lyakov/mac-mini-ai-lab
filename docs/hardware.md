# Hardware baseline · 23 December 2026

| Item | Observed configuration |
|---|---|
| Mac mini | About This Mac showed Apple M6 and 32 GB unified memory |
| Startup SSD | 512 GB ordered. Disk utility reported 500.3 GB physical and 494.3 GB in the main APFS container, GUID partition map |
| Ethernet | Built-in adapter supports 10 Gb/s. Active link 1 Gb/s, full duplex with flow control. Default route used built-in Ethernet |
| Display and input | Dell P2217H and wired USB keyboard and mouse through a USB-C hub worked at setup |
| OS | macOS 27.3.1, build 26C91, reported by sw_vers after the mandatory update |
| Security | FileVault on. Both accounts listed. Standard account unlocked the Mac after restart |
| External storage | Samsung 990 PRO 2 TB, M.2 2280, firmware 8B2QJXD7. NVMe x4 at 16 GT/s, TRIM supported, SMART verified |
| Enclosure | OWC Express 1M2 (OWCUS4EXP1M2), firmware 12.34, USB4 at 40 Gb/s |
| AI-LAB | GUID, encrypted APFS, ownership disabled, about 1.8 TiB available after cleanup |
| Backup | Dedicated disk pending. No restore test yet |

The link rate is a negotiated setting. Network throughput remains unmeasured.

## M6 baseline

The standard account ran `sysctl -a | grep '^hw.perflevel'` and `system_profiler SPHardwareDataType SPDisplaysDataType`. The CPU has 12 cores (2 Super, 4 Performance, 6 Efficiency). The GPU has 12 cores and reports Metal 4 support.

Before tool installation, the final two idle samples from `top` showed 99.63% and 99.59% CPU idle. Physical memory showed 14 GB used and 17 GB unused. `vm_stat` and `sysctl vm.swapusage` showed zero compressed pages and zero swap used.

## Sequential SSD results

Throughput in decimal MB/s. Each row contains three separate 8 GiB transfers.

| Device and operation | Trial 1 | Trial 2 | Trial 3 | Median |
|---|---:|---:|---:|---:|
| Internal read | 6,823 | 6,823 | 6,817 | 6,823 |
| Internal write | 6,207 | 6,894 | 6,834 | 6,834 |
| External read | 3,855 | 3,854 | 3,854 | 3,854 |
| External write | 3,666 | 3,691 | 3,691 | 3,691 |

All 12 trials completed without reported I/O errors or short transfers. The external SSD delivered 56.5% of internal read throughput and 54.0% of internal write throughput. Trials lasted 1.246–2.343 seconds. Sustained performance, random I/O, cache effects and model loading remain untested.

### Method

The standard user ran native arm64 fio 3.43 over SSH. Each drive used a fresh temporary directory under the home directory or AI-LAB/runs. After confirming the mount and device identity, the operator ran each command three times in that directory, writes first. The first internal write was a separate run. Looped trials had 15-second pauses. Direct I/O was requested.

~~~sh
fio --name=seq-write --filename=benchmark.bin --size=8G --rw=write --bs=1M --ioengine=posixaio --iodepth=16 --numjobs=1 --direct=1 --end_fsync=1 --group_reporting --eta=never
fio --name=seq-read --filename=benchmark.bin --size=8G --rw=read --readonly --allow_file_create=0 --bs=1M --ioengine=posixaio --iodepth=16 --numjobs=1 --direct=1 --group_reporting --eta=never
~~~

The write command overwrites its target. Use only a new disposable directory. Both test files and temporary directories were removed. Final available space was 388 GiB internally and 1.8 TiB externally.
