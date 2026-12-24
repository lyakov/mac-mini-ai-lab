# PM evaluation · Proposed acceptance tests

**Untested.** Prepare synthetic inputs and freeze the expected answers before running any engine. Give every source line an ID. Include multiple unseen variations per task. Keep one set aside for final evaluation. Use the same fixtures and instructions across configurations.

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

## Proposed gates

Require zero invented decisions or dates, incorrect action owners, fabricated quotes, speaker errors and silent truncations. Require every requested field, with explicit unknowns allowed only when supported. Count a missing citation as invalid. Target at least 98% valid evidence links across claims requiring support and 95% recall of distinct expected actions for each applicable case. Report numerators and denominators. Mark empty denominators inapplicable.

Check exact quotes and speaker IDs mechanically. Have a separate reviewer judge whether each quote supports the claim and identify missed facts. Record unsupported configurations, empty answers and timeouts. Repetition measures consistency. Report unique fixture counts separately. Do not generalize from one historical transcript.
