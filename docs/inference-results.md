# First Qwen3.5-4B inference tests · 23 December 2026

The M6 ran all 33 layers on Metal. None of three answers met the complete acceptance criteria. The structured request corrected the scheduling error but lost source attribution. This single scenario cannot establish general accuracy.

## Model identity and transfer

The source was the Unsloth Qwen3.5-4B Q4_K_M GGUF used on the Linux Mac Pro. The source file reported GGUF v3, qwen35, 426 tensors and 46 metadata entries. Source and destination matched at 2,740,937,888 bytes and SHA-256:

~~~text
00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4
~~~

Windows relayed the file with `scp -3` over two SSH connections. The transfer took 25.47 seconds at 107.63 MB/s (861.06 Mbps), exit code 0. On the mini, `stat -f %z` and `shasum -a 256` matched the Linux source before the .part suffix was removed. The file remains outside Git at `/Volumes/AI-LAB/models/gguf/Qwen3.5-4B-Q4_K_M.gguf`. This verifies the local copy against the source. The original upstream revision was not independently checked.

## Runtime

Apple M6, 32 GB unified memory, macOS 27.3.1, llama.cpp 1.2.0 build 13368 (7b923e60a). See [startup command](08-inference.md). The first loopback launch reported 0.645 s to listening. The restart with restricted CORS and detailed logging reported 0.383 s. Cache state was uncontrolled.

- The 4.21B model used Metal with Flash Attention enabled, two CPU pool threads, four slots, 4,096 tokens reported per slot and unified KV storage.
- Metal allocations in MiB were 2,603.50 for the mapped model, 128 for KV, 201 for recurrent state and 185.65 for compute. CPU buffers were 497.31 mapped, 24.09 compute and 3.79 output. Mapped sizes may overlap on unified memory.
- Before and after loading, wired memory rose from 1,869 to 4,972 MiB. Both snapshots showed zero swap and compression. These are system snapshots, not peak process usage.
- The loopback health check passed. No physically disconnected test was performed.

## Synthetic meeting record

> [01] Maya proposed a Friday rollout. [02] Leon said approval was still pending. [03] Maya agreed to send the test results by Thursday.

All three requests used `POST /v1/chat/completions`, temperature 0, seed 42 and streaming off. Thinking was selected through `chat_template_kwargs.enable_thinking`. Times sum the server’s prompt and generation measurements, excluding client overhead.

| Test | Thinking | Token limit | Input / cached | Generated | Prompt tok/s | Generation tok/s | Processing | Finish |
|---|---|---:|---:|---:|---:|---:|---:|---|
| General | Off | 256 | 76 / 0 | 64 | 131.63 | 47.96 | 1.891 s | stop |
| General | On | 2,048 | 74 / 72 | 2,048 | 37.15 | 48.27 | 42.457 s | length |
| Structured | Off | 256 | 176 / 0 | 34 | 740.55 | 48.71 | 0.915 s | stop |

The unweighted mean generation rate was 48.32 tok/s. Test 2 processed only two uncached input tokens and changed both thinking and the token limit. The three trials differ in prompt, cache state or output length. Do not compare their rates directly to historical TrashCan benchmarks.

### General request

The first two tests appended the following instruction to the notes after a blank line.

> Return a decision, an action with owner and due date, and an open question. Cite line numbers. Do not infer missing facts.

1. **Failed accuracy.** The answer moved the rollout from Friday to Thursday. Thursday applied only to the test results. It also assumed a dependency on approval and grouped citations without supporting individual claims.
2. **Failed completion.** The response exhausted its token allowance with an empty final answer. Factual accuracy could not be scored.

### Structured request

System instruction:

> You are a factual meeting-record extraction assistant. Extract only explicitly stated information. A proposal is not a decision. Pending approval is not approval or rejection. Never transfer a date from one event to another. Never invent dependencies, owners, dates or outcomes. If no decision is explicitly recorded, write No decision recorded. Cite the relevant source line immediately after each statement.

The user message put each numbered note on its own line below `SOURCE NOTES:`, followed by a blank line and this request.

~~~text
Extract the following fields:
Decision:
Current status:
Action:
Owner:
Due date:
Open question:

Return only these six fields. Use one line per field. Do not provide explanations.
~~~

**Partial.** The answer correctly reported no decision, pending approval and Maya’s Thursday deliverable. It omitted the Friday proposal and every citation. It reported no open question. No explicit question appeared in the source, although approval was unresolved. Score explicit questions separately from inferred follow-ups in future tests.

### Next checks

Reject truncated or empty final answers. Check each factual claim against its cited line. Test the revised instructions on unseen notes. Follow the [handoff](handoffs/2026-12-23.md) before running the separate [controlled benchmark](09-benchmark.md).
