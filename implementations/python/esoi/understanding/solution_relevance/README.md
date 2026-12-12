# Solution Relevance

**Purpose:** Name, for any change, candidate or request, the solutions that need their own consideration, so none is skipped.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Solution Relevance

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Solution Relevance (`solution-relevance`)

- Out of scope: Assembling the prompt for each solution (Solution Consideration does that); ranking records rather than solutions (Spec Search does that); deciding what kind of answer a request wants.
- Delegates to: spec-search
- Entry call: `esoi.run("solution-relevance", ...)`
- Selected implementation: Index with links (`index_with_links`)
- Metric: Relevant solutions named, recall first
- Implemented by: [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py), [`implementations/python/esoi/understanding/solution_relevance/relevance_cases.py`](relevance_cases.py), [`implementations/python/evaluation/components/solution_relevance/__init__.py`](../../../evaluation/components/solution_relevance/__init__.py), [`implementations/python/evaluation/components/solution_relevance/build_cases.py`](../../../evaluation/components/solution_relevance/build_cases.py), [`implementations/python/evaluation/components/solution_relevance/cases.json`](../../../evaluation/components/solution_relevance/cases.json), [`implementations/python/evaluation/components/solution_relevance/hand_cases.json`](../../../evaluation/components/solution_relevance/hand_cases.json), [`implementations/python/evaluation/components/solution_relevance/impls/__init__.py`](../../../evaluation/components/solution_relevance/impls/__init__.py), [`implementations/python/evaluation/components/solution_relevance/impls/index_with_links.py`](../../../evaluation/components/solution_relevance/impls/index_with_links.py) and 5 more

### Top implementations of Solution Relevance

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Index with links (`index_with_links`) | score 0.63 (53 of 86 cases) | free | selected |
| 2 | Lexical index (`lexical_index`) | score 0.62 (53 of 86 cases) | free |  |
| 3 | Lexical candidates, then a cheap model (`lexical_then_model`) | score 0.50 (64 of 86 cases) | $0.0001 |  |

1 more compared; the full list is in the results log.

**How it is scored:** Relevant solutions named, recall first. Measures whether, for a change, a candidate or a request, every solution that needed its own consideration is named, and how few that did not, at what cost: on cases mined from a repository's history (a commit's subject in, the solutions whose code it changed out) and hand-labelled cases for requests, outside candidates and bug reports, with a held-out share.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Index with links | `solution-relevance:index_with_links` | The field-weighted lexical hits of the specification index plus the solutions and implementations each hit links to (a linked record scores half of the hit that brought it), summed per solution, keeping those near the best. | [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py) | selected |
| Lexical index | `solution-relevance:lexical_index` | BASELINE: the field-weighted lexical hits of the specification index, each carried to the solution it belongs to. | [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py) |  |
| Cheap model over every solution | `solution-relevance:model_classifier` | PAID: a cheap model reads every solution's one-line summary and the matter, and names the solutions it concerns (the prompt and the reading of the reply are relevance.classification_prompt and relevance.parse_ids; the caller supplies the model). | [`implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py`](../../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Lexical candidates, then a cheap model | `solution-relevance:lexical_then_model` | PAID: the lexical arm's wider candidate list, then a cheap model chooses among those candidates only. | [`implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py`](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |

## Metrics

- Relevant solutions named, recall first (`metric-solution-relevance`): Measures whether, for a change, a candidate or a request, every solution that needed its own consideration is named, and how few that did not, at what cost: on cases mined from a repository's history (a commit's subject in, the solutions whose code it changed out) and hand-labelled cases for requests, outside candidates and bug reports, with a held-out share. (leader `index_with_links`, 53 of 86 cases)
- Whether metric-solution-relevance fits its solution (`metric-solution-relevance-fit`): The intent owner's judgement of whether metric-solution-relevance measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.

## Problems

- The solutions a matter concerns are not named (`prob-relevant-solutions-not-named`): A change, an outside candidate, a request or a bug report concerns some of a project's solutions, and no step of the work names which. A pass is then either broad, judging everything from general knowledge, or narrow by guess, and a solution that needed consideration is skipped.

## Ideals

- No relevant solution skipped (`ideal-no-solution-skipped`): Every solution a matter concerns is named for its own consideration, with few that it does not concern.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
