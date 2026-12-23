## 9. Capture the first benchmark

Step 6.11 is pending. Stop the lab server with Control-C in its terminal. Confirm it stopped with `pgrep -x llama-server`, inspect `llama-bench --help` and record memory and swap before starting. Check [llama-bench options](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench). Run one warm-up, then five repetitions. The unique directory prevents overwriting prior results.

~~~sh
(
  set -e
  MODEL=/Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf
  test -f "$MODEL"
  test "$(stat -f %d "$MODEL")" != "$(stat -f %d /Volumes)"
  test "$(stat -f %d "$MODEL")" = "$(stat -f %d /Volumes/AI-LAB/runs)"
  echo "00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4  $MODEL" | shasum -a 256 -c -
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
