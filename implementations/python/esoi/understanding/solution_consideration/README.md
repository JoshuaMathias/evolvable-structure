# Solution consideration

**Purpose:** Inform every judgement about a solution with what that solution has already learned.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Solution consideration

Part of [ESOI library's understanding tools](../README.md)

## Solution consideration (`solution-consideration`)

- Out of scope: The judgement itself; this solution prepares what informs it, and whoever considers decides. It's also not the choice of which solutions a matter concerns.
- Delegates to: solution-relevance, spec-search
- Entry call: `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})`
- Selected implementation: Network by tiers (`network_tiered`)
- Metric: Consideration soundness
- Implemented by: [`implementations/python/esoi/structure/structure_check/rules/consideration_rules.py`](../../structure/structure_check/rules/consideration_rules.py), [`implementations/python/esoi/understanding/solution_consideration/experiments.py`](experiments.py), [`implementations/python/esoi/understanding/solution_consideration/fan_out.py`](fan_out.py), [`implementations/python/esoi/understanding/solution_consideration/investigations.py`](investigations.py), [`implementations/python/esoi/understanding/solution_consideration/knowledge.py`](knowledge.py), [`implementations/python/esoi/understanding/solution_consideration/network_records.py`](network_records.py), [`implementations/python/esoi/understanding/solution_consideration/solution_prompt.py`](solution_prompt.py), [`implementations/python/evaluation/components/consideration_verdicts/__init__.py`](../../../evaluation/components/consideration_verdicts/__init__.py) and 17 more

### Top implementations of Solution consideration

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Network by tiers (`network_tiered`) | score 1.00 (22 of 22 cases) | free | selected |
| 2 | No knowledge included (`no_knowledge`) | score 0.68 (12 of 22 cases) | free |  |
| 3 | All knowledge included (`all_knowledge`) | score 0.68 (12 of 22 cases) | free |  |

1 more compared; the full list is in the results log.

**How it is scored:** Consideration soundness. Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Network by tiers | `solution-consideration:network_tiered` | A consideration is assembled from the network of specifications in tiers of closeness: first the solution's definition, its recorded results and current selection; then its metric, problems, ideals, queued findings and implementations; then its parent in brief, its children and dependencies by purpose and interface, and its dependents by what they rely on. A solution with children adds how they combine. The tiers fill a size budget in order, what is cut is named, and knowledge items are offered beside the consideration for the situation to choose from. | [`fan_out.py`](fan_out.py) | selected |
| Specification alone | `solution-consideration:definition_only` | The solution's own specification and nothing connected to it, cut to the budget. | [`definition_only.py`](../../../evaluation/components/solution_consideration/impls/definition_only.py) |  |
| All knowledge included | `solution-consideration:all_knowledge` | The consideration formed from the network, with every knowledge item of the solution written into it and those no longer active labelled. | [`all_knowledge.py`](../../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  |
| No knowledge included | `solution-consideration:no_knowledge` | The consideration formed from the network, with no knowledge item of the solution. | [`no_knowledge.py`](../../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  |

## Metrics

- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. (leader `network_tiered`, 22 of 22 cases)
- Fit of consideration soundness (`metric-solution-consideration-fit`): Ensures the metric Consideration soundness measures what its solution exists to achieve, as the intent owner judges it.

## Problems

- Broad consideration (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad consideration, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.

## Ideals

- Informed judgement (`ideal-each-solution-considered`): Each solution is an area that deserves its own depth of focus, and what it has specified, measured and learned is the expertise that makes that depth possible. Each level of a hierarchy is a distinct scope, with value of its own in how its parts combine.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
