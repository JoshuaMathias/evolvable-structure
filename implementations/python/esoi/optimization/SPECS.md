# Specifications of optimization

**Pragmatic Optimization**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

**Sub-intents**:
- [measuring](provide_measuring_solutions/measuring/SPECS.md#measuring) (Measuring Solutions)

## Intent

### optimization

<!-- esoi-base: name=cc035fd4 vision_statement=c8dca057 opportunities=0c47f29a solution_coherence=3af11305 solution_diagram=b7774162 implements=990c65f7 description=33365f2d advantages=a40f638c disadvantages=9a220102 artifacts=0927e4bc uses_solution_ids=b9e71d86 -->

**Name [human]:** Pragmatic Optimization

**Vision statement:** The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.

**Opportunities:** Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

**Solution coherence:** These solutions make improvement by metric continuous. Provide measuring solutions gives every metric a measuring solution to apply with its own parameters, held in one hierarchy apart from the intents of the solutions they measure. In that hierarchy, Refine metrics toward owner value holds each metric to its intent owner's judgement, and has Compare implementations by metric compare alternative forms of a metric by the owner's ratings. Explore alternatives widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Test metrics with known-worse implementations supplies deliberately worse implementations, which shows whether a metric rates a worse implementation lower. Replay real use measures an implementation on what people really asked, so a metric is judged on real use. Weigh metric parts folds accuracy, cost and time into one number, with weights from Set measure priorities from ideals, which records why and refuses to decide when its evidence decides nothing. Measure implementations on real cases measures every implementation as it is truly used, keeps each result with what produced it, and settles a case a script can decide with a scripted check before it spends a model call. Run metrics when they can change a decision weighs what a run costs against what it could change. It learns which results still describe what they measured from Check result freshness, and turns for what others have already measured to Grade public evidence. Grade public evidence grades what others report and sets each grade beside the standings that Compare implementations by metric holds. Compare implementations by metric reads each solution, its implementations and its metric from Hold intent specifications, and determines the best implementation tier by tier, stating how certain its lead is. It holds a part to the whole it serves by consulting Confirm against the parent metric. Promote the best implementation makes the implementation that Compare implementations by metric determines best its solution's selection, acting only on a lead stated certain and only on results produced on the same cases. Select implementations by context then serves that selection to all who depend on the solution. Work toward the next milestone finds the solution a request serves through Search specifications, directs the work to that solution's next priority, and shows what the work changed in the metric. It reads the metric's latest result from Compare implementations by metric. It trusts that result only when Check result freshness judges it current. It otherwise makes an offline run, within the limits that Run metrics when they can change a decision sets for it. Plan toward a milestone in periods turns each milestone into goals for shorter periods, so Work toward the next milestone knows what is next down to the day. Choose the highest leverage step names the one thing in a period that would change the most, rated by Measure leverage, and Keep next dates true moves a date that no longer says what comes next. Understand next focus orders from the highest containing solution down, and Know which scope applies now says which part the present moment belongs to.

**Solution diagram:** flowchart LR; n0["Provide measuring solutions"]; n1["Explore alternatives"]; n2["Test metrics with known-worse implementations"]; n3["Replay real use"]; n4["Refine metrics toward owner value"]; n5["Compare implementations by metric"]; n6["Weigh metric parts"]; n7["Set measure priorities from ideals"]; n8["Run metrics when they can change a decision"]; n9["Check result freshness"]; n10["Grade public evidence"]; n11["Hold intent specifications"]; n12["Confirm against the parent metric"]; n13["Promote the best implementation"]; n14["Work toward the next milestone"]; n15["Search specifications"]; n5 -->|"The comparison of alternative forms of a metric"| n4; n7 -->|"The priorities decided for each solution's metric"| n6; n9 -->|"Which results still describe what they measured"| n8; n10 -->|"Graded evidence that others measured"| n8; n5 -->|"The standings of one's own results"| n10; n11 -->|"Each solution, its implementations and its metric"| n5; n12 -->|"The result of the whole a part serves"| n5; n5 -->|"The implementation determined best and how certain its lead is"| n13; n15 -->|"The solution a request serves"| n14; n5 -->|"The latest result of a solution's metric"| n14; n9 -->|"Whether that result is still current"| n14; n8 -->|"The limits of an offline run"| n14

**Implements:** [optimize-intent](../SPECS.md#optimize-intent) (Optimize intent)

**Description [human]:** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.

**Advantages [human]:** The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. The automation tools and associated documentation make it efficient for AI to continuously iterate on a human intent, while ensuring ESOI is appropriately applied. The automated display of ESOI specifications and tracking of human corrections facilitates human intervention.

**Disadvantages [human]:** It pursues whatever the metric says, so a metric that misrepresents the owner is optimized just as faithfully. Its automation reaches only what a program can run; elsewhere a person applies the documentation by hand. A project must adopt the library's conventions and specification layout before it benefits.

**Artifacts [human]:**
- [implementations/python/esoi/optimization/flow.py::OptimizationFlow](flow.py) | the entry that calls each tool in turn
- [implementations/python/esoi/optimization/](.) | the tools themselves, one folder per solution
- $ esoi run | measures one implementation on a solution's cases
- $ esoi leaderboard | ranks the implementations of each solution
- $ esoi cascade | shows a metric's tiers and what to run next
- $ esoi select | shows or switches the implementation in use
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied
- `esoi.run("optimize-intent", ".")` | the call from code that returns the report of each tool

**Uses solution ids:**
- [intent-registry](../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [implementation-selection](../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [spec-search](../understanding/spec_search/SPECS.md#spec-search) (Search specifications)
- [evolve-way-of-working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Definitions:** text` to fill one): Definitions.

## Problems

### prob-measurements-untrusted

<!-- esoi-base: name=53f6819a description=a3b2d8d1 who_has_it=404c4feb significance=a2f9de06 impediment=ea8bec9f constraints=c9c5ee0f workarounds=d8275942 solution_ids=2a53ccc7 ideal_ids=bb0687e8 parent_problem_ids=aae851f8 -->

**Name:** Results untrusted

**Description:** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.

**Who has it:** Intent owners, and all who choose or improve an implementation by its metric.

**Significance:** On one extreme, a result that deserves no trust decides which implementation is used; on the other extreme, sound results are doubted, and every decision returns to personal judgement and the review of implementations.

**Impediment:** A number carries no trace of what produced it, keeping that trace costs effort each time something is measured, and chance makes small differences appear real.

**Constraints:** Keep with each result what produced it, so that anyone can produce it again. Compare only results produced under the same conditions. State how certain a difference is. Keeping what produced a result must cost little, less than doubting the result would.

**Workarounds:** Repeating a measurement, keeping a notebook of experiments, tests of statistical significance, and review by a second person.

**Solution ids:**
- [measurement-harness](measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [structure-check](../structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [public-evidence](when_metrics_are_run/public_evidence/SPECS.md#public-evidence) (Grade public evidence)
- [scripted-check](measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)
- [labelled-answer-check](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)
- [reference-set-check](measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Check returned sets against references)
- [resource-metering](measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)
- [pairwise-preference](measurement_harness/pairwise_preference/SPECS.md#pairwise-preference) (Prefer outputs pairwise)
- [real-use-replay](measurement_harness/real_use_replay/SPECS.md#real-use-replay) (Replay real use)
- [second-reading](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/second_reading/SPECS.md#second-reading) (Compare second readings)

**Ideal ids:**
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids:**
- [prob-best-alternative-unknown](../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-simulated-arm-false-loss

<!-- esoi-base: name=750123cb description=a79075e9 who_has_it=4ec8d8eb significance=38a16860 impediment=20615cd0 constraints=824cfc3a workarounds=7114b11f solution_ids=a247d845 ideal_ids=f7567552 parent_problem_ids=97efeebd -->

**Name:** Simulation compared as real

**Description:** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.

**Who has it:** Intent owners, and those who improve implementations through the early, low-cost tiers of a metric.

**Significance:** On one extreme, effort goes to correcting a selection that was right, or a sound implementation is passed over; on the other extreme, simulation is avoided and every comparison waits for costly real measurement.

**Impediment:** A simulated result and a real one have the same form, and what a simulation leaves unknown looks the same as what was not measured.

**Constraints:** Make each result declare whether it was simulated. Treat what is unknown as unknown, and not as a value. Keep simulation available wherever it lowers the cost of learning.

**Workarounds:** Labelling results by hand, and repeating every comparison in real operation.

**Solution ids:**
- [measurement-harness](measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)

**Ideal ids:**
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids:**
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-one-run-decides-a-ranking

<!-- esoi-base: name=04866742 description=ba06c7e7 who_has_it=93e234e3 significance=3c71aafb impediment=6d93c51f constraints=00aecc8f workarounds=54754a62 solution_ids=6a86dd61 ideal_ids=bb0687e8 parent_problem_ids=97efeebd -->

**Name:** One measurement decides

**Description:** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.

**Who has it:** Intent owners, and those who depend on a solution whose implementations vary in what they produce.

**Significance:** On one extreme, the implementation in use changes with the luck of the latest measurement; on the other extreme, measurement is repeated far beyond what the decision is worth.

**Impediment:** Each measurement appears complete in itself, the latest seems the most relevant, and repeating a measurement costs as much as making it.

**Constraints:** Combine repeated measurements of the same implementation under the same conditions into one result. Exclude measurements of anything that has since changed. Keep an implementation measured once comparable with one measured many times.

**Workarounds:** Averaging several measurements by hand, and choosing a larger sample.

**Solution ids:**
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)

**Ideal ids:**
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids:**
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-any-lead-replaces-the-selected-arm

<!-- esoi-base: name=61420b41 description=4c7147e1 who_has_it=685a7c7b significance=b6a9c81d impediment=dae97c4e constraints=b81f8e89 workarounds=5e8befb2 solution_ids=aee3135c ideal_ids=9c0ce18c parent_problem_ids=aae851f8 -->

**Name:** Selection follows any lead

**Description:** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.

**Who has it:** Those who depend on a solution, and its intent owner.

**Significance:** On one extreme, the selection changes back and forth with chance, and each change costs those who depend on it for no shown gain; on the other extreme, a demand for certainty keeps a better implementation out of use.

**Impediment:** How much lead is enough differs with what a change costs those who depend on the solution and with what further measurement would cost, so no single requirement suits every solution.

**Constraints:** Let each intent owner state, through the solution's metric, the lead required before the selected implementation is replaced. Use the best known implementation by default where none is stated. Decide between implementations that no lead separates by what else the intent owner values, such as cost.

**Workarounds:** A fixed margin, a person's approval of each change, and tests of statistical significance.

**Solution ids:**
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [parent-confirmation](leaderboard/parent_confirmation/SPECS.md#parent-confirmation) (Confirm against the parent metric)

**Ideal ids:**
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids:**
- [prob-best-alternative-unknown](../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-metric-measures-a-stand-in

<!-- esoi-base: name=4bc5ce1f description=f7fa73c2 who_has_it=7e2167ea significance=0a92b88e impediment=06b1fdb4 constraints=e5d5d8ed workarounds=b72dcdf1 solution_ids=ea495d62 ideal_ids=c9de3556 parent_problem_ids=aae851f8 -->

**Name:** Metric measures a stand-in

**Description:** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.

**Who has it:** Intent owners, and those who rely on a metric in place of reviewing implementations.

**Significance:** On one extreme, what the metric rewards is optimized faithfully while the outcome the owner values stays the same or declines, and a high result hides it; on the other extreme, metrics are distrusted altogether, and a person reviews every implementation again.

**Impediment:** The outcome an intent owner values is costly, slow or variable to measure and hard to put fully into words, something nearer at hand gives a quick and repeatable number, and the number alone does not show how far the two agree.

**Constraints:** Hold each metric to its intent owner's own judgement of what it should value. Measure the real thing, the problem solved in the wild, at the latest tier of every metric. Show that a metric's result falls for a worse implementation before it is relied on. Leverage what is quicker to measure wherever it lowers the cost of early tiers, and make evident which results came from it.

**Workarounds:** Trials in real conditions, comparing a metric with later outcomes, and review by those who use the result.

**Solution ids:**
- [metric-refinement](provide_measuring_solutions/measuring/metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)
- [measurement-harness](measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [discriminating-cases](measurement_harness/discriminating_cases/SPECS.md#discriminating-cases) (Test metrics with known-worse implementations)
- [structure-check](../structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [scripted-check](measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)
- [labelled-answer-check](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)
- [reference-set-check](measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Check returned sets against references)
- [resource-metering](measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)
- [pairwise-preference](measurement_harness/pairwise_preference/SPECS.md#pairwise-preference) (Prefer outputs pairwise)
- [real-use-replay](measurement_harness/real_use_replay/SPECS.md#real-use-replay) (Replay real use)
- [parent-confirmation](leaderboard/parent_confirmation/SPECS.md#parent-confirmation) (Confirm against the parent metric)
- [weighing-metric-parts](measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)
- [provide-measuring-solutions](provide_measuring_solutions/SPECS.md#provide-measuring-solutions) (Provide measuring solutions)

**Ideal ids:**
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Humble selection)

**Parent problem ids:**
- [prob-best-alternative-unknown](../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-improvement-unaccounted

<!-- esoi-base: name=c54077a4 description=6d965c7d who_has_it=08ffb418 significance=4d2f4f3e impediment=927c999e constraints=44aacf95 workarounds=f8213a8c solution_ids=8f2731c5 ideal_ids=09e53d05 parent_problem_ids=38c8dced -->

**Name:** Unaccounted improvement

**Description:** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.

**Who has it:** Intent owners, and the people and AI who improve implementations on their behalf.

**Significance:** On one extreme, a piece of work misses the priority or changes nothing, and the loss is that effort alone; on the other extreme, work that lowered the metric is reported as progress and built upon, so the loss compounds unseen.

**Impediment:** Whoever does the work is focused on the task at hand and is also the one who reports its outcome, and measuring before and after competes with the work for attention.

**Constraints:** Give whoever does the work its next priority without further instruction. Take the measure of a change independently of whoever made it. Avoid holding the work back for the sake of measuring it.

**Workarounds:** The worker's own report of what changed, review of completed work, and retrospectives.

**Solution ids:**
- [keep-metric-record](keep_metric_record/SPECS.md#keep-metric-record) (Work toward the next milestone)
- [plan-toward-a-milestone-in-periods](plan_in_periods/SPECS.md#plan-toward-a-milestone-in-periods) (Plan toward a milestone in periods)

**Ideal ids:**
- [ideal-best-available-implementation](#ideal-best-available-implementation) (Realized improvement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids:**
- [prob-progress-waits-on-people](../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-next-step-unknown

<!-- esoi-base: name=f9fc6336 description=3529553f who_has_it=462b20c3 significance=4b4ed717 solution_ids=5bb54ed3 ideal_ids=7e43951a parent_problem_ids=38c8dced -->

**Name:** Next step unknown

**Description:** Whoever should act next, a person or an AI, cannot tell which solution interface to use or which measurement to make toward a milestone, so progress waits for someone to decide it.

**Who has it:** Intent owners, and the people and AI who act for them.

**Significance:** On one extreme, an open list of options leaves the choice to whoever asks; on the other, one step is fixed that no longer serves the intent when its situation changes.

**Solution ids:**
- [understand-next-focus](keep_metric_record/SPECS.md#understand-next-focus) (Understand next focus)

**Ideal ids:**
- [ideal-self-evolving-structure](../SPECS.md#ideal-self-evolving-structure) (Self-sustaining progress)

**Parent problem ids:**
- [prob-progress-waits-on-people](../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Impediment, Constraints, Workarounds, Parent ideal ids.

## Ideals

### ideal-best-available-implementation

<!-- esoi-base: name=562057f0 principle=5a64af0e state_description=91ff1c48 hints_of_measurement=cac6928f problem_ids=31dfbc30 solution_ids=a6060d9d parent_ideal_ids=a7913531 -->

**Name:** Realized improvement

**Principle:** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.

**State description:** I am at the tiller before dawn when the mate, who learned to sail on another coast, shows me a different way to set the foresail. I don't weigh it by how strange it looks. I let the knotted line run out astern and count our speed, we reset the sail, and I count again: half a knot more, in the same wind. We keep it. I chalk both counts on the slate by the mast, where the next watch will see them without asking me. At first light I look astern, and the boats that follow our lantern have set their foresails the same way, though I sent no word. The harbor we were to reach by dusk is in sight a little after noon.

**Hints of measurement:** The time between an alternative being measured as better and all who depend on the solution benefiting from it declines, and the share of completed work whose effect on its metric is known rises toward all.

**Problem ids:**
- [prob-best-alternative-unknown](../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/SPECS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-improvement-unaccounted](#prob-improvement-unaccounted) (Unaccounted improvement)

**Solution ids:**
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [promote-the-winner](promote_the_winner/SPECS.md#promote-the-winner) (Promote the best implementation)
- [implementation-selection](../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [keep-metric-record](keep_metric_record/SPECS.md#keep-metric-record) (Work toward the next milestone)
- [parent-confirmation](leaderboard/parent_confirmation/SPECS.md#parent-confirmation) (Confirm against the parent metric)
- [plan-toward-a-milestone-in-periods](plan_in_periods/SPECS.md#plan-toward-a-milestone-in-periods) (Plan toward a milestone in periods)

**Parent ideal ids:**
- [ideal-review-by-metric](../SPECS.md#ideal-review-by-metric) (Optimized human value)

### ideal-metric-chosen-defaults

<!-- esoi-base: name=00d0d8c0 principle=02336762 state_description=205a942d hints_of_measurement=26a2ea8b problem_ids=00f47ee8 solution_ids=3ee044d3 parent_ideal_ids=a7913531 -->

**Name:** Humble selection

**Principle:** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.

**State description:** It is my bakery, and for twenty years the loaf on its shelves has been my own recipe. This morning I set that loaf on the long table among the others my bakers made, each on a plain plate with no name beside it. One comes from the new hand, who learned her trade in another country. The tasters come down the table holding the same card, the one I wrote before anyone lit an oven: crust, crumb, how it keeps until evening. When the cards are counted, the plate that wins is not mine. I taste it, and I understand at once. No one asks whose it is. By the next morning its recipe hangs beside every oven in the bakery, and I find I am glad to be kneading it. In the corner of the card I add a line about the crust: the card did not ask about it, and it mattered.

**Hints of measurement:** The share of solutions whose implementation in use is the one its authoritative metric determines best rises toward all, while selections decided by a person's preference against the metric decline; where an intent owner disagrees with a selection, the disagreement changes the metric.

**Problem ids:**
- [prob-best-alternative-unknown](../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/SPECS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-selection-default-kept-twice](../runtime/implementation_selection/SPECS.md#prob-selection-default-kept-twice) (Decision and use diverge)
- [prob-any-lead-replaces-the-selected-arm](#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)
- [prob-alternatives-unconsidered](alternative_exploration/SPECS.md#prob-alternatives-unconsidered) (Narrow exploration)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Solution ids:**
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [promote-the-winner](promote_the_winner/SPECS.md#promote-the-winner) (Promote the best implementation)
- [implementation-selection](../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [alternative-exploration](alternative_exploration/SPECS.md#alternative-exploration) (Explore alternatives)
- [metric-refinement](provide_measuring_solutions/measuring/metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)

**Parent ideal ids:**
- [ideal-review-by-metric](../SPECS.md#ideal-review-by-metric) (Optimized human value)

### ideal-trustworthy-evidence

<!-- esoi-base: name=b60bfbae principle=fa7a53bc state_description=2b863401 hints_of_measurement=30a36c69 problem_ids=58fba27d solution_ids=ed66bd75 parent_ideal_ids=a7913531 -->

**Name:** Trustworthy evidence

**Principle:** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.

**State description:** I kneel at a brass marker set in the rock of a hillside and read the height stamped on it. Beside the number are the date, the instrument, and the marker it was measured from. I did not set it, and I have never met who did. I level my own instrument, sight back along the same line, and arrive at the same height, within the width the stamp told me to expect. So I build on it: my line runs on from this marker across the valley, and beside each height I leave, I stamp how I came by it. Far along, two of my readings differ by less than that width, and I write them down as the same. Someone I will never meet is going to kneel here.

**Hints of measurement:** The share of results that can be produced again from what is kept with them approaches all, comparisons between results of unlike conditions decline toward none, and differences reported as certain are rarely reversed by further measurement.

**Problem ids:**
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)
- [prob-one-run-decides-a-ranking](#prob-one-run-decides-a-ranking) (One measurement decides)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-any-lead-replaces-the-selected-arm](#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)
- [prob-improvement-unaccounted](#prob-improvement-unaccounted) (Unaccounted improvement)

**Solution ids:**
- [keep-metric-record](keep_metric_record/SPECS.md#keep-metric-record) (Work toward the next milestone)
- [leaderboard](leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [measurement-harness](measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [structure-check](../structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [public-evidence](when_metrics_are_run/public_evidence/SPECS.md#public-evidence) (Grade public evidence)
- [scripted-check](measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)
- [labelled-answer-check](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)
- [reference-set-check](measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Check returned sets against references)
- [resource-metering](measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)
- [pairwise-preference](measurement_harness/pairwise_preference/SPECS.md#pairwise-preference) (Prefer outputs pairwise)
- [real-use-replay](measurement_harness/real_use_replay/SPECS.md#real-use-replay) (Replay real use)
- [parent-confirmation](leaderboard/parent_confirmation/SPECS.md#parent-confirmation) (Confirm against the parent metric)
- [second-reading](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/second_reading/SPECS.md#second-reading) (Compare second readings)
- [weighing-metric-parts](measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)
- [provide-measuring-solutions](provide_measuring_solutions/SPECS.md#provide-measuring-solutions) (Provide measuring solutions)

**Parent ideal ids:**
- [ideal-review-by-metric](../SPECS.md#ideal-review-by-metric) (Optimized human value)

### ideal-faithful-measurement

<!-- esoi-base: name=30baa0d1 principle=3f843255 state_description=34ac9025 hints_of_measurement=b7567412 problem_ids=beadf9d6 solution_ids=2dd8eff9 parent_ideal_ids=bb0687e8 -->

**Name:** Faithful measurement

**Principle:** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.

**State description:** I have cast a bell for the tower of a town in the hills. In the foundry yard I strike it, and it rings clean against the stone walls. I am pleased, and I know this tells me little: the bell was not made for my yard. So I have this very bell hauled up and hung where it will hang for a hundred years, and I walk out past the last houses to the far pasture, where the shepherds must hear it at dusk. I wait there among the sheep. When it rings, the note is thinner than I hoped, and a shepherd does not turn his head. I walk back knowing exactly what to change, and grateful that I did not take the yard's word for it.

**Hints of measurement:** The agreement between an implementation's measured result and the outcome observed where it is truly used rises with each tier of a metric, and the share of metrics shown able to tell a worse implementation from a better one approaches all.

**Problem ids:**
- [prob-evaluation-detached-from-shipped-code](measurement_harness/SPECS.md#prob-evaluation-detached-from-shipped-code) (Measurement of a copy)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Solution ids:**
- [measurement-harness](measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [discriminating-cases](measurement_harness/discriminating_cases/SPECS.md#discriminating-cases) (Test metrics with known-worse implementations)
- [metric-refinement](provide_measuring_solutions/measuring/metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)
- [scripted-check](measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)
- [labelled-answer-check](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)
- [reference-set-check](measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Check returned sets against references)
- [resource-metering](measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)
- [pairwise-preference](measurement_harness/pairwise_preference/SPECS.md#pairwise-preference) (Prefer outputs pairwise)
- [real-use-replay](measurement_harness/real_use_replay/SPECS.md#real-use-replay) (Replay real use)
- [weighing-metric-parts](measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)
- [provide-measuring-solutions](provide_measuring_solutions/SPECS.md#provide-measuring-solutions) (Provide measuring solutions)

**Parent ideal ids:**
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

## Metrics

### Metric for Plan toward a milestone in periods

<!-- esoi-base: purpose=3ae196e4 cascading_conditionals=72aa2562 formula=6152ed40 solution_ids=cde30f2b measuring_solution_ids=f9028ead parameters=0247cd8e -->

**Metric id:** metric-period-goals-met-on-time · **Measures:** [plan-toward-a-milestone-in-periods](plan_in_periods/SPECS.md#plan-toward-a-milestone-in-periods)

**Formula:** [(measure-success-share.share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** Period goals met on time

**Cascading conditionals:** one-quest [sample=sample:1 | real=yes | tier=3]

**Solution ids:**
- [plan-toward-a-milestone-in-periods](plan_in_periods/SPECS.md#plan-toward-a-milestone-in-periods) (Plan toward a milestone in periods)

**Measuring solution ids:**
- [measure-success-share](provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a goal of a period is met by the end of that period. Period: the period planned in. Perspective: the person whose goal it is.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Switching tier:** text` to fill one): Switching tier, Expiration, Command.
