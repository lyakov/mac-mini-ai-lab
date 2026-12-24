# Verified Backup and Recovery

On 24 December 2026, Time Machine restored one 10 MiB file from each SSD. Both matched the saved SHA-256 and the preserved original byte for byte. This verifies file recovery for the tested paths. Full-machine recovery, unattended scheduling and off-site recovery remain untested.

## Drive qualification

The 8 TB Seagate Backup Plus Hub (ST8000DM004) passed the Windows SeaTools short test on 23 December and the Long Generic test from 07:16:27 to 02:46:40 the following day (19 h 30 min 13 s, Eastern). CrystalDiskInfo reported Good, 19,460 power-on hours and zero reallocated, pending and uncorrectable sectors, command timeouts and CRC errors. The historical airflow temperature warning remains relevant. Monitoring showed a peak of 47 °C and zero reported read and uncorrectable errors. The final idle reading was 38 °C. macOS reported USB SMART unavailable. Monitor ventilation and keep another independent copy.

## USB connection and encrypted APFS

![Measured throughput in MB/s for four separate workloads](backup-speed.svg)

| Test | Size | MB/s | Observation |
|---|---:|---:|---|
| USB 2 random-data write | 8 GiB | 26.17 | 328 s. Immediate verification may have used cache |
| USB 3 cold read | 8 GiB | 190.89 | SHA-256 matched after reconnection, 45 s |
| USB 3 sequential write, queue depth 16 | 8 GiB | 51.9 | 323.28 ms mean latency, 165.665 s timed |
| USB 3 sequential write, queue depth 1 | 2 GiB | 126 | 8.30 ms mean latency, 17 s timed |

The storage device appeared under USB 2 with the Samsung adapter and USB 3 through the Anker hub with the original cable. Keep the latter connection. Both fio 3.43 runs used posixaio and 1 MiB blocks with zero errors. The first included file preparation outside the timed interval. The second reused part of the file. Size and file state also changed, so the difference cannot be attributed solely to queue depth. Test data was removed before setup.

## Time Machine evidence on the Mac mini M6

- TM-M6 became a case-sensitive, encrypted APFS Backup volume with a new UUID. The observed mount was `/Volumes/TM-M6 1`. Discover it each session.
- All nine inclusion checks passed for home, the repository, AI-LAB and its six working directories. The 09:14:58 snapshot showed Data and AI-LAB. The repository including .git was visible. The Qwen GGUF and all four [benchmark JSON files](benchmark-results.md) matched their recorded hashes. The backup volume consumed 18.5 GB after the first run.
- History also showed 09:27:26 and 09:37:09. The manual incremental run copied 30,265,344 bytes in 16 seconds. Both synthetic files matched their original checksums inside the 09:37:09 snapshot.
- After preserving the originals under different names, both restores completed within the same clock second. Each returned 10,485,760 bytes. SHA-256 and cmp passed for the home and AI-LAB/runs files. Cleanup removed the test fixtures and checksum record. Three snapshots remained.

Follow the [setup and recovery procedure](05-storage.md) for repeat checks. Verify the next scheduled run separately.
