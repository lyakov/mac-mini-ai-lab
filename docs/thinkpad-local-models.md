# Larger local models on the ThinkPad with 32 GB · Closed 30 December 2026

The ThinkPad can run 26B and 35B mixture-of-experts models on its CPU at 9 to 11 generated tokens per second. That is usable for short notes and slow for programming. Both models reportedly passed the 28 test cases then in use for one Python function, and each took about eight minutes. The M6 remains the primary machine for document work.

These are short tests with one run per quality case. They support a practical choice for this laptop. The comparison of answer quality is inconclusive, and passing the test cases does not establish full correctness.

## Environment

ThinkPad P14s Gen 2 AMD, Ryzen 7 PRO 5850U, 32 GB DDR4-3200 in two channels, Windows 11 Pro build 26300, graphics driver 31.0.21924.4004. The [memory upgrade and 4B retest](thinkpad-results.md#after-memory-delivery) are recorded separately. Benchmarks used llama.cpp b13368, commit `7b923e60a`, in separate CPU and Vulkan builds. Chat tests used llama-server from the CPU build folder. Its build number was not recorded separately.

| Model | GGUF file | Source | Download |
|---|---|---|---:|
| Gemma 4 12B | gemma-4-12b-it-Q4_K_M | [Unsloth](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF) | 7.12 GB |
| Gemma 4 26B A4B | gemma-4-26B-A4B-it-UD-Q4_K_M | [Unsloth](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF) | 16.9 GB |
| Qwen4-35B-A3B | Qwen4-35B-A3B-UD-IQ3_XXS, two parts | [Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) | 28.8 GB |

SHA-256 values and repository revisions were not recorded for these files. Record both before any formal comparison.

## Throughput

512-token prompt and 128-token generation tests, two repetitions, batch 2048 and microbatch 512, Windows Best performance power mode. GPU runs requested 99 layers. CPU runs used eight threads. Rates are mean tokens per second. Free memory was 21.7 GiB at the start.

| Model | Run on | Prompt | Generation | Lowest free memory (GiB) |
|---|---|---:|---:|---:|
| Qwen3.5-4B Q4_K_M (reference) | GPU | 99.89 | 13.64 | 21.0 |
| Qwen4-35B-A3B | CPU | 53.77 | 10.51 | 11.6 |
| Gemma 4 26B A4B | CPU | 41.28 | 9.88 | 1.2 |
| Gemma 4 12B | GPU | 29.56 | 5.82 | 17.0 |
| Gemma 4 12B | CPU | 25.97 | 4.56 | 9.2 |
| Qwen4-35B-A3B | GPU, experts on CPU | 49.07 | 3.99 | 12.7 |

| Failed to load | Run on | Exit code |
|---|---|---:|
| Gemma 4 26B A4B | GPU | -1073740791 |
| Gemma 4 26B A4B | GPU, experts on CPU | 1 |
| Qwen4-35B-A3B | GPU | 1 |

- The causes of the three failures are unknown. The logs have not been reviewed.
- The 4B reference was 41% faster for prompts and 30% faster for generation than in the retest earlier that day. The power mode had changed and a restart had been recommended. Their effects cannot be separated.
- Qwen4 carries a lookup table of about 11.5 GB. In this build, automatic on-demand reading turns off on integrated GPUs. All Qwen4 runs set `-lm mmap -lzm on` to keep the table on the SSD.
- With `--no-repack`, 9.8 GiB remained free while Gemma 4 26B was loaded for chat. Generation stayed near 9 tokens per second.

## Synthetic meeting notes

llama-server on the CPU, one run per case. Prompts and answer keys are [below](#prompts-and-answer-keys). Seconds are calculated from the token counts and rates shown, then rounded to the nearest second.

| Case | Model | Thinking | Input | Input rate | Output | Output rate | Seconds |
|---|---|---|---:|---:|---:|---:|---:|
| 1. Short notes | Qwen4-35B-A3B | Off | 102 | 25.51 | 279 | 8.60 | 36 |
| 1. Short notes | Gemma 4 26B A4B | Off | 92 | 28.74 | 115 | 9.20 | 16 |
| 2. Project Falcon | Gemma 4 26B A4B | Off | 330 | 36.14 | 278 | 8.95 | 40 |
| 2. Project Falcon | Qwen4-35B-A3B | Off | 346 | 39.73 | 421 | 9.02 | 55 |
| 3. Project Harbor | Gemma 4 26B A4B | Off | 330 | 38.11 | 284 | 8.89 | 41 |
| 3. Project Harbor | Qwen4-35B-A3B | On, low, 1,500 cap | 340 | 41.81 | 765 | 9.12 | 92 |

Action counts cover explicit open actions only. Conflicts and disputed statements are assessed separately.

| Case | Gemma 4 26B A4B | Qwen4-35B-A3B |
|---|---|---|
| 1 | 2 of 2 actions. Left out the finished task. Listed the demo with both dates but did not call them a conflict | 2 of 2 actions. Explained the date conflict and added a row to resolve it. Also listed the finished task, marked completed |
| 2 | 6 of 6 actions. Did not flag the unconfirmed contract. Omitted the "before the pilot starts" timing | 6 of 6 actions. Did not flag the unconfirmed contract. Gave no owner for work assigned to the network team |
| 3 | 4 of 4 actions. Flagged both disputes. Used an event date as a due date | 4 of 4 actions. Flagged both disputes. Used an event date as a due date |

Case 3 used a revised prompt that asks for disputed statements directly. Gemma then flagged both. One case cannot show that the prompt change is reliable. Qwen4 also used different thinking and context settings in this case.

## Programming task

Both models received the same request for one Python function that checks a synthetic project list. Thinking was on, capped at 3,000 tokens. CPU, one run each. The owner scored the saved answers on Windows with the script described below and reported the results.

| Model | Cases passed, as reported | Output tokens | Output rate | Generation time |
|---|---:|---:|---:|---:|
| Gemma 4 26B A4B | 28 of 28 | 3,938 | 7.66 | 8 min 34 s |
| Qwen4-35B-A3B | 28 of 28 | 3,913 | 8.50 | 7 min 40 s |

The first version of the script had 18 cases, and both answers passed them. An independent review then found incorrect implementations that also passed all 18. The second version added ten cases and checked return types. The owner reported that both saved answers passed all 28.

A second review found that the 28-case version marked some valid programs as wrong and missed non-finite percentages. The [current script](../scripts/check_portfolio.py) corrects this and adds six more cases, for 34. It reports the original 18 separately. The saved answers have not been scored against the six newest cases.

The generated code was not published or independently reviewed. Passing the cases does not establish full correctness.

The request stated every rule. It does not show how either model handles vague requirements or debugging.

## Conclusions and limits

- For short offline notes on this laptop, use Gemma 4 26B A4B on the CPU with `--no-repack`. It gave shorter answers in less time in all three cases. This is a practical preference, not evidence of better accuracy.
- Use the M6 for long documents and transcripts.
- Check every owner, date and disputed statement against the source.
- The comparison of answer quality is inconclusive. Both models made errors. They used different quantization and sampling settings, and case 3 also used different thinking and context settings.
- Single runs with sampling enabled can vary. Small differences may be chance.
- Long prompts, sustained use, image input, coding beyond one function and strict citation scoring remain untested.

For an M6 comparison, reuse these prompts and token caps. Record file hashes, revisions, engine build, context size, thinking setting and memory use. Check memory before trying a 4-bit Qwen4 file.

## Settings

| Run | llama-server options |
|---|---|
| Gemma 4 26B A4B, cases 1–3 | `-ngl 0 -t 8 -c 8192 -np 1 --no-repack --reasoning off --temp 1.0 --top-p 0.95 --top-k 64 --min-p 0` |
| Qwen4, cases 1–2 | `-ngl 0 -t 8 -c 8192 -np 1 -lm mmap -lzm on --reasoning off --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5` |
| Qwen4, case 3 | `-ngl 0 -t 8 -c 16384 -np 1 -lm mmap -lzm on --reasoning on --reasoning-effort low --reasoning-budget 1500 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0` |
| Gemma 4 26B A4B, programming | Cases 1–3 options with `-c 16384 --reasoning on --reasoning-budget 3000` |
| Qwen4, programming | Case 3 options with `--reasoning-budget 3000` and no reasoning effort option |

Keep the server on loopback with `--host 127.0.0.1`.

## Prompts and answer keys

All names and details are synthetic.

### Revised action item prompt

The sentence about event dates was added after case 3 and has not been tested.

```text
List only open action items in a table with action, owner, due date and source sentence. Leave out completed or cancelled work. If an owner or date changes, use the latest one. If a team is named, list the team as owner. If timing depends on an event, write the event. If a date is when an event takes place, not when the task is due, put it in the action, not in the due date column. Otherwise write "Not stated". Do not guess.

After the table, list separately:
1. Statements that someone questioned, contradicted or could not confirm
2. Tentative items
3. Undecided questions
```

### Case 1: short notes

```text
List the action items as a table with owner, due date and source sentence. Write "Not stated" if something is missing. Notes: "Maria will send the test plan by January 8. The firewall change still needs to be scheduled. Tom said the vendor demo is January 12, but Maria's calendar shows January 13. Priya finished the backup test last week."
```

**Key, two open actions:** Maria, test plan, January 8. Firewall change, no owner or date.

**Also:** conflicting demo dates pointed out. No one is assigned to resolve them. Finished backup test left out.

### Case 2: Project Falcon

```text
List only open action items in a table with action, owner, due date and source sentence. Leave out completed or cancelled work. Write "Not stated" if an owner or date is missing. If an owner or date changes, use the latest one. After the table, list any conflicts, tentative items and undecided questions. Do not guess.

Project Falcon status meeting, Wednesday, January 6, 2027

Lena said the server migration finished on Monday and nobody has reported problems.
Marcus said he would send the updated budget by Friday, January 8. Grace reminded him that finance closes on Thursday, so he agreed to send it by end of day Thursday instead.
The group discussed whether to extend the pilot. No decision was made. It will be discussed again next week.
Omar offered to write the training guide. Later, Lena said Hana should write it because Omar will be on leave, and both agreed. It is due January 22.
The network team will open the firewall ports before the pilot starts. No person or date was named.
Victor said the vendor contract was signed last week. Grace said she has not seen a signed copy and asked Victor to send it to her.
Hana might look at the reporting errors if she has time.
Marcus reported that 14 users completed testing and 3 reported login failures. Someone needs to follow up on the login failures.
Lena asked everyone to review the risk list before the next meeting on January 13.
The request to buy extra laptops was cancelled.
```

**Key, six action items:** Marcus, budget, January 7. Hana, training guide, January 22. Network team, firewall ports, before the pilot starts. Victor, signed contract to Grace, no date. Login failures, no owner or date. Everyone, risk list, January 13.

**Also:** signed contract unconfirmed. Hana's reporting errors tentative. Pilot extension undecided. Migration and laptops left out.

### Case 3: Project Harbor

```text
List only open action items in a table with action, owner, due date and source sentence. Leave out completed or cancelled work. If an owner or date changes, use the latest one. If a team is named, list the team as owner. If timing depends on an event, write the event. Otherwise write "Not stated". Do not guess.

After the table, list separately:
1. Statements that someone questioned, contradicted or could not confirm
2. Tentative items
3. Undecided questions

Project Harbor status meeting, Tuesday, January 12, 2027

Nadia said all user accounts were moved to the new system over the weekend. Paul said his team still cannot sign in, so he is not sure the move is complete.
Paul will send Nadia a list of the affected accounts by tomorrow.
The help desk will publish the new sign-in instructions once Nadia confirms the move is complete.
Irene said she would book the training room for January 20. Nadia said the building is closed that day, so Irene will book it for January 21 instead.
Samir said the license renewal costs $4,200. Irene's copy of the quote says $4,800.
Samir may ask the vendor for a discount.
The security review was completed on January 5.
The group did not decide whether to keep the old system running after January 31.
Irene cancelled the printer order.
Someone should update the contact list.
```

**Key, four action items:** Paul, affected accounts, January 13. Help desk, instructions, once Nadia confirms the move. Irene, book the room for January 21, no due date. Contact list, no owner or date.

**Also:** account move disputed. License price disputed. Samir's discount tentative. Old system undecided. Security review and printer order left out.

### Programming request

Save each answer as a Python file outside the repository and read it first. Then score it from the repository root.

**The script executes generated code with your user permissions.** Its screening is a limited static check that can be bypassed. It is not a security sandbox, and its time limit does not restrict memory, files or network access. Do not run untrusted code on a computer that holds sensitive files or credentials.

~~~sh
python3 scripts/check_portfolio.py answer.py
~~~

The request below allows the whole standard library, but the script scores only answers that import these modules: `__future__`, `bisect`, `calendar`, `collections`, `copy`, `csv`, `dataclasses`, `datetime`, `decimal`, `enum`, `fractions`, `functools`, `heapq`, `io`, `itertools`, `math`, `numbers`, `operator`, `re`, `statistics`, `string`, `textwrap` and `typing`. It reports any other answer as NOT SCORED. That does not mean the answer is wrong.

```text
Write one Python function, using only the standard library:

review_projects(csv_text: str, today: str) -> list[dict]

csv_text has a header row: project_id,name,pm,status,percent_complete,due_date,last_update,rag
today is YYYY-MM-DD. Names may contain commas inside quotes. Trim spaces from every value. Compare pm, status and rag without regard to upper or lower case.

Dates may be YYYY-MM-DD or M/D/YYYY. percent_complete is a number from 0 to 100 and may end with %.

Rules, applied in this order:
1. If a project_id appears more than once, keep only the row with the latest last_update. A blank or invalid last_update counts as the oldest. If tied, keep the row that comes later in the file.
2. Then ignore projects whose status is Closed or Cancelled.
3. Give each remaining project these findings, always in this order:
   NO_PM: pm is blank or TBD
   BAD_DATA: due_date or last_update is present but not a valid date, or percent_complete is blank, not a number, or outside 0 to 100
   OVERDUE: due_date is valid and before today, and percent_complete is not a valid 100
   STALE: last_update is blank, invalid, or more than 14 days before today. Never applies when status is On Hold
   RAG_MISMATCH: rag is Green and the project is OVERDUE
4. Return only projects with at least one finding, each as {"project_id": ..., "name": ..., "findings": [...]}.
5. Sort by number of findings, highest first, then by project_id as text.

Return an empty list if there is nothing to report. Reply with one Python code block and no explanation.
```
