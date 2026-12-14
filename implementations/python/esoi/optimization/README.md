# ESOI library's optimization tools

**Vision statement:** The best known implementation of every solution is determined by a metric that represents its intent owner, and implementations improve continuously through a pragmatic balance of measurement and immediate improvement.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's optimization tools

This sub-intent is an implementation of the solution `esoi-optimization` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Automation makes measurement cheap enough to compare alternatives no one would have compared by hand, so AI can iterate on a human intent continuously while its owner contributes at the metric. Rating ideas before they are built, and drawing on what others have already measured, could extend optimization to choices made before anything exists.

## How the solutions fit together

Each solution here supplies one thing that continuous improvement by metric needs: alternatives worth comparing, results that can be trusted, measuring only where it is worth its cost, a sound determination of the best, its use by everyone, and an account of what each piece of work changed. Alternative exploration widens what is compared beyond what a solution's contributors already know. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. It shows through Discriminating cases that the metric can tell a better implementation from a worse one. It first asks Measurement policy whether a run is worth its cost, and it keeps each result in the log that Cascading comparison reads. Measurement policy spends effort on measuring only where what is learned is worth more than it costs. It learns from Result currency which results still describe what they measured, and it turns to Public evidence for what others have already measured. Public evidence grades what others report, and it sets each grade beside the standings that Cascading comparison holds. Cascading comparison determines the best implementation of each solution, tier by tier from least to most costly, and says how certain its lead is. Automatic promotion puts that implementation into use for all who depend on the solution. It acts only on a lead that Cascading comparison has determined, and only on results that Real measurement produced on the same cases. Measured improvement directs each piece of work to its solution's next priority and shows what the work changed in the metric. It finds the solution a request serves through Specification search. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Cascading comparison<br/><i>leaderboard</i>"]
    s1["Real measurement<br/><i>measurement-harness</i>"]
    s2["Automatic promotion<br/><i>promote-the-winner</i>"]
    s3["Measurement policy<br/><i>when-metrics-are-run</i>"]
    s4["Discriminating cases<br/><i>discriminating-cases</i>"]
    s5["Result currency<br/><i>know-what-a-result-measures</i>"]
    s6["Public evidence<br/><i>public-evidence</i>"]
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s1
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s2
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s6
    s1 -->|"One result for each run, kept with what produced it, and the outcome of each case"| s2
    s3 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing"| s1
    s4 -->|"For each worse implementation, whether the metric rated it lower"| s1
    s5 -->|"For each result: current or overtaken, the reason naming what changed and which part owns it, and what changed that was judged not to bear on the result"| s3
    s6 -->|"For each candidate and dimension: a grade from A to D, the concerns raised, and the one measurement of one's own that would settle the question. Candidates can be ordered by dimension and compared with one's own results"| s3
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Alternative exploration](alternative_exploration/README.md) (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- [Measured improvement](keep_metric_record/README.md) (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- [Cascading comparison](leaderboard/README.md) (solution with implementations): Determine the best implementation of each solution by its metric.
- [Real measurement](measurement_harness/README.md) (solution with implementations and parts below it): Measure every implementation as it is truly used.
- [Automatic promotion](promote_the_winner/README.md) (solution with implementations): Put the best implementation of each solution into use for all who depend on it.
- [Measurement policy](when_metrics_are_run/README.md) (solution with implementations and parts below it): Spend measurement only where what it teaches is worth its cost.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Alternative exploration: Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and explore only as far as the intention at hand justifies. | `alternative-exploration` | `esoi admit SOLUTION NAME --why TEXT` | Alternatives proposed by contributors (`contributors-propose`) | Exploration yield |
| Measured improvement: Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports. | `keep-metric-record` | `esoi.run("keep-metric-record", '.')` | Readings taken by a program (`library-modules`) | Improvement accounting |
| Cascading comparison: Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, and determine as best the one with the highest result at the latest tier run, stating how certain its lead is. | `leaderboard` | `esoi.run("leaderboard", '.')` | Highest result, with exact tests of its lead (`margin-leaderboard`) | Determination accuracy |
| Real measurement: Run each implementation on the same cases through the path its dependents use, combine all that is valued into one number by weights fixed beforehand, and keep each result with what produced it. | `measurement-harness` | `esoi.run("measurement-harness", '.')` | Cases kept beside the implementation (`component-harness`) | Measurement fidelity |
| Automatic promotion: Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required. | `promote-the-winner` | `esoi.run("promote-the-winner", '.')` | Promotion written into the specification (`margin-promotion`) | Promotion soundness |
| Measurement policy: Place known improvements before measurement, run each metric from its least costly tier, and continue only while what may be learned is worth more than its cost, within limits and approvals set beforehand. | `when-metrics-are-run` | `esoi.run("when-metrics-are-run", '.')` | When a decision depends on it (`on-a-decision`) | Measurement worth |
| Discriminating cases: Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower. | `discriminating-cases` | `esoi.run("discriminating-cases", '.')` | Naive implementations kept beside the cases (`broken-baselines`) | Metric discrimination |
| Result currency: Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed. | `know-what-a-result-measures` | `esoi.run("know-what-a-result-measures", '.')` | Changes within what is truly used (`import_closure`) | Currency accuracy |
| Public evidence: Grade each reported result about a candidate by the independence, openness, scale, recency and comparability of its source, with visible weights, and measure oneself only what the graded evidence cannot settle. | `public-evidence` | `esoi.run("public-evidence", {'evidence': []})` | Grades by visible weights (`graded`) | Evidence grading accuracy |

## Problems and ideals

**Problems**

- Results untrusted (`prob-measurements-untrusted`): A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- Simulation compared as real (`prob-simulated-arm-false-loss`): A result from simulation and a result from real operation are compared as if alike, so what a simulation cannot show, such as real cost, is counted as a difference between implementations.
- One measurement decides (`prob-one-run-decides-a-ranking`): A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- Selection follows any lead (`prob-any-lead-replaces-the-selected-arm`): The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric's result does not move with what the intent owner values, because it measures a substitute that is easier to measure, or cannot tell a better implementation from a worse one.
- Unaccounted improvement (`prob-improvement-unaccounted`): Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- Best implementation not in use (`prob-winner-not-adopted`): An implementation that its solution's metric shows to be better than the selected one is not put into use.
- Measurement at the wrong time (`prob-metrics-run-at-the-wrong-time`): A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- and 1 more: all 11 are in [problems](#problems) of the full record below

**Ideals**

- Realized improvement (`ideal-best-available-implementation`): A better alternative has value only once it is in use, and an improvement is real only once the metric shows it. What is best is sought across all known perspectives, resources and methods, and serves all who depend on the solution.
- Humble selection (`ideal-metric-chosen-defaults`): No one knows beforehand which implementation is best. The metric that a solution's intent owner chose determines it, and what the metric determines is what is used. Familiarity, authorship and effort already spent do not make an implementation better.
- Trustworthy evidence (`ideal-trustworthy-evidence`): A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so honest evidence states its own uncertainty.
- Faithful measurement (`ideal-faithful-measurement`): The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- Worthwhile measurement (`ideal-timely-affordable-evidence`): A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- Current evidence (`ideal-stale-only-when-measured-changed`): A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and says nothing once it has changed. Knowing which is the case is what lets past measurement keep its value.

## Metrics and their leaders

- Exploration yield (`metric-exploration-yield`): Ensures exploration brings a solution alternatives that its contributors would not have considered and that prove worth comparing, for an effort the intention at hand justifies.
- Improvement accounting (`metric-keep-metric-record`): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.: leader `live_record`, 67 of 67 cases
- Determination accuracy (`metric-ranking-correctness`): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.: leader `live_leaderboard`, 57 of 57 cases
- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.: leader `live_harness`, 29 of 29 cases
- Promotion soundness (`metric-promotion-correctness`): Ensures all who depend on a solution use the implementation its metric determines best, and that no selection changes on evidence that does not warrant it.: leader `live_promote`, 17 of 17 cases
- Measurement worth (`metric-decisions-backed-by-current-results`): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.: leader `live_checker`, 16 of 16 cases
- Metric discrimination (`metric-case-discrimination`): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
- Currency accuracy (`metric-staleness-precision`): Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.: leader `import_closure`, 46 of 55 cases
- Evidence grading accuracy (`metric-public-evidence`): Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.: leader `graded`, 11 of 11 cases

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Records beside the code: [implementations/python/esoi/optimization/alternative_exploration](alternative_exploration/README.md), [implementations/python/esoi/optimization/keep_metric_record](keep_metric_record/README.md), [implementations/python/esoi/optimization/leaderboard](leaderboard/README.md), [implementations/python/esoi/optimization/measurement_harness](measurement_harness/README.md), [implementations/python/esoi/optimization/promote_the_winner](promote_the_winner/README.md), [implementations/python/esoi/optimization/when_metrics_are_run](when_metrics_are_run/README.md), [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](measurement_harness/discriminating_cases/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures](when_metrics_are_run/know_what_a_result_measures/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence](when_metrics_are_run/public_evidence/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- Results untrusted (`prob-measurements-untrusted`): A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- Simulation compared as real (`prob-simulated-arm-false-loss`): A result from simulation and a result from real operation are compared as if alike, so what a simulation cannot show, such as real cost, is counted as a difference between implementations.
- One measurement decides (`prob-one-run-decides-a-ranking`): A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- Selection follows any lead (`prob-any-lead-replaces-the-selected-arm`): The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric's result does not move with what the intent owner values, because it measures a substitute that is easier to measure, or cannot tell a better implementation from a worse one.
- Unaccounted improvement (`prob-improvement-unaccounted`): Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- Best implementation not in use (`prob-winner-not-adopted`): An implementation that its solution's metric shows to be better than the selected one is not put into use.
- Measurement at the wrong time (`prob-metrics-run-at-the-wrong-time`): A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- Result's currency unknown (`prob-results-stale-when-nothing-measured-changed`): After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.

### Ideals

- Realized improvement (`ideal-best-available-implementation`): A better alternative has value only once it is in use, and an improvement is real only once the metric shows it. What is best is sought across all known perspectives, resources and methods, and serves all who depend on the solution.
- Humble selection (`ideal-metric-chosen-defaults`): No one knows beforehand which implementation is best. The metric that a solution's intent owner chose determines it, and what the metric determines is what is used. Familiarity, authorship and effort already spent do not make an implementation better.
- Trustworthy evidence (`ideal-trustworthy-evidence`): A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so honest evidence states its own uncertainty.
- Faithful measurement (`ideal-faithful-measurement`): The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- Worthwhile measurement (`ideal-timely-affordable-evidence`): A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- Current evidence (`ideal-stale-only-when-measured-changed`): A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and says nothing once it has changed. Knowing which is the case is what lets past measurement keep its value.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Alternative exploration: Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and explore only as far as the intention at hand justifies. | `alternative-exploration` | Alternatives proposed by contributors (`contributors-propose`) | Exploration yield |
| Measured improvement: Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports. | `keep-metric-record` | Readings taken by a program (`library-modules`) | Improvement accounting |
| Cascading comparison: Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, and determine as best the one with the highest result at the latest tier run, stating how certain its lead is. | `leaderboard` | Highest result, with exact tests of its lead (`margin-leaderboard`) | Determination accuracy |
| Real measurement: Run each implementation on the same cases through the path its dependents use, combine all that is valued into one number by weights fixed beforehand, and keep each result with what produced it. | `measurement-harness` | Cases kept beside the implementation (`component-harness`) | Measurement fidelity |
| Automatic promotion: Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required. | `promote-the-winner` | Promotion written into the specification (`margin-promotion`) | Promotion soundness |
| Measurement policy: Place known improvements before measurement, run each metric from its least costly tier, and continue only while what may be learned is worth more than its cost, within limits and approvals set beforehand. | `when-metrics-are-run` | When a decision depends on it (`on-a-decision`) | Measurement worth |
| Discriminating cases: Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower. | `discriminating-cases` | Naive implementations kept beside the cases (`broken-baselines`) | Metric discrimination |
| Result currency: Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed. | `know-what-a-result-measures` | Changes within what is truly used (`import_closure`) | Currency accuracy |
| Public evidence: Grade each reported result about a candidate by the independence, openness, scale, recency and comparability of its source, with visible weights, and measure oneself only what the graded evidence cannot settle. | `public-evidence` | Grades by visible weights (`graded`) | Evidence grading accuracy |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Alternatives proposed by contributors | `alternative-exploration:contributors-propose` |  |  |
| Perspectives taken in turn | `alternative-exploration:perspectives-in-turn` |  |  |
| Readings taken by a program | `keep-metric-record:library-modules` | [implementations/python/esoi/optimization/keep_metric_record/interface.py::LibraryModules](keep_metric_record/interface.py) |  |
| Values the worker reports | `keep-metric-record:worker-reported` |  |  |
| Highest result, with exact tests of its lead | `leaderboard:margin-leaderboard` | [implementations/python/esoi/optimization/leaderboard/interface.py::MarginLeaderboard](leaderboard/interface.py) |  |
| Probability each is best | `leaderboard:posterior-ranking` |  |  |
| Cases kept beside the implementation | `measurement-harness:component-harness` | [implementations/python/esoi/optimization/measurement_harness/interface.py::ComponentHarness](measurement_harness/interface.py) |  |
| A service made for evaluation | `measurement-harness:external-eval-platform` |  |  |
| Promotion written into the specification | `promote-the-winner:margin-promotion` | [implementations/python/esoi/optimization/promote_the_winner/interface.py::MarginPromotion](promote_the_winner/interface.py) |  |
| A person changes the selection | `promote-the-winner:person-edits-the-records` |  |  |
| When a decision depends on it | `when-metrics-are-run:on-a-decision` | [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](when_metrics_are_run/interface.py) |  |
| After every change | `when-metrics-are-run:on-every-change` |  |  |
| At a fixed interval | `when-metrics-are-run:on-a-schedule` |  |  |
| When a sign of change appears | `when-metrics-are-run:on-drift` |  |  |
| Naive implementations kept beside the cases | `discriminating-cases:broken-baselines` | [implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py::BrokenBaselines](measurement_harness/discriminating_cases/interface.py) |  |
| Small changes made automatically | `discriminating-cases:mutation-testing` |  |  |
| Any change overtakes every result | `know-what-a-result-measures:repo_wide` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Changes within the owning part | `know-what-a-result-measures:component_paths` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Changes within what is truly used | `know-what-a-result-measures:import_closure` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Grades by visible weights | `public-evidence:graded` | [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](when_metrics_are_run/public_evidence/evidence_grading.py) |  |
| A model's reading of the sources | `public-evidence:model-summary` |  |  |

### Metrics

- Exploration yield (`metric-exploration-yield`): Ensures exploration brings a solution alternatives that its contributors would not have considered and that prove worth comparing, for an effort the intention at hand justifies.; `none`
- Improvement accounting (`metric-keep-metric-record`): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.; `esoi run keep_metric_record --impl live_record`
- Determination accuracy (`metric-ranking-correctness`): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.; `esoi run rank_implementations --impl live_leaderboard`
- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.; `esoi run measure_implementations --impl live_harness`
- Promotion soundness (`metric-promotion-correctness`): Ensures all who depend on a solution use the implementation its metric determines best, and that no selection changes on evidence that does not warrant it.; `esoi run promote_the_winner --impl live_promote`
- Measurement worth (`metric-decisions-backed-by-current-results`): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.; `esoi run know_stale_results --impl live_checker`
- Metric discrimination (`metric-case-discrimination`): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.; `none`
- Currency accuracy (`metric-staleness-precision`): Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.; `esoi run staleness_precision --impl repo_wide; esoi run staleness_precision --impl component_paths; esoi run staleness_precision --impl import_closure`
- Evidence grading accuracy (`metric-public-evidence`): Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.; `esoi run public_evidence --impl graded`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
