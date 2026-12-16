# solution_consideration

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > solution_consideration

Part of [ESOI library's understanding tools](../README.md)

## Solution consideration (`solution-consideration`)

Inform every judgement about a solution with what that solution has already learned.

- Out of scope: Reaching the verdict; this solution prepares what whoever judges reads, and they decide. It's also not the choice of which solutions a matter concerns.
- Delegates to: solution-relevance
- Entry call: `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})`
- Selected implementation: Network by closeness (`network_tiered`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/structure_check/rules/consideration_rules.py`](../../structure/structure_check/rules/consideration_rules.py), [`implementations/python/esoi/understanding/solution_consideration/experiments.py`](experiments.py), [`implementations/python/esoi/understanding/solution_consideration/fan_out.py`](fan_out.py), [`implementations/python/esoi/understanding/solution_consideration/investigations.py`](investigations.py), [`implementations/python/esoi/understanding/solution_consideration/knowledge.py`](knowledge.py), [`implementations/python/esoi/understanding/solution_consideration/knowledge_template.py`](knowledge_template.py), [`implementations/python/esoi/understanding/solution_consideration/network_specs.py`](network_specs.py), [`implementations/python/esoi/understanding/solution_consideration/solution_prompt.py`](solution_prompt.py) and 18 more

### Top implementations of Solution consideration

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Network by closeness (`network_tiered`) | score 1.00 (22 of 22 cases) | free | selected |
| 2 | No knowledge included (`no_knowledge`) | score 0.68 (12 of 22 cases) | free |  |
| 3 | All knowledge included (`all_knowledge`) | score 0.68 (12 of 22 cases) | free |  |

1 more compared; the full list is in the results log.

**How it is scored:** Consideration soundness. Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Consideration soundness (`measure-solution-consideration`)

Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Metric fit (`measure-solution-consideration-fit`)

Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Network by closeness | `solution-consideration:network_tiered` | A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out. | [`fan_out.py`](fan_out.py) | selected |
| Specification alone | `solution-consideration:definition_only` | The solution's own specification and nothing connected to it, cut to the attention allowed. | [`definition_only.py`](../../../evaluation/components/solution_consideration/impls/definition_only.py) |  |
| All knowledge included | `solution-consideration:all_knowledge` | A briefing drawn from the solution's network of specifications, with every knowledge item of the solution written into it, those contradicted or expired labelled as such. | [`all_knowledge.py`](../../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  |
| No knowledge included | `solution-consideration:no_knowledge` | A briefing drawn from the solution's network of specifications, with no knowledge item of the solution. | [`no_knowledge.py`](../../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  |

## Metrics

- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. (leader `network_tiered`, 22 of 22 cases)
- Metric fit (`metric-solution-consideration-fit`): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.

## Problems

- Uninformed judgement (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.

## Ideals

- Informed judgement (`ideal-each-solution-considered`): A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
