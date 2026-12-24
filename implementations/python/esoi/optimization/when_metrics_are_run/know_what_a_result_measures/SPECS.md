# Specifications of know_what_a_result_measures

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Problems

### prob-results-stale-when-nothing-measured-changed

<!-- esoi-base: name=5c9ce605 description=17c23469 who_has_it=242db085 significance=c381f8a9 impediment=424a78b6 constraints=e658180d workarounds=83334856 solution_ids=46599b51 ideal_ids=d0848c23 parent_problem_ids=f645e307 -->

**Name:** Result freshness unknown

**Description:** After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.

**Who has it:** Those who improve implementations, and intent owners, who bear the cost of measurement.

**Significance:** On one extreme, every change costs a full remeasurement, most of which repeats what is known; on the other extreme, a result is kept after what it measured has changed, and a decision rests on it. The second is the greater harm, since it stays hidden.

**Impediment:** What a result measured is not written in the result, and what an implementation depends on reaches further than what appears to belong to it.

**Constraints:** Keep a result as current while what it measured is unchanged, and only then. Name what changed, so the judgement can be reviewed. Inform whoever relies on a result that it is overtaken, and leave measuring again to whether what would be learned is worth the cost.

**Workarounds:** Measuring everything again after any change, measuring again when someone remembers, and results that expire by age.

**Solution ids:**
- [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

**Ideal ids:**
- [ideal-stale-only-when-measured-changed](#ideal-stale-only-when-measured-changed) (Current evidence)

**Parent problem ids:**
- [prob-metrics-run-at-the-wrong-time](../SPECS.md#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-stale-only-when-measured-changed

<!-- esoi-base: name=39c36d7c principle=08fd8abf state_description=7953d547 hints_of_measurement=7f8f672d problem_ids=e6124c11 solution_ids=46599b51 parent_ideal_ids=9ec1141a -->

**Name:** Current evidence

**Principle:** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

**State description:** I open my stall before the market fills and lay out my brass weights in their row. Each carries the assayer's seal from the spring. A child knocks the tray, and the half-pound weight rings on the cobbles and comes up with a chipped edge. I don't close the stall, and I don't send the whole row away. I tie a ribbon on that one weight, and on the small measure I had balanced against it, and set the two aside. I go on selling with the rest, whose seals I trust exactly as I did this morning. At noon the assayer passes, weighs the two, and stamps them again. No one who waited at my stall has reason to wonder about the flour they carry home.

**Hints of measurement:** The share of results kept as current after what they measured changed stays at none, while the share of results measured again although what they measured did not change declines.

**Problem ids:**
- [prob-results-stale-when-nothing-measured-changed](#prob-results-stale-when-nothing-measured-changed) (Result freshness unknown)

**Solution ids:**
- [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

**Parent ideal ids:**
- [ideal-timely-affordable-evidence](../SPECS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)

## Solutions

### know-what-a-result-measures

<!-- esoi-base: name=371d83a8 approach=f95b584a purpose=d87981da description=29a42f9f out_of_scope=0e812c68 measures_of_success=f26df842 milestones=1c110986 knowledge=df498a2c tags=5c7bc81a parameters=0910cded inputs=675bbe0e outputs=cfc83806 effects=d41dbbaa usage_notes=2c40ddb2 application_question=b0a4a24d problem_ids=e6124c11 ideal_ids=d0848c23 metric_ids=96ebea17 interface_name=7d9e08a6 implementations=d62a5e2e selected=0ad2cdc0 authoritative_metric_id=96ebea17 milestones_sentence=486bed72 -->

> Chosen now: [Changes within What Is Truly Used](#know-what-a-result-measuresimport_closure) (it is the one selected and it leads the metric, 46 of 55 cases).

**Name:** Check result freshness

**Approach:** Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed.

**Purpose:** Tell which results still describe what they measured.

**Description:** A result keeps its value for as long as what it measured is unchanged, so knowing exactly what each result measured is what lets past measurement be relied on. After any change, each kept result is judged on its own: it remains current when nothing it measured changed, and it is reported as overtaken when something did, with what changed and why that bears on the result. Where what a result measured cannot be told with confidence, the result is treated as overtaken, since a result wrongly kept is the greater harm. A person who knows that a change cannot have moved a result can attest to it, and their reason is kept.

**Out of scope:** Whether an overtaken result is worth renewing; this solution says what is no longer known, not what to do about it. It's also not a judgement of whether a change was an improvement, only of which results can still speak for what is in use.

**Measures of success:** The share of results judged rightly as current or overtaken, with none kept that was overtaken.

**Milestones:**
- cases-made-metric [met=2026-11-03]
  - **Sentence:** On the cases made for the metric, each a change to a small project where the results it overtakes are known, no result is kept whose measured implementation changed, and fewer results are given up for nothing than by the best available baseline of treating every change as overtaking every result.
- such-case-judged
  - **Sentence:** Every such case is judged rightly.
- replaying-history-real
  - **Sentence:** Replaying the history of one real project, no result judged current has changed when measured again, and fewer are measured again than by the same baseline.
- same-holds-changes
  - **Sentence:** The same holds for 100 changes drawn from the histories of 5 diverse real projects.
- real-use-no
  - **Sentence:** In real use, no decision is found to have rested on a result that had been overtaken.

**Knowledge:**
- Measuring again only what a change can affect is safe when everything whose result could change is included, and its worth lies in how little else it includes; safety comes first. *(theory; Rothermel and Harrold, Analyzing Regression Test Selection Techniques, 1996)* <!-- k-know-what-a-result-measures-1 -->
- Following what is used at the level of whole files is precise enough to spare most remeasurement and coarse enough to stay safe and cheap. *(evidence; Gligoric, Eloussi and Marinov, Practical Regression Test Selection with Dynamic File Dependencies, 2015)* <!-- k-know-what-a-result-measures-2 -->
- A metric may state which changes to an implementation require measuring again, and measuring again happens only when what may be learned is worth more than its cost. *(assumption; Chosen by the author; principle 10 in the skill)* <!-- k-know-what-a-result-measures-3 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** change_rule (The way of deciding which changes affect a result, where it differs from the one this solution selects)

**Inputs:** kept_result (A kept result), production_point (The point in the project's history at which it was produced), changes_since (What changed since), implementation_uses (What the project knows of what each implementation uses)

**Outputs:** result_status (For each result: current or overtaken), change_reason (The reason naming what changed), irrelevant_changes (What changed that was judged not to bear on the result)

**Effects:** reads_only (Reads the project's history and source; runs nothing of what it judges and calls no model), keeps_attestation (A person's attestation is kept beside the results with its reason)

**Usage notes:** `esoi stale --explain COMPONENT` lists, for each implementation, the changes that count and those set aside; `esoi stale --count` counts what each way of judging reports now; `esoi attest COMPONENT IMPL --reason "..."` keeps a person's statement that a change cannot have moved a result.

**Application question:** What changes to your solution, its cases or its surroundings should make an earlier result out of date?

**Problem ids:**
- [prob-results-stale-when-nothing-measured-changed](#prob-results-stale-when-nothing-measured-changed) (Result freshness unknown)

**Ideal ids:**
- [ideal-stale-only-when-measured-changed](#ideal-stale-only-when-measured-changed) (Current evidence)

**Metric ids:**
- [metric-staleness-precision](#metric-for-check-result-freshness)

**Interface name:** stale_results

**Implementations:**
- [repo_wide](#know-what-a-result-measuresrepo_wide) (Any Change Overtakes Every Result)
- [component_paths](#know-what-a-result-measurescomponent_paths) (Changes within the Owning Part)
- [import_closure](#know-what-a-result-measuresimport_closure) (Changes within What Is Truly Used)

**Selected:** [import_closure](#know-what-a-result-measuresimport_closure) (Changes within What Is Truly Used)

**Authoritative metric id:** [metric-staleness-precision](#metric-for-check-result-freshness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### know-what-a-result-measures:component_paths

<!-- esoi-base: name=c4c8f837 description=72e24e4c advantages=5863c133 disadvantages=2268d566 artifacts=6b142b3c solution_id=46599b51 -->

**Name:** Changes within the Owning Part

**Description:** A result is overtaken when a file changed that the project's map of ownership assigns to the part the result measured, to its cases, or to no part at all. A part the map does not cover is judged as if any change overtook it.

**Advantages:** Because it reads only a map of ownership the project already keeps, it is simple to follow and to verify, and a change to an unrelated part leaves a result current.

**Disadvantages:** Ownership is not use: a result is wrongly kept when its implementation relies on something another part owns, which the map does not say. It is only as right as the map is kept.

**Artifacts:**
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

**Solution id:** [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

### know-what-a-result-measures:import_closure

<!-- esoi-base: name=f86f2e49 description=24567786 advantages=e1caa3c9 disadvantages=d6b5934f artifacts=6b142b3c solution_id=46599b51 uses_solution_ids=06474cab -->

**Name:** Changes within What Is Truly Used

**Description:** A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused.

**Advantages:** Because it follows what an implementation truly uses, something shared counts for exactly the results that rely on it and for no others, which neither a judgement of the whole project nor a map of ownership can do.

**Disadvantages:** It follows only what an implementation's source declares that it uses, in the one programming language it was built to read, and cannot see what is chosen while running or read as data, so its precision is lost in those cases. Following everything used costs more to compute than reading a map.

**Artifacts:**
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

**Solution id:** [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### know-what-a-result-measures:repo_wide

<!-- esoi-base: name=73f515b4 description=ba6e2382 advantages=b6bdd5e8 disadvantages=7d207f6a artifacts=6b142b3c solution_id=46599b51 baseline=d824a183 -->

**Name:** Any Change Overtakes Every Result

**Description:** Every result is taken to have measured the whole project, the coarsest account of what a result measured. A result is therefore overtaken when anything in the project's measured code or cases changed since it was produced, and the change is named.

**Advantages:** Because it never asks what a result measured, it can never keep a result it should not, and it needs no knowledge of how a project is organized.

**Disadvantages:** Every change overtakes every result, so nearly all of what is measured again repeats what was known, and that cost grows with the size of the project and the pace of change.

**Artifacts:**
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

**Solution id:** [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Check result freshness

<!-- esoi-base: purpose=79609e6c cascading_conditionals=d719c095 formula=0099c5fa expiration=bbc00856 solution_ids=46599b51 measuring_solution_ids=554efb0d parameters=df8f6df3 command=dfa0e5d8 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=3e0d9178 cascading_conditionals_pass=830f03d1 cascading_conditionals_when=ea783c0b -->

**Metric id:** metric-staleness-precision · **Measures:** [know-what-a-result-measures](#know-what-a-result-measures)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of results judged rightly, over all results evaluated across a set of changes: a result is judged rightly when it is kept as current and nothing it measured changed, or reported as overtaken and something did.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** Each implementation judges, at no cost, the cases made for the metric: changes to a small project of several parts, where which results each change overtakes is known.
  - **Pass:** No result is wrongly kept, and no other implementation judges more results rightly.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-history [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** The changes in the history of one real project are replayed, and after each, the results judged current are measured again to see whether they still hold.
  - **Pass:** No result judged current has changed, and fewer results are measured again than by the best available baseline of treating every change as overtaking every result.
  - **When:** After the cases pass.
- hundred-changes [sample=sample:100 | real=yes | gate=competitive | tier=4]
  - **Instruction:** One hundred changes drawn from the histories of five or more diverse real projects are replayed in the same way, without stopping at a failure, so that every kind of change it misjudges is found.
  - **Pass:** No result judged current has changed, and fewer results are measured again than by the same baseline.
  - **When:** After one history passes.
- in-use [sample=sample:100 | real=yes | tier=final]
  - **Instruction:** In projects that rely on it, one hundred or more results are followed as they are renewed: each that was kept and later found to have changed, and each that was measured again and found unchanged, is counted.
  - **When:** As results are renewed in real use. No separate run is needed.

**Expiration:** Results expire when how what a result measured is told changes, or when the cases made for the metric do; a tier's result otherwise stands.

**Solution ids:**
- [know-what-a-result-measures](#know-what-a-result-measures) (Check result freshness)

**Measuring solution ids:**
- [measurement-harness](../../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: histories of changes, each with the results measured before them and what each result truly measured. Pass rule: a result is judged rightly when it is kept as current and nothing it measured changed, or reported as overtaken and something did; the value is the share judged rightly across a set of changes. Ensures: Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not. Limits: It weighs a result wrongly kept the same as one wrongly given up; the greater harm of the first is carried only by the pass conditions. Cases written by hand show what each way of judging can and cannot notice, not how often real changes fall in each case. What a result truly measured is itself a person's judgement for each such case. A change in circumstances outside the implementation, such as a service it relies on, is seen only where it is declared.

**Command:** esoi run staleness_precision --impl repo_wide; esoi run staleness_precision --impl component_paths; esoi run staleness_precision --impl import_closure

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](../SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
