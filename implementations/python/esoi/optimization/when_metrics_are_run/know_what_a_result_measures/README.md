# Check result freshness

**Purpose:** Tell which results still describe what they measured.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Run metrics when they can change a decision](../README.md) > Check result freshness

Part of [Run metrics when they can change a decision](../README.md)

## [Check result freshness](README.md) ([`know-what-a-result-measures`](SPECS.md#know-what-a-result-measures))

**Approach:** Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed.

**Application question:** What would make you stop trusting an earlier result?

**Out of scope:** Whether an overtaken result is worth renewing; this solution says what is no longer known, not what to do about it. It's also not a judgement of whether a change was an improvement, only of which results can still speak for what is in use.

- **Problems:**
  - **[Result freshness unknown](SPECS.md#prob-results-stale-when-nothing-measured-changed):** After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.
- **Ideals:**
  - **[Current evidence](SPECS.md#ideal-stale-only-when-measured-changed):** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.
- **Uses:** [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](../../keep_metric_record/README.md), [Run metrics when they can change a decision](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("know-what-a-result-measures", '.')`
- **Selected implementation:** **[Changes within What Is Truly Used](SPECS.md#know-what-a-result-measuresimport_closure):** A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-result-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: histories of changes, each with the results measured before them and what each result truly measured. Pass rule: a result is judged rightly when it is kept as current and nothing it measured changed, or reported as overtaken and something did; the value is the share judged rightly across a set of changes. Ensures: Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not. Limits: It weighs a result wrongly kept the same as one wrongly given up; the greater harm of the first is carried only by the pass conditions. Cases written by hand show what each way of judging can and cannot notice, not how often real changes fall in each case. What a result truly measured is itself a person's judgement for each such case. A change in circumstances outside the implementation, such as a service it relies on, is seen only where it is declared.
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/attest.py`](attest.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/code_fingerprint.py`](code_fingerprint.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/git_changes.py`](git_changes.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/import_scan.py`](import_scan.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/import_world.py`](import_world.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/interface.py`](interface.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/ownership_index.py`](ownership_index.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/package_init.py`](package_init.py) and 24 more

### Top implementations of Check result freshness

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Changes within What Is Truly Used (`import_closure`) | 84% (46 of 55 cases) | free | selected |
| 2 | Changes within the Owning Part (`component_paths`) | 62% (34 of 55 cases) | free |  |
| 3 | Any Change Overtakes Every Result (`repo_wide`) | 22% (12 of 55 cases) | free |  |

How sure: the lead of `import_closure` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-check-result-freshness)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Any Change Overtakes Every Result](SPECS.md#know-what-a-result-measuresrepo_wide)** | `know-what-a-result-measures:repo_wide` | Every result is taken to have measured the whole project, the coarsest account of what a result measured. A result is therefore overtaken when anything in the project's measured code or cases changed since it was produced, and the change is named. | [`staleness.py`](staleness.py) |  | none |
| **[Changes within the Owning Part](SPECS.md#know-what-a-result-measurescomponent_paths)** | `know-what-a-result-measures:component_paths` | A result is overtaken when a file changed that the project's map of ownership assigns to the part the result measured, to its cases, or to no part at all. A part the map does not cover is judged as if any change overtook it. | [`staleness.py`](staleness.py) |  | none |
| **[Changes within What Is Truly Used](SPECS.md#know-what-a-result-measuresimport_closure)** | `know-what-a-result-measures:import_closure` | A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused. | [`staleness.py`](staleness.py) | selected | [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-check-result-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `import_closure`, 46 of 55 cases)

## Problems

- **[Result freshness unknown](SPECS.md#prob-results-stale-when-nothing-measured-changed):** After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.

## Ideals

- **[Current evidence](SPECS.md#ideal-stale-only-when-measured-changed):** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

## Where to go next

- Up: [implementations/python/esoi/optimization/when_metrics_are_run](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
