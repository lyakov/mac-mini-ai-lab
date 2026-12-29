## Overview

Phase 6 progress • 28 December 2026

The Mac mini M6 passed initial startup, account and remote access checks. It has 32 GiB of unified memory, a nominal 512 GB SSD and a 10 Gb Ethernet port operating at 1 Gb/s. The Samsung 990 PRO 2 TB in the OWC Express 1M2 passed storage validation. Median sequential reads reached 6,823 MB/s internally and 3,854 MB/s externally. Wired TCP throughput reached 932–943 Mbps. Windows recorded 7,482 receive discards during the test window. The temporary firewall exception was removed. Phase 5 is complete. Step 6.13 matched the short 4B throughput tests. Step 6.14.10 records a conditional pass on five synthetic holdouts. Steps 6.14.11 and 6.14.12 recorded 18 strict passes across 33 advanced cases. Step 6.15 measured context capacity, sustained performance, recovery and output timing across 89 synthetic requests. See the [operating profiles](../docs/operating-profiles.md). Section 5B passed for both SSDs on 24 December 2026. Three API trials are recorded in section 8. Section 9 covers the completed M6 benchmark.

**Operating plan:** Native macOS, powered on for research sessions. Work directly on the Mac or through an SSH tunnel from Windows. Establish the llama.cpp baseline before installing MLX-LM. Keep real usernames and host details out of public logs. Account names here are examples.
