# Hold knowledge in context

**Purpose:** Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Hold knowledge in context

Part of [Measurement Quality](../README.md)

## [Hold knowledge in context](README.md) ([`contextual-knowledge`](SPECS.md#contextual-knowledge))

**Approach:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective.

**Application question:** From whose perspective, and in what context, does this hold?

**Out of scope:** Deciding which context is right; contexts are compared by the solution's metric.

- **Problems:**
  - **[Knowledge without its context](../SPECS.md#prob-knowledge-context-unstated):** A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
  - **[Perspectives unrecorded](../SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
  - **[Results untrusted](../../../../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Whole evidence in context](../SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Uses:** [Evolve a data model](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Entry call:** No entry declared
- **Selected implementation:** **[A Context Column in knowledge.csv](SPECS.md#contextual-knowledgecontext-field):** `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation.
- **Metric:** **[Measure measurement quality](SPECS.md#metric-for-hold-knowledge-in-context):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[Measure measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
      - **Parameters:** object: the knowledge rows of an intent, through their perspective and context fields

### Top implementations of Hold knowledge in context

| Implementation | Result | In use |
|---|---|---|
| A Context Column in knowledge.csv (`context-field`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure measurement quality](SPECS.md#metric-for-hold-knowledge-in-context)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[A Context Column in knowledge.csv](SPECS.md#contextual-knowledgecontext-field)** | `contextual-knowledge:context-field` | `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation. | no code yet | selected | [Evolve a data model](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) |

## Metrics

- **[Measure measurement quality](SPECS.md#metric-for-hold-knowledge-in-context):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
