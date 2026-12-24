# Strata · 10C.7–9

**Planned, untested.** Test whether smaller packs retain evidence quality. Start after Magnitude has stopped and the reference configuration has been restored. Apply the [shared controls](engine-evaluation.md).

1. **Setup.** Review the [repository](https://github.com/Niko1221/Strata) and a specific [release](https://github.com/Niko1221/Strata/releases). Inspect the CLI installer, update behavior and uninstall procedure. Verify external pack and cache paths. Leave desktop integrations and agent connections disabled.
2. **Compatibility.** Check the [Qwen4 packs](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata) against the selected build. Record pack revision, byte count, hashes and sidecars. Try Compact first. Advance to Balanced only with measured headroom. Published graphics card guidance cannot establish unified memory use. Validate the local API, offline mode and output limits.
3. **Benchmark.** Compare packs on identical synthetic cases. Count factual errors and missed actions separately. Keep different packs in the practical comparison. Test image extraction separately after confirming vision support. Log unsupported combinations instead of silently substituting a model.
