# Records of optimization

**ESOI library's optimization tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### optimization

<!-- esoi-base: name=eaac6d8c vision_statement=80987a04 implements=2d995142 opportunities=29ee1a9e description=33365f2d advantages=a40f638c disadvantages=9a220102 artifacts=db613759 uses_solution_ids=8bda1017 solution_coherence=5d8f8b42 solution_diagram=88a05fb5 -->

**Name**: ESOI library's optimization tools

**Vision statement**: The best known implementation of every solution is determined by a metric that represents its intent owner, and implementations improve continuously through a pragmatic balance of measurement and immediate improvement.

**Implements**: [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)

**Opportunities**: Automation makes measurement cheap enough to compare alternatives no one would have compared by hand, so AI can iterate on a human intent continuously while its owner contributes at the metric. Rating ideas before they are built, and drawing on what others have already measured, could extend optimization to choices made before anything exists.

**Description**: An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.

**Advantages**: The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. The automation tools and associated documentation make it efficient for AI to continuously iterate on a human intent, while ensuring ESOI is appropriately applied. The automated display of ESOI specifications and tracking of human corrections facilitates human intervention.

**Disadvantages**: It pursues whatever the metric says, so a metric that misrepresents the owner is optimized just as faithfully. Its automation reaches only what a program can run; elsewhere a person applies the documentation by hand. A project must adopt the library's conventions and specification layout before it benefits.

**Artifacts**:
- [implementations/python/esoi/optimization/flow.py::OptimizationFlow](flow.py) | the entry that calls each tool in turn
- [implementations/python/esoi/optimization/](.) | the tools themselves, one folder per solution
- $ esoi run | measures one implementation on a solution's cases
- $ esoi leaderboard | ranks the implementations of each solution
- $ esoi cascade | shows a metric's tiers and what to run next
- $ esoi select | shows or switches the implementation in use
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied
- `esoi.run("esoi-optimization", ".")` | the call from code that returns the report of each tool

**Uses solution ids**:
- [intent-registry](../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [spec-search](../understanding/spec_search/RECORDS.md#spec-search) (Specification search)

**Solution coherence**: Each solution here supplies one thing that continuous improvement by metric needs: alternatives worth comparing, results that can be trusted, measuring only where it is worth its cost, a sound determination of the best, its use by everyone, and an account of what each piece of work changed. Alternative exploration widens what is compared beyond what a solution's contributors already know. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. It shows through Discriminating cases that the metric can tell a better implementation from a worse one. It first asks Measurement policy whether a run is worth its cost, and it keeps each result in the log that Cascading comparison reads. Measurement policy spends effort on measuring only where what is learned is worth more than it costs. It learns from Result currency which results still describe what they measured, and it turns to Public evidence for what others have already measured. Public evidence grades what others report, and it sets each grade beside the standings that Cascading comparison holds. Cascading comparison determines the best implementation of each solution, tier by tier from least to most costly, and says how certain its lead is. Automatic promotion puts that implementation into use for all who depend on the solution. It acts only on a lead that Cascading comparison has determined, and only on results that Real measurement produced on the same cases. Measured improvement directs each piece of work to its solution's next priority and shows what the work changed in the metric. It finds the solution a request serves through Specification search. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending.

**Solution diagram**: flowchart LR; AE["Alternative exploration"]; RM["Real measurement"]; DC["Discriminating cases"]; MP["Measurement policy"]; RC["Result currency"]; PE["Public evidence"]; CC["Cascading comparison"]; AP["Automatic promotion"]; MI["Measured improvement"]; DC -->|"Whether the metric rated each worse implementation lower"| RM; MP -->|"Whether a run may proceed"| RM; CC -->|"The log of results and how they are compared"| RM; RC -->|"Which results still describe what they measured"| MP; PE -->|"Graded evidence that others measured"| MP; CC -->|"The standings of one's own results"| PE; CC -->|"The implementation determined best and how certain its lead is"| AP; RM -->|"Results kept with what produced them"| AP

## Problems

### prob-measurements-untrusted

<!-- esoi-base: name=53f6819a description=a3b2d8d1 who_has_it=404c4feb significance=a2f9de06 impediment=ea8bec9f constraints=080a265f workarounds=d8275942 solution_ids=f1a216db ideal_ids=bb0687e8 parent_problem_ids=aae851f8 -->

**Name**: Results untrusted

**Description**: A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.

**Who has it**: Intent owners, and all who choose or improve an implementation by its metric.

**Significance**: On one extreme, a result that deserves no trust decides which implementation is used; on the other extreme, sound results are doubted, and every decision returns to personal judgement and the review of implementations.

**Impediment**: A number carries no trace of what produced it, keeping that trace costs effort each time something is measured, and chance makes small differences appear real.

**Constraints**: Keep with each result what produced it, so that anyone can produce it again. Compare only results produced under the same conditions. State how certain a difference is. Cost less effort than the trust returns.

**Workarounds**: Repeating a measurement, keeping a notebook of experiments, tests of statistical significance, and review by a second person.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure check)
- [public-evidence](when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Public evidence)

**Ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-simulated-arm-false-loss

<!-- esoi-base: name=750123cb description=3ece099f who_has_it=4ec8d8eb significance=38a16860 impediment=20615cd0 constraints=824cfc3a workarounds=7114b11f solution_ids=a247d845 ideal_ids=f7567552 parent_problem_ids=97efeebd -->

**Name**: Simulation compared as real

**Description**: A result from simulation and a result from real operation are compared as if alike, so what a simulation cannot show, such as real cost, is counted as a difference between implementations.

**Who has it**: Intent owners, and those who improve implementations through the early, low-cost tiers of a metric.

**Significance**: On one extreme, effort goes to correcting a selection that was right, or a sound implementation is passed over; on the other extreme, simulation is avoided and every comparison waits for costly real measurement.

**Impediment**: A simulated result and a real one have the same form, and what a simulation leaves unknown looks the same as what was not measured.

**Constraints**: Make each result declare whether it was simulated. Treat what is unknown as unknown, and not as a value. Keep simulation available wherever it lowers the cost of learning.

**Workarounds**: Labelling results by hand, and repeating every comparison in real operation.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Ideal ids**:
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-one-run-decides-a-ranking

<!-- esoi-base: name=04866742 description=ba06c7e7 who_has_it=93e234e3 significance=3c71aafb impediment=6d93c51f constraints=00aecc8f workarounds=54754a62 solution_ids=6a86dd61 ideal_ids=bb0687e8 parent_problem_ids=97efeebd -->

**Name**: One measurement decides

**Description**: A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.

**Who has it**: Intent owners, and those who depend on a solution whose implementations vary in what they produce.

**Significance**: On one extreme, the implementation in use changes with the luck of the latest measurement; on the other extreme, measurement is repeated far beyond what the decision is worth.

**Impediment**: Each measurement appears complete in itself, the latest seems the most relevant, and repeating a measurement costs as much as making it.

**Constraints**: Combine repeated measurements of the same implementation under the same conditions into one result. Exclude measurements of anything that has since changed. Keep an implementation measured once comparable with one measured many times.

**Workarounds**: Averaging several measurements by hand, and choosing a larger sample.

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-any-lead-replaces-the-selected-arm

<!-- esoi-base: name=61420b41 description=4c7147e1 who_has_it=69a79333 significance=b6a9c81d impediment=84aa8615 constraints=1df7b2ef workarounds=5e8befb2 solution_ids=6a86dd61 ideal_ids=9c0ce18c parent_problem_ids=97efeebd -->

**Name**: Selection follows any lead

**Description**: The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.

**Who has it**: Those who depend on a solution, and intent owners whose metric weighs more than one factor.

**Significance**: On one extreme, the selection changes back and forth with chance, and each change costs those who depend on it for no shown gain; on the other extreme, a demand for certainty keeps a better implementation out of use.

**Impediment**: How much lead is enough differs with what a solution's dependents risk, with which part of a metric matters most, and with how the implementations compare on everything else the intent owner values.

**Constraints**: Let each metric state the lead required to replace the selected implementation, for the whole metric or for the part that matters most. Use the best known implementation by default where no requirement is stated. Decide between implementations that a lead does not separate by the remaining factors the intent owner values, such as cost.

**Workarounds**: A fixed margin, a person's approval of each change, and tests of statistical significance.

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-metric-measures-a-stand-in

<!-- esoi-base: name=4bc5ce1f description=175d0ac3 who_has_it=7e2167ea significance=bcca59f6 impediment=bec2e17b constraints=8c31e4a0 workarounds=b72dcdf1 solution_ids=0be57f73 ideal_ids=a7e324b5 parent_problem_ids=aae851f8 -->

**Name**: Metric measures a stand-in

**Description**: A metric's result does not move with what the intent owner values, because it measures a substitute that is easier to measure, or cannot tell a better implementation from a worse one.

**Who has it**: Intent owners, and those who rely on a metric in place of reviewing implementations.

**Significance**: On one extreme, a substitute is optimized faithfully while the real outcome stays the same or declines, and a high result hides it; on the other extreme, metrics are distrusted altogether, and a person reviews every implementation again.

**Impediment**: The real thing is costly, slow or variable to measure, a substitute gives a quick and repeatable number, and the number alone does not show which of the two it came from.

**Constraints**: Measure the real thing, the problem solved in the wild, at the latest tier of every metric. Make evident which results came from a substitute. Show that a metric can fail before it is relied on. Leverage substitutes where they lower the cost of early tiers.

**Workarounds**: Trials in real conditions, comparing a metric with later outcomes, and review by those who use the result.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [discriminating-cases](measurement_harness/discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating cases)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure check)

**Ideal ids**:
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-improvement-unaccounted

<!-- esoi-base: name=c54077a4 description=6d965c7d who_has_it=08ffb418 significance=ede2204e impediment=927c999e constraints=44aacf95 workarounds=d54c9319 solution_ids=afdb9271 ideal_ids=09e53d05 parent_problem_ids=38c8dced -->

**Name**: Unaccounted improvement

**Description**: Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.

**Who has it**: Intent owners, and the people and AI who improve implementations on their behalf.

**Significance**: On one extreme, effort goes to what is not the priority; on the other extreme, work that left the metric unchanged, or lowered it, is reported as progress and built upon.

**Impediment**: Whoever does the work is focused on the task at hand and is also the one who reports its outcome, and measuring before and after competes with the work for attention.

**Constraints**: Give whoever does the work its next priority without further instruction. Take the measure of a change independently of whoever made it. Avoid holding the work back for the sake of measuring it.

**Workarounds**: Status reports, review of completed work, and retrospectives.

**Solution ids**:
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Measured improvement)

**Ideal ids**:
- [ideal-best-available-implementation](#ideal-best-available-implementation) (Realized improvement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-progress-waits-on-people](../RECORDS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-best-available-implementation

<!-- esoi-base: name=562057f0 principle=ce3f59bf state_description=e46ba3fd hints_of_measurement=c48dbfbe problem_ids=3bd7b3b5 solution_ids=fe753326 parent_ideal_ids=a7913531 -->

**Name**: Realized improvement

**Principle**: A better alternative has value only once it is in use, and an improvement is real only once the metric shows it. What is best is sought across all known perspectives, resources and methods, and serves all who depend on the solution.

**State description**: I am at the tiller before dawn when the mate, who learned to sail on another coast, shows me a different way to set the foresail. I don't weigh it by how strange it looks. I read the log line, we reset the sail, and I read the line again: half a knot more, in the same wind. We keep it. I chalk both readings on the slate by the mast, where the next watch will see them without asking me. At first light I look astern, and the boats that follow our lantern have set their foresails the same way, though I sent no word. The harbor we were to reach by dusk is in sight a little after noon.

**Hints of measurement**: The time between a better alternative becoming known and all who depend on the solution benefiting from it declines, the share of completed work whose effect on its metric is known rises, and fewer selected implementations are later surpassed by an alternative that was knowable when they were selected.

**Problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-improvement-unaccounted](#prob-improvement-unaccounted) (Unaccounted improvement)
- [prob-alternatives-unconsidered](alternative_exploration/RECORDS.md#prob-alternatives-unconsidered) (Narrow exploration)

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [promote-the-winner](promote_the_winner/RECORDS.md#promote-the-winner) (Automatic promotion)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Measured improvement)
- [alternative-exploration](alternative_exploration/RECORDS.md#alternative-exploration) (Alternative exploration)

**Parent ideal ids**:
- [ideal-review-by-metric](../RECORDS.md#ideal-review-by-metric) (Optimized human value)

### ideal-metric-chosen-defaults

<!-- esoi-base: name=00d0d8c0 principle=d77ba88d state_description=fa76d31f hints_of_measurement=26a2ea8b problem_ids=7dc6d688 solution_ids=34c2e74f parent_ideal_ids=a7913531 -->

**Name**: Humble selection

**Principle**: No one knows beforehand which implementation is best. The metric that a solution's intent owner chose determines it, and what the metric determines is what is used. Familiarity, authorship and effort already spent do not make an implementation better.

**State description**: I carry my loaf into the village hall and set it on the long table among the others, each on a plain plate with no name beside it. I have baked this recipe for twenty years. The tasters come down the table holding the same card, the one we all agreed on before anyone lit an oven: crust, crumb, how it keeps until evening. When the cards are counted, the plate that wins is not mine. I taste it, and I understand at once. No one argues, and no one asks whose it is. By the next morning its recipe hangs beside every oven in the village, mine included, and I find I am glad to be kneading it. In the corner of the card there is a note in my handwriting about the crust, added for next year.

**Hints of measurement**: The share of solutions whose implementation in use is the one its authoritative metric determines best rises toward all, while selections decided by a person's preference against the metric decline; where an intent owner disagrees with a selection, the disagreement changes the metric.

**Problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-selection-default-kept-twice](../runtime/implementation_selection/RECORDS.md#prob-selection-default-kept-twice) (Decision and use diverge)
- [prob-any-lead-replaces-the-selected-arm](#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [promote-the-winner](promote_the_winner/RECORDS.md#promote-the-winner) (Automatic promotion)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

**Parent ideal ids**:
- [ideal-review-by-metric](../RECORDS.md#ideal-review-by-metric) (Optimized human value)

### ideal-trustworthy-evidence

<!-- esoi-base: name=b60bfbae principle=86a21fca state_description=2b863401 hints_of_measurement=30a36c69 problem_ids=58fba27d solution_ids=1b32ac93 parent_ideal_ids=161e6357 -->

**Name**: Trustworthy evidence

**Principle**: A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so honest evidence states its own uncertainty.

**State description**: I kneel at a brass marker set in the rock of a hillside and read the height stamped on it. Beside the number are the date, the instrument, and the marker it was measured from. I did not set it, and I have never met who did. I level my own instrument, sight back along the same line, and arrive at the same height, within the width the stamp told me to expect. So I build on it: my line runs on from this marker across the valley, and beside each height I leave, I stamp how I came by it. Far along, two of my readings differ by less than that width, and I write them down as the same. Someone I will never meet is going to kneel here.

**Hints of measurement**: The share of results that can be produced again from what is kept with them approaches all, comparisons between results of unlike conditions decline toward none, and differences reported as certain are rarely reversed by further measurement.

**Problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Results untrusted)
- [prob-one-run-decides-a-ranking](#prob-one-run-decides-a-ranking) (One measurement decides)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-any-lead-replaces-the-selected-arm](#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)
- [prob-improvement-unaccounted](#prob-improvement-unaccounted) (Unaccounted improvement)

**Solution ids**:
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Measured improvement)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure check)
- [public-evidence](when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Public evidence)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Humble selection)

### ideal-faithful-measurement

<!-- esoi-base: name=30baa0d1 principle=3f843255 state_description=1125b54e hints_of_measurement=b7567412 problem_ids=beadf9d6 solution_ids=538cbc4c parent_ideal_ids=bb0687e8 -->

**Name**: Faithful measurement

**Principle**: The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.

**State description**: I have cast a bell for the tower of a town in the hills. In the foundry yard I strike it, and it rings clean against the stone walls. I am pleased, and I know this tells me little: the bell was not made for my yard. So I have this very bell hauled up and hung where it will hang for a hundred years, and I walk out past the last houses to the far pasture, where the shepherds must hear it at dusk. I wait there among the sheep. When it rings, the note is thinner than I hoped, and a shepherd does not turn his head. I walk back knowing exactly what to change, and grateful that I did not ask the yard.

**Hints of measurement**: The agreement between an implementation's measured result and the outcome observed where it is truly used rises with each tier of a metric, and the share of metrics shown able to tell a worse implementation from a better one approaches all.

**Problem ids**:
- [prob-evaluation-detached-from-shipped-code](measurement_harness/RECORDS.md#prob-evaluation-detached-from-shipped-code) (Measurement of a copy)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [discriminating-cases](measurement_harness/discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating cases)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)
