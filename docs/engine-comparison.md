# Engine comparison · Results template

**Planned. No comparative scores yet.** Keep [controlled and practical runs](engine-evaluation.md) in separate tables. Duplicate this template per workload and storage device.

| Engine | Model and revision | Case | Completed / attempted | Median wall time and range | Peak memory / swap change | Gate result |
|---|---|---|---|---|---|---|
| llama.cpp | Pending matched run | — | — | — | — | Untested |
| MLX-LM | Pending | — | — | — | — | Untested |
| Magnitude | Pending | — | — | — | — | Untested |
| Strata | Pending | — | — | — | — | Untested |

Link each row to its model record, settings and sanitized evidence. Record first-token latency, generation rate, physical reads and failures alongside the table. Never score unavailable measurements as zero or discard failed attempts.

## Proposed decision rule

Reject configurations that fail privacy, storage, memory or [PM gates](pm-evaluation.md). Leave incomplete evidence unranked. For eligible configurations use 0–100 points per category, multiply by the weight and sum. Agree on fixed task budgets and applicable checklists before testing.

| Category | Weight | Measurement |
|---|---:|---|
| Accuracy and attribution | 35% | Percentage of reviewed claims supported and correctly attributed |
| Completeness | 20% | Percentage of expected facts and instruction checks satisfied |
| End-to-end time | 15% | 100 × fastest eligible median / candidate median |
| Memory | 10% | 100 × lowest eligible peak process memory / candidate peak |
| Reliability | 10% | Percentage of attempts completed without error |
| Maintenance | 5% | Percentage of install, pin, restart and rollback checks passed |
| Storage | 5% | 100 × smallest eligible persistent footprint / candidate footprint |

Compare within the same task and test category. Report ties and uncertainty when variation obscures differences. Recommend a specialist only for demonstrated benefits. Document any speed versus quality tradeoff in [decisions](decisions.md). Keep llama.cpp as default pending a separate decision.
