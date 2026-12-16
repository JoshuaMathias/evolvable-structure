# ESOI library's optimization tools

**Vision statement:** The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's optimization tools

This sub-intent is an implementation of the solution `esoi-optimization` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

## How the solutions fit together

Twenty-one solutions together make improvement by metric continuous. Metric refinement holds each metric to its intent owner's own judgement, and has Cascading comparison compare alternative forms of a metric by the owner's ratings, as it compares any implementations. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also measures the deliberately worse implementations that Known-worse implementations supplies, which shows whether a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result freshness, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result freshness judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending. Real measurement settles a case a script can decide with Scripted check, and runs Resource metering to count each case's time, calls and money, Reference-set check to compare a returned set with what was needed, Labelled-answer check to score answers against labelled cases, Pairwise preference where outputs have no pass or fail, and Real-use replay to judge what people really asked. Real measurement folds accuracy, cost and time into one number with weights it takes from Weighing, which decides them from each solution's own ideals and records why, and which refuses to decide when its evidence decides nothing. Cascading comparison holds a part to the whole it serves by consulting Parent confirmation.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measured improvement<br/><i>keep-metric-record</i>"]
    s1["Cascading comparison<br/><i>leaderboard</i>"]
    s2["Real measurement<br/><i>measurement-harness</i>"]
    s3["Metric refinement<br/><i>metric-refinement</i>"]
    s4["Automatic promotion<br/><i>promote-the-winner</i>"]
    s5["Measurement policy<br/><i>when-metrics-are-run</i>"]
    s6["Parent confirmation<br/><i>parent-confirmation</i>"]
    s7["Known-worse implementations<br/><i>discriminating-cases</i>"]
    s8["Labelled-answer check<br/><i>labelled-answer-check</i>"]
    s9["Pairwise preference<br/><i>pairwise-preference</i>"]
    s10["Real-use replay<br/><i>real-use-replay</i>"]
    s11["Reference-set check<br/><i>reference-set-check</i>"]
    s12["Resource metering<br/><i>resource-metering</i>"]
    s13["Scripted check<br/><i>scripted-check</i>"]
    s14["Result freshness<br/><i>know-what-a-result-measures</i>"]
    s15["Public evidence<br/><i>public-evidence</i>"]
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s0
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s2
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s3
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s4
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s15
    s2 -->|"One result for each run, kept with what produced it, and the outcome of each case. The result is the weighted share of cases passed, with its 95 percent interval (valid at every look when sequential stopping is used); also the per-kind shares, how often repeats of a case disagree, and gate breaches"| s0
    s2 -->|"One result for each run, kept with what produced it, and the outcome of each case. The result is the weighted share of cases passed, with its 95 percent interval (valid at every look when sequential stopping is used); also the per-kind shares, how often repeats of a case disagree, and gate breaches"| s4
    s5 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing. Sequential stopping adds whether to continue, the reason it stopped (separated, or spend bound reached), and whether the selection is significant or a best guess"| s0
    s5 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing. Sequential stopping adds whether to continue, the reason it stopped (separated, or spend bound reached), and whether the selection is significant or a best guess"| s2
    s6 -->|"Each implementation's parent result; how often the part's own measure and the parent rank the leaders differently"| s1
    s7 -->|"For each worse implementation, whether the metric rated it lower"| s2
    s8 -->|"Each case's answer and whether it was accepted; confusions by label"| s2
    s9 -->|"Per case, a win for one implementation, a loss, or a tie; how often the two orders disagreed"| s2
    s10 -->|"Each request's verdict by id; the readers' disagreement on tags and, where a model reads the results, its disagreement with a person (from second reading)"| s2
    s11 -->|"Pass or fail per case; needed items missed; forbidden items returned; recall and the share of returned items that were needed, as diagnostics; the readers' disagreement on the lists (from second reading)"| s2
    s12 -->|"Seconds, model calls and money per case, with the machine and its load beside each time; cases over a bound; cases whose repeats fall on both sides of a bound, as unstable"| s2
    s13 -->|"Each script's pass or fail and the clause a failure broke; clauses with no script; regressions"| s2
    s14 -->|"For each result: current or overtaken, the reason naming what changed, and what changed that was judged not to bear on the result"| s0
    s14 -->|"For each result: current or overtaken, the reason naming what changed, and what changed that was judged not to bear on the result"| s5
    s15 -->|"For each alternative and what was measured: a grade, the concerns raised, and the one measurement of one's own that would settle the question"| s5
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Measurement quality](metric_refinement/measurement-quality/README.md) (sub-intent): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- [Alternative exploration](alternative_exploration/README.md) (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- [Exploration yield](alternative_exploration/README.md) (solution with implementations): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- [Measured improvement](keep_metric_record/README.md) (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- [Improvement accounting](keep_metric_record/README.md) (solution with implementations): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.
- [Cascading comparison](leaderboard/README.md) (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- [Determination accuracy](leaderboard/README.md) (solution with implementations and parts below it): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.
- [Real measurement](measurement_harness/README.md) (solution with implementations and parts below it): Measure every implementation as it is truly used.
- [Measurement fidelity](measurement_harness/README.md) (solution with implementations and parts below it): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- [Owner representation](metric_refinement/README.md) (solution with implementations and parts below it): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
- [Automatic promotion](promote_the_winner/README.md) (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- [Promotion soundness](promote_the_winner/README.md) (solution with implementations): Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it.
- [Measurement policy](when_metrics_are_run/README.md) (solution with implementations and parts below it): Spend measurement only where what it teaches is worth its cost.
- [Measurement worth](when_metrics_are_run/README.md) (solution with implementations and parts below it): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Alternative exploration: Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs. | `alternative-exploration` | `esoi admit SOLUTION NAME --why TEXT` | Perspectives taken in turn (`perspectives-in-turn`) | none yet |
| Exploration yield: See the metric's record and cascading conditionals. | `measure-exploration-yield` | no entry declared | none selected | none yet |
| Measured improvement: Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports. | `keep-metric-record` | `esoi.run("keep-metric-record", '.')` | Readings taken by a program (`library-modules`) | none yet |
| Improvement accounting: See the metric's record and cascading conditionals. | `measure-keep-metric-record` | no entry declared | none selected | none yet |
| Cascading comparison: Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is. | `leaderboard` | `esoi.run("leaderboard", '.')` | Highest result, with exact tests of its lead (`margin-leaderboard`) | none yet |
| Determination accuracy: See the metric's record and cascading conditionals. | `measure-ranking-correctness` | no entry declared | none selected | none yet |
| Real measurement: Run each implementation on the same cases, drawn in the shares its dependents meet in real use, through the path they use; pass or fail each case on all that is valued, report the weighted share passed with its interval, and keep each result with what produced it. | `measurement-harness` | `esoi.run("measurement-harness", '.')` | Cases kept beside the implementation (`component-harness`) | none yet |
| Measurement fidelity: See the metric's record and cascading conditionals. | `measure-provenance-completeness` | no entry declared | none selected | none yet |
| Metric refinement: Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ. | `metric-refinement` | `esoi.record_tier_one` | Fit rated by the intent owner (`owner-rated-fit`) | none yet |
| Owner representation: See the metric's record and cascading conditionals. | `measure-owner-representation` | no entry declared | none selected | none yet |
| Automatic promotion: Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required. | `promote-the-winner` | `esoi.run("promote-the-winner", '.')` | Promotion written into the specification (`margin-promotion`) | none yet |
| Promotion soundness: See the metric's record and cascading conditionals. | `measure-promotion-correctness` | no entry declared | none selected | none yet |
| Measurement policy: Place known improvements before measurement, and run a metric only while what may be learned is worth more than its cost, within limits and approvals set beforehand. | `when-metrics-are-run` | `esoi.run("when-metrics-are-run", '.')` | When a decision depends on it (`on-a-decision`) | none yet |
| Measurement worth: See the metric's record and cascading conditionals. | `measure-decisions-backed-by-current-results` | no entry declared | none selected | none yet |
| Parent confirmation: Run the parent's metric with each of the part's leading implementations in place, and take the parent result as that implementation's result. | `parent-confirmation` | `esoi.run("parent-confirmation", ...)` | A stage that requires the parent at the peer floor (`peer-floor`) | none yet |
| Known-worse implementations: Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower. | `discriminating-cases` | `esoi.run("discriminating-cases", '.')` | Naive implementations kept beside the cases (`broken-baselines`) | none yet |
| Metric discrimination: See the metric's record and cascading conditionals. | `measure-case-discrimination` | no entry declared | none selected | none yet |
| Labelled-answer check: Score each answer against its labelled case and the answers accepted for it; for an implementation that learns, split the labelled cases into learn and test parts and score each test part with what learned from the others. | `labelled-answer-check` | no entry declared | none selected | none yet |
| Pairwise preference: Show the reader the two outputs for the same case once in each order, count a win for an implementation only when it is preferred in both orders, and otherwise record a tie. | `pairwise-preference` | no entry declared | none selected | none yet |
| Real-use replay: Replay recorded real requests, tagged by a reader with what each needed, through the implementation inside the deployment, have a reader the deployment's privacy terms allow (a person, or a pinned model with second reading on a sample) read each result against its tag, and keep only ids, tags and verdicts outside the deployment. | `real-use-replay` | no entry declared | none selected | none yet |
| Reference-set check: Compare the returned set with the listed needed items, the forbidden items and the cap, and pass it only when all three hold. | `reference-set-check` | no entry declared | none selected | none yet |
| Resource metering: Meter each case's seconds, model calls and money at committed prices, and fail the case when it exceeds a bound. | `resource-metering` | `esoi.run("resource-metering", ...)` | Call meter and run cost (`call-meter-and-run-cost`) | none yet |
| Scripted check: Write one script per promise and situation, run it with no model where the implementation can neither read nor change it, and check the outcome against the promise. | `scripted-check` | `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})` | Case expectations in expect.py (`expect-checks`) | none yet |
| Weighing: Take the owner's stated priorities, the ideals each part serves, or recorded results against a real outcome; derive weights that sum to 1 by a standard method; keep them with a source that says how they were decided; and refuse, naming the reason, when the evidence is too little to decide. | `weighing-metric-parts` | `esoi.run("weighing-metric-parts", ...)` | Owner comparisons turned into weights (`stated-priorities`) | none yet |
| Weighing fidelity: See the metric's record and cascading conditionals. | `measure-weighing-fidelity` | no entry declared | none selected | none yet |
| Result freshness: Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed. | `know-what-a-result-measures` | `esoi.run("know-what-a-result-measures", '.')` | Changes within what is truly used (`import_closure`) | none yet |
| Currency accuracy: See the metric's record and cascading conditionals. | `measure-staleness-precision` | no entry declared | none selected | none yet |
| Public evidence: Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match one's own, state the reason for each grade, and measure oneself only what the graded evidence cannot settle. | `public-evidence` | `esoi.run("public-evidence", {'evidence': []})` | Grades by visible weights (`graded`) | none yet |
| Evidence grading accuracy: See the metric's record and cascading conditionals. | `measure-public-evidence` | no entry declared | none selected | none yet |

## Problems and ideals

**Problems**

- Results untrusted (`prob-measurements-untrusted`): A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- Simulation compared as real (`prob-simulated-arm-false-loss`): A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- One measurement decides (`prob-one-run-decides-a-ranking`): A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- Selection follows any lead (`prob-any-lead-replaces-the-selected-arm`): The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- Unaccounted improvement (`prob-improvement-unaccounted`): Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- Best implementation not in use (`prob-winner-not-adopted`): An implementation that its solution's metric shows to be better than the selected one is not put into use.
- Measurement at the wrong time (`prob-metrics-run-at-the-wrong-time`): A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- and 1 more: all 11 are in [problems](#problems) of the full specifications below

**Ideals**

- Realized improvement (`ideal-best-available-implementation`): A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- Humble selection (`ideal-metric-chosen-defaults`): No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- Trustworthy evidence (`ideal-trustworthy-evidence`): A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- Faithful measurement (`ideal-faithful-measurement`): The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- Worthwhile measurement (`ideal-timely-affordable-evidence`): A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- Current evidence (`ideal-stale-only-when-measured-changed`): A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

## Metrics and their leaders

- Exploration yield (`metric-exploration-yield`): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- Improvement accounting (`metric-keep-metric-record`): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.: leader `live_record`, 67 of 67 cases
- Determination accuracy (`metric-ranking-correctness`): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.: leader `live_leaderboard`, 57 of 57 cases
- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.: leader `live_harness`, 29 of 29 cases
- Owner representation (`metric-owner-representation`): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
- Promotion soundness (`metric-promotion-correctness`): Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it.: leader `live_promote`, 17 of 17 cases
- Measurement worth (`metric-decisions-backed-by-current-results`): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.: leader `live_checker`, 27 of 27 cases
- Measurement quality (`metric-parent-confirmation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Metric discrimination (`metric-case-discrimination`): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
- Measurement quality (`metric-labelled-answer-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- and 8 more: all 18 are in [metrics](#metrics) of the full specifications below

## Where to go next

- Sub-intent: [Measurement quality](metric_refinement/measurement-quality/README.md): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/optimization/alternative_exploration](alternative_exploration/README.md), [implementations/python/esoi/optimization/keep_metric_record](keep_metric_record/README.md), [implementations/python/esoi/optimization/leaderboard](leaderboard/README.md), [implementations/python/esoi/optimization/measurement_harness](measurement_harness/README.md), [implementations/python/esoi/optimization/metric_refinement](metric_refinement/README.md), [implementations/python/esoi/optimization/promote_the_winner](promote_the_winner/README.md), [implementations/python/esoi/optimization/when_metrics_are_run](when_metrics_are_run/README.md), [implementations/python/esoi/optimization/leaderboard/parent_confirmation](leaderboard/parent_confirmation/README.md), [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](measurement_harness/discriminating_cases/README.md), [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check](measurement_harness/labelled_answer_check/README.md), [implementations/python/esoi/optimization/measurement_harness/pairwise_preference](measurement_harness/pairwise_preference/README.md), [implementations/python/esoi/optimization/measurement_harness/real_use_replay](measurement_harness/real_use_replay/README.md), [implementations/python/esoi/optimization/measurement_harness/reference_set_check](measurement_harness/reference_set_check/README.md), [implementations/python/esoi/optimization/measurement_harness/resource_metering](measurement_harness/resource_metering/README.md), [implementations/python/esoi/optimization/measurement_harness/scripted_check](measurement_harness/scripted_check/README.md), [implementations/python/esoi/optimization/measurement_harness/weighing](measurement_harness/weighing/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures](when_metrics_are_run/know_what_a_result_measures/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence](when_metrics_are_run/public_evidence/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Results untrusted (`prob-measurements-untrusted`): A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- Simulation compared as real (`prob-simulated-arm-false-loss`): A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- One measurement decides (`prob-one-run-decides-a-ranking`): A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- Selection follows any lead (`prob-any-lead-replaces-the-selected-arm`): The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- Unaccounted improvement (`prob-improvement-unaccounted`): Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- Best implementation not in use (`prob-winner-not-adopted`): An implementation that its solution's metric shows to be better than the selected one is not put into use.
- Measurement at the wrong time (`prob-metrics-run-at-the-wrong-time`): A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- Result freshness unknown (`prob-results-stale-when-nothing-measured-changed`): After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.

### Ideals

- Realized improvement (`ideal-best-available-implementation`): A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- Humble selection (`ideal-metric-chosen-defaults`): No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- Trustworthy evidence (`ideal-trustworthy-evidence`): A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- Faithful measurement (`ideal-faithful-measurement`): The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- Worthwhile measurement (`ideal-timely-affordable-evidence`): A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- Current evidence (`ideal-stale-only-when-measured-changed`): A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Alternative exploration: Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs. | `alternative-exploration` | Perspectives taken in turn (`perspectives-in-turn`) | none yet |
| Exploration yield: See the metric's record and cascading conditionals. | `measure-exploration-yield` | none selected | none yet |
| Measured improvement: Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports. | `keep-metric-record` | Readings taken by a program (`library-modules`) | none yet |
| Improvement accounting: See the metric's record and cascading conditionals. | `measure-keep-metric-record` | none selected | none yet |
| Cascading comparison: Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is. | `leaderboard` | Highest result, with exact tests of its lead (`margin-leaderboard`) | none yet |
| Determination accuracy: See the metric's record and cascading conditionals. | `measure-ranking-correctness` | none selected | none yet |
| Real measurement: Run each implementation on the same cases, drawn in the shares its dependents meet in real use, through the path they use; pass or fail each case on all that is valued, report the weighted share passed with its interval, and keep each result with what produced it. | `measurement-harness` | Cases kept beside the implementation (`component-harness`) | none yet |
| Measurement fidelity: See the metric's record and cascading conditionals. | `measure-provenance-completeness` | none selected | none yet |
| Metric refinement: Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ. | `metric-refinement` | Fit rated by the intent owner (`owner-rated-fit`) | none yet |
| Owner representation: See the metric's record and cascading conditionals. | `measure-owner-representation` | none selected | none yet |
| Automatic promotion: Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required. | `promote-the-winner` | Promotion written into the specification (`margin-promotion`) | none yet |
| Promotion soundness: See the metric's record and cascading conditionals. | `measure-promotion-correctness` | none selected | none yet |
| Measurement policy: Place known improvements before measurement, and run a metric only while what may be learned is worth more than its cost, within limits and approvals set beforehand. | `when-metrics-are-run` | When a decision depends on it (`on-a-decision`) | none yet |
| Measurement worth: See the metric's record and cascading conditionals. | `measure-decisions-backed-by-current-results` | none selected | none yet |
| Parent confirmation: Run the parent's metric with each of the part's leading implementations in place, and take the parent result as that implementation's result. | `parent-confirmation` | A stage that requires the parent at the peer floor (`peer-floor`) | none yet |
| Known-worse implementations: Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower. | `discriminating-cases` | Naive implementations kept beside the cases (`broken-baselines`) | none yet |
| Metric discrimination: See the metric's record and cascading conditionals. | `measure-case-discrimination` | none selected | none yet |
| Labelled-answer check: Score each answer against its labelled case and the answers accepted for it; for an implementation that learns, split the labelled cases into learn and test parts and score each test part with what learned from the others. | `labelled-answer-check` | none selected | none yet |
| Pairwise preference: Show the reader the two outputs for the same case once in each order, count a win for an implementation only when it is preferred in both orders, and otherwise record a tie. | `pairwise-preference` | none selected | none yet |
| Real-use replay: Replay recorded real requests, tagged by a reader with what each needed, through the implementation inside the deployment, have a reader the deployment's privacy terms allow (a person, or a pinned model with second reading on a sample) read each result against its tag, and keep only ids, tags and verdicts outside the deployment. | `real-use-replay` | none selected | none yet |
| Reference-set check: Compare the returned set with the listed needed items, the forbidden items and the cap, and pass it only when all three hold. | `reference-set-check` | none selected | none yet |
| Resource metering: Meter each case's seconds, model calls and money at committed prices, and fail the case when it exceeds a bound. | `resource-metering` | Call meter and run cost (`call-meter-and-run-cost`) | none yet |
| Scripted check: Write one script per promise and situation, run it with no model where the implementation can neither read nor change it, and check the outcome against the promise. | `scripted-check` | Case expectations in expect.py (`expect-checks`) | none yet |
| Weighing: Take the owner's stated priorities, the ideals each part serves, or recorded results against a real outcome; derive weights that sum to 1 by a standard method; keep them with a source that says how they were decided; and refuse, naming the reason, when the evidence is too little to decide. | `weighing-metric-parts` | Owner comparisons turned into weights (`stated-priorities`) | none yet |
| Weighing fidelity: See the metric's record and cascading conditionals. | `measure-weighing-fidelity` | none selected | none yet |
| Result freshness: Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed. | `know-what-a-result-measures` | Changes within what is truly used (`import_closure`) | none yet |
| Currency accuracy: See the metric's record and cascading conditionals. | `measure-staleness-precision` | none selected | none yet |
| Public evidence: Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match one's own, state the reason for each grade, and measure oneself only what the graded evidence cannot settle. | `public-evidence` | Grades by visible weights (`graded`) | none yet |
| Evidence grading accuracy: See the metric's record and cascading conditionals. | `measure-public-evidence` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Perspectives taken in turn | `alternative-exploration:perspectives-in-turn` |  |  |
| Search of what others have built | `alternative-exploration:prior-work-search` |  |  |
| Readings taken by a program | `keep-metric-record:library-modules` | [implementations/python/esoi/optimization/keep_metric_record/interface.py::LibraryModules](keep_metric_record/interface.py) |  |
| Highest result, with exact tests of its lead | `leaderboard:margin-leaderboard` | [implementations/python/esoi/optimization/leaderboard/interface.py::MarginLeaderboard](leaderboard/interface.py) |  |
| Lead stated as a probability | `leaderboard:posterior-ranking` |  |  |
| Cases kept beside the implementation | `measurement-harness:component-harness` | [implementations/python/esoi/optimization/measurement_harness/interface.py::ComponentHarness](measurement_harness/interface.py) |  |
| A service made for evaluation | `measurement-harness:external-eval-platform` |  |  |
| Fit rated by the intent owner | `metric-refinement:owner-rated-fit` |  |  |
| Metrics as solutions in a hierarchy of their own | `metric-refinement:metric-hierarchy` |  | [measurement-quality](metric_refinement/measurement-quality/README.md) |
| Promotion written into the specification | `promote-the-winner:margin-promotion` | [implementations/python/esoi/optimization/promote_the_winner/interface.py::MarginPromotion](promote_the_winner/interface.py) |  |
| When a decision depends on it | `when-metrics-are-run:on-a-decision` | [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](when_metrics_are_run/interface.py) |  |
| When a sign of change appears | `when-metrics-are-run:on-drift` |  |  |
| A stage that requires the parent at the peer floor | `parent-confirmation:peer-floor` | [implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py::PeerFloor](leaderboard/parent_confirmation/interface.py) |  |
| Naive implementations kept beside the cases | `discriminating-cases:broken-baselines` | [implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py::BrokenBaselines](measurement_harness/discriminating_cases/interface.py) |  |
| Small changes made automatically | `discriminating-cases:mutation-testing` |  |  |
| Labelled cases scored against accepted answers | `labelled-answer-check:labelled-cases` |  |  |
| Each pair read in both orders | `pairwise-preference:both-orders` |  |  |
| Replay inside the deployment | `real-use-replay:inside-the-deployment` |  |  |
| Needed and forbidden items listed per case | `reference-set-check:listed-items` |  |  |
| Call meter and run cost | `resource-metering:call-meter-and-run-cost` | [implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py::CallMeterAndRunCost](measurement_harness/resource_metering/interface.py) |  |
| Case expectations in expect.py | `scripted-check:expect-checks` | [implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py::ExpectChecks](measurement_harness/scripted_check/interface.py) |  |
| Owner comparisons turned into weights | `weighing-metric-parts:stated-priorities` | [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::StatedPriorities](measurement_harness/weighing/interface.py) |  |
| Ideals served per part | `weighing-metric-parts:ideal-derived` | [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::IdealDerived](measurement_harness/weighing/interface.py) |  |
| Weights fitted to a real outcome | `weighing-metric-parts:outcome-fitted` | [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::OutcomeFitted](measurement_harness/weighing/interface.py) |  |
| Any change overtakes every result | `know-what-a-result-measures:repo_wide` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Changes within the owning part | `know-what-a-result-measures:component_paths` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Changes within what is truly used | `know-what-a-result-measures:import_closure` | [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](when_metrics_are_run/know_what_a_result_measures/staleness.py) |  |
| Grades by visible weights | `public-evidence:graded` | [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](when_metrics_are_run/public_evidence/evidence_grading.py) |  |
| A model's reading of the sources | `public-evidence:model-summary` |  |  |
| Outside results pooled by past agreement | `public-evidence:pooled` |  |  |

### Metrics

- Exploration yield (`metric-exploration-yield`): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.; `none`
- Improvement accounting (`metric-keep-metric-record`): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.; `esoi run keep_metric_record --impl live_record`
- Determination accuracy (`metric-ranking-correctness`): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.; `esoi run rank_implementations --impl live_leaderboard`
- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.; `esoi run measure_implementations --impl live_harness`
- Owner representation (`metric-owner-representation`): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.; `none`
- Promotion soundness (`metric-promotion-correctness`): Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it.; `esoi run promote_the_winner --impl live_promote`
- Measurement worth (`metric-decisions-backed-by-current-results`): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.; `esoi run know_stale_results --impl live_checker`
- Measurement quality (`metric-parent-confirmation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Metric discrimination (`metric-case-discrimination`): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.; `none`
- Measurement quality (`metric-labelled-answer-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-pairwise-preference`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-real-use-replay`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-reference-set-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-resource-metering`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-scripted-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Weighing fidelity (`metric-weighing`): Ensures the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing.; `esoi run weigh_metric_parts --impl stated-priorities; esoi run weigh_metric_parts --impl ideal-derived; esoi run weigh_metric_parts --impl outcome-fitted`
- Currency accuracy (`metric-staleness-precision`): Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.; `esoi run staleness_precision --impl repo_wide; esoi run staleness_precision --impl component_paths; esoi run staleness_precision --impl import_closure`
- Evidence grading accuracy (`metric-public-evidence`): Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.; `esoi run public_evidence --impl graded`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
