# Specifications of parent_confirmation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### parent-confirmation

<!-- esoi-base: name=b482598b approach=2a952fa2 purpose=2ea953b9 description=96d6ec31 out_of_scope=0fa7ced2 measures_of_success=a61b4605 milestones=97161cc3 limitations=fd84d493 knowledge=0f1d8c7f parameters=d7fcf9c8 inputs=1f3cb895 outputs=d6d0939b application_question=db4fb055 problem_ids=9d6cdbbe ideal_ids=92916a86 metric_ids=d92db3c1 interface_name=b62dfae7 implementations=32560a65 selected=32560a65 authoritative_metric_id=d92db3c1 milestones_sentence=71a2776c -->

> Chosen now: [A Stage That Requires the Parent at the Peer Floor](#parent-confirmationpeer-floor) (it is the one selected).

**Name:** Confirm against the parent metric

**Approach:** Run the parent's metric with each leading implementation of the part in place, and confirm those not significantly below the best at the parent.

**Purpose:** Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

**Description:** Checks the leading implementations of a part against the whole it serves, because the part's own measure can rank them differently from the whole. Only the leaders are run at the parent, since a parent run costs far more than a run on the part. An implementation is confirmed when it is not significantly below the best implementation at the parent. When the part's own measure and the parent disagree on the order of the leaders, every other implementation is run at the parent too. An implementation with no parent result is never confirmed.

**Out of scope:** Ranking or choosing among implementations that are not leaders on the part's own measure, and judging the part where no parent metric exists.

**Measures of success:** The share of leaders confirmed at the parent (parent passed share and confirmed), and the rank agreement between the part's own measure and the parent.

**Milestones:**
- peer-floor-holds-an-arm [met=2026-12-15]
  - **Sentence:** Confirmed is false for any implementation significantly below the best at the parent (Fisher test).
- parent-result-for-leaders [met=2026-12-16]
  - **Sentence:** Every leader has a parent result, or a missing one that is never counted as a pass.

**Limitations:** Confirmation holds only for the leaders it was run on, and only as far as the parent setting really puts the part's implementation in place. A parent run costs far more than a run on the part.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-parent-confirmation-1 -->

**Parameters:** parent_metric (The metric of the whole the part serves), setting (The parent setting that puts one implementation of the part in place), leaders (The implementations run at the parent, being those whose confidence interval on the part's own measure overlaps the interval of the best one; optional, worked out from the results), extra_leaders (Whether to run all other implementations at the parent too, chosen when the part's own measure and the parent rank the leaders differently; optional)

**Inputs:** part_results (Each implementation's results on the part's own measure), parent_results (Each implementation's results at the parent, one set per setting)

**Outputs:** parent_result (Each implementation's result on the parent's metric, used as its result for the part; missing, and never counted as a pass, when it has no parent result), parent_passed_share (The share of parent cases the implementation passed, from 0 to 1, higher is better), confirmed (Whether the implementation meets the peer floor, meaning it is not significantly below the best implementation at the parent (two-sided exact Fisher test)), confirmed_reason (Why the implementation misses the peer floor, given only when it does), rank_agreement (1 minus how often the part's own measure and the parent rank the leaders differently, from 0 to 1, higher is better; one value for the whole set of leaders)

**Application question:** What is this a part of, and how can you tell when the whole is going well?

**Problem ids:**
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)
- [prob-any-lead-replaces-the-selected-arm](../../SPECS.md#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids:**
- [metric-parent-confirmation](#metric-for-confirm-against-the-parent-metric)

**Interface name:** ParentConfirming

**Implementations:**
- [peer-floor](#parent-confirmationpeer-floor) (A Stage That Requires the Parent at the Peer Floor)

**Selected:** [peer-floor](#parent-confirmationpeer-floor) (A Stage That Requires the Parent at the Peer Floor)

**Authoritative metric id:** [metric-parent-confirmation](#metric-for-confirm-against-the-parent-metric)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### parent-confirmation:peer-floor

<!-- esoi-base: name=7478ede9 description=54f293c4 advantages=952375ed disadvantages=2272fb40 artifacts=7ed050b2 solution_id=9b0c4cba uses_solution_ids=06474cab -->

**Name:** A Stage That Requires the Parent at the Peer Floor

**Description:** Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named).

**Advantages:** Built on the cascade's existing stages, so a part's gain that measurably costs the whole keeps an implementation from being selected, and it needs no new run command.

**Disadvantages:** It only holds an arm to the best arm and reports the leaders' parent results; it does not rank the leaders by the parent result (Cascading comparison does), and it does not report how often the part's own measure and the parent rank the leaders differently.

**Artifacts:**
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py::PeerFloor](interface.py)
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py::unmet](peer_floor.py)
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py::below_peer](peer_floor.py)
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py::parent_results](peer_floor.py)

**Solution id:** [parent-confirmation](#parent-confirmation) (Confirm against the parent metric)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Confirm against the parent metric

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=9b0c4cba measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=4c314d93 -->

**Metric id:** metric-parent-confirmation · **Measures:** [parent-confirmation](#parent-confirmation)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [parent-confirmation](#parent-confirmation) (Confirm against the parent metric)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: running the leading implementations of a part under the metric of the whole. Intended measurement: which implementation of the part serves the whole best. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
