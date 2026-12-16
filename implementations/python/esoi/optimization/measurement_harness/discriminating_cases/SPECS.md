# Specifications of discriminating_cases

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### discriminating-cases

<!-- esoi-base: name=0e079355 approach=4f8a5766 purpose=6d63973f description=bf13481e out_of_scope=e2d4349d measures_of_success=c69433fe milestones=1f0affaf knowledge=d14a647c tags=5c7bc81a parameters=903ea500 inputs=cda40e37 outputs=02162421 effects=903ea500 usage_notes=5f575aec application_question=90a6f383 problem_ids=afa12281 ideal_ids=a7e324b5 metric_ids=5cfe2d79 interface_name=052a618e implementations=6cb03f96 selected=03b34d3d authoritative_metric_id=5cfe2d79 delegates_to=140bedbf change_driver=fdf9ba08 ideal_ids_limitations=d3a87e4d milestones_sentence=ac72f19e -->

> Chosen now: [Naive implementations kept beside the cases](#discriminating-casesbroken-baselines) (it is the one selected).

**Name:** Known-worse implementations

**Approach:** Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower.

**Purpose:** Show that a metric can tell a better implementation from a worse one.

**Description:** A metric deserves trust only when its result is worse for a worse implementation, and a metric that passes everything looks the same as a metric that is satisfied. Each metric is therefore shown implementations made deliberately worse in ways that matter to the intent owner, and is relied on once it rates each of them lower. Whatever it fails to notice is where the metric improves next.

**Out of scope:** Whether a metric values what the intent owner values; a metric can tell worse from better and still reward the wrong thing. It's also not a source of alternatives: an implementation made worse on purpose is never considered for use.

**Measures of success:** The share of implementations known to be worse that a metric rates lower than the implementation in use.

**Milestones:**
- deliberately-worse-implementat
  - **Sentence:** Every deliberately worse implementation kept beside a metric's cases is rated lower by that metric, measured at no cost, with the result recorded.
- real-metric-implementation
  - **Sentence:** For one real metric, every implementation made worse in a way that truly occurred in its solution's history is rated lower.
- across-metrics-diverse
  - **Sentence:** Across 30 metrics in 5 diverse projects, every such implementation is rated lower, a greater share than for metrics relied on through the best available baseline of reviewing their cases by reading, and each one a metric missed on the way has improved that metric.
- thirty-mistakes-reached
  - **Sentence:** Thirty mistakes that reached real use are traced to the metric in force at the time, and each one that metric had rated no lower has improved it.

**Knowledge:**
- A set of cases that fails when small faults are introduced is likely to notice larger ones, so a metric is shown simple faults first. *(theory; The coupling effect in mutation testing: DeMillo, Lipton and Sayward, Hints on Test Data Selection, 1978)* <!-- k-discriminating-cases-1 -->
- A claim that nothing could contradict says nothing, so a metric is relied on only once it has been shown able to fail. *(perspective; Popper, The Logic of Scientific Discovery, 1959)* <!-- k-discriminating-cases-2 -->
- A solution with one implementation has nothing to be compared with, so its metric must be shown able to fail by other means. *(assumption; Chosen by the author; docs/explanation/choosing-by-metric.md in this repository)* <!-- k-discriminating-cases-3 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** None.

**Inputs:** A metric's cases, and the deliberately worse implementations kept beside them.

**Outputs:** For each worse implementation, whether the metric rated it lower.

**Effects:** None.

**Usage notes:** Write the implementation a hurried first attempt would produce, not an absurd one: a metric shown only absurd faults has been shown little.

**Application question:** What would a hurried first attempt at your solution get wrong?

**Problem ids:**
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)
  - **Limitations:** Whether what a metric measures is what is truly used is outside the measurement, which shows only that its result can fall.

**Metric ids:**
- [metric-case-discrimination](#metric-for-known-worse-implementations)

**Interface name:** DiscriminatingCases

**Implementations:**
- [broken-baselines](#discriminating-casesbroken-baselines) (Naive implementations kept beside the cases)
- [mutation-testing](#discriminating-casesmutation-testing) (Small changes made automatically)

**Selected:** [broken-baselines](#discriminating-casesbroken-baselines) (Naive implementations kept beside the cases)

**Authoritative metric id:** [metric-case-discrimination](#metric-for-known-worse-implementations)

**Delegates to:**
- none

**Change driver:** ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-case-discrimination

<!-- esoi-base: name=2bf84e1f approach=690e8749 purpose=3b48ab6f description=f4b18b4e measures_of_success=7df8b8ba milestones=16b67cc6 limitations=463b168a application_question=84bbbb85 milestones_sentence=03976c08 -->

> No implementation is selected yet.

**Name:** Metric discrimination

**Approach:** Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use.

**Purpose:** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Description:** A metric deserves trust only when its result is lower for a worse implementation, and a metric that passes everything looks the same as one that is satisfied. Each metric is shown implementations made deliberately worse in ways that matter to the intent owner, and the share it rates below the implementation in use is counted, so what a metric fails to notice is found and is where the metric improves next.

**Measures of success:** The share of implementations known to be worse that a metric rates below the implementation in use, and the share of mistakes that reached real use that the metric would have rated lower.

**Milestones:**
- baselines-kept
  - **Sentence:** Every metric has deliberately worse implementations kept beside its cases, and each is rated lower by the metric at no cost.
- one-metric-discriminates
  - **Sentence:** For one real metric, every implementation made worse in a way that truly occurred in its solution's history is rated lower.
- thirty-metrics-discriminate
  - **Sentence:** Thirty metrics in five diverse projects rate every such implementation lower, and each one a metric missed has improved that metric.
- in-use-confirmed
  - **Sentence:** Mistakes that reached real use are each rated lower by the metric that was relied on when they were made.

**Limitations:** It sees only the kinds of worse that someone thought to make, so a metric can pass and still miss a fault no one imagined. It cannot see whether a metric rewards the right thing, only that it does not reward everything. A deliberately worse implementation may be cruder than the mistakes that truly occur. Crude faults are the easiest to rate lower, so a high value from made-up faults says less than one from mistakes that truly occurred.

**Application question:** What would a hurried first attempt at the solution get wrong, and which of those faults does each metric rate lower?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### discriminating-cases:broken-baselines

<!-- esoi-base: name=61d91d39 description=dee9b8de advantages=66c4d1b9 disadvantages=70ab9e42 artifacts=a54c1740 solution_id=3cfab6e1 -->

**Name:** Naive implementations kept beside the cases

**Description:** Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice.

**Advantages:** Because each naive implementation is written with a particular mistake in mind, a metric that fails it is shown to notice a mistake that matters. They cost almost nothing to run, and the next reader sees at once what the metric guards against.

**Disadvantages:** A metric is shown only the mistakes someone thought to write, and each one is written and kept by hand.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py::BrokenBaselines](interface.py)

**Solution id:** [discriminating-cases](#discriminating-cases) (Known-worse implementations)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### discriminating-cases:mutation-testing

<!-- esoi-base: name=d5c093af description=db98228e advantages=33c7fdd3 disadvantages=a0fba440 solution_id=3cfab6e1 -->

**Name:** Small changes made automatically

**Description:** The selected implementation is changed automatically, one small change at a time, and the metric is run on each changed form. Changes are drawn from the kinds of mistake that matter for the solution, such as a dropped step or a reversed condition, and a change that leaves behaviour the same is set aside before it counts. The share the metric rates lower is its result, and each one it does not is a gap to examine.

**Advantages:** Because the changes are generated, no one has to imagine the mistakes, and gaps are found across the whole implementation, including those no one thought of.

**Disadvantages:** Many small changes leave behaviour the same, so part of what the metric appears to miss is no fault at all and must be sorted out by a person. Running a metric once for every change is slow for a large implementation, and unaffordable for a metric that spends money.

**Solution id:** [discriminating-cases](#discriminating-cases) (Known-worse implementations)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Known-worse implementations

<!-- esoi-base: purpose=45a59a7f cascading_conditionals=9ae159ef expiration=4c69ba0d solution_ids=3cfab6e1 measuring_solution_ids=2a39cbde parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=cffcce8a cascading_conditionals_pass=5ea18262 cascading_conditionals_when=e2beb379 -->

**Metric id:** metric-case-discrimination · **Measures:** [discriminating-cases](#discriminating-cases)

> **Formula:** The average share of implementations known to be worse that a metric rates below the implementation in use, over all metrics relied on through the implementation being compared.

**Formula:**

> **Measured by:**
>
> - **Metric discrimination** ([measure-case-discrimination](#measure-case-discrimination)): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Purpose:** The average share of implementations known to be worse that a metric rates below the implementation in use, over all metrics relied on through the implementation being compared.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- baselines [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Each deliberately worse implementation kept beside a metric's cases is measured by that metric at no cost.
  - **Pass:** Every one is rated lower.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-metric [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real metric that passed the baselines tier measures implementations made worse in ways that truly occurred, drawn from the mistakes corrected in its solution's own history.
  - **Pass:** Every one is rated lower.
  - **When:** After the baselines pass.
- thirty-metrics [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty metrics across five or more diverse projects are measured in the same way, and so are metrics relied on through the best available baseline, a review of their cases by reading; stopping at the first metric of the implementation that rates one no lower.
  - **Pass:** Every metric rates every worse implementation lower, and the value is above the baseline's.
  - **When:** After one metric passes.
- in-use [sample=sample:30 | real=yes | tier=final]
  - **Instruction:** Thirty or more mistakes that reached real use are traced back, as they occur, to the metric in force at the time; each one that the metric had rated no lower counts against it, and improves it.
  - **When:** As mistakes are found in real use. No separate run is needed.

**Expiration:** Results expire for a metric when its cases or its scoring change; a tier's result otherwise stands.

**Solution ids:**
- [discriminating-cases](#discriminating-cases) (Known-worse implementations)

**Measuring solution ids:**
- [measure-case-discrimination](#measure-case-discrimination) (Metric discrimination)

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../../SPECS.md#metric-for-pragmatic-optimization)

**Run policy ids:**
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
