# structure_quality

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > structure_quality

Part of [ESOI library's structure tools](../README.md)

## Division quality (`structure-quality`)

Show those who shape a structure how well it divides its work, and where to improve it next.

- Out of scope: Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a rule that stops a change: the number informs those who decide.
- Delegates to: structure-check
- Entry call: `esoi.run("structure-quality", 'docs')`
- Selected implementation: Balanced read-only scorer (`balanced_static`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/structure_check/rules/structure_quality_rules.py`](../structure_check/rules/structure_quality_rules.py), [`implementations/python/esoi/structure/structure_quality/adopted.py`](adopted.py), [`implementations/python/esoi/structure/structure_quality/assess.py`](assess.py), [`implementations/python/esoi/structure/structure_quality/balance.py`](balance.py), [`implementations/python/esoi/structure/structure_quality/behavior.py`](behavior.py), [`implementations/python/esoi/structure/structure_quality/cochange.py`](cochange.py), [`implementations/python/esoi/structure/structure_quality/compare.py`](compare.py), [`implementations/python/esoi/structure/structure_quality/complexity.py`](complexity.py) and 24 more

### Top implementations of Division quality

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Balanced read-only scorer (`balanced_static`) | score 1.00 (49 of 49 cases) | free | selected |
| 2 | Size only (`file_size_only`) | score 0.44 (10 of 49 cases) | free |  |

**How it is scored:** Division quality agreement. Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Division quality agreement (`measure-structure-quality-agreement`)

Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Balanced read-only scorer | `structure-quality:balanced_static` | The structure is read as it stands, without running it and without AI. Seven measures of its division are taken: scope (one purpose for each part), size, coupling (what parts depend on beyond what is declared), reuse (repetition between parts), flow (whether parts call each other as the specifications say), public surface (whether what a part offers to others is used) and kept behavior. Each is scored against limits fixed beforehand, graded by how far a part exceeds its limit, and folded into one number by weights fixed before any structure was scored, so that no single measure can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each measure comes with its worst places named, and one that cannot be taken is reported as not measured, never as perfect. | [`interface.py`](interface.py) | selected |
| Size only | `structure-quality:file_size_only` | The structure is read as it stands and scored on one quality, size, which is given the whole weight beforehand: whether each part, and each group of parts, stays within a budget fixed beforehand. | [`interface.py`](interface.py) |  |
| Expert AI review | `structure-quality:expert_review` | An AI model with expert knowledge of design reads an outline of the structure (its solutions, its parts, their sizes and what each depends on) and judges each quality of its division, naming the worst places in the same form as any other scorer. | [`interface.py`](interface.py) |  |

## Metrics

- Division quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another. (leader `balanced_static`, 49 of 49 cases)

## Problems

- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.

## Ideals

- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
