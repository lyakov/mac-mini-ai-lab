# Magnitude · 10C.4–6

**Planned, untested.** Investigate whether fetching experts from the external SSD lets larger models finish long PM tasks without swap. Follow the [shared controls](engine-evaluation.md).

1. **Setup.** Review the [repository](https://github.com/magnitudedev/magnitude) and [CLI installation guide](https://docs.magnitude.dev/installation/cli-only). The CLI can update while serving. Select a fixed release at installation and verify the pin after restart. Confirm supported storage overrides before allowing downloads under the default home directory. Avoid persistent services.
2. **Compatibility.** Select a supported family from the [catalog](model-catalog.md). Verify the exact local GGUF can load without conversion, replacement or extra downloads. Record any draft or projector separately. Check loopback binding, model listing, streaming and nonstreaming responses, reasoning settings and offline restart.
3. **Benchmark.** Measure first compilation separately. Compare identical and changed meeting prefixes to isolate caching. Measure disk reads during generation at each depth. Report speculative decoding separately if it cannot be matched. A successful load alone does not show that a model meets the quality or memory targets.
