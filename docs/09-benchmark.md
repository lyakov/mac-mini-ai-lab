## 9. Capture the first benchmark

Step 6.11 passed. See docs/benchmark-results.md for all results. The five-repeat baseline averaged 1,380.78 input and 49.70 generated tokens/s. Stop the lab server with Control-C in its terminal. Confirm it stopped with `pgrep -x llama-server`, inspect `llama-bench --help` and record memory and swap before starting. Check [llama-bench options](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench). Run one warm-up, then five repetitions. The unique directory prevents overwriting prior results.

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
  bench() {
    llama-bench -m "$MODEL" -ngl 99 -t 2 -fa auto --offline "$@"
  }
  measure() {
    label=$1
    shift
    mkdir "$RUN/$label"
    bench "$@" -o json > "$RUN/$label/results.json" 2> "$RUN/$label/engine.log"
  }
  sysctl vm.swapusage
  bench -p 512 -n 128 -r 1
  measure baseline -p 512 -n 128 -r 5
  measure input -p 512,2048,4096,8192,16384,32768 -n 0 -r 3
  measure pilot -p 0 -n 128 -d 0,8192 -r 1
  bench -p 0 -n 128 -d 0 -r 1
  measure generation -p 0 -n 128 -d 0,2048,4096,8192,16384,32768 -r 5
  sysctl vm.swapusage
  cd "$RUN"
  python3 - <<'PYTHON'
import hashlib, json, re
from pathlib import Path
for name, count, reps in [('baseline',2,5), ('input',6,3), ('pilot',2,1), ('generation',6,5)]:
    raw = (Path(name)/'results.json').read_bytes()
    rows = json.loads(raw)
    if not isinstance(rows, list) or len(rows) != count:
        raise ValueError(name)
    for row in rows:
        rates = row['samples_ts']
        if len(rates) != reps or not all(v > 0 for v in rates) or not row['avg_ts'] > 0:
            raise ValueError(name)
        if row['build_commit'] != '7b923e60a':
            raise ValueError('Different build. Record separately.')
        print(name, row['n_prompt'], row['n_gen'], row['n_depth'], row['avg_ts'])
    print(name, hashlib.sha256(raw).hexdigest())
    for line in (Path(name)/'engine.log').read_text().splitlines():
        if re.search('error|warning|failed|fatal', line, re.I):
            print('Review', name, line)
PYTHON

)
~~~

Read pp512 as prompt processing and tg128 as generation. Record tokens/second and variation separately. Inspect the log for backend and failures. These synthetic speeds do not measure time to first token or answer accuracy. For interactive testing separately record wall time to first visible answer and final answer, including reasoning delays. Keep raw logs private.

### Step 6.13 · Two-Mac reference

[Results and chart](../docs/cross-platform.md) · Five repetitions per workload, using the same GGUF, two CPU threads, 99 requested GPU layers and batches of 2048/512. Both workloads passed validation on all four configurations.

| System | Split / Flash Attention | pp512 tok/s | tg128 tok/s |
|---|---|---:|---:|
| Mac Pro Vulkan b13120 | Layer / off | 273.32 | 27.60 |
| Mac Pro Vulkan b13120 | Layer / on | 267.25 | 26.10 |
| Mac Pro Vulkan b13120 | Tensor / on | 448.23 | 29.06 |
| M6 Metal b13368 | Layer / auto | 1,366.30 | 49.28 |

Use the M6 for prompt-heavy trials. Keep tensor splitting with Flash Attention for the dual-GPU 4B reference. Builds differ.

### 9C. Audit structured meeting records

Run `python3 scripts/check_pm.py` from the repository root. Compare the three rows with [the recorded results](../docs/pm-evaluation-results.md). The script checks saved synthetic examples offline. It cannot judge meaning.

On the five holdout cases, PM-01G captured all 30 field meanings. Four records met every citation rule. In H-03 the task had no named owner. The answer correctly left ownership unknown but cited the task as proof. Review missing owners and dates against the full source. Keep assignments out of project systems until a person confirms them.

### 9D. Check multiple assignments

The [advanced evaluation](../docs/releases/v0.8.0.md) found two missing owners in 18 holdout assignments. Check named teams and trace each revised deadline back to its original assignment. For disagreements, preserve both reports. For reversals, cite the original and final decisions. Review the whole record before using any field.

### 9E. Compare context size and response time

The installation test in Section 8 starts a 4K server. For the 32K research measurements, stop that server and follow Section 8A. Verify the configured context and the available parallel slot before benchmarking. A 4K server cannot accept the 28,672-token reference input.

For Qwen3.5-4B Q4_K_M on the 32 GiB M6, start with 32K for document trials.
With 28,672 input tokens, median engine time was 31.79 seconds for 128 output
tokens and 84.61 seconds for 2,048. Each median covers three fresh server runs.
The 256K trial took 796.48 seconds for 229,376 input tokens and 128 output
tokens. Both input length and context changed across the scaling trials.

Record model build, input and output counts, cache reuse, peak server RSS,
system swap and engine time. Keep startup time and document preparation
separate. Compare equivalent workloads before drawing conclusions.

See [memory measurements](../docs/memory-results.md) and
[output timing](../docs/output-scaling.md). From the repository root,
run `python3 scripts/build_memory_charts.py --check` to verify the charts
against the published CSV files. This check runs no inference.

#### Verify the published research datasets

From the repository root, run the dataset validator.

~~~sh
python3 scripts/validate_memory_data.py --check
~~~

The validator checks the four public CSV datasets, their
measurement relationships, operating profiles, timing estimates
and selected values in the documentation. It also checks chart
reproducibility without starting an inference server.

Consult the [research data dictionary](../docs/measurements/README.md)
for field definitions and calculation methods. Review the
[validation record](../docs/releases/v0.9.0-validation.md)
for the documented test results and limitations.
