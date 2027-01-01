# Measure leverage

**Purpose:** Ensures the steps with the most lasting effect are seen as such by whoever decides what to do next.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../README.md) > [Measuring Solutions](../README.md) > Measure leverage

Part of [Measuring Solutions](../README.md)

## [Measure leverage](README.md) ([`measure-leverage`](SPECS.md#measure-leverage))

**Approach:** Rate every candidate against the others on how large, how lasting and how enabling its effect is, and keep urgency out of the rating.

**Application question:** What are you trying to bring about, and what could you do toward it?

**Out of scope:** Dates and urgency. The order of the work. Whether a step was done well.

**Inherited:** knowledge, parameters from content-representation

- **Problems:**
  - **[Leverage goes unjudged](SPECS.md#prob-urgent-crowds-out-leverage):** Nothing judges how much each thing that could be done would change in the long run, so it cannot be weighed against what has a date.
- **Ideals:**
  - **[Greatest difference first](SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Evolve Python code](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Choose the highest leverage step](../../../plan_in_periods/README.md), [Provide measuring solutions](../../README.md)
- **Entry call:** `esoi.run("measure-leverage", ...)`
- **Selected implementation:** **[Rating of All Candidates Together](SPECS.md#measure-leveragerate-all-together):** One call to a model with every candidate listed and every level of the three questions defined, so each is judged against the others. The reply also carries each candidate's reason and next small step.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-measure-leverage):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: a scope's candidates and what matters to its owner. Accepted answer: the candidate ranked first.
- Implemented by: [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/leverage/__init__.py`](__init__.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/leverage/interface.py`](interface.py), [`implementations/python/esoi/optimization/leaderboard/leverage_scale.py`](../../../leaderboard/leverage_scale.py)

### Top implementations of Measure leverage

| Implementation | Result | In use |
|---|---|---|
| Rating of All Candidates Together (`rate-all-together`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-measure-leverage)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rating of All Candidates Together](SPECS.md#measure-leveragerate-all-together)** | `measure-leverage:rate-all-together` | One call to a model with every candidate listed and every level of the three questions defined, so each is judged against the others. The reply also carries each candidate's reason and next small step. | [`interface.py`](interface.py) | selected | [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Evolve Python code](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-measure-leverage):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[Leverage goes unjudged](SPECS.md#prob-urgent-crowds-out-leverage):** Nothing judges how much each thing that could be done would change in the long run, so it cannot be weighed against what has a date.

## Ideals

- **[Greatest difference first](SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions](../../README.md)
- Intent: [Measuring Solutions](../README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
