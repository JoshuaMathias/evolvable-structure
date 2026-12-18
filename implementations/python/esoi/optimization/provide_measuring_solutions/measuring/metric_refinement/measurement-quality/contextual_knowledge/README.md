# Contextual knowledge

**Purpose:** Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Contextual knowledge

Part of [Measurement quality](../README.md)

## [Contextual knowledge](README.md) (`contextual-knowledge`)

**Approach:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective.

**Application question:** From whose perspective, and in what context, does this hold?

**Out of scope:** Deciding which context is right; contexts are compared by the solution's metric.

- **Entry call:** No entry declared
- **Selected implementation:** **[A context column in knowledge.csv](SPECS.md#contextual-knowledgecontext-field):** `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation.
- **Metric:** **[Measurement quality](SPECS.md#metric-for-contextual-knowledge):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
      - **Parameters:** object: the knowledge rows of an intent, through their perspective and context fields

### Top implementations of Contextual knowledge

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-contextual-knowledge)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[A context column in knowledge.csv](SPECS.md#contextual-knowledgecontext-field)** | `contextual-knowledge:context-field` | `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation. | no code yet | selected | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-contextual-knowledge):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
