# Specifications of metric_refinement

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../SPECS.md#optimization)

## Solutions

### metric-refinement

<!-- esoi-base: name=014da1b1 approach=1b2eaa2f purpose=e2ff2caf description=2ef85595 out_of_scope=2e52a72f measures_of_success=ca067e7a milestones=347c94a9 knowledge=c5d3de6d tags=5c7bc81a parameters=cd7c1572 inputs=6c72f4c9 outputs=dcdf5934 effects=d077dc9c usage_notes=4b7703cb application_question=fc868f2e problem_ids=afa12281 ideal_ids=c9de3556 metric_ids=2d3a7ac8 implementations=3aba9753 selected=414b1b60 parent_problem_ids=aae851f8 authoritative_metric_id=2d3a7ac8 delegates_to=6a86dd61 ideal_ids_limitations=49536f2a milestones_sentence=1004f7e7 -->

> Chosen now: [Fit rated by the intent owner](#metric-refinementowner-rated-fit) (it is the one selected).

**Name:** Metric refinement

**Approach:** Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ.

**Purpose:** Refine each metric toward what its intent owner values.

**Description:** A metric is worth optimizing only as far as it represents its intent owner, and optimization makes any gap matter more, since implementations converge on whatever the metric rewards. A metric is therefore itself a solution with alternatives: its factors and weights, its cases, the way each tier is judged. The intent owner rates how well a metric represents what they value before it is relied on, and corrects it wherever an implementation scored well and served them poorly. A person's judgement is kept apart from an AI's and overrides it, and each correction is learned from. A metric refined for one solution is reused by others through its parameters, so an owner's contribution to a metric reaches every solution that metric serves.

**Out of scope:** What the intent owner should value; this solution represents their judgement and does not form it. It's also not a metric of a metric without end: the owner's own rating is where it stops.

**Measures of success:** The agreement between how a metric orders implementations and how its intent owner orders the same implementations when judging them directly.

**Milestones:**
- metric-refined-has
  - **Sentence:** Every metric refined has its intent owner's rating, with a reason for each level, given since the metric's specification last changed, as a review with no cost finds.
- simulated-ai-intent
  - **Sentence:** For all of 7 simulated AI intent owners, each with a metric of a different solution, the metric agrees with the owner's direct judgement more often once refined than under the best available baseline of a metric written once and left as it is.
- same-holds
  - **Sentence:** The same holds for all of 30.
- human-intent-owners
  - **Sentence:** Human intent owners of 5 intents find the same for 30 pairs of implementations of their own solutions, and each disagreement found has refined its metric and been judged again.
- metric-kept-solution
  - **Sentence:** One metric is kept as a solution in a hierarchy of metrics of its own and serves two solutions through its parameters, each with an authoritative metric that differs from every other's.

**Knowledge:**
- A measure used as a target drifts from what it stood for, so a metric is held to its intent owner's judgement again after implementations have been optimized on it. *(theory; Goodhart 1975; Campbell 1979)* <!-- k-metric-refinement-1 -->
- The intent owner chooses the metric implementations of the intent's solutions, and metric recursion stops at the owner's own rating. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-metric-refinement-2 -->
- Metrics can also be solutions, refined over time with alternative implementations, including versions of their cases. *(assumption; Chosen by the author; the Metric definition in the skill)* <!-- k-metric-refinement-3 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** The metric to refine, and the scale on which its intent owner rates it.

**Inputs:** A metric's specification, the specification of the solution it serves, and the implementations it has ordered.

**Outputs:** The intent owner's rating of how well the metric represents what they value, with a reason for each level, and each case where the metric's ordering and the owner's judgement part.

**Effects:** Keeps each rating with who gave it, a person's apart from an AI's.

**Usage notes:** `esoi.record_tier_one` keeps an intent owner's rating of a metric. A metric that rates other metrics names them in its `measures_metric_ids`. See docs/explanation/choosing-by-metric.md.

**Application question:** What metric should better reflect what you value, and on what scale will you rate how well it does?

**Problem ids:**
- [prob-metric-measures-a-stand-in](../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-faithful-measurement](../SPECS.md#ideal-faithful-measurement) (Faithful measurement)
  - **Limitations:** Whether what is measured is the implementation as it is truly used is outside the measurement, which compares a metric's ordering with its owner's judgement.
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

**Metric ids:**
- [metric-owner-representation](#metric-for-metric-refinement)

**Implementations:**
- [owner-rated-fit](#metric-refinementowner-rated-fit) (Fit rated by the intent owner)
- [metric-hierarchy](#metric-refinementmetric-hierarchy) (Metrics as solutions in a hierarchy of their own)

**Selected:** [owner-rated-fit](#metric-refinementowner-rated-fit) (Fit rated by the intent owner)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id:** [metric-owner-representation](#metric-for-metric-refinement)

**Delegates to:**
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Interface name, Parent ideal ids, Governs metric ids, Change driver.

### measure-owner-representation

<!-- esoi-base: name=0de6a4fb approach=ff965dc6 purpose=31f03e00 description=2595d593 measures_of_success=af5b0db2 milestones=fdde4a71 limitations=960b6d82 application_question=ec514f63 milestones_sentence=feb1809b -->

> No implementation is selected yet.

**Name:** Owner representation

**Approach:** Have the intent owner judge pairs of implementations directly, and count the pairs the metric orders as the owner did.

**Purpose:** Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

**Description:** What is optimized is what the metric rewards, so a metric is only as good as how closely it orders implementations as the intent owner would if they could judge each pair with full knowledge. The owner judges pairs of implementations directly, and the pairs the metric orders the same way are counted, so a metric that ranks well on a number and wrongly on what the owner values is found by its disagreements.

**Measures of success:** The share of pairs the metric orders as the owner does, over all pairs judged, and the agreement of the owner with themselves when they judge the same pair again.

**Milestones:**
- form-checked
  - **Sentence:** What counts as the owner judging a pair directly, and which pairs are drawn, is written so that two readers draw the same pairs from one set of implementations.
- one-metric-judged
  - **Sentence:** The owner judges pairs of one metric's implementations directly, and the share the metric orders alike is recorded.
- thirty-metrics-judged
  - **Sentence:** Thirty metrics are judged in the same way and the average share is above that of a metric chosen without the owner.
- owners-confirm
  - **Sentence:** Thirty owners say that the pairs where the metric differed from them were ones where the metric was wrong.

**Limitations:** The owner's direct judgement is limited by what they can observe of an implementation, so a metric can be right where the owner is mistaken. Direct judgement costs the owner's attention, so only a sample of pairs is ever judged. A value the owner holds goes unseen where no two compared implementations differ in it.

**Application question:** Which pairs of implementations does the owner judge, and by what do they judge them?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### metric-refinement:owner-rated-fit

<!-- esoi-base: name=75d406d8 description=62144618 advantages=d0e09134 disadvantages=a2ae389f artifacts=8668d3c3 solution_id=9b20962d uses_solution_ids=6a86dd61 -->

**Name:** Fit rated by the intent owner

**Description:** The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own.

**Advantages:** Because the owner rates the metric's specification, a metric is held to their judgement before any implementation is measured by it, at the cost of one reading. Because every value of the scale is defined and each level has its reason, a rating can be disputed and corrected.

**Disadvantages:** It is one judgement at one time of a metric's specification, so it does not show how the metric orders real implementations. The owner must attend to every metric that is rated, which is the attention a metric exists to spare.

**Artifacts:**
- `esoi.record_tier_one(config, METRIC, RATED_METRIC, ratings)` | keeps an intent owner's rating of a metric

**Solution id:** [metric-refinement](#metric-refinement) (Metric refinement)

**Uses solution ids:**
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### metric-refinement:metric-hierarchy

<!-- esoi-base: name=10217851 description=e69f686c advantages=a393a715 disadvantages=61c29568 solution_id=9b20962d sub_intent=c0607685 -->

**Name:** Metrics as solutions in a hierarchy of their own

**Description:** Each metric is a solution in an intent hierarchy of metrics, separate from the intent of the solution it serves. Its implementations are alternative forms of the metric, such as other weights, other cases or another way of judging, and they are compared by the metric's own metric: how often each orders implementations as the intent owner does when judging them directly. The best form is selected automatically, and one metric serves many solutions through its parameters. The intent owner's rating remains the first tier of each metric's own metric, which is where the hierarchy ends.

**Advantages:** Because a metric is compared as any implementation is, it improves by the same automatic selection as what it measures, with the owner contributing only direct judgements. Because metrics live in a hierarchy of their own, a refinement made for one solution reaches every solution that shares the metric.

**Disadvantages:** It needs the owner's direct judgement of enough pairs of implementations to compare forms of a metric, which few solutions have at first. A second hierarchy is more structure to understand and keep, and a change to a shared metric moves the selection of every solution it serves.

**Solution id:** [metric-refinement](#metric-refinement) (Metric refinement)

**Sub intent:** [measurement-quality](measurement-quality/SPECS.md#measurement-quality) (Measurement quality)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids.

## Metrics

### Metric for Metric refinement

<!-- esoi-base: purpose=73083c49 cascading_conditionals=e741c2ba expiration=347b981a solution_ids=9b20962d measuring_solution_ids=7fc425ef parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=4e5a71b1 cascading_conditionals_pass=84a15c0f cascading_conditionals_when=6d052e4a -->

**Metric id:** metric-owner-representation · **Measures:** [metric-refinement](#metric-refinement)

> **Formula:** The share of pairs of implementations that a metric orders as its intent owner does when judging the two directly, over all pairs evaluated.

**Formula:**

> **Measured by:**
>
> - **Owner representation** ([measure-owner-representation](#measure-owner-representation)): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

**Purpose:** The share of pairs of implementations that a metric orders as its intent owner does when judging the two directly, over all pairs evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A review with no cost that every metric the implementation refined has its intent owner's rating, with a reason for each level, given since the metric's specification last changed.
  - **Pass:** All pass.
  - **When:** After the idea tier passes.
- one-metric [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** One simulated AI intent owner judges directly each pair among the implementations of one solution, and the metric of that solution orders the same pairs, once as refined with the implementation and once as left by the best available baseline.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-metrics [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty diverse simulated AI intent owners do the same, each with the metric of a different solution, stopping at the first failure, so the first seven passing is reached on the way.
  - **Pass:** The value is above the baseline's for all thirty.
  - **When:** After one metric passes.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents judge directly thirty pairs of implementations of their own solutions, and their metrics order the same pairs as refined and as left by the baseline; each disagreement refines the metric and is judged again.
  - **When:** After thirty metrics pass.

**Expiration:** Results expire for a metric when its specification changes; a tier's result otherwise stands.

**Solution ids:**
- [metric-refinement](#metric-refinement) (Metric refinement)

**Measuring solution ids:**
- [measure-owner-representation](#measure-owner-representation) (Owner representation)

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-pragmatic-optimization)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
