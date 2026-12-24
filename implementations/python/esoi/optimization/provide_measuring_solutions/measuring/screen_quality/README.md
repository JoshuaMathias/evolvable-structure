# Measure screen quality

**Purpose:** Ensures a screen makes sense to the person who meets it before its owner or anyone else is shown it.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../README.md) > [Measuring Solutions](../README.md) > Measure screen quality

Part of [Measuring Solutions](../README.md)

## [Measure screen quality](README.md) ([`measure-screen-quality`](SPECS.md#measure-screen-quality))

**Approach:** Look at each changed screen as the person who meets it for the first time and then as an expert designer, and let no single weakness hide behind the rest.

**Application question:** What design rules apply, what model looks at the screens, and what changed lines mean a screen must be looked at again?

**Out of scope:** Whether the screen works. Whether the work sits in the right place in a structure. Motion, sound and use over time.

- **Problems:**
  - **[A screen that passes and confuses](SPECS.md#prob-screen-passes-and-confuses):** A screen can follow every written rule and pass every script while the person who meets it cannot tell what it is, why it is there or what it wants.
- **Ideals:**
  - **[Self-explaining screens](SPECS.md#ideal-screen-explains-itself):** A screen is good when the person it is for understands it without the person who made it.
- **Uses:** [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Evolve without breaking dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure change quality](../change_quality/README.md), [Provide measuring solutions](../../README.md)
- **Entry call:** `esoi.run("measure-screen-quality", ...)`
- **Selected implementation:** **[Rating after a First Look](SPECS.md#measure-screen-qualitylook-first-then-rate):** One call to a strong model that can see. It first answers as the person, from the pictures, and lists what it could not explain and what is said more than once. Then it rates the three questions with every level defined, told that small faults are normal and that a failing level needs a fault most people would trip on.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-measure-screen-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: pictures of screens with a brief. Accepted answers: whether the screen passes, and for a planted fault which question finds it. Limits: a public page is called sound because many people use it, not because anyone proved it.
- Implemented by: [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/__init__.py`](__init__.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/interface.py`](interface.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/records.py`](records.py), [`implementations/python/esoi/optimization/leaderboard/screen_quality_scale.py`](../../../leaderboard/screen_quality_scale.py)

### Top implementations of Measure screen quality

| Implementation | Result | In use |
|---|---|---|
| Rating after a First Look (`look-first-then-rate`) | not measured | selected |
| Rating Only (`rating-only`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-measure-screen-quality)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rating after a First Look](SPECS.md#measure-screen-qualitylook-first-then-rate)** | `measure-screen-quality:look-first-then-rate` | One call to a strong model that can see. It first answers as the person, from the pictures, and lists what it could not explain and what is said more than once. Then it rates the three questions with every level defined, told that small faults are normal and that a failing level needs a fault most people would trip on. | [`interface.py`](interface.py) | selected | [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Evolve without breaking dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |
| **[Rating Only](SPECS.md#measure-screen-qualityrating-only)** | `measure-screen-quality:rating-only` | The same three questions and levels with no account of the screen first and no word on what counts as a failing fault. | [`interface.py`](interface.py) |  | [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md) |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-measure-screen-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[A screen that passes and confuses](SPECS.md#prob-screen-passes-and-confuses):** A screen can follow every written rule and pass every script while the person who meets it cannot tell what it is, why it is there or what it wants.

## Ideals

- **[Self-explaining screens](SPECS.md#ideal-screen-explains-itself):** A screen is good when the person it is for understands it without the person who made it.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions](../../README.md)
- Intent: [Measuring Solutions](../README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
