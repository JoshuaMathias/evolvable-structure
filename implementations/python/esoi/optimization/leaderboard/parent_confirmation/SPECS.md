# Specifications of parent_confirmation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### parent-confirmation

<!-- esoi-base: name=187d20b6 description=650d04f1 purpose=d94fedc8 approach=0e550ada out_of_scope=a7933141 measures_of_success=a29844a6 milestones=c9b3aa65 limitations=8fcbb7a3 knowledge=0f1d8c7f parameters=cba75ea8 inputs=f30001db outputs=bf1e62d8 application_question=5d9d8fdc problem_ids=9d6cdbbe ideal_ids=92916a86 metric_ids=d92db3c1 interface_name=b62dfae7 implementations=32560a65 selected=32560a65 authoritative_metric_id=d92db3c1 delegates_to=6a86dd61 milestones_sentence=4973f38e -->

> Chosen now: [A stage that requires the parent at the peer floor](#parent-confirmationpeer-floor) (it is the one selected).

**Name**: Parent confirmation

**Description**: Holds a part to the whole it serves, so a part's gain that costs the whole is never selected. Run the parent's metric with each of the part's leading implementations in place, and take the parent result as that implementation's result.

**Purpose**: Holds a part to the whole it serves, so a part's gain that costs the whole is never selected.

**Approach**: Run the parent's metric with each of the part's leading implementations in place, and take the parent result as that implementation's result.

**Out of scope**: Choosing among the leaders by their parent results, which Cascading comparison does.

**Measures of success**: Selections that hold at the parent's metric, and how often the part's own measure and the parent rank the leaders differently.

**Milestones**:
- peer-floor-holds-an-arm [met=2026-12-15]
  - **Sentence**: The peer floor holds an arm to the best arm by a Fisher test (lead_requirement.below_peer).
- parent-result-for-leaders
  - **Sentence**: The parent result is taken as the part's result for the leaders.

**Limitations**: The parent result costs far more than the part's own, so it runs only for the leaders.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-parent-confirmation-1 -->

**Parameters**: The parent metric; the setting that puts a part's implementation in place; and the leaders, every implementation whose interval on the part's own measure overlaps the highest, and also the rest when the part's own measure and the parent rank the leaders differently.

**Inputs**: The part's own measure's results, and the parent's results per setting.

**Outputs**: Each implementation's parent result; how often the part's own measure and the parent rank the leaders differently.

**Application question**: Which parent metric does this part feed, and which setting runs it with a given implementation of the part?

**Problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)
- [prob-any-lead-replaces-the-selected-arm](../../SPECS.md#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids**:
- [metric-parent-confirmation](#metric-parent-confirmation)

**Interface name**: ParentConfirming

**Implementations**:
- [peer-floor](#parent-confirmationpeer-floor) (A stage that requires the parent at the peer floor)

**Selected**: [peer-floor](#parent-confirmationpeer-floor) (A stage that requires the parent at the peer floor)

**Authoritative metric id**: [metric-parent-confirmation](#metric-parent-confirmation)

**Delegates to**:
- [leaderboard](../SPECS.md#leaderboard) (Cascading comparison)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### parent-confirmation:peer-floor

<!-- esoi-base: solution_id=9b0c4cba name=6dac24d2 description=712d425e advantages=952375ed disadvantages=f9447b3c artifacts=e6ca77d1 -->

**Solution id**: [parent-confirmation](#parent-confirmation) (Parent confirmation)

**Name**: A stage that requires the parent at the peer floor

**Description**: Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. It does not yet take the parent result as the part's result for the leaders.

**Advantages**: Built on the cascade's existing stages, so a part's gain that measurably costs the whole keeps an implementation from being selected, and it needs no new run command.

**Disadvantages**: It only holds an arm to the best arm; it does not rank the leaders by the parent result, and it does not report how often the part's own measure and the parent rank the leaders differently.

**Artifacts**:
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py::PeerFloor](interface.py)
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py::unmet](peer_floor.py)
- [implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py::below_peer](peer_floor.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-parent-confirmation

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=9b0c4cba measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [parent-confirmation](#parent-confirmation) (Parent confirmation)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
