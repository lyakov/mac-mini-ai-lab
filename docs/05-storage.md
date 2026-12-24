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

Keep code internally and research files on AI-LAB. Store recovery passwords separately. The [December recovery test](../docs/backup-results.md) covered files on both SSDs.

### 5A. Set up a dedicated backup disk once

The lab uses an 8 TB Seagate on the USB 3 branch of the Anker hub. Keep AI-LAB attached separately. For a new build, identify the physical backup disk by capacity and model with `diskutil list external physical` and Disk Utility → View → Show All Devices. Stop if identification or permission to erase is uncertain. Formatting destroys existing data. Never format a source disk or repeat setup on an existing backup.

For the approved empty target, the lab used GUID Partition Map and encrypted APFS. In System Settings → General → Time Machine, add TM-M6 with encryption enabled. Save the password away from the Mac. Check Options for exclusions and the desired schedule. Unlock both sources, pause database writers and choose Back Up Now.

~~~sh
tmutil destinationinfo
tmutil status
tmutil isexcluded "$HOME" "$HOME/Projects/mac-mini-ai-lab" /Volumes/AI-LAB /Volumes/AI-LAB/{models,documents,datasets,indexes,runs,exports}
tmutil listbackups
~~~

Use the current mount point from destinationinfo with `diskutil info`. Confirm encryption and the Backup role with `diskutil apfs list`. Record the new volume identity privately. An idle session alone cannot establish success.

### 5B. Verify recovery from each source

1. Create distinct disposable files under home and AI-LAB/runs. Save each SHA-256 separately with `shasum -a 256`. Check inclusion for each file.
2. Run `tmutil startbackup -b -d "$id"` using the destination ID from destinationinfo. Run `tmutil listbackups -m` and select the completed snapshot containing both files. Pin its full path in BACKUP. Inspect Data/Users and AI-LAB. Verify both snapshot hashes before moving either test file.
3. Preserve each test file under an unused .original name. For each restore, set src to the exact snapshot file and dst to the original absolute path. Check the source volume identity and destination parent before running this block in macOS Terminal.

~~~sh
(
  set -e
  test -n "$src" && test -n "$dst" || exit 1
  test -f "$src"
  test -f "$dst.original"
  test ! -e "$dst"
  test ! -L "$dst"
  tmutil restore -v "$src" "$dst"
  stat -f %z "$dst"
  shasum -a 256 "$dst" "$dst.original"
  cmp "$dst" "$dst.original"
)
~~~

Require both sizes, saved hashes and byte comparisons to match. On failure preserve all evidence. After success remove only the disposable files and checksum record. Retain snapshots. Repeat monthly and after storage changes. Keep an independent copy of irreplaceable files.
