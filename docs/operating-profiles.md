# Operating profiles

Mac Mini AI Lab | December 2026

Practical context and response budget selection for
Qwen3.5-4B Q4_K_M on a 32 GiB Apple M6 system.

## Start here

Use the 32K profile as the provisional default for
routine document experiments.

The 32K profile accommodates the tested 28,672-token input
and leaves room for the four measured response lengths.

The context scaling experiment recorded 3.98 GiB of peak server
RSS and 31.81 seconds of engine time for 128 generated tokens.

The follow-up sustained inference, repeated loading and output
scaling experiments provide additional evidence for this
configuration.

The research did not measure the distribution of real document
sizes or establish acceptable waiting times for individual
workflows. The preferred context may change after those
requirements are measured.

Choose a smaller context when the complete request fits
comfortably and shorter waiting times are important.

Choose a larger context when the source material requires
additional capacity and longer execution time is acceptable.

The operating profiles are recommendations for testing.
No server configuration was changed as part of this research.

## Quick selection guide

| Candidate experiment | Suggested starting profile |
|---|---|
| Classify a short message | Quick |
| Rewrite a paragraph | Quick |
| Summarize a short email thread | Interactive |
| Extract actions from meeting notes | Standard |
| Review a longer project document | Default |
| Draft a structured report from supplied material | Default |
| Examine several related documents | Extended |
| Process a large document collection | Batch |
| Investigate maximum context capacity | Research |

These examples identify candidate workloads. The memory
and performance experiments did not establish application
accuracy for these tasks.

## The seven operating profiles

The workload descriptions match the proposed_use field in the
[operating profile dataset](measurements/operating-profiles.csv).
Each describes a candidate experiment. The performance research
does not establish suitability or accuracy for the proposed task.

| Profile | Context | Tested input | Peak RSS GiB | KV GiB | Candidate use for testing |
|---|---:|---:|---:|---:|---|
| Quick | 4,096 | 3,584 | 3.04 | 0.125 | Short questions and classification |
| Interactive | 8,192 | 7,168 | 3.18 | 0.25 | Short correspondence and email analysis |
| Standard | 16,384 | 14,336 | 3.44 | 0.5 | Meeting notes and structured extraction |
| **Default** | 32,768 | 28,672 | 3.98 | 1 | Routine document analysis |
| Extended | 65,536 | 57,344 | 5.06 | 2 | Long transcripts and combined records |
| Batch | 131,072 | 114,688 | 7.20 | 4 | Planned large-document processing |
| Research | 262,144 | 229,376 | 11.49 | 8 | Long-context capacity evaluation |

Peak RSS values come from the original context scaling
experiments with 128 output tokens.

The KV buffer allocation overlaps with server memory
accounting. Do not add the two columns.

The tested input occupied 87.5% of each configured context.

The remaining 12.5% was available for generated output
and unused context capacity.

## Understand context capacity

The context is the token capacity shared by input and output.

A complete input may include:

- System instructions.
- Task instructions.
- Source documents.
- Conversation history.
- Retrieved reference passages.
- Formatting examples.
- Chat template tokens.

Calculate remaining capacity using the following relationship.

```text
Remaining tokens =
    configured context
    minus complete tokenized input
    minus requested output
```

Count the complete request with the tokenizer appropriate
to the selected model.

Page counts and word counts provide only rough planning
guidance. Tables, source code, identifiers and document
formatting can change token consumption substantially.

## Execution time reference

The following values are engine execution times in seconds
at the tested input length for each profile.

| Profile | 128 tokens | 512 tokens | 1,024 tokens | 2,048 tokens |
|---|---:|---:|---:|---:|
| Quick | 5.36 S | 13.45 E* | N/A | N/A |
| Interactive | 8.34 S | 16.78 E | 28.03 E* | N/A |
| Standard | 15.03 S | 24.13 E | 36.26 E | 60.51 E* |
| **Default** | 31.79 M | 42.26 M | 56.35 M | 84.61 M |
| Extended | 80.11 S | 93.74 E | 111.91 E | 148.26 E |
| Batch | 239.74 S | 261.47 E | 290.45 E | 348.40 E |
| Research | 796.48 S | 839.89 E | 897.76 E | 1,013.51 E |

### Evidence classifications

| Marker | Meaning | Combinations |
|---|---|---:|
| M | Measured median of three independent runs | 4 |
| S | Measured single run | 6 |
| E | Estimated execution time | 15 |
| N/A | Requested output exceeds available context | 3 |

An asterisk identifies a configuration with zero remaining
context reserve.

Estimated timings assume approximately unchanged generation
throughput relative to the corresponding reference measurement.

Estimated seconds = prompt seconds + (requested output tokens - 1) / generation tokens per second.

The [research data dictionary](measurements/README.md)
documents the calculation, evidence classifications and the
source fields needed to reproduce the estimates.

The 32K median measurements replace earlier timing estimates
for that profile.

Engine execution time excludes model loading, document
conversion, retrieval, network overhead and human review.

The timing table applies to the recorded input lengths.
A shorter prompt can produce a different execution time.

## Remaining context capacity

The following table shows remaining tokens after the
tested input and requested output.

| Profile | 128 tokens | 512 tokens | 1,024 tokens | 2,048 tokens |
|---|---:|---:|---:|---:|
| Quick | 384 | **0** | N/A | N/A |
| Interactive | 896 | 512 | **0** | N/A |
| Standard | 1,920 | 1,536 | 1,024 | **0** |
| **Default** | 3,968 | 3,584 | 3,072 | 2,048 |
| Extended | 8,064 | 7,680 | 7,168 | 6,144 |
| Batch | 16,256 | 15,872 | 15,360 | 14,336 |
| Research | 32,640 | 32,256 | 31,744 | 30,720 |

### Zero-reserve warning

Three combinations consume their entire configured context.

- Quick with 512 output tokens.
- Interactive with 1,024 output tokens.
- Standard with 2,048 output tokens.

These combinations fit the recorded synthetic input
mathematically. Additional instructions or formatting
tokens could exceed capacity.

For routine use, shorten the input or select the next
larger profile when no reserve remains.

## Recommended default profile

| Setting | Value |
|---|---:|
| Configured context | 32,768 tokens |
| Tested input | 28,672 tokens |
| Tested output lengths | 128 through 2,048 tokens |
| Reference peak server RSS | 3.98 GiB |
| Reference KV allocation | 1 GiB |
| Sustained requests | 57 |
| Independent recovery cycles | 10 |
| Output scaling cycles | 12 |

The 32K configuration has been examined through several
independent experiments.

The provisional recommendation reflects the measured
trade-off between input capacity, processing time and resident
memory for the tested synthetic workload.

The 16K reference experiment processed 14,336 input tokens in
15.03 seconds using 3.44 GiB of peak server RSS. The 32K reference
processed 28,672 input tokens in 31.81 seconds using 3.98 GiB.
The 64K reference processed 57,344 input tokens in 80.11 seconds
using 5.06 GiB.

Each comparison used 128 generated tokens. Input length increased
with context capacity, so the difference cannot be attributed
to context configuration alone.

The follow-up experiments evaluated the selected 32K configuration.
They do not establish that 32K is universally preferable to
smaller or larger contexts.

Application-specific quality evaluation remains necessary.

### Example 1. Meeting summary

Assume the complete tokenized request contains 28,672 tokens.

A response budget of 512 tokens leaves 3,584 tokens of
unused context capacity.

The measured median engine time for that configuration
was approximately 42.26 seconds.

### Example 2. Structured project analysis

Assume the same 28,672-token input and a response budget
of 1,024 tokens.

The resulting request leaves 3,072 tokens of unused capacity.

The measured median engine time was approximately
56.35 seconds.

A possible future workload could request decisions,
action items, owners, dates and unresolved questions.

The output would require independent verification against
the source material.

### Example 3. Detailed document review

A 2,048-token output budget with the same input leaves
2,048 tokens of unused context.

The measured median engine time was approximately
84.61 seconds.

The experiment forced the requested output length.
A model completing its answer earlier may require less time.

## Selecting a profile for a new document

1. Prepare the complete input and instructions.
2. Count the input tokens using the model tokenizer.
3. Choose the requested response budget.
4. Add an appropriate reserve for formatting and changes.
5. Select the smallest profile that accommodates the total.
6. Check the expected execution time.
7. Evaluate the output against the original source.

For example, a request containing 12,000 input tokens,
1,024 requested output tokens and a planned reserve of
1,024 tokens requires 14,048 tokens.

The Standard profile provides 16,384 tokens of capacity.

The measured Standard profile used 14,336 input tokens.
The catalog timing therefore provides a planning reference
for this example. The example itself was not benchmarked.

## When to divide a document

Consider dividing the input into smaller sections when:

- The complete request exceeds context capacity.
- The expected response exceeds the available output budget.
- Interactive waiting time becomes unacceptable.
- Only a few sections are relevant to the question.
- Independent verification of source passages is important.
- The model misses information in long documents.

Preserve section identifiers and source references when
dividing a document.

For multi-section summaries, verify that the final synthesis
retains relevant decisions, dates, dependencies and exceptions.

Retrieval and document segmentation strategies require
separate evaluation.

## Configuring llama-server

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

## Practical performance considerations

### Short requests

A smaller context is a reasonable starting point for
short input and frequent interaction.

The Quick and Interactive profiles have lower measured
memory consumption than the larger configurations.

### Long requests

The 128K and 256K experiments required approximately
four minutes and thirteen minutes respectively for
128 generated tokens at the tested input lengths.

Their execution times make advance planning important.

### Output length

At 32K context and 28,672 input tokens, increasing output
from 128 to 2,048 tokens increased median engine time by
approximately 2.66 times.

The measured generation rate remained relatively stable.

### Repeated requests

The sustained experiment completed 57 sequential requests
over more than 30 minutes.

The repeated loading experiment completed ten independent
server cycles without evidence of progressive memory
accumulation within the observation period.

Concurrent requests and longer endurance workloads remain
untested in this research series.

## Performance and answer quality

A completed request establishes that the inference engine
processed input and generated output.

Application suitability also depends on the model's ability
to interpret the source material correctly.

For document and project management workloads, evaluate:

- Factual accuracy.
- Missing information.
- Unsupported statements.
- Correct attribution of actions and decisions.
- Dates and deadline changes.
- Source citations.
- Completeness of structured output.
- Human correction time.

Review the earlier project management extraction evaluations
before relying on generated summaries.

## Scope and limitations

These profiles apply to the tested Apple M6 system with
32 GiB of unified memory and Qwen3.5-4B Q4_K_M.

Results may change with:

- Model architecture and parameter count.
- Quantization.
- Inference engine and build.
- KV cache format.
- Input length and structure.
- Parallel request settings.
- Background activity.
- Hardware and operating system configuration.

The 256K profile represents the largest configured context
completed in this research series.

It does not establish a universal hardware limit or
validated comprehension across 256K tokens.

## Machine-readable reference data

- [Operating profiles](measurements/operating-profiles.csv)
- [Output timing catalog](measurements/output-timing-catalog.csv)
- [Context scaling measurements](measurements/context-scaling.csv)
- [Measured output scaling](measurements/output-scaling.csv)

### Dataset interpretation

The operating profile dataset preserves the original
single-run context benchmark measurements.

The output timing catalog uses the subsequent repeated
measurements for the Default profile.

Consequently, the Default profile's original 128-token
reference time of 31.8104 seconds differs slightly from
the later median of 31.791682 seconds.

Both measurements are retained for traceability.

The timing catalog provides explicit evidence classifications,
repetition counts, remaining token capacity and an application
accuracy validation flag.

## Supporting research

- [Memory and context scaling](memory-results.md)
- [Sustained inference and recovery](stability-results.md)
- [Output length and execution time](output-scaling.md)
- [Earlier inference benchmarks](benchmark-results.md)
- [Project management extraction evaluation](pm-evaluation-results.md)
- [Model catalog](model-catalog.md)
- [Project roadmap](../ROADMAP.md)
