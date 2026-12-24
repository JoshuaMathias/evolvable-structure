# Label cases

**Purpose:** Let the people who know say what is right in a metric's cases, apart from the labels written first.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Label cases

Part of [intent_registry](../README.md)

## [Label cases](README.md) ([`label-cases`](SPECS.md#label-cases))

**Approach:** Show each case's label and whether a person has looked at it, and record a person's correction or confirmation with where their words are.

**Out of scope:** Deciding what is right (the person's), and measuring an implementation against labels (Check answers against labels).

- **Problems:**
  - **[Labels unverified](SPECS.md#prob-labels-unverified):** The cases a metric scores are labelled once, often by the same AI that is measured, and nobody has looked at whether the labels are right, so the number it gives may measure the labels' mistakes.
- **Ideals:**
  - **[Optimized human value](../../../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Review sheet and corrections](SPECS.md#label-casesreview-sheet-and-corrections):** `esoi labels COMPONENT` prints the sheet, and `--correct CASE --field F --value V --why WHERE --by NAME [--apply]` or `--confirm CASE` records a person's judgement; a rerun uses it.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-label-cases):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a person has looked at the case; how many of those they changed is shown beside it. Holder: code.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/label_cases/labels.py`](labels.py)

### Top implementations of Label cases

| Implementation | Result | In use |
|---|---|---|
| Review sheet and corrections (`review-sheet-and-corrections`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-label-cases)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Review sheet and corrections](SPECS.md#label-casesreview-sheet-and-corrections)** | `label-cases:review-sheet-and-corrections` | `esoi labels COMPONENT` prints the sheet, and `--correct CASE --field F --value V --why WHERE --by NAME [--apply]` or `--confirm CASE` records a person's judgement; a rerun uses it. | [`labels.py`](labels.py) | selected | [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-label-cases):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Problems

- **[Labels unverified](SPECS.md#prob-labels-unverified):** The cases a metric scores are labelled once, often by the same AI that is measured, and nobody has looked at whether the labels are right, so the number it gives may measure the labels' mistakes.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
