# Gate work by tier

A program that must refuse work until an implementation has earned it (a study that may not run a costly metric yet, a release
that waits for tier 4) reads the tiers of a solution's cascade instead of keeping its own list. The tiers are explained in
[choosing by metric](../explanation/choosing-by-metric.md#standard-tiers).

```python
import esoi
from esoi.structure.intent_registry import config

cfg = config.load()                                    # the adopting repository's esoi.toml
esoi.passed_tier(cfg, "evidence-weighting", "bayes")   # 3: the highest tier passed in order, None when none, 99 for final
allowed, why = esoi.tier_allowed(cfg, "evidence-weighting", 4, "bayes")
if not allowed:
    raise PermissionError(why)                         # fail closed: e.g. "tier 4 waits until tier 3 passes; stopped at ..."
for arm, status in esoi.tier_status(cfg, "evidence-weighting").items():
    print(arm, status.passed_label, status.why)        # every implementation with results, each stage passed or why not
```

- An implementation is an arm name or `solution:arm`.
- A solution's cascade is the first linked metric with readable `cascading_conditionals`; with none, `tier_allowed` returns
  `(False, why)` and the others return nothing.
- A tier the cascade does not have is not allowed. Running tier N is allowed when every stage before the first stage of tier N
  passed.
- Record a tier 1 rating with `esoi.record_tier_one(cfg, metric_id, arm, score, judge="ai" | "owner" | "human", by=..., note=...)`.
  The default questions and weights come from `esoi.tier_one_questions(problem_names, ideal_names)`; the score is their weighted
  sum (`esoi.optimization.leaderboard.tiers.tier_one_score`). A person's explicit choice is a rating of 1.
- Policy beyond the cascade (a study clock, a freeze) belongs to the program: it calls `tier_allowed` and adds its own refusals.
