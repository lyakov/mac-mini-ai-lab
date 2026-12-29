## 8. Run the first local model

Start with Qwen3.5-4B to overlap with the TrashCan fast tier. For a matched comparison use the exact original GGUF and SHA-256 if available. Otherwise choose a single text model Q4_K_M GGUF from [Unsloth’s model files](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main). Avoid projector files and split sets for this test. Record repository, revision, original name, license and published hash. Save the file under AI-LAB/models/gguf and preserve the source filename.

~~~sh
LAB=/Volumes/AI-LAB
MODEL="$LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf"
ls -lh "$MODEL"
shasum -a 256 "$MODEL"
~~~

Compare with the published hash or the source machine. Stop on mismatch. Close other AI apps. Open Activity Monitor → Memory and note pressure and swap. Use the following 4K configuration for the initial installation test. It verifies basic inference. Section 8A describes the provisional 32K research configuration.

In Terminal run the server in the foreground.

~~~sh
llama-server -m "$MODEL" -c 4096 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

Look for Metal initialization and actual layer offload in the log. Open http://127.0.0.1:8080 on the Mac. If occupied, use 8181 in both places. Keep the service local. To verify readiness from another Terminal window run curl -fsS http://127.0.0.1:8080/health.

Use this synthetic test in a new chat.

> [01] Maya proposed a Friday rollout. [02] Leon said approval was still pending. [03] Maya agreed to send the test results by Thursday. Return a decision, an action with owner and due date, and an open question. Cite line numbers. Do not infer missing facts.

**Pass:** Friday remains a proposal, approval is pending, Maya owns the Thursday action and each claim points to supporting lines. Save the response, elapsed time and model settings. For a separate offline test, work at the physical console before disconnecting networking. Restore networking afterward. Stop with Control-C in the server window before benchmarking.

If loading fails, check the mount, hash, available memory and support for the model architecture. If memory pressure persists, stop other runtimes and reduce context before changing models. Never disable macOS memory protections to force a model to fit.

### 8A. Start the 32K document research profile

The 4K installation test confirms that the inference engine can load
the model and answer a request. The provisional document research
profile uses a 32,768-token context. Changing profiles requires
restarting the server.

**1. Stop the existing foreground server.**

Press Ctrl-C in the terminal running the installation test.
Check for a remaining process and a listener on port 8080.

~~~sh
pgrep -fl llama-server
lsof -nP -iTCP:8080 -sTCP:LISTEN
~~~

Neither command should display a matching server or listener.
A nonzero exit status is expected when there are no matches.
Investigate any remaining process before proceeding. Do not
terminate an unrelated process.

**2. Verify the model.**

Set MODEL to the full path of the research model. Adjust the
example path if the model is stored elsewhere.

~~~sh
MODEL="/Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf"
test -r "$MODEL" && shasum -a 256 "$MODEL"
~~~

Confirm that the file is readable and that its SHA-256 matches
the approved model checksum before starting the server.

**3. Start the 32K research configuration.**

Run this command in the foreground.

~~~sh
llama-server -m "$MODEL" -c 32768 -ngl 99 -t 2 -np 1 --host 127.0.0.1 --port 8080 --cors-origins localhost -lv 4
~~~

The research configuration uses two CPU threads, one parallel
slot, GPU offload and a loopback-only listener. The GPU layer
request of 99 allows all available model layers to be offloaded.

Inspect the startup log. The reference experiment reported
33 of 33 layers offloaded, Flash Attention enabled, a context
of 32,768 tokens and one parallel slot. Flash Attention was
reported by the engine without an explicit command-line override.

Different engine builds or models may produce different results.
Investigate configuration differences before comparing measurements.

**4. Verify readiness.**

Open another terminal and check the local health endpoint.

~~~sh
curl -fsS http://127.0.0.1:8080/health
~~~

Confirm a successful response before submitting a workload.

**5. Stop and verify shutdown.**

Press Ctrl-C in the server terminal when testing is complete.
Repeat the process and port checks from step 1. Confirm that
the server has exited and released port 8080.

The 32K profile is provisional. Its performance was measured
with synthetic inputs. Application accuracy requires separate
evaluation.

### Observed on 23 December 2026

The verified Qwen3.5-4B Q4_K_M model loaded with 33/33 layers on Metal and Flash Attention enabled. The health endpoint returned OK. Three synthetic API requests exposed different failure modes.

| Test | Generation speed | Outcome |
|---|---:|---|
| General, thinking off | 47.96 tok/s | Invented a move from Friday to Thursday |
| General, thinking on | 48.27 tok/s | Reached 2,048 tokens with no final answer |
| Structured, thinking off | 48.71 tok/s | Corrected the decision and action but omitted citations |

Check the finish reason, final answer, facts and citations separately. Flag empty or truncated responses. When only extracting explicit facts, separate unresolved issues from questions that were actually asked. These requests do not establish a hardware speedup.
