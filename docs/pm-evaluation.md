# PM evaluation · Proposed acceptance tests

**PM-01 evaluated on synthetic notes.** [Results](pm-evaluation-results.md) · [Holdout review](pm-holdout-results.md). [PM-02A](releases/v0.8.0.md) tested action registers on short synthetic notes. The full 30-minute PM-02 and PM-03 through PM-10 remain untested. Reuse these published cases only for regression checks. Prepare synthetic inputs and freeze the expected answers before running any engine. Give every source line an ID. Include multiple unseen variations per task. Keep one set aside for final evaluation. Use the same fixtures and instructions across configurations.

| Case | Input | Check |
|---|---|---|
| PM-01 | [Maya and Leon](08-inference.md) | Friday proposed, approval pending, Maya sends results by Thursday. Cite each fact |
| PM-02 | 30-minute meeting | Match decisions, actions and quoted speakers |
| PM-03 | 60-minute meeting | Preserve an early decision and late correction with citations |
| PM-04 | Transcript and later email | Distinguish revised dates from proposals |
| PM-05 | Weekly status notes | Report only supported milestones, risks and owners |
| PM-06 | Requirements interview | Trace each requirement to source and flag gaps |
| PM-07 | Dependency log | Separate possible risks from confirmed blockers |
| PM-08 | Executive brief | Preserve unresolved decisions and requested action |
| PM-09 | Scanned table | Match readable cells exactly and mark obscured cells unknown |
| PM-10 | Multiple documents | Cite the correct version and abstain on missing facts |

## Scoring the frozen run

Count each field and source ID pair separately. An explicit statement that nobody was assigned warrants a citation. Silence requires an empty evidence array. Report required links recovered and valid links among all supplied separately. Examine contradictions by reading the source. A matching number alone can support the opposite claim. Keep future precision targets separate from the frozen coverage target.

## Proposed gates

Require zero invented decisions or dates, incorrect action owners, fabricated quotes, speaker errors and silent truncations. Require every requested field, with explicit unknowns allowed only when supported. Count a missing citation as invalid. Target at least 98% valid evidence links across claims requiring support and 95% recall of distinct expected actions for each applicable case. Report numerators and denominators. Mark empty denominators inapplicable.

Check exact quotes and speaker IDs mechanically. Have a separate reviewer judge whether each quote supports the claim and identify missed facts. Record unsupported configurations, empty answers and timeouts. Repetition measures consistency. Report unique fixture counts separately. Do not generalize from one historical transcript.
