# Measure change quality

**Purpose:** Ensures a change holds the rules that apply to it, and that whoever makes it knows them first.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../README.md) > [Measuring Solutions](../README.md) > Measure change quality

Part of [Measuring Solutions](../README.md)

## [Measure change quality](README.md) ([`measure-change-quality`](SPECS.md#measure-change-quality))

**Approach:** Find what applies to a change from its files, hand that over before the work, and judge the work by the same finding.

**Application question:** Which rules is your judge right about often enough to stop work with?

**Out of scope:** Choosing or writing the rules. Whether the change does what was asked. How the work is carried out.

- **Problems:**
  - **[A rule that is written and not met](SPECS.md#prob-rule-known-and-not-met):** The rules that apply to a change are written down somewhere, and whoever makes the change is not told which they are, so a fault that a rule already forbids is made again.
- **Ideals:**
  - **[Foretold judgement](SPECS.md#ideal-told-what-it-is-judged-by):** Work goes well when those who do it are told beforehand exactly what it will be judged by, and nothing that does not concern it.
- **Uses:** [Search specifications](../../../../understanding/spec_search/README.md), [Measure structure fit](../structure_fit/README.md), [Measure screen quality](../screen_quality/README.md), [Map parts to purposes](../../../../structure/ownership_map/README.md), [Evolve without breaking dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Provide measuring solutions](../../README.md)
- **Entry call:** `esoi.run("measure-change-quality")`
- **Selected implementation:** **[Each Rule, Then Together](SPECS.md#measure-change-qualityeach-rule-then-together):** A model reads the rules in one call and says of each whether it holds, is broken, or cannot be seen, naming the words that break it. Code then makes one result with the measures already made.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-measure-change-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled work: sound and poor. Accepted answers: whether each rule holds. Limits: a house rule says little about work made elsewhere.
- Implemented by: [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/change_quality/__init__.py`](__init__.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/change_quality/interface.py`](interface.py), [`implementations/python/esoi/understanding/spec_search/change_selection.py`](../../../../understanding/spec_search/change_selection.py)

### Top implementations of Measure change quality

| Implementation | Result | In use |
|---|---|---|
| Each Rule, Then Together (`each-rule-then-together`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-measure-change-quality)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Each Rule, Then Together](SPECS.md#measure-change-qualityeach-rule-then-together)** | `measure-change-quality:each-rule-then-together` | A model reads the rules in one call and says of each whether it holds, is broken, or cannot be seen, naming the words that break it. Code then makes one result with the measures already made. | [`interface.py`](interface.py) | selected | [Search specifications](../../../../understanding/spec_search/README.md), [Measure structure fit](../structure_fit/README.md), [Measure screen quality](../screen_quality/README.md), [Map parts to purposes](../../../../structure/ownership_map/README.md), [Evolve without breaking dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-measure-change-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[A rule that is written and not met](SPECS.md#prob-rule-known-and-not-met):** The rules that apply to a change are written down somewhere, and whoever makes the change is not told which they are, so a fault that a rule already forbids is made again.

## Ideals

- **[Foretold judgement](SPECS.md#ideal-told-what-it-is-judged-by):** Work goes well when those who do it are told beforehand exactly what it will be judged by, and nothing that does not concern it.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions](../../README.md)
- Intent: [Measuring Solutions](../README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
