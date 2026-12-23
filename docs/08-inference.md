## 8. Run the first local model

Start with Qwen3.5-4B to overlap with the TrashCan fast tier. For a matched comparison use the exact original GGUF and SHA-256 if available. Otherwise choose a single text model Q4_K_M GGUF from [Unsloth’s model files](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main). Avoid projector files and split sets for this test. Record repository, revision, original name, license and published hash. Save the file under AI-LAB/models/gguf and preserve the source filename.

~~~sh
LAB=/Volumes/AI-LAB
MODEL="$LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf"
ls -lh "$MODEL"
shasum -a 256 "$MODEL"
~~~

Compare with the published hash or the source machine. Stop on mismatch. Close other AI apps. Open Activity Monitor → Memory and note pressure and swap. In Terminal run the server in the foreground.

~~~sh
llama-server -m "$MODEL" -c 4096 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

Look for Metal initialization and actual layer offload in the log. Open http://127.0.0.1:8080 on the Mac. If occupied, use 8181 in both places. Keep the service local. To verify readiness from another Terminal window run curl -fsS http://127.0.0.1:8080/health.

Use this synthetic test in a new chat.

> [01] Maya proposed a Friday rollout. [02] Leon said approval was still pending. [03] Maya agreed to send the test results by Thursday. Return a decision, an action with owner and due date, and an open question. Cite line numbers. Do not infer missing facts.

**Pass:** Friday remains a proposal, approval is pending, Maya owns the Thursday action and each claim points to supporting lines. Save the response, elapsed time and model settings. For a separate offline test, work at the physical console before disconnecting networking. Restore networking afterward. Stop with Control-C in the server window before benchmarking.

If loading fails, check the mount, hash, available memory and support for the model architecture. If memory pressure persists, stop other runtimes and reduce context before changing models. Never disable macOS memory protections to force a model to fit.

### Observed on 23 December 2026

The verified Qwen3.5-4B Q4_K_M model loaded with 33/33 layers on Metal and Flash Attention enabled. The health endpoint returned OK. Three synthetic API requests exposed different failure modes.

| Test | Generation speed | Outcome |
|---|---:|---|
| General, thinking off | 47.96 tok/s | Invented a move from Friday to Thursday |
| General, thinking on | 48.27 tok/s | Reached 2,048 tokens with no final answer |
| Structured, thinking off | 48.71 tok/s | Corrected the decision and action but omitted citations |

Check the finish reason, final answer, facts and citations separately. Flag empty or truncated responses. When only extracting explicit facts, separate unresolved issues from questions that were actually asked. These requests do not establish a hardware speedup.
