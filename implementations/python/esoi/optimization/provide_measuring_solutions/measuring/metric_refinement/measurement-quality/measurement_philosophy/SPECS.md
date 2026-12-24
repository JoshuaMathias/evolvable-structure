# Specifications of measurement_philosophy

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### measurement-philosophy

<!-- esoi-base: name=06ade322 approach=8429cc4d purpose=146055f5 description=243f80ac out_of_scope=d85eda5a measures_of_success=fba44a05 milestones=0904551b limitations=93ac9e11 knowledge=d249cf1a parameters=4c3b368a inputs=315e9ace outputs=72c5de1d effects=92d46394 usage_notes=641da216 application_question=0f03fcde problem_ids=8ee73612 ideal_ids=55edc935 metric_ids=c234f9d6 interface_name=2d892954 implementations=6e4d118a selected=5b8874f5 authoritative_metric_id=c234f9d6 milestones_sentence=3efa02f7 -->

> Chosen now: [Ideals-Derived Priorities with Certainty by Stage](#measurement-philosophyideals-derived-priorities) (it is the one selected).

**Name:** Set measure priorities from ideals

**Approach:** Count each measure as much as the ideals it serves, and raise the certainty each stage requires with the stage's cost, up to a last stage set by the cost of a wrong result.

**Purpose:** Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.

**Description:** Decides from a solution's ideals and its Measures of success what matters about the solution, and how certain a result must be at each stage of its cascade (the ordered checks, cheapest first). Each measure counts as much as the ideals it serves, by how much of each ideal it covers (read from the problem, ideal and solution links already specified), and a cost counts against the solution. With no reason to rate one measure above another, measures get equal shares (two get 0.5 each), and each share is split equally again among the measures inside it. Where the ideals justify one measure as more but state no amount, the amount is open for the owner (see the milestone justified-more-example). The measures and their grouping come from the scope of the intent, which must state what each group represents, justify it and name or remove overlap, because equal shares depend on how measures are grouped. The required certainty rises stage by stage with each stage's cost, up to the level the evidence standard sets at the last stage from the cost of a wrong result. Thin ideals give equal shares, and the output says so. Priorities the owner states replace the decided ones.

**Out of scope:** What a solution's ideals should be, how much data a decision needs, and whose views count. The certainty itself is not decided here: it is read from the evidence standard.

**Measures of success:** The priorities it decides put a solution's measures in the order the owner ranks them, tested on the owner's past corrections of a weight (the metric measurement-philosophy). Each measure's strength follows the share of its ideals it covers. Each stage's required certainty rises with the stage's cost, to the evidence standard's level at the last stage. A thin-ideals solution is reported as equal shares. No weight or stage threshold is set by hand. The share of priorities a person overrides falls.

**Milestones:**
- owner-priority-corrections
  - **Sentence:** The fixture of the owner's weight and ranking corrections holds 30 cases, so tier 4 of the metric measurement-philosophy can run. Found so far: one stated correction with no figure.
- scope-states-grouping
  - **Sentence:** For each scale, the scope of its intent states what every group of measures represents and why they are grouped so, naming or removing overlap. Done for specification quality (see Weighing); gap for every other scale.
- justified-more-example
  - **Sentence:** Open for the owner: when one measure is justified as more with no amount stated, the default splits the difference by the number of measures, whereas maximum entropy with only 'A is at least B' gives 0.5 and 0.5. The owner chooses.
- priorities-decided-for-one-solution
  - **Sentence:** The metric measurement-philosophy passes tier 3: for one real solution the decided order of measures is the owner's.
- stage-certainty-from-standard
  - **Sentence:** Every pass threshold of a cascade (all cases at tiers 2 to 4, 90 percent above) is a certainty decided from the evidence standard, and no cascade holds one set by hand.
- matches-owner-on-thirty
  - **Sentence:** The metric measurement-philosophy passes tier 4 (30 corrections): every correction matches, and more of them than equal priorities would match.

**Limitations:** It is only as good as the ideal links: a solution with few or uneven ideals gets flat or skewed priorities, and the output says so. It reads the Measures of success text as the solution's list of measures, so a short text gives a short list. It orders what the ideals already say and cannot add an ideal the owner never wrote.

**Knowledge:**
- How much data is enough is decided by judging on every case and source reachable at reasonable cost and not on the ones at hand, so the standard sets how much data a decision needs and a result records how much it used. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-1 -->
- Alternatives are compared by number, never by impression where a measurement is possible, and every comparison states how sure it is. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives." Also: "my experience with machine learning experiments, which taught me the value of statistical comparisons to make decisions.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-2 -->
- The perspectives that would judge differently are looked for and measured, through a blind second rater or a person's correction overriding an AI's, and never argued away. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives." Also: "I found myself dissatisfied with bias in scientific research and existing methods for evaluating theories and paradigms.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-3 -->
- A result is objective for a stated context (its cases, its raters, its intent) and not for all contexts, so every result records what it was run on. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "These values ... define how I evaluate objective truth (I consider objectivity to be relative and contextual).")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-4 -->
- The weights of a metric's parts are the measurement philosophy applied to the particular solution, so priorities come from the solution's own ideals and not from numbers chosen without reasons. *(lesson; person:the owner, 2026-12-16: "Metric balance weights are intended to represent the measurement philosophy applied to the particular solution, esoi can provide a measurement solution for deciding weights of a solution's metrics.")* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-philosophy-1 -->
- A metric is a limited approximation of an intent, and metrics are defined to quantify intellectual humility and uncertainty with sensible weights for different factors, so the certainty a stage requires is stated and not assumed. *(assumption; person:Joshua, SKILL.md, principle 7: "Metrics are defined to quantify intellectual humility and uncertainty, with sensible weights for different factors to take into account.")* [perspective: Joshua, as ESOI's author] [context: the ESOI library, principles of SKILL.md] <!-- k-measurement-philosophy-2 -->
- The number of cases and tiers a metric runs depends on the priority of the solution and the cost per case, and 90 to 100 percent on the fourth tier may be enough to move forward, so the certainty required at a stage rises with the stage's cost. *(assumption; person:Joshua, SKILL.md, principle 10, standard tiers: "the number of cases and tiers to run on depends on the priority of the solution and the cost per case"; "90-100% on Tier 4 is sufficient to move forward".)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, principles of SKILL.md] <!-- k-measurement-philosophy-3 -->
- With no justification to treat one option as more than another, options get equal shares (two options 0.5 each), each share is split again by the same rule among the options inside it, and where one is justified as more, how much more is itself split by default by the number of options (0.5 against 0.25 and 0.25); this is intellectual humility applied to numbers, called here nested indifference. *(assumption; person:the owner, 2026-12-16 (relayed): the default rule is intellectual humility applied to numbers, equal shares unless justified, applied recursively inside each share.)* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-philosophy-4 -->
- Giving equal probability to options with no reason to prefer one is the principle of indifference (the principle of insufficient reason), so equal shares by default has a long-standing basis. *(theory; Laplace, Essai philosophique sur les probabilites, 1814; named the principle of indifference by Keynes, A Treatise on Probability, 1921)* [perspective: probability theory] [context: options with no stated reason to prefer one] <!-- k-measurement-philosophy-5 -->
- Under no constraint beyond the options themselves, the maximum-entropy distribution, the one maximally noncommittal about missing information, is the equal one. For the owner's example of A against B and C, maximum entropy with the group totals stated as equal gives 0.5, 0.25 and 0.25, the same as nested indifference, while plain indifference without the grouping gives a third each; so nested indifference equals maximum entropy once the grouping is stated. *(theory; Jaynes, Information Theory and Statistical Mechanics, Physical Review 106(4), 1957, pp. 620-630)* [perspective: maximum entropy inference] [context: probability assignment from partial knowledge] <!-- k-measurement-philosophy-6 -->
- Equal weights on predictors are robust: unit-weighted linear models often predict as well as or better than fitted weights, because fitted weights carry estimation error. *(evidence; Dawes, The robust beauty of improper linear models in decision making, American Psychologist 34(7), 1979, pp. 571-582)* [perspective: judgement and decision research] [context: predicting a numerical criterion from numerical predictors] <!-- k-measurement-philosophy-7 -->
- Equal weighting heuristics (tallying, which weighs all cues equally, and 1/N, which allocates resources equally across alternatives) can match or beat more complex methods, and out of sample the naive 1/N portfolio is hard to beat by optimised allocations. *(evidence; Gigerenzer and Gaissmaier, Heuristic decision making, Annual Review of Psychology 62, 2011, pp. 451-482; DeMiguel, Garlappi and Uppal, Optimal versus naive diversification, Review of Financial Studies 22(5), 2009, pp. 1915-1953)* [perspective: heuristics research and portfolio theory] [context: uncertain environments with limited data] <!-- k-measurement-philosophy-8 -->
- Indifference gives different answers under different partitions of the options (Bertrand's paradox), so the scope of an intent must state and justify its options and their grouping, for example whether precision stands against efficiency and clarity as two groups, and name or remove overlap between options (double counting); this is why equal shares depend on the scope. *(theory; Bertrand, Calcul des probabilites, 1889)* [perspective: probability theory] [context: assigning equal shares over a chosen partition] <!-- k-measurement-philosophy-9 -->

**Parameters:** override (Priorities the owner states, which replace the decided ones. Optional), meanings (What each measure and each group of measures represents, stated by the scope of the intent. A group with no stated meaning is invalid, and this solution rejects it)

**Inputs:** solution (Its ideals, its purpose and its Measures of success text), decision (What is being decided, such as the weights of a metric's parts or the pass bar of a stage), evidence_standard (What Epistemology decided for this decision: the data bound, comparison, confidence, perspectives and context required. This solution takes it as given and does not ask for it)

**Outputs:** priorities (The solution's measures in order, each with how strongly it counts (equal shares unless the ideals justify more) and the reason, drawn from its ideals), required_certainty (The certainty each stage of the cascade must reach to pass. It rises with each stage's cost, up to the evidence standard's level at the last stage)

**Effects:** returns_only (It returns the priorities and the certainty and writes nothing)

**Usage notes:** Called by Weighing for each metric with more than one part, and by a metric's cascade for the certainty each stage requires, including a metric with one part. A person calls it directly only to give an Override.

**Application question:** What do you rank above what this solution's ideals and Measures of success already say, if anything?

**Problem ids:**
- [prob-priorities-invented-per-metric](../SPECS.md#prob-priorities-invented-per-metric) (Measure priorities invented)
- [prob-role-left-out](../SPECS.md#prob-role-left-out) (Role left out of the metric)

**Ideal ids:**
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)
- [ideal-timely-affordable-evidence](../../../../../when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Metric ids:**
- [metric-measurement-philosophy](#metric-for-set-measure-priorities-from-ideals)

**Interface name:** Measurement philosophy

**Implementations:**
- [ideals-derived-priorities](#measurement-philosophyideals-derived-priorities) (Ideals-Derived Priorities with Certainty by Stage)
- [owner-ranked-measures](#measurement-philosophyowner-ranked-measures) (Owner-Ranked Measures)
- [fitted-from-outcomes](#measurement-philosophyfitted-from-outcomes) (Outcome-Fitted Priorities)

**Selected:** [ideals-derived-priorities](#measurement-philosophyideals-derived-priorities) (Ideals-Derived Priorities with Certainty by Stage)

**Authoritative metric id:** [metric-measurement-philosophy](#metric-for-set-measure-priorities-from-ideals)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### measurement-philosophy:ideals-derived-priorities

<!-- esoi-base: name=0144bddc description=9846a0bc advantages=3ee9ad90 disadvantages=b3487625 solution_id=f7a8c37e uses_solution_ids=acc3755e -->

**Name:** Ideals-Derived Priorities with Certainty by Stage

**Description:** Each measure of success counts as strongly as the ideals it serves, in proportion to how much of each ideal it covers (read from the problem, ideal and solution links already specified), and a cost counts against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. When the ideals are too thin to rank the measures, the priorities are flat and the output says so.

**Advantages:** A solution needs no extra writing, because the links it already has decide the priorities, and each priority's reason is the ideals it serves, so a person can trace it. Hand-set weights and stage thresholds are no longer needed.

**Disadvantages:** It is only as good as the ideal links: a solution with few or unevenly written ideals gets flat or skewed priorities, and it cannot see a measure that serves an ideal nobody linked.

**Solution id:** [measurement-philosophy](#measurement-philosophy) (Set measure priorities from ideals)

**Uses solution ids:**
- [epistemology](../epistemology/SPECS.md#epistemology) (Settle what counts as evidence)
- [evolve-philosophy](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) (Evolve a philosophy)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### measurement-philosophy:owner-ranked-measures

<!-- esoi-base: name=6e566b4d description=5a341f20 advantages=674dd95b disadvantages=1cd707fe solution_id=f7a8c37e uses_solution_ids=0d2d5972 -->

**Name:** Owner-Ranked Measures

**Description:** The owner ranks the solution's measures once, and the ranking is kept as the priorities with the owner's reason for each rank, a cost ranked as counting against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result.

**Advantages:** It is direct, because the owner's own judgement is the priority, and cheap to audit, because there is one ranking and one reason for each rank.

**Disadvantages:** It does not scale across hundreds of solutions, because each needs the owner's attention, and it goes stale when the ideals change until the owner ranks again.

**Solution id:** [measurement-philosophy](#measurement-philosophy) (Set measure priorities from ideals)

**Uses solution ids:**
- [epistemology](../epistemology/SPECS.md#epistemology) (Settle what counts as evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### measurement-philosophy:fitted-from-outcomes

<!-- esoi-base: name=774c06dd description=88a9f26a advantages=30423152 disadvantages=d2e75415 solution_id=f7a8c37e uses_solution_ids=0d2d5972 -->

**Name:** Outcome-Fitted Priorities

**Description:** Priorities are fitted from how well each measure predicts a real outcome recorded later, each with its fitted strength and the interval of that strength as its reason. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. Where too few outcomes are recorded it decides no priorities and says so.

**Advantages:** It is grounded in what actually happened, so a measure that does not predict the outcome loses strength without anyone arguing it down, and where its outcomes are enough it can replace a priority that the ideals or an owner only suggest.

**Disadvantages:** It needs recorded outcomes, which most solutions lack, it takes time to wait for them, and a noisy outcome gives noisy priorities.

**Solution id:** [measurement-philosophy](#measurement-philosophy) (Set measure priorities from ideals)

**Uses solution ids:**
- [epistemology](../epistemology/SPECS.md#epistemology) (Settle what counts as evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Set measure priorities from ideals

<!-- esoi-base: purpose=ab3d3501 cascading_conditionals=4bb71f71 formula=702936b7 expiration=461cc20d solution_ids=f7a8c37e measuring_solution_ids=cd4c6f6b parameters=ab7c2432 parent_metric_ids=a9032c15 run_policy_ids=a8083038 cascading_conditionals_instruction=d65d8578 cascading_conditionals_pass=3bd55b86 cascading_conditionals_when=dc578192 -->

**Metric id:** metric-measurement-philosophy · **Measures:** [measurement-philosophy](#measurement-philosophy)

**Formula:** [(measurement-harness.Passed share, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The formula uses the Passed share output of measurement-harness (Real measurement), from 0 to 1 with 1 higher: the share of decisions where the implementation's answer is the owner's choice.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric are run at no cost. Each is a solution with its ideals and measures, and its right priorities are known by construction. The four situations are: a measure serving two ideals, a cost, thin ideals, and stage certainty.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation or the cases change.
- one-correction [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real correction by the owner of a weight or a ranking of measures is replayed: the priorities the implementation decides for that case is compared with what the owner chose.
  - **Pass:** The decided priorities is the owner's choice.
  - **When:** After the form tier passes.
- thirty-corrections [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real corrections by the owner are replayed the same way, and the run stops at the first mismatch.
  - **Pass:** Every correction matches, and more of them than equal priorities for every measure would match.
  - **When:** After one correction matches, and only once the labelled fixture holds thirty real corrections of the owner.
- hundred-decisions [sample=sample:100 | real=yes | tier=5]
  - **Instruction:** One hundred decisions across the intents of ESOI and two projects that apply it are each judged by their intent owner, a person, as the priorities they would have chosen. The hundred include at least one for each kind of decision (a selection, a rating, a weight) and each level of stakes (low, medium, high), and more for the common ones.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** After thirty corrections match.
- three-hundred-decisions [sample=sample:300 | real=yes | tier=6]
  - **Instruction:** Three hundred decisions are judged the same way, drawn so that each kind of decision occurs as often as in real use.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** After one hundred decisions pass.
- thousand-decisions [sample=sample:1000 | real=yes | tier=7]
  - **Instruction:** One thousand decisions are judged the same way.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** Only when the owner directs a thousand-decision run, after three hundred decisions pass.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents are shown the priorities decided for thirty of their own decisions and say whether each is the one they would have chosen. Each mismatch is traced to the implementation or to the metric and improves the one at fault.
  - **When:** After the hundred decisions pass.

**Expiration:** Results expire when the rule that decides priorities, the ideals and measures it reads, or the cases change, and not otherwise.

**Solution ids:**
- [measurement-philosophy](#measurement-philosophy) (Set measure priorities from ideals)

**Measuring solution ids:**
- [measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: solutions whose measures have a right order. Three sources, in this order. First, cases made for the metric. Second, the owner's recorded corrections of a weight or a ranking. Third, solutions whose owners judge the order. Each case holds the solution, its ideals and measures, and the order the owner chose. The made cases cover four situations. A measure serving two ideals counts more than one serving one. A cost counts against a measure. A solution with thin ideals gets flat priorities, marked as flat. Stage certainty rises with the stage's cost and reaches the evidence standard's at the last stage. Pass rule: a case passes when the priorities the implementation decides put the measures in the owner's order. A thin-ideals case must be reported as flat, not given a guessed order. Every stage's certainty must be at least the previous stage's, and the last must equal the evidence standard's. Ensures: the priorities and stage certainties the implementation decides are the ones the solution's owner would have chosen from the solution's own ideals. Limits: the owner's recorded corrections of a weight are still too few to fill the thirty-correction tier. A case made for the metric has a right order by construction, which a real solution lacks. A correction records the order the owner chose, not the ideals that produced it.
- **Check answers against labels** ([labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** The labelled cases are the owner's corrections of a weight or a ranking of measures, each labelled with the order the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's order and any order the owner states would have done as well. No implementation learns from the cases, so there are no splits.

**Parent metric ids:**
- [metric-epistemology](../epistemology/SPECS.md#metric-for-settle-what-counts-as-evidence)

**Run policy ids:**
- [when-metrics-are-run](../../../../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
