## 10. Compare with TrashCan AI

[Step 6.13](../docs/cross-platform.md) completed the synthetic 4B comparison on 26 December. The 9B, long-context and interactive comparisons remain separate work.

The supplied 20 December project summary reports the following historical results. The original quantization, prompts and test parameters must be recovered before claiming a matched comparison.

| Mac Pro 2013 tier | Reading tok/s | Writing tok/s |
|---|---:|---:|
| Qwen3.5-4B fast | 450 | 28.1 |
| Qwen3.5-9B code | 253 | 24.2 |
| Qwen3.6-35B-A3B quality | 86 | 14.8 |

Check [TrashCan AI](https://github.com/lyakov/trashcan-ai) docs/benchmarks.md and docs/compare before testing. Record the legacy b13120 build and the Mac build separately. Match GGUF hash, prompt, template, context, generation cap, reasoning mode, sampling and repetitions. Document platform-specific offload. Run identical new tests on both machines if old settings are incomplete. Report unmatched trials separately.

1. For future task comparisons, match the 4B prompts first, then the 9B coding task.
2. For the historical 5,360-token workload increase context to at least 8,192 on both systems, verify actual token counts and leave output room. Check for truncation.
3. Try larger models only after measuring memory headroom. Weights, cache, runtime, OS and other applications share memory. Stop if pressure stays yellow or red or swap grows through repeated runs.
4. Compare cold startup separately from warm responses. For power comparisons use the same wall meter and workload on both machines. Do not compare an internal sensor directly with wall power.
5. Add MLX as a separate experiment. Different formats or quantizations make this a comparison of complete configurations. Install a second frontend only for a specific workflow question.

### 10A. Second engine, MLX-LM

After saving section 9 results, stop llama-server. Using the standard research account, create an isolated environment on the internal SSD. Keep downloaded weights on the unlocked external volume. If the environment already exists, reuse it and record changes before upgrading.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB/models/mlx
  export HF_HOME="$PWD/hf-cache"
  ENV="$HOME/.venvs/mini-mlx"
  mkdir -p "$HOME/.venvs"
  if [ ! -d "$ENV" ]; then uv venv --python 3.12 "$ENV"; fi
  source "$ENV/bin/activate"
  uv pip install mlx-lm
  uv pip freeze
  mlx_lm.generate --help
)
~~~

Save the package list with the run. Check [MLX-LM](https://github.com/ml-explore/mlx-lm) and the model card for architecture support. Choose an MLX conversion of the same Qwen3.5-4B instruction model and record its source revision, quantization and tokenizer. Place the complete model directory, including tokenizer and configuration, at /Volumes/AI-LAB/models/mlx/baseline. The GGUF from section 8 is a separate artifact.

~~~sh
(
  set -e
  cd /Volumes/AI-LAB/models/mlx
  export HF_HOME="$PWD/hf-cache"
  source "$HOME/.venvs/mini-mlx/bin/activate"
  test -f baseline/config.json
  mlx_lm.generate --model "$PWD/baseline" --max-tokens 256 --prompt "Maya proposed Friday. Leon says approval is pending. Is the rollout approved? Cite the evidence."
)
~~~

Expect a pending decision. If unsupported, record the error and retain the working llama.cpp baseline. To compare, repeat this exact prompt and the section 8 attribution test in both engines, with matched output caps and reasoning settings. Record one warm-up and five measured trials per engine. Compare median end-to-end time, accuracy, peak memory and swap change. Keep synthetic llama-bench results separate. If quantization or templates differ, report the difference alongside the results. No default engine change until the comparison is complete.

### 10B. Select models by workload

Start with one loaded generation model at a time on the 32 GB Mac. A tier describes a job. One model can cover several jobs. Start with the section 8 baseline for Fast and General, then add candidates only where tests show a gap. No model has passed these tests on this Mac yet.

| Tier | Trial using synthetic inputs | Evidence for selection |
|---|---|---|
| Fast | Clean ten emails with repeated signatures and quoted replies | Preserve every unique action and date. Compare time per message. |
| General | Produce notes from the ten meetings in section 11 | Compare missed actions, wrong owners and editing time. |
| Code | Write a Markdown exporter for sample messages | Review before running in a disposable folder. Test duplicates, missing subjects and Unicode. Verify originals stay unchanged. |
| Quality | Reconcile conflicting dates in a transcript and a later email | Cite the latest confirmed decision and flag unresolved conflicts. Reject invented approvals. |
| Vision | Extract a table from a scan with one obscured cell | Count exact cell matches and check that the unreadable value stays unknown. Verify image support in the chosen runtime. |
| Embeddings | Run the retrieval experiment in section 12 | Score top-five retrieval on answerable questions. Score abstention separately for the full pipeline. |

Before downloading, check the model card, license, exact runtime support and published benchmarks for the intended task. Record each candidate in docs/model-catalog.md with its tier, revision, format, hash, runtime, tested context, peak memory, elapsed time, errors and decision. Keep weights outside Git.

Choose the fastest candidate that meets the task’s accuracy requirements without sustained memory pressure. If a specialist adds no repeatable benefit over the current model, keep the existing model for both roles. For retrieval, repeat the memory test with the embedding and answering components running together before enabling concurrent use.

### 10C. Evaluate larger models on the 32 GB M6

**Planned and untested.** Complete 6.14–6.15, 10A and 10B first. Keep llama.cpp as the reference. Evaluate [Magnitude](../docs/magnitude.md) first and [Strata](../docs/strata.md) second. Run one engine at a time on synthetic inputs. Do not change the Mac Pro setup.

Use the [evaluation plan](../docs/engine-evaluation.md) to separate identical-file tests from comparisons of different packages. Check [PM accuracy](../docs/pm-evaluation.md) before ranking speed. Report failed or unsupported cases in the [comparison record](../docs/engine-comparison.md).
