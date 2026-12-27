# PM-01 prompt trials

Eight requests used the same Maya and Leon fixture. The six required links included both the proposal and pending approval for the decision. All six field meanings were correct in these trials.

| Variant | Required links found | Seconds | Observation |
|---|---:|---:|---|
| A original | 0/6 | 0.9054 | Omitted citations |
| B explicit rules | 5/6 | 1.5291 | Omitted the proposal |
| C worked example | 6/6 | 1.7894 | Correct six-line answer |
| C repeated | 6/6 | 1.2542 | Identical content, 571/575 tokens cached |
| D JSON | 6/6 | 4.3985 | Exact structured answer |
| E evidence first | 5/6 | 4.7737 | Omitted pending approval |
| F1 review D | 6/6 | 4.9198 | Preserved correct answer |
| F2 review E | 4/6 | 4.2896 | Removed the remaining decision citation |

F timings cover the review request alone. Keep C for readable output experiments. The same-model reviewer failed to repair E. D then missed two field meanings on five new cases. G added a decision taxonomy, separated approval from follow-up status and provided three compact examples. Its fixed overhead was 1,226 tokens. With 256 reserved for output and a 256-token margin, roughly 2,358 source tokens remain at 4,096 context. Recount each rendered prompt.

[Development and holdout comparison](pm-evaluation-results.md)
