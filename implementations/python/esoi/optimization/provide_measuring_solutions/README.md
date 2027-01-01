# Provide measuring solutions

**Purpose:** Give every metric a measuring solution to apply, found in one place apart from the solution it measures.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Provide measuring solutions

Part of [Pragmatic Optimization](../README.md)

## [Provide measuring solutions](README.md) ([`provide-measuring-solutions`](SPECS.md#provide-measuring-solutions))

**Approach:** Hold every measuring solution in one hierarchy, and have each metric apply one with its own parameters instead of writing a measure of its own.

**Application question:** What do you want to be able to tell is going well?

**Out of scope:** Deciding whether a measure is good, which belongs to the measures of the measuring solutions, and running a metric.

- **Problems:**
  - **[Measure restated per metric](measuring/SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Metric measures a stand-in](../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Faithful measurement](../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Trustworthy evidence](../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Measure defined once](measuring/SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Uses:** [Refine metrics toward owner value](measuring/metric_refinement/README.md), [Apply philosophy](../../standards/apply_philosophy/README.md), [Evolve without breaking dependents](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents), [Measure exploration yield](measuring/SPECS.md#measure-exploration-yield), [Measure metric discrimination](measuring/SPECS.md#measure-case-discrimination), [Reproduce results from kept records](measuring/SPECS.md#measure-provenance-completeness), [Measure application effort](measuring/SPECS.md#measure-adoption-effort), [Measure intent fidelity](measuring/SPECS.md#measure-intent-fidelity), [Measure evolvability](measuring/SPECS.md#measure-evolvability), [Measure intent owner value efficiency](measuring/SPECS.md#measure-intent-owner-value-efficiency), [Measure contribution reach](measuring/SPECS.md#measure-contribution-reach), [Measure structure return for cost](measuring/SPECS.md#measure-structure-cost-against-catches), [Measure steps followed](measuring/SPECS.md#measure-steps-followed), [Measure solution applicability](measuring/SPECS.md#measure-solution-applicability), [Measure a count against a target](measuring/SPECS.md#measure-count-against-target), [Measure the share of tries that turned out right](measuring/SPECS.md#measure-success-share), [Measure days done in a row](measuring/SPECS.md#measure-daily-streak), [Measure an outcome reached by a date](measuring/SPECS.md#measure-outcome-by-date), [Rate a field against its definition](measuring/SPECS.md#measure-field-rating), [Measure perspective coverage](measuring/SPECS.md#measure-perspective-coverage), [Measure structure completeness](measuring/SPECS.md#measure-structure-completeness), [Measure by an agent trial](measuring/SPECS.md#measure-by-agent-trial), [Measure from a perspective](measuring/SPECS.md#measure-by-perspective), [Compare with alternatives](measuring/SPECS.md#compare-with-alternatives), [Ask skeptics to try it](measuring/SPECS.md#ask-skeptics-to-try-it), [Measure scientific utility](measuring/SPECS.md#measure-scientific-utility), [Measure fit with theory](measuring/SPECS.md#measure-fit-with-theory), [Measure idea quality](measuring/SPECS.md#measure-idea-quality), [Measure artifact quality](measuring/SPECS.md#measure-artifact-quality), [Measure primary use](measuring/SPECS.md#measure-primary-use), [Measure diverse perspectives](measuring/SPECS.md#measure-diverse-perspectives), [Measure comprehensive perspectives](measuring/SPECS.md#measure-comprehensive-perspectives), [Measure scaled robustness](measuring/SPECS.md#measure-scaled-robustness), [Measure reality](measuring/SPECS.md#measure-reality), [Measure change quality](measuring/change_quality/README.md), [Measure leverage](measuring/leverage/README.md), [Measure screen quality](measuring/screen_quality/README.md), [Measure structure fit](measuring/structure_fit/README.md)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Measuring Solutions](measuring/README.md):** Every measuring solution is held in this one hierarchy, with Measurement quality as the sub-intent that refines them. A metric of any intent names one of its solutions and gives parameters, and the solution's own specification says what each parameter means.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-provide-measuring-solutions):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every metric names a measuring solution that exists; every measuring solution is in the measuring hierarchy. Scripts: one script reads every metrics file.

### Top implementations of Provide measuring solutions

| Implementation | Result | In use |
|---|---|---|
| Measuring Solutions (`measuring`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-provide-measuring-solutions)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Measuring Solutions](measuring/README.md)** (sub-intent): Every metric applies a measuring solution with its own parameters, and no measure is written twice.
- **[Measure change quality](measuring/change_quality/README.md)** (solution with implementations): Ensures a change holds the rules that apply to it, and that whoever makes it knows them first.
- **[Measure leverage](measuring/leverage/README.md)** (solution with implementations): Ensures the steps with the most lasting effect are seen as such by whoever decides what to do next.
- **[Refine metrics toward owner value](measuring/metric_refinement/README.md)** (solution with implementations and parts below it): Refine each metric toward what its intent owner values.
- **[Measure screen quality](measuring/screen_quality/README.md)** (solution with implementations): Ensures a screen makes sense to the person who meets it before its owner or anyone else is shown it.
- **[Measure structure fit](measuring/structure_fit/README.md)** (solution with implementations): Ensures a metric prefers the work that later progress can build on.

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-provide-measuring-solutions):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
