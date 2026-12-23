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

Keep code on the internal drive. Keep model weights, raw documents, indexes and run logs on AI-LAB. Keep recovery secrets elsewhere. No dedicated backup disk is available at setup. Use the following two stages.

### 5A. Initial build without a backup disk

Proceed with assembly, installation, synthetic prompts and repeatable benchmarks. Keep personal documents, email archives and unique source files off the lab for now. A failure could still cost new measurements and unpublished work. At session end, record model revisions, hashes, commands and configuration. Once the public repository exists, push only reviewed public code, documentation and sanitized results. Never use it for private recovery copies. A second folder on AI-LAB shares the same failure risk.

### 5B. Purchase and validate a dedicated Time Machine drive

Plan the purchase before moving to irreplaceable data. Estimate the protected data size and expected growth after the first model trials. [Apple’s sizing advice](https://support.apple.com/en-us/104984) recommends at least twice the Mac’s capacity. For this lab, apply that rule of thumb to both sources if protecting everything. The combined nominal capacity is 2.512 TB, so twice that is 5.024 TB. Budget for a dedicated 6 TB or larger external USB drive for full coverage. A 4 TB drive is a selective option if the protected data is expected to stay below about 2 TB. History also depends on how often files change.

Check for a compatible cable, a free port and any required power outlet. Keep AI-LAB attached independently. Reserve the new disk for Time Machine.

1. With both source volumes unlocked, place a disposable text file with distinct content on each. Save their SHA-256 hashes using shasum -a 256 on each file.
2. Connect the new disk. Verify its identity and capacity before accepting any erase prompt. Never select AI-LAB or the internal SSD as the destination.
3. In System Settings → General → Time Machine choose Add Backup Disk. Select the new drive, enable encryption and store its password separately.
4. Review Options and confirm AI-LAB is included. If space is limited, exclude only replaceable downloads and caches after recording how to recover them. Keep original documents, unique model files, research results and private configurations covered.
5. Stop services that write databases. Choose Back Up Now and wait for completion before shutting down. Move the two test files to temporary folders on their respective volumes. Restore each file to its original location through Time Machine and compare both hashes with the originals.
6. Record the date, included volumes, exclusions and restore results privately. If either file is missing or changed, correct coverage and repeat before storing unique data. For on-demand use check the latest successful backup at session end, eject safely and repeat a restore test monthly.
