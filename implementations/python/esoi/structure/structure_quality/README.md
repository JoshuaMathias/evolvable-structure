# Structure quality

**Purpose:** Show those who shape a structure how well it divides its work, and where to improve it next.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Structure quality

Part of [ESOI library's structure tools](../README.md)

## Structure quality (`structure-quality`)

- Out of scope: Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a gate: what it finds informs, and never blocks a change.
- Delegates to: structure-check, structure-budget
- Entry call: `esoi.run("structure-quality", 'docs')`
- Selected implementation: Balanced static scorer (`balanced_static`)
- Metric: Structure quality agreement
- Implemented by: [`implementations/python/esoi/structure/structure_check/rules/structure_quality_rules.py`](../structure_check/rules/structure_quality_rules.py), [`implementations/python/esoi/structure/structure_quality/adopted.py`](adopted.py), [`implementations/python/esoi/structure/structure_quality/assess.py`](assess.py), [`implementations/python/esoi/structure/structure_quality/balance.py`](balance.py), [`implementations/python/esoi/structure/structure_quality/behavior.py`](behavior.py), [`implementations/python/esoi/structure/structure_quality/cochange.py`](cochange.py), [`implementations/python/esoi/structure/structure_quality/compare.py`](compare.py), [`implementations/python/esoi/structure/structure_quality/complexity.py`](complexity.py) and 24 more

### Top implementations of Structure quality

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Balanced static scorer (`balanced_static`) | score 1.00 (49 of 49 cases) | free | selected |
| 2 | File size only (`file_size_only`) | score 0.44 (10 of 49 cases) | free |  |

**How it is scored:** Structure quality agreement. Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be won by improving one quality at the expense of another.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Balanced static scorer | `structure-quality:balanced_static` | The structure is read as it stands, without running it and without a model. Seven qualities of its division (scope, size, coupling, reuse, flow, public surface and kept behavior) are each scored against budgets fixed beforehand, graded by how far a part exceeds its budget, and folded into one number by weights fixed before any structure was scored, so that no single quality can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each quality comes with its worst places named, and a quality that cannot be measured is reported as not measured, never as perfect. | [`interface.py`](interface.py) | selected |
| File size only | `structure-quality:file_size_only` | The structure is read as it stands and scored on size alone: whether each part, and each group of parts, stays within a budget fixed beforehand. | [`interface.py`](interface.py) |  |
| Expert scoping review | `structure-quality:expert_review` | An expert model reads an outline of the structure (its solutions, its parts, their sizes and what each depends on) and judges each quality of its division, naming the worst places in the same form as any other scorer. Each review is paid for, so it is run only with the approval of whoever pays, on a small staged sample first. | [`interface.py`](interface.py) |  |

## Metrics

- Structure quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be won by improving one quality at the expense of another. (leader `balanced_static`, 49 of 49 cases)
- Structure quality agreement fit (`metric-structure-quality-agreement-fit`): Ensures the metric of structure quality measures what its solution needs, as the intent owner judges it.

## Problems

- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.

## Ideals

- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
