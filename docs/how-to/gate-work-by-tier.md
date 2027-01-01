# Gate work by tier

## Tell an AI to pass a tier

Say it in one sentence, with the metric or the solution it measures:

> Pass tier 5 of story-reaches-its-people.

The AI goes on until this command ends with 0, which it does only when that tier and every one before it are passed:

```bash
esoi cascade story-reaches-its-people --tier 5
```

Until then it ends with 1 and says what the tier asks, what is missing and the next command. `--impl NAME` asks about one way in place of any of them, and `--tier final` about the last tier. It reads recorded results and runs nothing, so it costs nothing to ask again.

A way to measure, such as a panel of a hundred simulated people, has no tier 5 for your page: the tier belongs to the metric of what you measure with it. Name the way on that metric's stage (`full-audience [applies=ask-the-people | tier=5 | sample=sample:100 | min-pass-rate=0.9]`). Asked about the way itself, the command names the metrics that use it.

## Measure every feature with the same audience

The feature names the way to measure, never the audience itself. Who the people are is the implementation in use of that one solution, so a change of strategy is made in one place:

1. The audience is a solution, here `ask-the-people`, with one implementation for each audience you consider.
2. If it is in another project, the feature's project [adopts it](adopt-a-solution-from-a-library.md): `[adopts.niche] repo = "../niche"` in `esoi.toml`, and a row in `solutions.csv` with `@niche/ask-the-people` under `adopts`. `esoi check --findings` says when a stage applies a solution that neither this project nor ESOI has.
3. The feature's metric applies it at the tier where it is worth the cost: tier 4 for the feature's own cases, tier 5 for everyone it serves. Then "Pass tier 5 of period review's metric" asks for both. A small change stops at tier 2 or 3.

Each result recorded at such a stage notes which implementation was in use. When another one is selected, the tier counts as not run for every feature that applies it, and `esoi cascade NAME --tier 5` says so. The cheaper tiers stand. Results from before this was noted are judged as they were.

## From a program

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
    raise PermissionError(why)                         # fail closed: e.g. "tier 4 waits until every stage before it passes; ..."
esoi.stage_allowed(cfg, "evidence-weighting", "ten-cases", "bayes")   # a stage that shares its tier with earlier ones
for arm, status in esoi.tier_status(cfg, "evidence-weighting").items():
    print(arm, status.passed_label, status.why)        # every recorded, unarchived implementation, each stage passed or why not
```

What is refused, so a gate built on it fails closed:

- an implementation that is not a recorded implementation of that solution (an unknown name, or a `solution:` prefix naming another
  solution), or that is archived;
- a tier the cascade does not have, or a value that is not a tier;
- a tier or stage before which some stage did not pass. A stage passes only when its accuracy clears an absolute bar
  (`gate=all-pass` or `min-pass-rate`) and its other conditions, so write a bar on every stage that should gate work. A stopped,
  expired or stale result counts as not run. When several stages share a tier, `tier_allowed` answers for the tier's first stage;
  gate each later one with `stage_allowed`.
- a solution whose `authoritative_metric_id` has no readable cascade.

Tier 1: show the rater `esoi.tier_one_brief(cfg, metric_id, arm)` (the scale's construct, object, domain and every level, the metric's
questions with their weights), then record one level and a reason per question with
`esoi.record_tier_one(cfg, metric_id, arm, [(level, reason), ...], judge="ai" | "human", role="owner" | "rater", by=..., note=...,
evidence=...)`. The score is computed from the levels; a bare number is refused, and a row that answers other questions or weights never
counts. Tier 1 passes when the rating that counts has no `n/a`, no answer below the scale's `floor:`, and reaches its `pass:` level
on balance, or on the owner's explicit choice,
`esoi.tier_one_choose(cfg, metric_id, arm, reason, judge=..., by=...)`. Usually an AI acting as the intent owner records `role="owner"`; a person overrides with `judge="human"` (a person's rating is the
owner's unless it says `role="rater"`), which needs `by` and `evidence`. A gate that must not take a person's written claim on trust names a verifier that checks the evidence at its source (a
decision system, a signed commit); with none, a person's rating with `by` and `evidence` counts:

```toml
[tier_one]
verifier = "mypackage.approvals:verify"   # verify(config, row) -> (True, "") or (False, why)
owner = "human"                            # this gate needs a person's decision: an AI's never passes tier 1 or applies a case correction (needs verifier)
```

Or write `by=human` on the cascade's tier 1 stage to require a person there only (it also needs the `verifier`). A configuration the
tiers cannot be read under is refused by `tier_allowed` and `stage_allowed` with the reason, never raised.
 The questions and weights
alone are `esoi.tier_one_solution_questions(loaded_registry, solution_id)`. An explicit choice is `esoi.tier_one_choose`, never a top rating.

Any specification (an intent, problem, ideal, solution, implementation or metric) is rated at tier 1 on the `specification-quality` scale: `esoi.specification_brief(cfg, spec_id, owner_words="")` shows the specification, its links and the template's questions for its type.
`esoi.rate_specification(cfg, spec_id, [(level, reason), ...])` records the rating and `esoi.specification_passes(cfg, spec_id)` returns `(passed, why)`.

`esoi run` applies the same gate itself, on the metric that runs the component: cases of a tier are not run while an earlier
stage has not passed for that implementation, whether the plain command chose them or `--only`, `--sample` or `--failed` named
them. A case belongs to the first stage whose `only:` pattern or `sample:N` set holds it. The refusal names the tier, the stage
that stops it and the command that runs that stage; `--force "GUARD: answer"` runs anyway and records the reason in the row's details.
A stage passes on recorded results, so record a settled tier (`--record`) before running the next. A `real=no` stage on the full
set stays runnable by an implementation that calls no model. Ablation and validity arms are not gated.

Policy beyond the cascade (a study clock, a freeze) belongs to the program: it calls `tier_allowed` and adds its own refusals.
