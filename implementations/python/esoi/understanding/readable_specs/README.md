# readable_specs

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > readable_specs

Part of [ESOI library's understanding tools](../README.md)

## Readable specifications (`readable-specs`)

Display an intent specification for people to understand at a glance.

- Out of scope: Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not where a specification is corrected, nor a person's own account of the intent, which is kept apart from the generated pages and left as written.
- Delegates to: intent-registry, review-tracker, specification-correction
- Entry call: `esoi.run("readable-specs", '.')`
- Selected implementation: At a glance, full specification below (`at_a_glance`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/structure_check/check.py`](../../structure/structure_check/check.py), [`implementations/python/esoi/structure/structure_check/coherence.py`](../../structure/structure_check/coherence.py), [`implementations/python/esoi/structure/structure_check/coherence_code_evidence.py`](../../structure/structure_check/coherence_code_evidence.py), [`implementations/python/esoi/structure/structure_check/coherence_diagram.py`](../../structure/structure_check/coherence_diagram.py), [`implementations/python/esoi/structure/structure_check/coherence_paragraph.py`](../../structure/structure_check/coherence_paragraph.py), [`implementations/python/esoi/structure/structure_check/coherence_specs.py`](../../structure/structure_check/coherence_specs.py), [`implementations/python/esoi/structure/structure_check/ratchet.py`](../../structure/structure_check/ratchet.py), [`implementations/python/esoi/structure/structure_check/rules/entry_rules.py`](../../structure/structure_check/rules/entry_rules.py) and 51 more

### Top implementations of Readable specifications

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_readme` | 100% (10 of 10 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Page fidelity. Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Page fidelity (`measure-readme-fidelity`)

Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Understanding at a glance (`measure-readme-glanceability`)

Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Whole specification in order | `readable-specs:full_page` | A page wherever an intent's specifications are kept states what the intent is and, in one paragraph, how its solutions fit together, and then gives every problem, ideal, solution, implementation and metric in full, one type after another. | [`interface.py`](interface.py) |  |
| At a glance, full specification below | `readable-specs:at_a_glance` | The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full. | [`interface.py`](interface.py) | selected |
| Compact page of links | `readable-specs:links_page` | The page holds the intent's name, its vision statement and links: to each sub-intent, the parent intent, the top of the repository and each file of specifications with its count. | [`interface.py`](interface.py) |  |

## Metrics

- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. (leader `live_readme`, 10 of 10 cases)
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next. (leader `at_a_glance`, 2 of 4 cases)

## Problems

- Specifications unreadable at a glance (`prob-specs-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.

## Ideals

- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
