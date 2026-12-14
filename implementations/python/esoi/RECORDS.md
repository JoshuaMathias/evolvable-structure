# Records of esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/RECORDS.md#esoi)

## Problems

### prob-intent-lost-between-person-and-code

<!-- esoi-base: name=cf17a5bc description=8050e7b1 who_has_it=3c219c11 significance=d4cdd5cc impediment=71f0fbf9 constraints=e9f4e687 workarounds=58c83013 solution_ids=3572bc01 ideal_ids=ade3d4a6 parent_problem_ids=db1e4c34 -->

**Name**: Intent lost in translation

**Description**: An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.

**Who has it**: Intent owners, and the people and AI who carry out their intentions.

**Significance**: On one extreme, the intent owner must explain, review and correct at every step, so their attention limits what can be done; on the other extreme, work proceeds confidently toward what the owner did not mean, and the cost grows with everything built on it.

**Impediment**: Words have a limited ability to express an intent, the intent itself evolves, and whoever carries it out fills what is unsaid with their own assumptions without knowing they did.

**Constraints**: Represent the intent as its owner means it, so that a delegate would act as the owner. Require only the understanding relevant to the task at hand. Remain true as the intent changes. Leverage a pragmatic balance of the effort to specify and the cost of being misunderstood.

**Workarounds**: Conversation, written requirements and instructions, examples, and review and correction after the fact.

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [intent-registry](structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [ownership-map](structure/ownership_map/RECORDS.md#ownership-map) (Ownership map)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-structure-reinvented

<!-- esoi-base: name=7d81696e description=2a22271c who_has_it=c28a17cf significance=c0a8697b impediment=794a75b9 constraints=f8926519 workarounds=3b212f1f solution_ids=2049b5e4 ideal_ids=82e33341 -->

**Name**: Structure reinvented

**Description**: Those who pursue an intent design a structure for it anew or go without one, because establishing structure appears to cost more than the task at hand justifies.

**Who has it**: Intent owners, and those who contribute to their intents.

**Significance**: On one extreme, effort goes into designing structure in place of pursuing the intent; on the other extreme, the intent proceeds without structure and each contribution starts over. In both, what the structure of one intent taught is unavailable to the next.

**Impediment**: A structure general enough for any intent seems too abstract to apply to a particular one, and the cost of structure is felt at the beginning while its benefit arrives later.

**Constraints**: Apply to any system and intent. Begin from the intent owner's own words. Cost less to establish than it returns within the timeframe prioritized. Allow starting simply without starting over later.

**Workarounds**: Conventions, templates, methodologies and frameworks particular to a field, and copying the structure of an earlier project.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Framework application)
- [spec-search](understanding/spec_search/RECORDS.md#spec-search) (Specification search)

**Ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.

### prob-work-does-not-last

<!-- esoi-base: name=82307a7b description=0e5152a8 who_has_it=8f5b8db9 significance=f88d6838 impediment=b062b67c constraints=15854f9e workarounds=90f10485 solution_ids=acaf75fc ideal_ids=357834a0 parent_problem_ids=db1e4c34 -->

**Name**: Short-lived work

**Description**: What is built to finish the task at hand serves only that task, so when the purpose changes it is rebuilt, and effort does not accumulate into progress over time.

**Who has it**: Intent owners, and those whose contributions are discarded or rebuilt.

**Significance**: On one extreme, little is kept stable and each change of purpose starts over; on the other extreme, what was built hardens around its first purpose and obstructs the next. The farthest future that can reasonably be planned for receives little from present effort.

**Impediment**: Finishing the task at hand is visible and rewarded now, what will be useful the next time must be predicted, and fast progress now is sometimes truly what the future needs.

**Constraints**: Find the balance of what stays stable and what is changeable for the purpose at hand. Retain the benefits of the past when the purpose changes. Accomplish the task at hand while serving a vision higher than it. Apply structure only where its disadvantages don't outweigh its advantages.

**Workarounds**: Reusable components, written lessons, reorganizing after the fact, and long-term plans.

**Solution ids**:
- [esoi-structure](#esoi-structure) (Evolvable structure)

**Ideal ids**:
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-best-alternative-unknown

<!-- esoi-base: name=e3c750dc description=e7695439 who_has_it=f230220f significance=b31dba77 impediment=cb9c15b6 constraints=0bd06ea9 workarounds=d6cdc396 solution_ids=adb17ba2 ideal_ids=f08313ee parent_problem_ids=4013cee1 -->

**Name**: Best alternative unknown

**Description**: There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.

**Who has it**: Intent owners and those who rely on the product of their intention.

**Significance**: On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative.

**Impediment**: It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement, and the pragmatic balance of exploration vs decision could differ according to the likelihood of gains from further exploration, measurement costs, and the priorities at hand.

**Constraints**: Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent. Explore efficiently through incremental updates to applied knowledge. Leverage a pragmatic balance of exploration cost, opportunity cost, and long-term benefits that are also served by short-term benefits.

**Workarounds**: Brainstorming, debate, seeking alternative perspectives, and comparison on metrics.

**Solution ids**:
- [measurement-harness](optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [leaderboard](optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)

**Ideal ids**:
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-metric-chosen-defaults](optimization/RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-best-available-implementation](optimization/RECORDS.md#ideal-best-available-implementation) (Realized improvement)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-switching-means-editing-code

<!-- esoi-base: name=fa78f6a7 description=99623bc0 who_has_it=9ca94f7d significance=58708d40 impediment=deec4075 constraints=902bdc04 workarounds=815eb332 solution_ids=00fa1f52 ideal_ids=31cf60cb parent_problem_ids=db1e4c34 -->

**Name**: Contributions stay local

**Description**: An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.

**Who has it**: Those who contribute improvements, and those who depend on what was improved.

**Significance**: On one extreme, a better way exists and few who depend on the old way benefit from it; on the other extreme, a change is pushed to all who depend on it and breaks those it did not fit. The impact of a contribution stays at a fraction of its potential.

**Impediment**: Whatever depends on a solution comes to depend on the particular way it was carried out, and what is best differs with the situation of each who depends on it.

**Constraints**: Deliver an improvement to all who depend on a solution by default, without them changing. Serve each context with what is best for it. Keep what depends on a solution working while its implementation changes, and make any failure evident at once.

**Workarounds**: Announcements, migrations, shared libraries and services, standards, and training.

**Solution ids**:
- [esoi-runtime](#esoi-runtime) (Adaptable operation)
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assembly by interface)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled impact)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-progress-waits-on-people

<!-- esoi-base: name=efb8c9ee description=4e189f9b who_has_it=1da02591 significance=2b342451 impediment=770797d1 constraints=e8394823 workarounds=4c6a0b72 solution_ids=1142fd5e ideal_ids=c43ff6c8 parent_problem_ids=db1e4c34 -->

**Name**: Progress waits on people

**Description**: Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.

**Who has it**: Intent owners, and the people and AI who wait on their attention.

**Significance**: On one extreme, progress halts whenever the person's attention is elsewhere, so their hours bound what is accomplished; on the other extreme, the person is left out to keep progress moving, and their most valuable input is missing.

**Impediment**: The judgement of what is better lives in the person, and trust that anything else represents that judgement must be earned through evidence.

**Constraints**: Make the next highest priority improvement clear without further instruction. Place a person's input where it has the most value, and welcome it anywhere. Keep progress made without a person accountable to the intent owner's ideals.

**Workarounds**: Delegation, checklists, status meetings, review of samples, and dashboards.

**Solution ids**:
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)

**Ideal ids**:
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-sustaining progress)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-duplicate-solution

<!-- esoi-base: name=6578cc69 description=21ec6121 who_has_it=25d4e86e significance=531d5406 impediment=557fce2a constraints=59aae44f workarounds=3ef0b058 solution_ids=e1af614c ideal_ids=fd2221b5 parent_problem_ids=db1e4c34 -->

**Name**: Duplicate solution

**Description**: A new solution is added that duplicates an existing one.

**Who has it**: Intent owners, and those who contribute to or depend on either solution.

**Significance**: Effort and measurement divide between two solutions of one purpose, so neither improves as fast as one would, and those who depend on them choose between the two without a metric that compares them.

**Impediment**: Whoever adds a solution is focused on the need in front of them, and the existing solution may be described in other words or kept where they did not look.

**Constraints**: Bring existing solutions of similar purpose to awareness when and only when such awareness is useful. Allow a new solution where its definition of best is different.

**Workarounds**: Searching before building, asking those who know the system, and consolidating duplicates when they are noticed.

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [spec-search](understanding/spec_search/RECORDS.md#spec-search) (Specification search)
- [library-adoption](structure/library_adoption/RECORDS.md#library-adoption) (Library adoption)

**Ideal ids**:
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-found-structure](understanding/local_application_index/RECORDS.md#ideal-found-structure) (Found structure)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-existing-solution-unused

<!-- esoi-base: name=8e0686d4 description=6b7c0bbe who_has_it=0ea1840a significance=70da835d impediment=1817107d constraints=30c8959b workarounds=64e87d80 solution_ids=48679bd1 ideal_ids=16fbfd07 parent_problem_ids=db1e4c34 -->

**Name**: Existing solution unused

**Description**: The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.

**Who has it**: Those who build without the existing solution, and those who contribute to it.

**Significance**: What was already learned is paid for again, in full where the overlap went unnoticed, and the existing solution misses the use that would have improved it.

**Impediment**: A partial overlap is harder to recognize than a duplicate, and adapting what exists can appear more costly than starting anew.

**Constraints**: Bring a relevant solution to awareness when and only when such awareness is useful. Leverage a solution only where its disadvantages don't outweigh its advantages for the purpose.

**Workarounds**: Searching, recommendations from colleagues, and catalogs of what exists.

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [solution-relevance](understanding/solution_relevance/RECORDS.md#solution-relevance) (Solution relevance)
- [library-adoption](structure/library_adoption/RECORDS.md#library-adoption) (Library adoption)

**Ideal ids**:
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-no-solution-skipped](understanding/solution_relevance/RECORDS.md#ideal-no-solution-skipped) (Relevant awareness)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-dependents-unaware-of-change

<!-- esoi-base: name=59d08028 description=c993eccf who_has_it=c0cb9660 significance=e38bd4be impediment=85a5f4ef constraints=03f3fc65 workarounds=f72962d6 solution_ids=eae00c4f ideal_ids=31cf60cb parent_problem_ids=db1e4c34 -->

**Name**: Dependents unaware of change

**Description**: Something changes, and the solutions that need to change their definition or implementation as a result are not known.

**Who has it**: Those who make a change, and those who rely on the solutions it affects.

**Significance**: On one extreme, a dependent fails or quietly produces worse results far from the change that caused it; on the other extreme, fear of such failure prevents improving what many depend on.

**Impediment**: Dependencies form implicitly as solutions build on each other, and whoever makes a change sees only what is in front of them.

**Constraints**: Make dependencies known in both directions as they form, automatically where possible. Bring a change to the awareness of only those it affects.

**Workarounds**: Memory of who uses what, announcements of changes, and testing everything after every change.

**Solution ids**:
- [esoi-runtime](#esoi-runtime) (Adaptable operation)
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assembly by interface)
- [consumer-check](runtime/consumer_check/RECORDS.md#consumer-check) (Dependent verification)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled impact)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-solution-misused

<!-- esoi-base: name=ce8f9d74 description=6f07aca0 who_has_it=73a6ba57 significance=26dfdc59 impediment=1b710005 constraints=dd4bd152 workarounds=f9d709b5 solution_ids=db3f644c ideal_ids=157d1866 parent_problem_ids=db1e4c34 -->

**Name**: Solution misused

**Description**: A solution is applied to a case it was not meant for.

**Who has it**: Those who choose a solution for a case, and those who rely on the result.

**Significance**: The result appears sound while being wrong for the case, so the mistake is found late, after other work is built on it.

**Impediment**: A solution's name and familiarity invite its use, while what it intentionally avoids is not apparent at the moment of choosing.

**Constraints**: Make what a solution is for, and what it intentionally avoids, evident at the moment it is chosen. Avoid discouraging the uses that fit.

**Workarounds**: Documentation of exclusions, asking the solution's owner, and review of how a solution is used.

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [solution-consideration](understanding/solution_consideration/RECORDS.md#solution-consideration) (Solution consideration)

**Ideal ids**:
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-each-solution-considered](understanding/solution_consideration/RECORDS.md#ideal-each-solution-considered) (Informed judgement)

**Parent problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-explicit-intent

<!-- esoi-base: name=3fc939ee principle=11b211a3 state_description=89833fdd hints_of_measurement=03b1a4da problem_ids=d0d500e3 solution_ids=3f08492f parent_ideal_ids=82e33341 -->

**Name**: Understood intent

**Principle**: An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.

**State description**: I hum a few bars of a melody to a room of musicians I have never met, leave one page of notes on a stand, and go. Walking away, I hear the music continue through the open door. It is not a copy of what I hummed: there are harmonies I did not write and instruments I did not choose, yet every phrase is one I recognize as mine. When a player hesitates over a passage, they glance at the page, nod, and play on without anyone calling me back. Days later I return with the melody changed, and I only need to hum the part that is different. I listen from the doorway, and realize I can no longer tell which notes were mine.

**Hints of measurement**: The probability that a delegate's decision matches the intent owner's, given only the intent specification, approaches one across delegates of differing background, while the attention spent by the owner and by each delegate to reach understanding declines.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-purposeless-oversized-code](structure/RECORDS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-review-not-recorded](structure/intent_registry/RECORDS.md#prob-review-not-recorded) (Authorship unknown)

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [intent-registry](structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [ownership-map](structure/ownership_map/RECORDS.md#ownership-map) (Ownership map)
- [the-standard](understanding/the_standard/RECORDS.md#the-standard) (Framework guidance)

**Parent ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

### ideal-adoptable-structure

<!-- esoi-base: name=6a9388d8 principle=cb4d6019 state_description=45a525c4 hints_of_measurement=52b26d18 problem_ids=9c12ed96 solution_ids=f368998a -->

**Name**: Ready foundation

**Principle**: A structure that is already there when an intention forms lets effort go to the intention itself. Because it is the same structure under every intent, it brings what was learned under the others.

**State description**: I walk into a workshop in a city I have never visited, to begin something I have never built. Nothing needs setting up. My hand reaches for a drawer and finds the tool I wanted. On the wall, the plans are drawn in the notation I use at home, so I see at once what is being made, why, and which part is waiting for me. Within the hour I am working, and what I learned last year in a different workshop, on a different craft, serves me here without translation. Before I leave, I see a better way to arrange a shelf. Back in my own workshop, I arrange mine the same way, and everything on it still fits.

**Hints of measurement**: The effort to establish structure for a new intent declines toward none relative to the effort of pursuing the intent itself, and the share of what was learned under one intent that is applied under another rises.

**Problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)
- [prob-others-cannot-adopt](understanding/the_standard/RECORDS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Solution ids**:
- [apply-esoi](#apply-esoi) (Framework application)
- [the-standard](understanding/the_standard/RECORDS.md#the-standard) (Framework guidance)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### ideal-lasting-progress

<!-- esoi-base: name=6fe17863 principle=11aa1400 state_description=4bc2f31f hints_of_measurement=3634f30e problem_ids=0b42a250 solution_ids=acaf75fc parent_ideal_ids=82e33341 -->

**Name**: Lasting progress

**Principle**: Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.

**State description**: I stand in a house I built years ago as a workshop. Today it is a home: where my bench stood there is a table, and children I had not imagined then are eating at it. The beams I raised are the same beams, and I can see my old chisel marks in them. When the family needed another room, a wall I had left unburdened came out in an afternoon, and the roof never noticed. I run my hand along a doorframe that has been widened twice. Each change is visible in the wood, and none of them undid the one before. I came today to build something else entirely, and I find I only need to add to what stands.

**Hints of measurement**: The share of earlier effort that still serves after a purpose changes rises, and the effort each change requires declines relative to building anew.

**Problem ids**:
- [prob-work-does-not-last](#prob-work-does-not-last) (Short-lived work)

**Solution ids**:
- [esoi-structure](#esoi-structure) (Evolvable structure)

**Parent ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

### ideal-review-by-metric

<!-- esoi-base: name=4769c47a principle=c06161c7 state_description=1cfdb7bf hints_of_measurement=494fe7f4 problem_ids=73da4d88 solution_ids=953af4f0 parent_ideal_ids=ade3d4a6 -->

**Name**: Optimized human value

**Principle**: An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.

**State description**: I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems. At the center is a component labeled metric, and all other components are solutions. A drive gear in the center of the metric component moves the whole system. I notice that outer edges of the metric's gear system are causing a connecting gear between the metric and a solution to get stuck, and I can easily slide gears around and change their speed and size. I change configurations of the metric's gears until it doesn't cause gears connecting components to get stuck. Then I notice I can move around components and create or remove components, and some solutions are built of connecting components surrounding an inner metric. I notice some gears in solutions that aren't making a difference and make changes to the gears to improve their contribution to the overall system. Then I find my perspective zooming out until I see the gear system inside a heart, and then zoom out further to see a body of connected gear components. I realize it's my own body.

**Hints of measurement**: The posterior probability that a normalized unit of the intent owner's contribution yields the most value (according to the metric of its containing solution, if applicable), estimated across all specifications and implementations' artifacts, shifts towards contributions to metrics ranking higher, with root metrics having the highest eventual value (not necessarily immediate).

**Problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-review-needs-implementations](understanding/review_tracker/RECORDS.md#prob-review-needs-implementations) (Review needs implementations)
- [prob-winner-not-adopted](optimization/promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [promote-the-winner](optimization/promote_the_winner/RECORDS.md#promote-the-winner) (Automatic promotion)
- [review-tracker](understanding/review_tracker/RECORDS.md#review-tracker) (Review tracker)

**Parent ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)

### ideal-effortless-substitution

<!-- esoi-base: name=5b150719 principle=35603d00 state_description=cdc0834d hints_of_measurement=8e1289a4 problem_ids=62b20636 solution_ids=47df29cb parent_ideal_ids=82e33341 -->

**Name**: Scaled impact

**Principle**: The impact of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.

**State description**: I kneel at a spring high on a mountainside and lift out one stone that was holding back the water. I do nothing else. As I walk down, I pass a mill whose wheel is turning faster, then terraces where the channels run full, then a village where someone fills a jar without looking up. None of them changed anything, and none of them know my name. Farther down, where the stream divides, each branch takes the amount its own field can hold, and no field is flooded. At the bottom of the valley I turn around and see green reaching to the edges, and I think of the stone.

**Hints of measurement**: The ratio of those who benefit from a contribution to those who had to act for it to reach them rises, toward every dependent benefiting by default, while failures that a change causes among dependents decline toward none.

**Problem ids**:
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Dependents unaware of change)
- [prob-swappable-needs-ceremony](runtime/RECORDS.md#prob-swappable-needs-ceremony) (Replaceability deferred)

**Solution ids**:
- [esoi-runtime](#esoi-runtime) (Adaptable operation)
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assembly by interface)
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

**Parent ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

### ideal-self-evolving-structure

<!-- esoi-base: name=18fa4c82 principle=419247af state_description=9d809ea3 hints_of_measurement=48367bb5 problem_ids=a493e47e solution_ids=35c70fa7 parent_ideal_ids=82e33341 -->

**Name**: Self-sustaining progress

**Principle**: Progress that knows its own next step does not wait. Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.

**State description**: I return to a garden I planted and left a season ago. The paths are where I laid them, yet the beds have changed: a vine I had trained along the fence now climbs a trellis that wasn't there, and it carries more fruit. Beside the gate hangs a slate. On it, in several hands, is written what was tried while I was gone, what grew better for it, and one line at the bottom naming what will be tended next. I agree with the line. I take the chalk and add a single wish for the far corner, then sit down in the shade. While I rest, I hear someone already working there.

**Hints of measurement**: The share of improvements to a structure that are identified, made and verified without human instruction rises, while the intent owner's agreement with those improvements holds or rises.

**Problem ids**:
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)
- [prob-structure-rules-decay](structure/structure_check/RECORDS.md#prob-structure-rules-decay) (Structure rules decay)

**Solution ids**:
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [structure-check](structure/structure_check/RECORDS.md#structure-check) (Structure check)

**Parent ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

### ideal-declared-once

<!-- esoi-base: name=f64f3fee principle=ace5e259 state_description=af97a5c1 hints_of_measurement=e82b93d9 problem_ids=c9f5bd01 solution_ids=a80be544 parent_ideal_ids=82e33341 -->

**Name**: Leveraged structure

**Principle**: What already exists is often worth more than what could be built anew, wherever its advantages outweigh its disadvantages for the purpose. Effort that builds on existing structure compounds, and effort that duplicates it divides.

**State description**: I arrive at a river with a plan to build a bridge, and timber on my back. Before I set it down, a path I hadn't noticed turns me a few steps upstream, where a bridge already stands. It ends one span short of the far bank, at the place I need to reach. I test the last post with my weight: it was made for people on foot, which is all I am, though I would not drive a cart across. I build one span. Walking over, I can't find the seam between their work and mine, and I notice I am still carrying most of my timber.

**Hints of measurement**: The share of new effort that extends existing solutions rises relative to effort that rebuilds what exists, while occurrences of duplication, missed opportunity and mistaken use decline and the attention spent on awareness that proved irrelevant stays low.

**Problem ids**:
- [prob-duplicate-solution](#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](#prob-existing-solution-unused) (Existing solution unused)
- [prob-solution-misused](#prob-solution-misused) (Solution misused)
- [prob-records-copy-the-code](structure/intent_registry/specify_from_code/RECORDS.md#prob-records-copy-the-code) (Specification restates what is built)
- [prob-copied-library-solutions](structure/library_adoption/RECORDS.md#prob-copied-library-solutions) (Borrowed solutions restated)

**Solution ids**:
- [specify-from-code](structure/intent_registry/specify_from_code/RECORDS.md#specify-from-code) (Specification from code)
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [library-adoption](structure/library_adoption/RECORDS.md#library-adoption) (Library adoption)
- [spec-search](understanding/spec_search/RECORDS.md#spec-search) (Specification search)

**Parent ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)

## Solutions

### apply-esoi

<!-- esoi-base: name=21b011bb description=52114989 purpose=4b57f2a7 approach=49edd491 application_question=f659902f out_of_scope=30cd64df measures_of_success=67035858 milestones=886fe0cb knowledge=ce493065 tags=7f0bd032 parameters=fed4b099 inputs=8d58588d outputs=77c6e107 usage_notes=629dbd00 problem_ids=db1e4c34 ideal_ids=82e33341 metric_ids=ef266b58 interface_name=77bca628 implementations=7dff7d0e selected=fb41eb6d authoritative_metric_id=954550da delegates_to=38ca7b3f metric_ids_limitations=a09ccc69 ideal_ids_limitations=eecdda50 -->

> Chosen now: [ESOI library applied to every part](#apply-esoithrough-the-four-containers) (it is the one selected).

**Name**: Framework application

**Description**: A framework has value only where it is applied, and what most often prevents application is the cost of beginning. ESOI becomes the root structure of a given intent through one path, which begins with the intent owner's own words and needs nothing else to start. Each part of the framework is taken up in proportion to what the intent's next priority requires. Starting simply never requires starting over, because whatever is added later builds on the same specifications.

**Purpose**: Establish ESOI as the root structure of any intent.

**Approach**: Specify the intent in its owner's words, then apply understanding, structure, optimization and operation in the proportion that the intent's next priority requires.

**Application question**: How will ESOI be applied to your intent?

**Out of scope**: What the intent is for; the intent owner decides that, and this solution begins once there is an intent to specify. It's also not the continued evolution of an intent once ESOI is established, which the solutions it applies carry on.

**Measures of success**: The effort an intent owner spends to establish ESOI as the root structure of their intent, relative to the best available alternative.

**Milestones**:
1. Tier 4 of Application effort passes: all of 30 diverse simulated AI intent owners establish ESOI as the root structure of an intent with less effort than the best available baseline framework takes them.
2. Tier 5 passes: all of 7 humans do the same with an intent of their own, and any obstacle one of them met has been addressed and re-evaluated on the same person if available.
3. The final tier: a formal research study of 30 or more participants finds that ESOI takes less effort to establish as the root structure of an intent than top alternative frameworks.

**Knowledge**:
- A complex system that works is found to have evolved from a simple system that worked, so application begins with the simplest form that serves the intent. *(perspective; Gall's Law: Gall, Systemantics, 1975)* <!-- k-apply-esoi-1 -->
- An innovation is adopted sooner when it can be tried in part, is simple to grasp and shows its advantage early. *(evidence; Rogers, Diffusion of Innovations, 1962)* <!-- k-apply-esoi-2 -->
- A handful of people trying a thing reveals most of the obstacles everyone will meet, so evidence from a few people is worth gathering before a formal study. *(evidence; Nielsen and Landauer, A Mathematical Model of the Finding of Usability Problems, 1993)* <!-- k-apply-esoi-3 -->
- Applying practical, evolvable structure first improves the likelihood of an intent being optimally fulfilled in the optimal timeframe. *(assumption; Chosen by the author; principle 1 in the skill)* <!-- k-apply-esoi-4 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters**: Which implementation of each solution to apply.

**Inputs**: An intent owner, an intent in their own words

**Outputs**: ESOI as the root structure of the intent

**Usage notes**: Begin as soon as there is an intent; nothing else is needed to start.

**Problem ids**:
- [prob-structure-reinvented](#prob-structure-reinvented) (Structure reinvented)

**Ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Ready foundation)
  - **Limitations**: Whether what was learned under one intent is applied under another is outside the measurement, which observes one beginning at a time.

**Metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)
  - **Limitations**: It measures the cost of beginning and not what the intent gains afterwards; that return is measured by the metrics of the solutions applied.
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)
  - **Limitations**: It measures how well the top intent explains its solutions as one whole, which serves a reader's understanding and not the effort of applying them.

**Interface name**: ApplyingEsoi

**Implementations**:
- [through-the-four-containers](#apply-esoithrough-the-four-containers) (ESOI library applied to every part)
- [documents-only](#apply-esoidocuments-only) (Documentation applied by hand)

**Selected**: [through-the-four-containers](#apply-esoithrough-the-four-containers) (ESOI library applied to every part)

**Authoritative metric id**: [metric-adoption-effort](#metric-adoption-effort) (Application effort)

**Delegates to**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Effects, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

### esoi-understanding

<!-- esoi-base: name=e3a8c8c5 description=97d80dc2 purpose=2acd05aa approach=c7ef9d15 application_question=5320dcc3 out_of_scope=f476f09b measures_of_success=eaed985b milestones=3826f08e knowledge=8f937e4d tags=d60c1c2c inputs=50a6c91f outputs=381b1390 effects=4deab790 usage_notes=0cd03546 problem_ids=64813caa ideal_ids=b3d4a189 metric_ids=3e7ef42c interface_name=6bec5244 implementations=04214cad selected=04214cad authoritative_metric_id=14f44a54 delegates_to=2da691a4 change_driver=59e094f3 metric_ids_limitations=1c8570e5 ideal_ids_limitations=cb114f81 -->

> Chosen now: [ESOI library's understanding tools](understanding/RECORDS.md#understanding) (it is the one selected).

**Name**: Pragmatic understanding

**Description**: An intention is carried out as its owner means only when it is understood, and understanding is pragmatic when specification is precise, efficient and clear together. An intent is specified through a consistent set of specification templates in which each field serves a distinct role, so that useful context survives translation from consciousness into words. Humans and AI are given only the specifications relevant to the task at hand, so the attention required stays small as what is specified grows, and an existing solution comes to awareness when and only when that is useful. An intent owner's corrections are learned from, so each correction improves how later specifications are written.

**Purpose**: Convey the intent owner's meaning to all who carry out the intent.

**Approach**: Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections.

**Application question**: How will those who carry out your intent learn what you mean?

**Out of scope**: The content of any particular intent; this solution is how an intent is specified and understood, not what is intended. It's also not agreement with the intent: an intent that is understood may or may not be worthwhile.

**Measures of success**: The fidelity with which delegates act as the intent owner would, from the intent specification alone, for the attention spent.

**Milestones**:
1. Tier 4 of Intent fidelity passes: for all of 30 diverse simulated AI intent owners, delegates given only an ESOI intent specification act closer to how the owner would, for the attention spent, than delegates given the best available baseline documentation of the same intent.
2. Tier 5 passes: all of 7 humans find the same for delegates of their own intents, and any mismatch found has improved the specification that allowed it and been re-evaluated on the same person if available.
3. The final tier: a formal research study of 30 or more intent owners finds that delegates act with greater fidelity, for the attention spent, from ESOI specifications than from top alternative forms of specification.

**Knowledge**:
- People coordinate without constant communication when they hold the same model of the task, so the job of a specification is to build that shared model. *(theory; Shared mental models: Cannon-Bowers, Salas and Converse, Shared Mental Models in Expert Team Decision Making, 1993)* <!-- k-esoi-understanding-1 -->
- Stating the purpose behind an instruction lets those who carry it out act well in situations the instruction did not foresee, so a specification says why before how. *(perspective; Commander's intent: Klein, Sources of Power, 1998)* <!-- k-esoi-understanding-2 -->
- Someone who knows a thing underestimates what others need to be told, so the clarity of a specification is judged by a reader who has only the specification. *(evidence; The curse of knowledge: Camerer, Loewenstein and Weber, 1989)* <!-- k-esoi-understanding-3 -->
- A reader can attend to only a few things at once, so understanding improves when each reader is given only what is relevant to their task. *(theory; Cognitive load theory: Sweller, Cognitive Load During Problem Solving, 1988)* <!-- k-esoi-understanding-4 -->
- Cooperative communication says as much as is needed and no more, truthfully, relevantly and clearly, so precision, efficiency and clarity are sought together and not traded for each other. *(theory; Grice, Logic and Conversation, 1975)* <!-- k-esoi-understanding-5 -->
- A person knows more than they can tell, so a specification is completed by correcting what delegates do with it and not only by adding words. *(theory; Tacit knowledge: Polanyi, The Tacit Dimension, 1966)* <!-- k-esoi-understanding-6 -->
- Pragmatic understanding is achieved only through the precision of a scientist, the efficiency of a poet and the clarity of a teacher together. *(assumption; Chosen by the author; principle 13 in the skill)* <!-- k-esoi-understanding-7 -->

**Tags**: [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}, {"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Inputs**: An intent owner, an intent

**Outputs**: The intent specification, understood as its owner means it

**Effects**: The intent owner's corrections improve later specifications.

**Usage notes**: Use whenever an intent is specified, changed, or handed to others to carry out.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-duplicate-solution](#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](#prob-existing-solution-unused) (Existing solution unused)
- [prob-solution-misused](#prob-solution-misused) (Solution misused)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
  - **Limitations**: Whether existing solutions are leveraged is outside the measurement, which observes delegates' decisions; a duplicated, unused or misapplied solution is seen only where a sampled decision turns on it.

**Metric ids**:
- [metric-intent-fidelity](#metric-intent-fidelity) (Intent fidelity)
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)
  - **Limitations**: It measures how well the sub-intent that implements this solution explains its own solutions, which serves a reader's understanding of that sub-intent and not this solution's ideals.

**Interface name**: Understanding

**Implementations**:
- [understanding](understanding/RECORDS.md#understanding) (ESOI library's understanding tools)

**Selected**: [understanding](understanding/RECORDS.md#understanding) (ESOI library's understanding tools)

**Authoritative metric id**: [metric-intent-fidelity](#metric-intent-fidelity) (Intent fidelity)

**Delegates to**:
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parameters, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-structure

<!-- esoi-base: name=d6d9fe75 description=df8f2828 purpose=5912cbbd approach=73b5ba66 application_question=a7b9074b out_of_scope=3b68124e measures_of_success=9e943a56 milestones=ae8aa99d knowledge=ae4267b1 tags=7f0bd032 inputs=06e4c3d0 outputs=327dfb22 effects=3a2cbd5a usage_notes=389143ad problem_ids=57bd29fa ideal_ids=0220da27 metric_ids=34c44fcd interface_name=624b82ed implementations=520cdb56 selected=520cdb56 authoritative_metric_id=3845908f delegates_to=b9697668 change_driver=f0371d4d metric_ids_limitations=1c8570e5 ideal_ids_limitations=f8dbd7b4 -->

> Chosen now: [ESOI library's structure tools](structure/RECORDS.md#structure) (it is the one selected).

**Name**: Evolvable structure

**Description**: Progress over time comes from structure that finds the balance of longevity and changeability: stable where stability is useful, changeable where change is likely. An intent is held as a network of problems, ideals, solutions, implementations and metrics, in which sub-intents arise as implementations of solutions and everything implemented falls under a solution. Because each part has a stated purpose and each solution has its priorities in order, the next highest priority improvement is clear without further instruction, and iteration can be automated. When the intent changes, the network shows what the change touches, so everything else keeps its benefit.

**Purpose**: Provide every intent a stable foundation that evolves with it.

**Approach**: Establish a network of intent specifications that defines what is stable and what is changeable, places everything implemented under a solution, and makes the next highest priority improvement clear.

**Application question**: What structure will hold everything your intent specifies and builds, as it changes?

**Out of scope**: What fills the structure; this solution is the form that specifications and their connections take, not what any of them say. It's also not structure for its own sake: where the disadvantages of a structure outweigh its advantages for a purpose, less is applied.

**Measures of success**: The benefit a structure retains through changes of intent, for the human input those changes require.

**Milestones**:
1. Tier 4 of Evolvability passes: across 30 diverse simulated changes of intent, structures built on ESOI's evolvable structure retain more of their prior benefit, for the human input required, than the same intents built on the best available baseline structures.
2. Tier 5 passes: all of 7 humans find the same through real changes to intents of their own, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available.
3. The final tier: a formal research study that follows 30 or more intents through real changes finds that more benefit is retained, for the human input required, with ESOI than with top alternative frameworks.

**Knowledge**:
- Complex systems evolve far faster when built from stable intermediate forms, so a structure that stays stable is what lets everything built on it change. *(theory; Simon, The Architecture of Complexity, 1962)* <!-- k-esoi-structure-1 -->
- The parts of a lasting structure change at different rates, and it endures when the slow parts don't obstruct the fast ones, so choosing what is stable and what is changeable is the design. *(perspective; Shearing layers: Brand, How Buildings Learn, 1994)* <!-- k-esoi-structure-2 -->
- Dividing a design by stable rules creates the option to improve each part independently, and those options hold much of a design's value. *(theory; Baldwin and Clark, Design Rules: The Power of Modularity, 2000)* <!-- k-esoi-structure-3 -->
- A system in use must keep changing or it becomes less useful, and its complexity rises unless work is done to reduce it, so a structure has to improve itself continually. *(evidence; Lehman, Programs, Life Cycles, and Laws of Software Evolution, 1980)* <!-- k-esoi-structure-4 -->
- Why each part exists stays known only when the link from a need to what fulfills it is kept as the work is done, since it is rarely recovered afterwards. *(evidence; Gotel and Finkelstein, An Analysis of the Requirements Traceability Problem, 1994)* <!-- k-esoi-structure-5 -->
- What an organization builds mirrors how its people communicate, so one consistent structure across intents also shapes how their contributors work together. *(perspective; Conway, How Do Committees Invent?, 1968)* <!-- k-esoi-structure-6 -->
- AI makes structure practical to establish first: the effort of initial design that once outweighed its benefit is now small, unless it is human effort. *(assumption; Chosen by the author; principle 1 in the skill)* <!-- k-esoi-structure-7 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Inputs**: An intent, its specifications, and what is built from them

**Outputs**: A network in which every specification and everything implemented has its place

**Effects**: The next highest priority improvement is known at any time.

**Usage notes**: Apply before building, and return to it whenever the intent changes.

**Problem ids**:
- [prob-work-does-not-last](#prob-work-does-not-last) (Short-lived work)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids**:
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-sustaining progress)
  - **Limitations**: Evolvability observes a structure through changes of intent, so progress the structure makes while its intent stays the same is outside the measurement.

**Metric ids**:
- [metric-evolvability](#metric-evolvability) (Evolvability)
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)
  - **Limitations**: It measures how well the sub-intent that implements this solution explains its own solutions, which serves a reader's understanding of that sub-intent and not this solution's ideals.

**Interface name**: Structuring

**Implementations**:
- [structure](structure/RECORDS.md#structure) (ESOI library's structure tools)

**Selected**: [structure](structure/RECORDS.md#structure) (ESOI library's structure tools)

**Authoritative metric id**: [metric-evolvability](#metric-evolvability) (Evolvability)

**Delegates to**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parameters, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-optimization

<!-- esoi-base: name=b37f3bf2 description=5ac626ed purpose=9b4a516c approach=0701cd95 application_question=28d7bf1e out_of_scope=f3cb85bb measures_of_success=020ca4fe milestones=e0080843 knowledge=079c4b11 tags=5bcba984 parameters=90c10a53 inputs=50a6c91f outputs=8c37a741 effects=3f4702b7 problem_ids=8db30cca ideal_ids=a7913531 metric_ids=63a6b56f interface_name=18cdfeaa implementations=be92e94a selected=be92e94a authoritative_metric_id=31632b05 delegates_to=dabe0dce change_driver=fdf9ba08 -->

> Chosen now: [ESOI library's optimization tools](optimization/RECORDS.md#optimization) (it is the one selected).

**Name**: Pragmatic optimization

**Description**: Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. A solution's components are not implementations playing different roles at once: They are solutions within a single implementation, which is a sub-intent. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics. Because optimizing on a metric makes implementations converge, every solution's authoritative metric differs from every other's, though the difference may lie only in the parameters of a shared metric solution. Automation supports all of these points.

**Purpose**: Scale the value of the intent owner's contributions.

**Approach**: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision.

**Application question**: What structure would pragmatically scale the value of the intent owner's contribution?

**Out of scope**: The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

**Measures of success**: The estimated efficiency of intent owner value provided through ESOI's structure.

**Milestones**:
1. All of 7 simulated AI intent owners have measurable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines.
2. All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available.
3. A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

**Knowledge**:
- Whether to keep exploring alternatives or act on the best known one is a trade-off with a mathematical treatment, so the balance can be reasoned about instead of guessed. *(theory; Exploration versus exploitation in multi-armed bandits: Robbins 1952; Sutton and Barto, Reinforcement Learning, 2018)* <!-- k-esoi-optimization-1 -->
- A measurement is worth running only when what it could change in the decision is worth more than it costs. *(theory; Value of information: Howard, Information Value Theory, 1966)* <!-- k-esoi-optimization-2 -->
- A measure used as a target drifts from what it stood for, so a metric's representation of the intent owner must itself keep being improved. *(theory; Goodhart 1975; Campbell 1979)* <!-- k-esoi-optimization-3 -->
- Screening many alternatives cheaply and spending more only on those that survive finds the best one at a fraction of the cost of measuring all of them fully. *(evidence; Successive halving and Hyperband: Jamieson and Talwalkar 2016; Li et al. 2018)* <!-- k-esoi-optimization-4 -->
- Decisions hold up better against one combined criterion fixed before alternatives are compared than against several metrics weighed after the results are seen. *(evidence; Overall evaluation criterion: Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments, 2020)* <!-- k-esoi-optimization-5 -->
- Those who depend on a part can trust its interface while what is inside it changes. *(theory; Information hiding: Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, 1972)* <!-- k-esoi-optimization-6 -->
- A system's structure can be guided over time by automated measures of what it is meant to achieve. *(perspective; Fitness functions: Ford, Parsons and Kua, Building Evolutionary Architectures, 2017)* <!-- k-esoi-optimization-7 -->
- What an intent owner values for one solution can be approximated well enough by a single weighted metric to choose between implementations. *(assumption; Chosen by the author; principle 2 and the Metric definition in the skill)* <!-- k-esoi-optimization-8 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: The metric and its tiers for each solution.

**Inputs**: An intent owner, an intent

**Outputs**: The optimal fulfilling of the intent

**Effects**: The implementation in use changes to the one its metric ranks best.

**Problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids**:
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)

**Metric ids**:
- [metric-intent-owner-value-efficiency](#metric-intent-owner-value-efficiency) (Intent owner value efficiency)
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: Optimizing

**Implementations**:
- [optimization](optimization/RECORDS.md#optimization) (ESOI library's optimization tools)

**Selected**: [optimization](optimization/RECORDS.md#optimization) (ESOI library's optimization tools)

**Authoritative metric id**: [metric-intent-owner-value-efficiency](#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Delegates to**:
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-runtime

<!-- esoi-base: name=8196f02f description=11770685 purpose=7b308d9c approach=0adda28e application_question=34eda14f out_of_scope=0550e01c measures_of_success=69bb2c49 milestones=b3ba7c83 knowledge=d6ce57df tags=c48320b0 inputs=d59b1642 outputs=ba6c1441 effects=10e0a86d usage_notes=2e68e37f problem_ids=c96d5a96 ideal_ids=31cf60cb metric_ids=3fc77eb1 interface_name=01cac221 implementations=d92c6a81 selected=d92c6a81 authoritative_metric_id=91b1ec72 delegates_to=d265272f change_driver=82edf9a2 metric_ids_limitations=be105d54 ideal_ids_limitations=cfc3682d -->

> Chosen now: [ESOI library's runtime tools](runtime/RECORDS.md#runtime) (it is the one selected).

**Name**: Adaptable operation

**Description**: The impact of a contribution scales when all who depend on a solution benefit from its improvement without changing what they do. Those who depend on a solution interact with its interface and are served the implementation currently selected as best, so a better implementation takes effect everywhere at once. What is best can differ by situation: the implementation served adapts to the context of each use, in the moment, while the interface stays stable. Implementations build through connecting solution interfaces, forming a web of dependencies that refines itself as each part improves. The risk of depending on what changes is mitigated through stable interfaces, alternative implementations, and failures that are evident at once. This applies to anything in operation, whether software, how AI behaves, or a business offering.

**Purpose**: Deliver every improvement to all who depend on a solution.

**Approach**: Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change.

**Application question**: How will those who depend on your solutions receive each improvement?

**Out of scope**: The interfaces and implementations themselves; this solution is how they connect in operation. It's also not assurance that a selected implementation is good, only that what is selected is what is used.

**Measures of success**: The share of dependents that benefit from an improvement without changing themselves.

**Milestones**:
1. Tier 4 of Contribution reach passes: across 30 diverse simulated improvements, a greater share of dependents benefit without changing, and fewer fail, with ESOI's adaptable operation than with the best available baseline way of connecting dependents.
2. Tier 5 passes: in all of 7 systems that humans operate for real purposes, improvements reach every known dependent by default, and any failure a change caused among dependents has been addressed and re-evaluated in the same system.
3. The final tier: a formal research study of 30 or more systems in operation finds that improvements reach a greater share of dependents, with fewer failures, with ESOI than with top alternative frameworks.

**Knowledge**:
- What depends on an abstraction, and not on a particular implementation, is unaffected when the implementation changes. *(theory; Martin, The Dependency Inversion Principle, 1996)* <!-- k-esoi-runtime-1 -->
- One implementation can replace another only when it honors everything dependents rely on in the interface, so substitution is defined by behavior and not by name. *(theory; Liskov and Wing, A Behavioral Notion of Subtyping, 1994)* <!-- k-esoi-runtime-2 -->
- With enough dependents, every observable behavior of an implementation is relied on by someone, so a failure after a change must be made evident at once and never assumed absent. *(perspective; Hyrum's Law: Winters, Manshreck and Wright, Software Engineering at Google, 2020)* <!-- k-esoi-runtime-3 -->
- Most people keep what they are given by default, so an improvement reaches all who depend on a solution only when it arrives as the default. *(evidence; Johnson and Goldstein, Do Defaults Save Lives?, 2003)* <!-- k-esoi-runtime-4 -->
- Left to each person's own adoption, an improvement spreads slowly and unevenly among those who could benefit. *(evidence; Rogers, Diffusion of Innovations, 1962)* <!-- k-esoi-runtime-5 -->
- Changes that are small, frequent and reversible reach those who depend on them with less risk than large, rare ones. *(evidence; Humble and Farley, Continuous Delivery, 2010)* <!-- k-esoi-runtime-6 -->
- A web of solutions that depend on each other through interfaces refines itself over time as each part improves. *(assumption; Chosen by the author; principle 2 in the skill)* <!-- k-esoi-runtime-7 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Inputs**: A solution, its selected implementation, and all who depend on it

**Outputs**: The selected implementation in use by all who depend on the solution

**Effects**: A failure that a change causes among dependents is evident at once.

**Usage notes**: Use wherever one solution depends on another.

**Problem ids**:
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Dependents unaware of change)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled impact)
  - **Limitations**: How much each dependent gains is outside the measurement, which counts whom an improvement reaches.

**Metric ids**:
- [metric-contribution-reach](#metric-contribution-reach) (Contribution reach)
  - **Limitations**: Whether each context is served what is best for that context is not measured, only that what is selected is what is used.
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)
  - **Limitations**: It measures how well the sub-intent that implements this solution explains its own solutions, which serves a reader's understanding of that sub-intent and not this solution's ideals.

**Interface name**: RuntimeServing

**Implementations**:
- [runtime](runtime/RECORDS.md#runtime) (ESOI library's runtime tools)

**Selected**: [runtime](runtime/RECORDS.md#runtime) (ESOI library's runtime tools)

**Authoritative metric id**: [metric-contribution-reach](#metric-contribution-reach) (Contribution reach)

**Delegates to**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-structure](#esoi-structure) (Evolvable structure)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parameters, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### apply-esoi:documents-only

<!-- esoi-base: solution_id=c87117c2 name=8583ab8a description=be187d91 advantages=cab2484e disadvantages=ba12752c artifacts=72858558 uses_solution_ids=34704295 -->

**Solution id**: [apply-esoi](#apply-esoi) (Framework application)

**Name**: Documentation applied by hand

**Description**: The intent owner, or an AI on their behalf, specifies the intent by filling in ESOI's specification templates as its documentation guides. The same documentation guides how to structure the intent, compare alternatives and put the best into use, each done by hand. Specifications are kept wherever the intent already keeps its writing, and metrics are judged and recorded by whoever does the work. Nothing is installed.

**Advantages**: Because nothing is installed, it applies to any intent, technical or not, and can begin at once. Because a person or an AI applies each practice with judgement, it bends to situations no tool anticipated.

**Disadvantages**: Consistency depends on the diligence of whoever applies it: nothing verifies that specifications stay connected and current as the intent changes. Selection of the best implementation and awareness of what exists are carried by attention alone, which costs more as the intent grows.

**Artifacts**:
- [implementations/python/esoi/apply_esoi.py::DocumentsOnly](apply_esoi.py) | reports how far an intent applied by hand has come
- [docs/how-to/](../../../docs/how-to) | the steps a person or an AI follows, beginning with apply-by-hand
- [docs/reference/templates/](../../../docs/reference/templates) | the specification templates to fill in

**Uses solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### apply-esoi:through-the-four-containers

<!-- esoi-base: solution_id=c87117c2 name=c61612cd description=6c957788 advantages=50d72714 disadvantages=cd6c946e artifacts=43ecb246 uses_solution_ids=38ca7b3f -->

**Solution id**: [apply-esoi](#apply-esoi) (Framework application)

**Name**: ESOI library applied to every part

**Description**: The intent is specified from the same documentation and specification templates, and the open-source ESOI library carries out what can be automated in each part of the framework. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. The documentation carries what a person decides; the library carries what can be verified and repeated.

**Advantages**: Because verification and selection are automated, specifications stay consistent as the intent grows and the best implementation is used without anyone attending to it. Because AI can run the same tools continually, progress continues with little human input. Nothing of the application by hand is lost, so an intent can begin by hand and add the library later.

**Disadvantages**: Its automation reaches only what a program can run, which favors intents built as software. The library's conventions must be adopted and kept before it returns their cost. What is automated can be trusted more than it deserves: a passing check says specifications are consistent, not that they say what the intent owner means.

**Artifacts**:
- [implementations/python/esoi/apply_esoi.py::ThroughTheFourContainers](apply_esoi.py) | the entry that calls each part of the framework in turn
- [implementations/python/esoi/](.) | the library, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- [docs/how-to/](../../../docs/how-to) | how each tool is applied

**Uses solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-adoption-effort

<!-- esoi-base: name=1877c210 purpose=3da521d7 record=387ee458 limitations=5a44d87d cascading_conditionals=23f25ecd expiration=210fa0e4 solution_ids=f368998a cascading_conditionals_instruction=440930e5 cascading_conditionals_pass=d4d2e2de cascading_conditionals_when=e70a67bc -->

**Name**: Application effort

**Purpose**: Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.

**Record**: The effort an intent owner spends from first stating an intent until it is specified well enough for others to begin carrying it out, divided by the effort the same owner spends to reach that point with the best available baseline framework, averaged over all intent owners evaluated (below 1 is better).

**Limitations**: It measures the cost of beginning and not what the intent gains afterwards. A simulated owner meets different obstacles than a person. Effort is an estimate wherever it is not observed directly, and "well enough to begin" is judged, in ESOI by Specification quality and in a baseline by that framework's own account of readiness.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner establish ESOI with little effort, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that the implementation's guidance covers every field of every specification template, so that a specification made by following it can be complete.
  - **Pass**: Every field is covered.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI intent owner takes one intent from its first statement to ready for others, once through the implementation and once through the best available baseline framework, and the effort of each is recorded.
  - **Pass**: The value is below 1.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AI intent owners do the same, stopping at the first failure.
  - **Pass**: All thirty are below 1.
  - **When**: Extended beyond thirty where that is worth its cost before people are asked.
- seven-people [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: Seven people each take an intent of their own to ready for others through the implementation, their effort is recorded, and it is divided by the effort each estimates the best alternative they know would have taken; any obstacle one of them met is addressed and re-evaluated with the same person where available.
  - **Pass**: All seven are below 1.
  - **When**: When people with intents of their own are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study of thirty or more participants measures the same quantity against top alternative frameworks.
  - **When**: When a study is worth its cost.

**Expiration**: Results expire when the path of application changes what an intent owner does to begin; a tier's result otherwise stands.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Framework application)
- [the-standard](understanding/the_standard/RECORDS.md#the-standard) (Framework guidance)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.

### metric-intent-fidelity

<!-- esoi-base: name=370e8a11 purpose=0f62621b record=90cde0eb limitations=e06d34a4 cascading_conditionals=73be1e1d expiration=066e22ec solution_ids=34704295 parent_metric_ids=954550da cascading_conditionals_instruction=eb840f27 cascading_conditionals_rating=dab6498d cascading_conditionals_pass=637c230b cascading_conditionals_when=cdf60dee -->

**Name**: Intent fidelity

**Purpose**: Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Record**: The average rate at which delegates' decisions match the intent owner's, divided by the normalized attention the owner and delegates spent to reach understanding, over all intents evaluated.

**Limitations**: Fidelity is seen only in the decisions sampled, so a misunderstanding that would show in another situation is not seen. Dividing by attention can reward a specification too thin to cover what was not sampled. A simulated owner or delegate understands differently from a person. The owner judges each match, so the metric inherits what the owner notices.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let delegates act as the intent owner would from the specification alone, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that every specification answers each required field of its template and that every connection between specifications resolves.
  - **Pass**: Every specification is complete and connected.
- one-delegate [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One AI delegate, given only the intent specification of one simulated AI intent owner, makes the decisions of a representative task, and the owner rates each decision; the same is done from the best available baseline documentation of that intent.
  - **Rating**: The intent owner rates each decision as how they would have decided (1), partly so (0.5) or not so (0); a delegate's rate is the average over its decisions.
  - **Pass**: The value is above the baseline's.
- thirty-delegates [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse pairs of simulated AI intent owner and AI delegate do the same, stopping at the first failure.
  - **Pass**: All thirty are above their baseline.
  - **When**: Extended beyond thirty where that is worth its cost before people are asked.
- seven-owners [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: Seven people rate, in the same way, the decisions of delegates of their own intents (AI delegates, and human delegates where available); each mismatch improves the specification that allowed it and is re-evaluated with the same person where available.
  - **Pass**: All seven are above their baseline.
  - **When**: When people with intents of their own are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study of thirty or more intent owners compares ESOI specifications with top alternative forms of specification.
  - **When**: When a study is worth its cost.

**Expiration**: Results expire when the specification templates or the guidance for writing specifications change; a tier's result otherwise stands.

**Solution ids**:
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.

### metric-evolvability

<!-- esoi-base: name=f0a9cac1 purpose=6740f3b1 record=1b3b1bc6 limitations=25236b94 cascading_conditionals=4de74584 expiration=746bfcf6 solution_ids=acaf75fc parent_metric_ids=954550da cascading_conditionals_instruction=30aefb01 cascading_conditionals_rating=4edb3b21 cascading_conditionals_pass=69230236 cascading_conditionals_when=a41759e6 -->

**Name**: Evolvability

**Purpose**: Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Record**: The average share of prior benefit retained through a change of intent, divided by the normalized human input the change required, over all changes evaluated.

**Limitations**: A change that was simulated or chosen for evaluation may be easier or harder than those an intent truly meets. Benefit retained is an estimate, so the metric inherits the judgement of whoever estimates it. A change that should have happened and did not is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a structure retain the benefits of its past through a change of intent, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that everything implemented falls under a solution and that every solution connects to a problem, an ideal and a metric.
  - **Pass**: Everything is placed and connected.
- one-change [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated change of intent is carried through one structure built with the implementation, and through the best available baseline structure for the same intent.
  - **Rating**: The benefit retained is the share of what the structure fulfilled before the change, and the changed intent still wants, that it fulfills after, as the intent owner estimates it.
  - **Pass**: The value is above the baseline's.
- thirty-changes [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated changes across seven or more diverse intents are carried through in the same way, stopping at the first failure.
  - **Pass**: All thirty are above their baseline.
  - **When**: Extended beyond thirty where that is worth its cost before people are asked.
- seven-owners [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: Seven people carry real changes to intents of their own through structures built with the implementation, and the same quantity is recorded against what each estimates the change would have taken in the structure they had before; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Pass**: All seven are above what they had before.
  - **When**: When people whose intents are changing are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study follows thirty or more intents through real changes and compares ESOI with top alternative frameworks.
  - **When**: When a study is worth its cost.

**Expiration**: Results expire when the specification templates or the ways specifications connect change; a tier's result otherwise stands.

**Solution ids**:
- [esoi-structure](#esoi-structure) (Evolvable structure)

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.

### metric-intent-owner-value-efficiency

<!-- esoi-base: name=69ceda95 purpose=61c380c0 record=fc993df2 limitations=9d2e39f1 cascading_conditionals=23f25ecd expiration=702e376a solution_ids=2d995142 parent_metric_ids=954550da cascading_conditionals_instruction=d6de6e82 cascading_conditionals_rating=0e6b8af6 cascading_conditionals_pass=a9549e45 cascading_conditionals_when=be32b227 -->

**Name**: Intent owner value efficiency

**Purpose**: Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Record**: The average normalized increase in intent fulfilment divided by the normalized resources spent by the intent owner, over all intent owners evaluated (each intent owner represented as average of multiple intents where applicable).

**Limitations**: Value and contribution are estimates, so the metric inherits the judgement of whoever estimates them. A simulated owner contributes differently from a person. Value that arrives after the measured period is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner's contributions fulfill as much of their intent as possible for the resources they spend, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that each solution has one authoritative metric and that its best-scoring implementation is the one selected.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI intent owner pursues one intent with ESOI's structure and with the best available baseline.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: The value is above the baseline's.
  - **When**: After the form tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AI intent owners do the same, stopping at the first failure, so the first seven passing is reached on the way.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: All improve.
  - **When**: After one owner passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-people [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: Seven people use ESOI's structure and indicate whether the efficiency and value of their contributions improved; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: All seven indicate improvement.
  - **When**: After thirty owners pass.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study of thirty or more participants compares ESOI with top alternative frameworks.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **When**: After seven people pass.

**Expiration**: Results expire when the structure's standard changes how an intent owner contributes or how solutions are optimized; a tier's result otherwise stands.

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.

### metric-contribution-reach

<!-- esoi-base: name=8efa3162 purpose=1c8f657b record=f2c829f2 limitations=71f2e766 cascading_conditionals=7f729d0b expiration=4fc6fcec solution_ids=677e08c5 parent_metric_ids=954550da cascading_conditionals_instruction=1174208c cascading_conditionals_rating=ec08e42c cascading_conditionals_pass=eeedea9b cascading_conditionals_when=77159e4f -->

**Name**: Contribution reach

**Purpose**: Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Record**: The share of a solution's known dependents that benefit from an improvement to it without changing themselves, minus the share that fail because of it, averaged over all improvements evaluated.

**Limitations**: It counts whom an improvement reaches, not how much each gains, and not whether each context is served what is best for that context. A dependent that is not known cannot be counted. A simulated system has fewer and simpler dependents than one in real operation.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an improvement benefit all who depend on a solution without them changing, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that every dependent reaches each solution through its interface and that a choice naming no known implementation fails at once.
  - **Pass**: Every dependent connects through an interface.
- one-improvement [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One improvement to one solution is put into use in a simulated system whose dependents are connected as the rated implementation connects them, and again in the same system connected in the best available baseline way; each dependent is observed.
  - **Rating**: A dependent benefits when its own metric holds or rises with the improvement in use and it changed nothing; it fails when it stops working or its own metric falls.
  - **Pass**: The value is above the baseline's.
- thirty-improvements [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse improvements across seven or more diverse simulated systems are observed in the same way, stopping at the first failure.
  - **Pass**: All thirty are above their baseline.
  - **When**: Extended beyond thirty where that is worth its cost before real systems are observed.
- seven-systems [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: In seven systems that people operate for real purposes, improvements are observed as they reach dependents; any failure a change caused among dependents is addressed and re-evaluated in the same system.
  - **Pass**: In all seven, every known dependent benefits without changing and none fails.
  - **When**: When systems in real operation are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study of thirty or more systems in operation compares ESOI with top alternative frameworks.
  - **When**: When a study is worth its cost.

**Expiration**: Results expire when the way dependents connect to solutions changes; a tier's result otherwise stands.

**Solution ids**:
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.

### metric-solution-coherence

<!-- esoi-base: name=f09adaf9 purpose=895ad09a record=14db4d91 limitations=05636cc5 solution_ids=83c8631e command=3c4131ac parent_metric_ids=954550da -->

**Name**: Solution coherence

**Purpose**: Ensures a reader of an intent understands how its solutions fit together, as they truly connect.

**Record**: The share of intents that pass the coherence gate.

**Limitations**: The gate passes an intent whose solution coherence names every solution and states each declared connection, whose solution diagram draws exactly those, and where each is found in what is built with none over the configured limit of connections; it does not see whether the explanation reads as one line of thought. A connection exists for it only when the selected implementation declares it, so a flow that is real and undeclared is not seen. It serves the ideal Understood intent and none of the ideals particular to the solutions it is attached to.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Framework application)
- [esoi-understanding](#esoi-understanding) (Pragmatic understanding)
- [esoi-structure](#esoi-structure) (Evolvable structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Adaptable operation)

**Command**: python3 -m esoi.structure.structure_check.coherence --gate

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Run policy ids.
