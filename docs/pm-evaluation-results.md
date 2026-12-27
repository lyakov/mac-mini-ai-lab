# Structured extraction results · 26 December 2026

**Keep PM-01G for further research.** On five development cases it fixed the approval and rejection errors. On five reserved cases it preserved all field meanings but supplied an extra owner citation. Read the [holdout review](pm-holdout-results.md) before using these results.

![Records meeting factual and citation rules. D development 1 of 5, G development 5 of 5, G holdout 4 of 5.](pm-evaluation.svg)

| Split | Exact values | Correct meanings | Exact arrays | Required links found | Exact records | Strict records |
|---|---:|---:|---:|---:|---:|---:|
| D development | 21/30 | 28/30 | 26/30 | 27/30 | 0/5 | 1/5 |
| G development | 29/30 | 30/30 | 30/30 | 30/30 | 4/5 | 5/5 |
| G holdout | 28/30 | 30/30 | 29/30 | 27/27 | 3/5 | 4/5 |

Strict review allows equivalent phrasing and requires complete, relevant evidence without extras. D misreported approval as pending notice distribution and denied a recorded rejection. It missed the pending-approval line twice. G corrected all four cases. The fifth used indirect speech for an unanswered question.

## Conditions

Mac mini M6, 32 GB, macOS 27.3.1 build 26C91, llama.cpp b13368 (7b923e60a), Metal 33/33, Flash Attention enabled. Qwen3.5-4B-Q4_K_M.gguf SHA-256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`. One sequential request per case and strategy. Temperature 0, seed 42, thinking disabled, 256 output tokens. Prompt caching enabled. Observed swap usage was zero at the checkpoints. Peak memory and cold-start latency remain unmeasured.

| Batch | Input | Cached | Generated | Mean seconds | Batch seconds |
|---|---:|---:|---:|---:|---:|
| D development | 2,709 | 2,265 | 907 | 3.8319 | 19.1686 |
| G development | 6,374 | 4,744 | 674 | 3.0838 | 15.4282 |
| G holdout | 6,375 | 5,930 | 694 | 2.9867 | 14.9405 |

G development took 19.5% less time per request. Instructions, examples, formatting, generated length and cache state varied. One batch cannot isolate the cause.

## Recheck without inference

Run `python3 scripts/check_pm.py` from the repository root with Python 3.9+. It checks the [template](../evaluation/request-template.json) hash and recalculates exact counts from [normalized synthetic records](../evaluation/pm01.json). These contain the six reference fields, synthetic notes and parsed outputs transcribed from the experiment. Compare against the local originals with the archive tool in section 13. Rewording requires human judgment.

For a new synthetic case, use the [frozen instructions](../evaluation/PM-01G.txt) in the template. Replace only the source placeholder with numbered notes, exclude references and send the JSON to the local chat completions endpoint. Preserve the first raw response and timings. Published cases are now regression material.

~~~sh
llama-server -m /Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf -c 4096 -ngl 99 -t 2 -np 1 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

Start only if the server is absent. See [prompt trials](pm-prompt-evolution.md) and [scoring rules](pm-evaluation.md).
