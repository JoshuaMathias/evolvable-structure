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
    print(arm, status.passed_label, status.why)        # every recorded, unarchived implementation, each stage passed or why not
```

What is refused, so a gate built on it fails closed:

- an implementation that is not a recorded implementation of that solution (an unknown name, or a `solution:` prefix naming another
  solution), or that is archived;
- a tier the cascade does not have, or a value that is not a tier;
- a tier whose earlier tiers did not all pass. A stage passes only when its result clears an absolute bar (`gate=all-pass` or
  `min-pass-rate`) and its other conditions, so write a bar on every stage that should gate work. A stopped, expired or stale
  result counts as not run.

Tier 1: show the rater `esoi.tier_one_brief(cfg, metric_id, arm)`, then record the score with
`esoi.record_tier_one(cfg, metric_id, arm, score, judge="ai" | "owner" | "human", by=..., note=...)`. The questions and weights
alone are `esoi.tier_one_solution_questions(loaded_registry, solution_id)`. A person's explicit choice is a rating of 1.

Policy beyond the cascade (a study clock, a freeze) belongs to the program: it calls `tier_allowed` and adds its own refusals.
