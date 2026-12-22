## 9. Capture the first benchmark

In the original window confirm MODEL still points at the file. Check [llama-bench options](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench). Run one warm-up, then five repetitions. The unique directory prevents overwriting prior results.

~~~sh
(
  set -e
  test -f "$MODEL"
  RUN=$(mktemp -d /Volumes/AI-LAB/runs/bench.XXXXXXXX)
  echo "$RUN"
  date -u > "$RUN/system.txt"
  sw_vers >> "$RUN/system.txt"
  llama-cli --version >> "$RUN/system.txt" 2>&1
  shasum -a 256 "$MODEL" > "$RUN/model.sha256"
  llama-bench -m "$MODEL" -p 512 -n 128 -r 1
  llama-bench -m "$MODEL" -p 512 -n 128 -r 5 -o json > "$RUN/results.json" 2> "$RUN/engine.log"
  cat "$RUN/results.json"
)
~~~

Read pp512 as prompt processing and tg128 as generation. Record tokens/second and variation separately. Inspect the log for backend and failures. These synthetic speeds do not measure time to first token or answer accuracy. For interactive testing separately record wall time to first visible answer and final answer, including reasoning delays. Keep raw logs private.
