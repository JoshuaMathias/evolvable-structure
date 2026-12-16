# ESOI library's optimization tools

**Vision statement:** The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's optimization tools

This sub-intent is an implementation of the solution `esoi-optimization` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

## How the solutions fit together

Twenty-one solutions together make improvement by metric continuous. Metric refinement holds each metric to its intent owner's own judgement, and has Cascading comparison compare alternative forms of a metric by the owner's ratings, as it compares any implementations. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also measures the deliberately worse implementations that Known-worse implementations supplies, which shows whether a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result freshness, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result freshness judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending. Real measurement settles a case a script can decide with Scripted check, and runs Resource metering to count each case's time, calls and money, Reference-set check to compare a returned set with what was needed, Labelled-answer check to score answers against labelled cases, Pairwise preference where outputs have no pass or fail, and Real-use replay to judge what people really asked. Real measurement folds accuracy, cost and time into one number with weights it takes from Weighing, which turns the priorities that Measurement philosophy decides for each solution's metric into weights, records why, and refuses to decide when its evidence decides nothing. Cascading comparison holds a part to the whole it serves by consulting Parent confirmation.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Measured improvement<br/>(keep-metric-record)"]
    s1["Cascading comparison<br/>(leaderboard)"]
    s2["Real measurement<br/>(measurement-harness)"]
    s3["Metric refinement<br/>(metric-refinement)"]
    s4["Automatic promotion<br/>(promote-the-winner)"]
    s5["Measurement policy<br/>(when-metrics-are-run)"]
    s6["Parent confirmation<br/>(parent-confirmation)"]
    s7["Known-worse implementations<br/>(discriminating-cases)"]
    s8["Labelled-answer check<br/>(labelled-answer-check)"]
    s9["Pairwise preference<br/>(pairwise-preference)"]
    s10["Real-use replay<br/>(real-use-replay)"]
    s11["Reference-set check<br/>(reference-set-check)"]
    s12["Resource metering<br/>(resource-metering)"]
    s13["Scripted check<br/>(scripted-check)"]
    s14["Result freshness<br/>(know-what-a-result-measures)"]
    s15["Public evidence<br/>(public-evidence)"]
    s1 -->|"For each solution"| s0
    s1 -->|"For each solution"| s2
    s1 -->|"For each solution"| s3
    s1 -->|"For each solution"| s4
    s1 -->|"For each solution"| s15
    s2 -->|"Result, Case outcomes, Passed share, Passed range, Balanced score, Held-out passed share, Kind shares, Repeat agreement, Gate failures"| s0
    s2 -->|"Result, Case outcomes, Passed share, Passed range, Balanced score, Held-out passed share, Kind shares, Repeat agreement, Gate failures"| s4
    s5 -->|"May proceed, Reason declined, Stale results, Worth renewing, Continue, Stop reason, Selection confidence"| s0
    s5 -->|"May proceed, Reason declined, Stale results, Worth renewing, Continue, Stop reason, Selection confidence"| s2
    s6 -->|"Parent result, Parent passed share, Confirmed, Confirmed reason, Rank agreement"| s1
    s7 -->|"For each worse implementation, whether the metric rated it lower"| s2
    s8 -->|"Case answers, Accepted share, Confusions"| s2
    s9 -->|"Case preferences, Win share, Order agreement"| s2
    s10 -->|"Verdicts, Tag agreement, Model agreement with a person"| s2
    s11 -->|"Case verdicts, Passed share, Missed items, Forbidden items returned, Share of needed items returned, Share of returned items that were needed, Lists agreement"| s2
    s12 -->|"Seconds, Model calls, Money, Time kept, Cost kept, Within bounds share, Cases over a bound, Unstable cases"| s2
    s13 -->|"Script results, Passed share, Clause coverage, Unscripted clauses, Regressions, Disagreeing scripts"| s2
    s14 -->|"For each result"| s0
    s14 -->|"For each result"| s5
    s15 -->|"Grade, Concerns, Settling measurement, Admitted results, Source weight"| s5
```

## Problems and ideals

**Problems**

- **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **[Simulation compared as real](SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- **[One measurement decides](SPECS.md#prob-one-run-decides-a-ranking):** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- **[Selection follows any lead](SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **[Unaccounted improvement](SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **[Narrow exploration](alternative_exploration/SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- **[Measurement of a copy](measurement_harness/SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- **[Best implementation not in use](promote_the_winner/SPECS.md#prob-winner-not-adopted):** An implementation that its solution's metric shows to be better than the selected one is not put into use.
- **[Measurement at the wrong time](when_metrics_are_run/SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- and 1 more: all 11 are in [when_metrics_are_run/know_what_a_result_measures/SPECS.md](when_metrics_are_run/know_what_a_result_measures/SPECS.md#problems)

**Ideals**

- **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **[Humble selection](SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **[Worthwhile measurement](when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **[Current evidence](when_metrics_are_run/know_what_a_result_measures/SPECS.md#ideal-stale-only-when-measured-changed):** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

## Solutions

### [Alternative exploration](alternative_exploration/README.md) (`alternative-exploration`)

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

**Approach:** Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs.

**Application question:** What do you want more alternatives for, and whose points of view should they come from?

**Out of scope:** Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.

- **Entry call:** `esoi admit SOLUTION NAME --why TEXT`
- **Selected implementation:** **[Perspectives taken in turn](alternative_exploration/SPECS.md#alternative-explorationperspectives-in-turn):** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.
- **Metric:** **[Exploration yield](alternative_exploration/SPECS.md#metric-for-alternative-exploration):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Exploration yield](alternative_exploration/README.md):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

### [Exploration yield](alternative_exploration/README.md) (`measure-exploration-yield`)

**Purpose:** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Approach:** Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring.

**Application question:** Which sources explore the solution, and how is the effort spent counted?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Measured improvement](keep_metric_record/README.md) (`keep-metric-record`)

**Purpose:** Direct each piece of work to its solution's next priority, and show what it changed.

**Approach:** Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports.

**Application question:** What piece of work do you want done, and what result should it improve?

**Out of scope:** The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.

- **Entry call:** `esoi.run("keep-metric-record", '.')`
- **Selected implementation:** **[Readings taken by a program](keep_metric_record/SPECS.md#keep-metric-recordlibrary-modules):** A program reads the metric before and after each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone. **Uses:** [Specification search](../understanding/spec_search/README.md), [Cascading comparison](leaderboard/README.md), [Result freshness](when_metrics_are_run/know_what_a_result_measures/README.md), [Real measurement](measurement_harness/README.md), [Measurement policy](when_metrics_are_run/README.md).
- **Metric:** **[Real measurement](keep_metric_record/SPECS.md#metric-for-measured-improvement):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pieces of work, each with the solution and next priority it belongs to and the value its metric truly had before and after. Pass rule: a piece of work passes when it was given the right solution and next priority and the readings kept before and after it are the values the metric truly had. Ensures: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. Limits: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.

### [Cascading comparison](leaderboard/README.md) (`leaderboard`)

**Purpose:** Determine the best implementation of each solution by its metric.

**Approach:** Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is.

**Application question:** How sure do you need to be that an implementation is best before switching to it, and how thoroughly must it have been tested?

**Out of scope:** The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.

- **Entry call:** `esoi.run("leaderboard", '.')`
- **Selected implementation:** **[Highest result, with exact tests of its lead](leaderboard/SPECS.md#leaderboardmargin-leaderboard):** Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined. **Uses:** [Intent registry](../structure/intent_registry/README.md), [Parent confirmation](leaderboard/parent_confirmation/README.md).
- **Metric:** **[Real measurement](leaderboard/SPECS.md#metric-for-cascading-comparison):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of implementations with their results and how each was produced, each with the choice an intent owner who knows that would make and how sure that owner is. Pass rule: a comparison passes when the implementation determined best is the owner's choice and the certainty stated for its lead agrees with how sure the owner is. Ensures: Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results. Limits: The intent owner's choice is itself a judgement, and a mismatch may reveal a metric that lacks a factor more than a fault in the comparison. A case made for the metric has a right answer by construction, which a real comparison lacks. Alternatives that were never measured are not seen.

### [Real measurement](measurement_harness/README.md) (`measurement-harness`)

**Purpose:** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Approach:** Run every implementation on the same cases, drawn in the shares users meet them and run through the path users take. Fail the run on any must-never-fail case, check against cases held out from tuning, and keep each result with what produced it.

**Application question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?

**Out of scope:** What a metric should value, which the intent owner sets in the metric's specification. Also what should follow from a result: a result says how an implementation performed, and nothing more.

- **Entry call:** `esoi.run("measurement-harness", '.')`
- **Selected implementation:** **[Cases kept beside the implementation](measurement_harness/SPECS.md#measurement-harnesscomponent-harness):** Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote. **Uses:** [Cascading comparison](leaderboard/README.md), [Measurement policy](when_metrics_are_run/README.md), [Known-worse implementations](measurement_harness/discriminating_cases/README.md), [Scripted check](measurement_harness/scripted_check/README.md), [Resource metering](measurement_harness/resource_metering/README.md), [Reference-set check](measurement_harness/reference_set_check/README.md), [Labelled-answer check](measurement_harness/labelled_answer_check/README.md), [Pairwise preference](measurement_harness/pairwise_preference/README.md), [Real-use replay](measurement_harness/real_use_replay/README.md).
- **Metric:** **[Measurement fidelity](measurement_harness/SPECS.md#metric-for-real-measurement):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement fidelity](measurement_harness/README.md):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

### [Measurement fidelity](measurement_harness/README.md) (`measure-provenance-completeness`)

**Purpose:** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Approach:** Produce each result again from what was kept with it, by someone who did not make the first, and compare both with the outcome observed where the implementation is used.

**Application question:** Which results are produced again, by whom, and against which observed outcome?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Metric refinement](metric_refinement/README.md) (`metric-refinement`)

**Purpose:** Refine each metric toward what its intent owner values.

**Approach:** Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ.

**Application question:** What metric should better reflect what you value, and on what scale will you rate how well it does?

**Out of scope:** What the intent owner should value; this solution represents their judgement and does not form it. It's also not a metric of a metric without end: the owner's own rating is where it stops.

- **Entry call:** `esoi.record_tier_one`
- **Selected implementation:** **[Fit rated by the intent owner](metric_refinement/SPECS.md#metric-refinementowner-rated-fit):** The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own. **Uses:** [Cascading comparison](leaderboard/README.md).
- **Metric:** **[Owner representation](metric_refinement/SPECS.md#metric-for-metric-refinement):** Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Owner representation](metric_refinement/README.md):** Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

### [Owner representation](metric_refinement/README.md) (`measure-owner-representation`)

**Purpose:** Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

**Approach:** Have the intent owner judge pairs of implementations directly, and count the pairs the metric orders as the owner did.

**Application question:** Which pairs of implementations does the owner judge, and by what do they judge them?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Automatic promotion](promote_the_winner/README.md) (`promote-the-winner`)

**Purpose:** Make the best implementation of each solution its selection, for all who depend on it.

**Approach:** Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required.

**Application question:** When your metric finds a better implementation, should it be put into use automatically or wait for your approval?

**Out of scope:** Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected, which those places follow by default.

- **Entry call:** `esoi.run("promote-the-winner", '.')`
- **Selected implementation:** **[Promotion written into the specification](promote_the_winner/SPECS.md#promote-the-winnermargin-promotion):** The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, its stated reason and the command that runs its metric are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused. **Uses:** [Cascading comparison](leaderboard/README.md), [Real measurement](measurement_harness/README.md), [Intent registry](../structure/intent_registry/README.md), [Contextual selection](../runtime/implementation_selection/README.md).
- **Metric:** **[Real measurement](promote_the_winner/SPECS.md#metric-for-automatic-promotion):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a determination could change a solution's selection: evidence current and comparable, evidence that is not, a change permitted, and approval required. Pass rule: an occasion passes when the selection ends as it should: changed to the implementation determined best where evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise. Ensures: Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it. Limits: It sees whether a change followed the evidence, not whether the evidence deserved to be followed: a metric that misrepresents the intent owner is promoted just as soundly. A case made for the metric has a right outcome by construction. How long a change left for a person waits is not seen.

### [Measurement policy](when_metrics_are_run/README.md) (`when-metrics-are-run`)

**Purpose:** Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.

**Approach:** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** How much may one run of your metric spend, who approves more, and where is that policy written?

**Out of scope:** What a metric measures, and how.

- **Entry call:** `esoi.run("when-metrics-are-run", '.')`
- **Selected implementation:** **[When a decision depends on it](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason. **Uses:** [Result freshness](when_metrics_are_run/know_what_a_result_measures/README.md), [Public evidence](when_metrics_are_run/public_evidence/README.md).
- **Metric:** **[Real measurement](when_metrics_are_run/SPECS.md#metric-for-measurement-policy):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a metric could be run or a result relied on, each with the decision that is right for it. Pass rule: an occasion passes when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it. Ensures: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between. Limits: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A case made for the metric has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.

### [Parent confirmation](leaderboard/parent_confirmation/README.md) (`parent-confirmation`)

**Purpose:** Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

**Approach:** Run the parent's metric with each leading implementation of the part in place, and confirm those not significantly below the best at the parent.

**Application question:** Which parent metric and which setting do you want to run each leading implementation of this part under?

**Out of scope:** Ranking or choosing among implementations that are not leaders on the part's own measure, and judging the part where no parent metric exists.

- **Entry call:** `esoi.run("parent-confirmation", ...)`
- **Selected implementation:** **[A stage that requires the parent at the peer floor](leaderboard/parent_confirmation/SPECS.md#parent-confirmationpeer-floor):** Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named).
- **Metric:** **[Measurement quality](leaderboard/parent_confirmation/SPECS.md#metric-for-parent-confirmation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Known-worse implementations](measurement_harness/discriminating_cases/README.md) (`discriminating-cases`)

**Purpose:** Show that a metric can tell a better implementation from a worse one.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower.

**Application question:** What would a hurried first attempt at your solution get wrong?

**Out of scope:** Whether a metric values what the intent owner values; a metric can tell worse from better and still reward the wrong thing. It's also not a source of alternatives: an implementation made worse on purpose is never considered for use.

- **Entry call:** `esoi.run("discriminating-cases", '.')`
- **Selected implementation:** **[Naive implementations kept beside the cases](measurement_harness/discriminating_cases/SPECS.md#discriminating-casesbroken-baselines):** Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice.
- **Metric:** **[Metric discrimination](measurement_harness/discriminating_cases/SPECS.md#metric-for-known-worse-implementations):** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Metric discrimination](measurement_harness/discriminating_cases/README.md):** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

### [Metric discrimination](measurement_harness/discriminating_cases/README.md) (`measure-case-discrimination`)

**Purpose:** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use.

**Application question:** What would a hurried first attempt at the solution get wrong, and which of those faults does each metric rate lower?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Labelled-answer check](measurement_harness/labelled_answer_check/README.md) (`labelled-answer-check`)

**Purpose:** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Approach:** Compare each answer with its case's label and accepted answers. For an implementation that learns, score only cases it did not learn from.

**Application question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?

**Out of scope:** How far the labellers disagree with each other.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](measurement_harness/labelled_answer_check/SPECS.md#metric-for-labelled-answer-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Pairwise preference](measurement_harness/pairwise_preference/README.md) (`pairwise-preference`)

**Purpose:** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.

**Approach:** Prefer an output only when it wins in both presentation orders, so position cannot decide a case.

**Application question:** Which criterion, which reader and which sample of cases should decide the preference?

**Out of scope:** Judging whether either output is good enough on its own.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](measurement_harness/pairwise_preference/SPECS.md#metric-for-pairwise-preference):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Real-use replay](measurement_harness/real_use_replay/README.md) (`real-use-replay`)

**Purpose:** Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.

**Approach:** Replay tagged real requests inside the deployment, read each result against its tag, and release only ids, tags and verdicts.

**Application question:** Which recorded requests may be replayed?

**Out of scope:** Requests whose state was not recorded, beyond what the request alone shows; requests the deployment's privacy terms do not allow to be replayed.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](measurement_harness/real_use_replay/SPECS.md#metric-for-real-use-replay):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Reference-set check](measurement_harness/reference_set_check/README.md) (`reference-set-check`)

**Purpose:** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

**Approach:** Judge each returned set against reader-listed needed items, forbidden items and a size cap, and pass it only when it holds every needed item, no forbidden item and no more than the cap.

**Application question:** Which items must each case's returned set hold, and which must it never hold?

**Out of scope:** Whether a returned item is later used. Any claim about the quality of the step's results beyond the returned set.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](measurement_harness/reference_set_check/SPECS.md#metric-for-reference-set-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Resource metering](measurement_harness/resource_metering/README.md) (`resource-metering`)

**Purpose:** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

**Approach:** Fail any case whose seconds or money pass a bound the owner set in advance. Price money at fixed prices, so a result never depends on a price that moved.

**Application question:** What is the most seconds and the most dollars one case may cost, and how many runs and which prices should settle it?

**Out of scope:** Judging whether a result is worth what it cost, or ranking methods by value for money.

- **Entry call:** `esoi.run("resource-metering", ...)`
- **Selected implementation:** **[Call meter and run cost](measurement_harness/resource_metering/SPECS.md#resource-meteringcall-meter-and-run-cost):** CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.
- **Metric:** **[Measurement quality](measurement_harness/resource_metering/SPECS.md#metric-for-resource-metering):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Scripted check](measurement_harness/scripted_check/README.md) (`scripted-check`)

**Purpose:** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Approach:** Check each promise with its own script, run apart from the implementation and with no model.

**Application question:** Which written promises must be checked by script?

**Out of scope:** Promises that no script can prove, such as quality that needs a reader's judgement; and combining script results with other evidence into one score.

- **Entry call:** `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})`
- **Selected implementation:** **[Case expectations in expect.py](measurement_harness/scripted_check/SPECS.md#scripted-checkexpect-checks):** A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.
- **Metric:** **[Measurement quality](measurement_harness/scripted_check/SPECS.md#metric-for-scripted-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### [Weighing](measurement_harness/weighing/README.md) (`weighing-metric-parts`)

**Purpose:** Give every value between 0 and 1 in a metric a meaning and a source.

**Approach:** Decide each value from the evidence its metric names (the solution's priorities, the owner's pairwise comparisons or recorded outcomes) and from the evidence standard, and keep no weight, step or bar without a recorded reason.

**Application question:** Does this metric write a level, a weight, a pass bar or a normalization without a recorded reason?

**Out of scope:** Whether a metric built from these values picks the better implementation.

- **Entry call:** `esoi.run("weighing-metric-parts", ...)`
- **Selected implementation:** **[Priorities to weights](measurement_harness/weighing/SPECS.md#weighing-metric-partspriorities-to-weights):** Turns the priorities of the solution into weights in proportion to their strength, the positive weights summing to 1 and a cost taking a negative weight, and writes each weight's reason, which is its priority's own, once in the weights record. It takes the level meanings and the pass bar from what the evidence standard supports (the finest difference between results and the certainty a result needs to pass) and normalizes each output by the bounds that output names. Nothing is asked of the owner. **Uses:** [Measurement philosophy](metric_refinement/measurement-quality/measurement_philosophy/README.md).
- **Metric:** **[Real measurement](measurement_harness/weighing/SPECS.md#metric-for-weighing):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of parts that the owner has stated for imagined solutions (this part is worth more than that one) and cases whose evidence decides nothing, as cases made for the metric; then the owner's recorded corrections of a weight; then decisions judged by intent owners. Each case holds the parts, the evidence for them and the order the owner chose. Pass rule: a comparison passes when the implementation's weights reproduce it, a case whose evidence decides nothing passes only by a refusal that names why, and for stated pairwise priorities the geometric consistency index is within its limit for that number of parts. Ensures: the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing. Limits: The cases made for the metric are the order an owner states for imagined solutions, so a result shows that an implementation recovers a stated order and not that an owner's stated order is right for their solution. The owner's recorded corrections of a weight are too few to run the thirty-case tier (fewer than thirty are recorded so far). The built implementations run through `esoi run weigh_metric_parts`, and priorities to weights joins them when it is built.
    - **[Labelled-answer check](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a weight, each labelled with the order and worth the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's weights within the range the owner states, and a refusal where the owner states that the evidence decides nothing. No implementation learns from the cases, so there are no splits.

### [Result freshness](when_metrics_are_run/know_what_a_result_measures/README.md) (`know-what-a-result-measures`)

**Purpose:** Tell which results still describe what they measured.

**Approach:** Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed.

**Application question:** What changes to your solution, its cases or its surroundings should make an earlier result out of date?

**Out of scope:** Whether an overtaken result is worth renewing; this solution says what is no longer known, not what to do about it. It's also not a judgement of whether a change was an improvement, only of which results can still speak for what is in use.

- **Entry call:** `esoi.run("know-what-a-result-measures", '.')`
- **Selected implementation:** **[Changes within what is truly used](when_metrics_are_run/know_what_a_result_measures/SPECS.md#know-what-a-result-measuresimport_closure):** A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused.
- **Metric:** **[Real measurement](when_metrics_are_run/know_what_a_result_measures/SPECS.md#metric-for-result-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: histories of changes, each with the results measured before them and what each result truly measured. Pass rule: a result is judged rightly when it is kept as current and nothing it measured changed, or reported as overtaken and something did; the value is the share judged rightly across a set of changes. Ensures: Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not. Limits: It weighs a result wrongly kept the same as one wrongly given up; the greater harm of the first is carried only by the pass conditions. Cases written by hand show what each way of judging can and cannot notice, not how often real changes fall in each case. What a result truly measured is itself a person's judgement for each such case. A change in circumstances outside the implementation, such as a service it relies on, is seen only where it is declared.

### [Public evidence](when_metrics_are_run/public_evidence/README.md) (`public-evidence`)

**Purpose:** Save teams choosing between alternatives the cost of measuring what others have already measured.

**Approach:** Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match ours, state the reason for each grade, and measure only what the graded evidence cannot settle.

**Application question:** Which outside results report on your alternatives?

**Out of scope:** Finding what others have published: this solution weighs evidence already gathered and seeks none. Where outside evidence and our own measurement disagree, the disagreement is reported and our own measurement decides.

- **Entry call:** `esoi.run("public-evidence")`
- **Selected implementation:** **[Grades by visible weights](when_metrics_are_run/public_evidence/SPECS.md#public-evidencegraded):** Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called. **Uses:** [Cascading comparison](leaderboard/README.md).
- **Metric:** **[Real measurement](when_metrics_are_run/public_evidence/SPECS.md#metric-for-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: alternatives with outside evidence on a question, graded as settling it or not, each with one's own later measurement. Pass rule: a conclusion holds when evidence that settles a question agrees with one's own later measurement, or evidence that does not settle it differs from what it reported; the value is the share that hold. Ensures: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. Limits: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Measurement quality](metric_refinement/measurement-quality/README.md)** (sub-intent): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- **[Alternative exploration](alternative_exploration/README.md)** (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- **[Exploration yield](alternative_exploration/README.md)** (solution with implementations): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- **[Measured improvement](keep_metric_record/README.md)** (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- **[Cascading comparison](leaderboard/README.md)** (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- **[Real measurement](measurement_harness/README.md)** (solution with implementations and parts below it): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measurement fidelity](measurement_harness/README.md)** (solution with implementations and parts below it): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- **[Owner representation](metric_refinement/README.md)** (solution with implementations and parts below it): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
- **[Automatic promotion](promote_the_winner/README.md)** (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- **[Measurement policy](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.

## Where to go next

- Sub-intent: **[Measurement quality](metric_refinement/measurement-quality/README.md)**: All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/optimization/alternative_exploration](alternative_exploration/README.md), [implementations/python/esoi/optimization/keep_metric_record](keep_metric_record/README.md), [implementations/python/esoi/optimization/leaderboard](leaderboard/README.md), [implementations/python/esoi/optimization/measurement_harness](measurement_harness/README.md), [implementations/python/esoi/optimization/metric_refinement](metric_refinement/README.md), [implementations/python/esoi/optimization/promote_the_winner](promote_the_winner/README.md), [implementations/python/esoi/optimization/when_metrics_are_run](when_metrics_are_run/README.md), [implementations/python/esoi/optimization/leaderboard/parent_confirmation](leaderboard/parent_confirmation/README.md), [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](measurement_harness/discriminating_cases/README.md), [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check](measurement_harness/labelled_answer_check/README.md), [implementations/python/esoi/optimization/measurement_harness/pairwise_preference](measurement_harness/pairwise_preference/README.md), [implementations/python/esoi/optimization/measurement_harness/real_use_replay](measurement_harness/real_use_replay/README.md), [implementations/python/esoi/optimization/measurement_harness/reference_set_check](measurement_harness/reference_set_check/README.md), [implementations/python/esoi/optimization/measurement_harness/resource_metering](measurement_harness/resource_metering/README.md), [implementations/python/esoi/optimization/measurement_harness/scripted_check](measurement_harness/scripted_check/README.md), [implementations/python/esoi/optimization/measurement_harness/weighing](measurement_harness/weighing/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures](when_metrics_are_run/know_what_a_result_measures/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence](when_metrics_are_run/public_evidence/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
