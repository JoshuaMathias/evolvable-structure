# Specifications of esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/SPECS.md#esoi)

## Problems

### prob-intent-lost-between-person-and-code

<!-- esoi-base: name=cf17a5bc description=8050e7b1 who_has_it=3c219c11 significance=d4cdd5cc impediment=71f0fbf9 constraints=6e898858 workarounds=58c83013 solution_ids=0cb56e48 ideal_ids=ade3d4a6 parent_problem_ids=db1e4c34 -->

**Name:** Intent lost in translation

**Description:** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.

**Who has it:** Intent owners, and the people and AI who carry out their intentions.

**Significance:** On one extreme, the intent owner must explain, review and correct at every step, so their attention limits what can be done; on the other extreme, work proceeds confidently toward what the owner did not mean, and the cost grows with everything built on it.

**Impediment:** Words have a limited ability to express an intent, the intent itself evolves, and whoever carries it out fills what is unsaid with their own assumptions without knowing they did.

**Constraints:** Represent the intent as its owner means it, so that a delegate would act as the owner. Require only the understanding relevant to the task at hand. Keep the representation true as the intent changes. Leverage a pragmatic balance of the effort to specify and the cost of being misunderstood.

**Workarounds:** Conversation, written requirements and instructions, examples, and review and correction after the fact.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [intent-registry](structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [ownership-map](structure/ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [apply-philosophy](standards/apply_philosophy/SPECS.md#apply-philosophy) (Apply philosophy)
- [design-framework](#design-framework) (Design the framework)
- [interpret-philosophy](standards/interpret_philosophy/SPECS.md#interpret-philosophy) (Interpret philosophy)
- [instruct-as-author](standards/instruct_as_author/SPECS.md#instruct-as-author) (Instruct as the author)

**Ideal ids:**
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-structure-reinvented

<!-- esoi-base: name=bfcdbd72 description=ef4891ed who_has_it=7b43ee02 significance=4ec078c2 impediment=794a75b9 constraints=e2a696f0 workarounds=3b212f1f solution_ids=9772b75d ideal_ids=82e33341 -->

**Name:** Missing root structure

**Description:** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.

**Who has it:** Intent owners, and those who contribute to their intents or rely on what they produce.

**Significance:** On one extreme, an intention proceeds without structure, and its fulfilment is bounded by the attention of those present; on the other extreme, a structure is designed anew for each intention, and effort goes into the structure in place of the intention. In both, what one intent taught is unavailable to the next.

**Impediment:** A structure general enough for any intent seems too abstract to apply to a particular one, and the cost of structure is felt at the beginning while its benefit arrives later.

**Constraints:** Apply to any system and intent. Cost less to establish than it returns within the timeframe prioritized. Allow starting simply without starting over later. Satisfy the constraints of every problem that names this one as its parent, each of which is one area of it.

**Workarounds:** Conventions, templates, methodologies and frameworks particular to a field, and copying the structure of an earlier project.

**Solution ids:**
- [apply-framework](#apply-framework) (Apply the framework)
- [ensure-structure](#ensure-structure) (Ensure structure)
- [start-where-owner-is](ui/start_where_owner_is/SPECS.md#start-where-owner-is) (Start where the owner is)
- [specify-integrated-self](ui/start_where_owner_is/SPECS.md#specify-integrated-self) (Specify an integrated self)
- [understand-next-focus](#understand-next-focus) (Understand next focus)
- [import-existing-material](#import-existing-material) (Import existing material)
- [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

**Ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

### prob-work-does-not-last

<!-- esoi-base: name=82307a7b description=b867a700 who_has_it=8f5b8db9 significance=6ffdf02f impediment=b062b67c constraints=15854f9e workarounds=90f10485 solution_ids=bb6ccb04 ideal_ids=357834a0 parent_problem_ids=db1e4c34 -->

**Name:** Short-lived work

**Description:** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.

**Who has it:** Intent owners, and those whose contributions are discarded or rebuilt.

**Significance:** On one extreme, little is kept stable and each change of purpose starts over; on the other extreme, what was built hardens around its first purpose and obstructs the next. In both, the farthest future that can reasonably be planned for receives little from present effort.

**Impediment:** Finishing the task at hand is visible and rewarded now, what will be useful the next time must be predicted, and fast progress now is sometimes truly what the future needs.

**Constraints:** Find the balance of what stays stable and what is changeable for the purpose at hand. Retain the benefits of the past when the purpose changes. Accomplish the task at hand while serving a vision higher than it. Apply structure only where its disadvantages don't outweigh its advantages.

**Workarounds:** Reusable components, written lessons, reorganizing after the fact, and long-term plans.

**Solution ids:**
- [ensure-structure](#ensure-structure) (Ensure structure)
- [evaluate-a-condition](structure/intent_registry/SPECS.md#evaluate-a-condition) (Evaluate a condition)
- [run-a-solution-flow](runtime/run_a_solution_flow/SPECS.md#run-a-solution-flow) (Run a solution flow)

**Ideal ids:**
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-best-alternative-unknown

<!-- esoi-base: name=e3c750dc description=e7695439 who_has_it=f230220f significance=b31dba77 impediment=cb9c15b6 constraints=0bd06ea9 workarounds=d6cdc396 solution_ids=1e4bcad2 ideal_ids=f08313ee parent_problem_ids=db1e4c34 -->

**Name [human]:** Best alternative unknown

**Description [human]:** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.

**Who has it [human]:** Intent owners and those who rely on the product of their intention.

**Significance [human]:** On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative.

**Impediment [human]:** It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement, and the pragmatic balance of exploration vs decision could differ according to the likelihood of gains from further exploration, measurement costs, and the priorities at hand.

**Constraints [human]:** Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent. Explore efficiently through incremental updates to applied knowledge. Leverage a pragmatic balance of exploration cost, opportunity cost, and long-term benefits that are also served by short-term benefits.

**Workarounds [human]:** Brainstorming, debate, seeking alternative perspectives, and comparison on metrics.

**Solution ids:**
- [measurement-harness](optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [leaderboard](optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [optimize-intent](#optimize-intent) (Optimize intent)

**Ideal ids:**
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-metric-chosen-defaults](optimization/SPECS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-best-available-implementation](optimization/SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-switching-means-editing-code

<!-- esoi-base: name=fa78f6a7 description=99623bc0 who_has_it=9ca94f7d significance=58708d40 impediment=deec4075 constraints=902bdc04 workarounds=41556cc8 solution_ids=3b38631c ideal_ids=31cf60cb parent_problem_ids=db1e4c34 -->

**Name:** Contributions stay local

**Description:** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.

**Who has it:** Those who contribute improvements, and those who depend on what was improved.

**Significance:** On one extreme, a better way exists and few who depend on the old way benefit from it; on the other extreme, a change is pushed to all who depend on it and breaks those it did not fit. The impact of a contribution stays at a fraction of its potential.

**Impediment:** Whatever depends on a solution comes to depend on the particular way it was carried out, and what is best differs with the situation of each who depends on it.

**Constraints:** Deliver an improvement to all who depend on a solution by default, without them changing. Serve each context with what is best for it. Keep what depends on a solution working while its implementation changes, and make any failure evident at once.

**Workarounds:** Announcements, instructions for changing over, shared resources, standards, and training.

**Solution ids:**
- [operate-esoi](#operate-esoi) (Operate ESOI)
- [implementation-selection](runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [assemble-by-name](runtime/assemble_by_name/SPECS.md#assemble-by-name) (Assemble systems by interface)
- [consumer-check](runtime/consumer_check/SPECS.md#consumer-check) (Verify dependent systems)

**Ideal ids:**
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled value)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-progress-waits-on-people

<!-- esoi-base: name=efb8c9ee description=4e189f9b who_has_it=1da02591 significance=2b342451 impediment=770797d1 constraints=e8394823 workarounds=4c6a0b72 solution_ids=4cec1a25 ideal_ids=c43ff6c8 parent_problem_ids=db1e4c34 -->

**Name:** Progress waits on people

**Description:** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.

**Who has it:** Intent owners, and the people and AI who wait on their attention.

**Significance:** On one extreme, progress halts whenever the person's attention is elsewhere, so their hours bound what is accomplished; on the other extreme, the person is left out to keep progress moving, and their most valuable input is missing.

**Impediment:** The judgement of what is better lives in the person, and trust that anything else represents that judgement must be earned through evidence.

**Constraints:** Make the next highest priority improvement clear without further instruction. Place a person's input where it has the most value, and welcome it anywhere. Keep progress made without a person accountable to the intent owner's ideals.

**Workarounds:** Delegation, checklists, status meetings, review of samples, and dashboards.

**Solution ids:**
- [optimize-intent](#optimize-intent) (Optimize intent)
- [structure-check](structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [apply-framework](#apply-framework) (Apply the framework)
- [understand-next-focus](#understand-next-focus) (Understand next focus)
- [interpret-a-request](#interpret-a-request) (Interpret a request)

**Ideal ids:**
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-sustaining progress)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-duplicate-solution

<!-- esoi-base: name=6578cc69 description=21ec6121 who_has_it=25d4e86e significance=79d18b0b impediment=557fce2a constraints=59aae44f workarounds=3ef0b058 solution_ids=a1e8494f ideal_ids=fd2221b5 parent_problem_ids=db1e4c34 -->

**Name:** Duplicate solution

**Description:** A new solution is added that duplicates an existing one.

**Who has it:** Intent owners, and those who contribute to or depend on either solution.

**Significance:** On one extreme, effort and learning divide between two solutions of one purpose, so neither improves as fast as one would, and those who depend on them must choose between the two; on the other extreme, a need whose definition of best is truly different is forced into an existing solution, which then serves neither need well.

**Impediment:** Whoever adds a solution is focused on the need in front of them, and the existing solution may be described in other words or kept where they did not look.

**Constraints:** Bring existing solutions of similar purpose to awareness when and only when such awareness is useful. Allow a new solution where its definition of best is different.

**Workarounds:** Searching before building, asking those who know the system, and consolidating duplicates when they are noticed.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [spec-search](understanding/spec_search/SPECS.md#spec-search) (Search specifications)
- [library-adoption](structure/library_adoption/SPECS.md#library-adoption) (Adopt solutions defined elsewhere)
- [local-application-index](understanding/local_application_index/SPECS.md#local-application-index) (Orient to where intents are specified)
- [solution-placement](understanding/solution_placement/SPECS.md#solution-placement) (Place a new solution)
- [find-applicable-solution](understanding/find_applicable_solution/SPECS.md#find-applicable-solution) (Find an applicable solution)
- [measure-solution-applicability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)
- [apply-solution](understanding/apply_solution/SPECS.md#apply-solution) (Apply a solution to an intent)
- [retire-a-specification](structure/intent_registry/lifecycle/SPECS.md#retire-a-specification) (Retire a specification)

**Ideal ids:**
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-found-structure](understanding/local_application_index/SPECS.md#ideal-found-structure) (Known structure)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-existing-solution-unused

<!-- esoi-base: name=8e0686d4 description=6b7c0bbe who_has_it=0ea1840a significance=cc544aa5 impediment=1817107d constraints=30c8959b workarounds=64e87d80 solution_ids=048b1347 ideal_ids=16fbfd07 parent_problem_ids=db1e4c34 -->

**Name:** Existing solution unused

**Description:** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.

**Who has it:** Those who build without the existing solution, and those who contribute to it.

**Significance:** On one extreme, what an existing solution already learned is paid for again, in proportion to the overlap, and that solution misses the use that would have improved it; on the other extreme, a solution is leveraged where its disadvantages outweigh its advantages for the purpose, and the need bends to fit it.

**Impediment:** A partial overlap is harder to recognize than a duplicate, and adapting what exists can appear more costly than starting anew.

**Constraints:** Bring a relevant solution to awareness when and only when such awareness is useful. Leverage a solution only where its disadvantages don't outweigh its advantages for the purpose.

**Workarounds:** Searching, recommendations from colleagues, and catalogs of what exists.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [solution-relevance](understanding/solution_relevance/SPECS.md#solution-relevance) (Identify relevant solutions)
- [library-adoption](structure/library_adoption/SPECS.md#library-adoption) (Adopt solutions defined elsewhere)

**Ideal ids:**
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-no-solution-skipped](understanding/solution_relevance/SPECS.md#ideal-no-solution-skipped) (Relevant awareness)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-dependents-unaware-of-change

<!-- esoi-base: name=1c0fbec5 description=c993eccf who_has_it=c0cb9660 significance=e38bd4be impediment=85a5f4ef constraints=03f3fc65 workarounds=f72962d6 solution_ids=55dc23f3 ideal_ids=73d04e33 parent_problem_ids=db1e4c34 -->

**Name:** Unseen dependencies

**Description:** Something changes, and the solutions that need to change their definition or implementation as a result are not known.

**Who has it:** Those who make a change, and those who rely on the solutions it affects.

**Significance:** On one extreme, a dependent fails or quietly produces worse results far from the change that caused it; on the other extreme, fear of such failure prevents improving what many depend on.

**Impediment:** Dependencies form implicitly as solutions build on each other, and whoever makes a change sees only what is in front of them.

**Constraints:** Make dependencies known in both directions as they form, automatically where possible. Bring a change to the awareness of only those it affects.

**Workarounds:** Memory of who uses what, announcements of changes, and testing everything after every change.

**Solution ids:**
- [operate-esoi](#operate-esoi) (Operate ESOI)
- [assemble-by-name](runtime/assemble_by_name/SPECS.md#assemble-by-name) (Assemble systems by interface)
- [consumer-check](runtime/consumer_check/SPECS.md#consumer-check) (Verify dependent systems)
- [ensure-structure](#ensure-structure) (Ensure structure)
- [reuse-outputs](runtime/reuse_outputs/SPECS.md#reuse-outputs) (Reuse unchanged outputs)
- [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)

**Ideal ids:**
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled value)
- [ideal-sound-integration](runtime/consumer_check/SPECS.md#ideal-sound-integration) (Sound dependence)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-solution-misused

<!-- esoi-base: name=ce8f9d74 description=6f07aca0 who_has_it=73a6ba57 significance=7b652d5d impediment=1b710005 constraints=dd4bd152 workarounds=f9d709b5 solution_ids=7ea81124 ideal_ids=157d1866 parent_problem_ids=db1e4c34 -->

**Name:** Solution misused

**Description:** A solution is applied to a case it was not meant for.

**Who has it:** Those who choose a solution for a case, and those who rely on the result.

**Significance:** On one extreme, a misuse appears sound while being wrong for the case, and the harm grows with everything built on it before it is found; on the other extreme, caution about misuse keeps a solution from the cases it fits.

**Impediment:** A solution's name and familiarity invite its use, while what it intentionally avoids is not apparent at the moment of choosing.

**Constraints:** Make what a solution is for, and what it intentionally avoids, evident at the moment it is chosen. Avoid discouraging the uses that fit.

**Workarounds:** Documentation of exclusions, asking the solution's owner, and review of how a solution is used.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [solution-consideration](understanding/solution_consideration/SPECS.md#solution-consideration) (Consider existing solutions)
- [measure-solution-applicability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)

**Ideal ids:**
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
- [ideal-each-solution-considered](understanding/solution_consideration/SPECS.md#ideal-each-solution-considered) (Informed judgement)

**Parent problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-explicit-intent

<!-- esoi-base: name=3fc939ee principle=b459fcfe state_description=b7b33e05 hints_of_measurement=03b1a4da problem_ids=d0d500e3 solution_ids=5e0aa72f parent_ideal_ids=82e33341 -->

**Name:** Understood intent

**Principle:** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.

**State description:** I hum a few bars of a melody to a room of musicians I have never met, leave one page of notes on a stand, and go. Walking away, I hear the music continue through the open door. It is not a copy of what I hummed: there are harmonies I did not write and instruments I did not choose, yet every phrase is one I recognize as mine. When a player hesitates over a passage, they glance at the page, nod, and play on without anyone calling me back. Days later I return with the melody changed, and I only need to hum the part that is different. I listen from the doorway, and hear the changed part come back in every instrument.

**Hints of measurement:** The probability that a delegate's decision matches the intent owner's, given only the intent specification, approaches one across delegates of differing background, while the attention spent by the owner and by each delegate to reach understanding declines.

**Problem ids:**
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-purposeless-oversized-code](structure/SPECS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-review-not-recorded](structure/intent_registry/SPECS.md#prob-review-not-recorded) (Authorship unknown)

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [intent-registry](structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [ownership-map](structure/ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [the-standard](standards/the_standard/SPECS.md#the-standard) (Convey framework guidance)
- [apply-philosophy](standards/apply_philosophy/SPECS.md#apply-philosophy) (Apply philosophy)
- [design-framework](#design-framework) (Design the framework)
- [interpret-philosophy](standards/interpret_philosophy/SPECS.md#interpret-philosophy) (Interpret philosophy)
- [instruct-as-author](standards/instruct_as_author/SPECS.md#instruct-as-author) (Instruct as the author)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

### ideal-adoptable-structure

<!-- esoi-base: name=0ba4dbb8 principle=b2c01d03 state_description=45a525c4 hints_of_measurement=735c0126 problem_ids=9c12ed96 solution_ids=aaf83805 -->

**Name:** Rooted intention

**Principle:** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.

**State description:** I walk into a workshop in a city I have never visited, to begin something I have never built. Nothing needs setting up. My hand reaches for a drawer and finds the tool I wanted. On the wall, the plans are drawn in the notation I use at home, so I see at once what is being made, why, and which part is waiting for me. Within the hour I am working, and what I learned last year in a different workshop, on a different craft, serves me here without translation. Before I leave, I see a better way to arrange a shelf. Back in my own workshop, I arrange mine the same way, and everything on it still fits.

**Hints of measurement:** The effort to establish structure for a new intent declines toward none relative to the effort of pursuing the intent itself, the share of what was learned under one intent that is applied under another rises, and each ideal that names this one as its parent is reached further than without the foundation.

**Problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)
- [prob-others-cannot-adopt](standards/the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Solution ids:**
- [apply-framework](#apply-framework) (Apply the framework)
- [the-standard](standards/the_standard/SPECS.md#the-standard) (Convey framework guidance)
- [start-where-owner-is](ui/start_where_owner_is/SPECS.md#start-where-owner-is) (Start where the owner is)
- [specify-integrated-self](ui/start_where_owner_is/SPECS.md#specify-integrated-self) (Specify an integrated self)
- [understand-next-focus](#understand-next-focus) (Understand next focus)
- [interpret-a-request](#interpret-a-request) (Interpret a request)
- [import-existing-material](#import-existing-material) (Import existing material)
- [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### ideal-lasting-progress

<!-- esoi-base: name=6fe17863 principle=11aa1400 state_description=4bc2f31f hints_of_measurement=3634f30e problem_ids=bdd9a32c solution_ids=d395e9b5 parent_ideal_ids=82e33341 -->

**Name:** Lasting progress

**Principle:** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.

**State description:** I stand in a house I built years ago as a workshop. Today it is a home: where my bench stood there is a table, and children I had not imagined then are eating at it. The beams I raised are the same beams, and I can see my old chisel marks in them. When the family needed another room, a wall I had left unburdened came out in an afternoon, and the roof never noticed. I run my hand along a doorframe that has been widened twice. Each change is visible in the wood, and none of them undid the one before. I came today to build something else entirely, and I find I only need to add to what stands.

**Hints of measurement:** The share of earlier effort that still serves after a purpose changes rises, and the effort each change requires declines relative to building anew.

**Problem ids:**
- [prob-work-does-not-last](#prob-work-does-not-last) (Short-lived work)
- [prob-change-reach-unknown](structure/SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)
- [prob-change-cannot-be-undone](structure/intent_registry/roll_back_a_change/SPECS.md#prob-change-cannot-be-undone) (Change cannot be undone)
- [prob-asked-twice-or-stale](structure/intent_registry/record_the_latest_interaction/SPECS.md#prob-asked-twice-or-stale) (Asked twice or answered stale)

**Solution ids:**
- [ensure-structure](#ensure-structure) (Ensure structure)
- [apply-framework](#apply-framework) (Apply the framework)
- [understand-next-focus](#understand-next-focus) (Understand next focus)
- [run-a-solution-flow](runtime/run_a_solution_flow/SPECS.md#run-a-solution-flow) (Run a solution flow)
- [record-the-latest-interaction](structure/intent_registry/record_the_latest_interaction/SPECS.md#record-the-latest-interaction) (Record the latest interaction)
- [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)
- [roll-back-a-change](structure/intent_registry/roll_back_a_change/SPECS.md#roll-back-a-change) (Roll back a change)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

### ideal-review-by-metric

<!-- esoi-base: name=4769c47a principle=c06161c7 state_description=1cfdb7bf hints_of_measurement=494fe7f4 problem_ids=471d9a07 solution_ids=ed22d329 parent_ideal_ids=82e33341 -->

**Name [human]:** Optimized human value

**Principle [human]:** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.

**State description [human]:** I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems. At the center is a component labeled metric, and all other components are solutions. A drive gear in the center of the metric component moves the whole system. I notice that outer edges of the metric's gear system are causing a connecting gear between the metric and a solution to get stuck, and I can easily slide gears around and change their speed and size. I change configurations of the metric's gears until it doesn't cause gears connecting components to get stuck. Then I notice I can move around components and create or remove components, and some solutions are built of connecting components surrounding an inner metric. I notice some gears in solutions that aren't making a difference and make changes to the gears to improve their contribution to the overall system. Then I find my perspective zooming out until I see the gear system inside a heart, and then zoom out further to see a body of connected gear components. I realize it's my own body.

**Hints of measurement [human]:** The posterior probability that a normalized unit of the intent owner's contribution yields the most value (according to the metric of its containing solution, if applicable), estimated across all specifications and implementations' artifacts, shifts towards contributions to metrics ranking higher, with root metrics having the highest eventual value (not necessarily immediate).

**Problem ids:**
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-review-needs-implementations](understanding/review_tracker/SPECS.md#prob-review-needs-implementations) (Review requires reading implementations)
- [prob-winner-not-adopted](optimization/promote_the_winner/SPECS.md#prob-winner-not-adopted) (Best implementation not in use)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)
- [prob-decision-not-owners](structure/intent_registry/lifecycle/SPECS.md#prob-decision-not-owners) (Decision not the owner's)
- [prob-labels-unverified](structure/intent_registry/label_cases/SPECS.md#prob-labels-unverified) (Labels unverified)

**Solution ids:**
- [optimize-intent](#optimize-intent) (Optimize intent)
- [promote-the-winner](optimization/promote_the_winner/SPECS.md#promote-the-winner) (Promote the best implementation)
- [review-tracker](understanding/review_tracker/SPECS.md#review-tracker) (Review intents with their results)
- [override-a-selection](structure/intent_registry/lifecycle/SPECS.md#override-a-selection) (Override a selection)
- [label-cases](structure/intent_registry/label_cases/SPECS.md#label-cases) (Label cases)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

### ideal-effortless-substitution

<!-- esoi-base: name=ffe635d9 principle=4bb335d1 state_description=cdc0834d hints_of_measurement=8e1289a4 problem_ids=62b20636 solution_ids=d19da373 parent_ideal_ids=82e33341 -->

**Name:** Scaled value

**Principle:** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.

**State description:** I kneel at a spring high on a mountainside and lift out one stone that was holding back the water. I do nothing else. As I walk down, I pass a mill whose wheel is turning faster, then terraces where the channels run full, then a village where someone fills a jar without looking up. None of them changed anything, and none of them know my name. Farther down, where the stream divides, each branch takes the amount its own field can hold, and no field is flooded. At the bottom of the valley I turn around and see green reaching to the edges, and I think of the stone.

**Hints of measurement:** The ratio of those who benefit from a contribution to those who had to act for it to reach them rises, toward every dependent benefiting by default, while failures that a change causes among dependents decline toward none.

**Problem ids:**
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Unseen dependencies)
- [prob-swappable-needs-ceremony](runtime/SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)

**Solution ids:**
- [operate-esoi](#operate-esoi) (Operate ESOI)
- [assemble-by-name](runtime/assemble_by_name/SPECS.md#assemble-by-name) (Assemble systems by interface)
- [implementation-selection](runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [consumer-check](runtime/consumer_check/SPECS.md#consumer-check) (Verify dependent systems)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

### ideal-self-evolving-structure

<!-- esoi-base: name=18fa4c82 principle=ca1cc6d0 state_description=9d809ea3 hints_of_measurement=48367bb5 problem_ids=38c8dced solution_ids=27ff4f14 parent_ideal_ids=82e33341 -->

**Name:** Self-sustaining progress

**Principle:** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.

**State description:** I return to a garden I planted and left a season ago. The paths are where I laid them, yet the beds have changed: a vine I had trained along the fence now climbs a trellis that wasn't there, and it carries more fruit. Beside the gate hangs a slate. On it, in several hands, is written what was tried while I was gone, what grew better for it, and one line at the bottom naming what will be tended next. I agree with the line. I take the chalk and add a single wish for the far corner, then sit down in the shade. While I rest, I hear someone already working there.

**Hints of measurement:** The share of improvements to a structure that are identified, made and verified without human instruction rises, while the intent owner's agreement with those improvements holds or rises.

**Problem ids:**
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Solution ids:**
- [ensure-structure](#ensure-structure) (Ensure structure)
- [structure-check](structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [optimize-intent](#optimize-intent) (Optimize intent)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

### ideal-declared-once

<!-- esoi-base: name=f64f3fee principle=d837177e state_description=af97a5c1 hints_of_measurement=e82b93d9 problem_ids=b34cc0c6 solution_ids=dceb339f parent_ideal_ids=82e33341 -->

**Name:** Leveraged structure

**Principle:** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.

**State description:** I arrive at a river with a plan to build a bridge, and timber on my back. Before I set it down, a path I hadn't noticed turns me a few steps upstream, where a bridge already stands. It ends one span short of the far bank, at the place I need to reach. I test the last post with my weight: it was made for people on foot, which is all I am, though I would not drive a cart across. I build one span. Walking over, I can't find the seam between their work and mine, and I notice I am still carrying most of my timber.

**Hints of measurement:** The share of new effort that extends existing solutions rises relative to effort that rebuilds what exists, while occurrences of duplication, missed opportunity and mistaken use decline and the attention spent on awareness that proved irrelevant stays low.

**Problem ids:**
- [prob-duplicate-solution](#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](#prob-existing-solution-unused) (Existing solution unused)
- [prob-solution-misused](#prob-solution-misused) (Solution misused)
- [prob-copied-library-solutions](structure/library_adoption/SPECS.md#prob-copied-library-solutions) (Borrowed solutions restated)
- [prob-applicable-solution-unfound](understanding/find_applicable_solution/SPECS.md#prob-applicable-solution-unfound) (Applicable solution unfound)
- [prob-obsolete-specification-steers](structure/intent_registry/lifecycle/SPECS.md#prob-obsolete-specification-steers) (Obsolete specification keeps steering)

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)
- [library-adoption](structure/library_adoption/SPECS.md#library-adoption) (Adopt solutions defined elsewhere)
- [spec-search](understanding/spec_search/SPECS.md#spec-search) (Search specifications)
- [solution-relevance](understanding/solution_relevance/SPECS.md#solution-relevance) (Identify relevant solutions)
- [solution-consideration](understanding/solution_consideration/SPECS.md#solution-consideration) (Consider existing solutions)
- [ensure-structure](#ensure-structure) (Ensure structure)
- [reuse-outputs](runtime/reuse_outputs/SPECS.md#reuse-outputs) (Reuse unchanged outputs)
- [solution-placement](understanding/solution_placement/SPECS.md#solution-placement) (Place a new solution)
- [find-applicable-solution](understanding/find_applicable_solution/SPECS.md#find-applicable-solution) (Find an applicable solution)
- [measure-solution-applicability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)
- [apply-solution](understanding/apply_solution/SPECS.md#apply-solution) (Apply a solution to an intent)
- [evaluate-a-condition](structure/intent_registry/SPECS.md#evaluate-a-condition) (Evaluate a condition)
- [retire-a-specification](structure/intent_registry/lifecycle/SPECS.md#retire-a-specification) (Retire a specification)

**Parent ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

## Solutions

### design-framework

<!-- esoi-base: name=974c2288 approach=440f5b63 purpose=fb852522 description=2a7ab249 out_of_scope=ee20659a measures_of_success=883f48f0 milestones=7243dc0c tags=7f0bd032 parameters=63648586 inputs=a21fef4e outputs=c89116aa application_question=0c00ac78 problem_ids=4013cee1 ideal_ids=ade3d4a6 metric_ids=e135ac0f interface_name=b9a13629 implementations=0b21aadd selected=0b21aadd authoritative_metric_id=e135ac0f milestones_sentence=9e071dfd -->

> Chosen now: [ESOI Standards](standards/SPECS.md#standards) (it is the one selected).

**Name:** Design the framework

**Approach:** Communicate the framework's design decisions through a coherent artwork of instruction that embodies its architect.

**Purpose:** Establish what the design framework is.

**Description:** The framework's design decisions come from its author's judgement and experience, which rules alone don't capture. The instruction is written by the author as one work, where word choice, order and examples carry how they think. All other parts of the framework apply what's established here. AI improves the files that derive from the author's instruction and records lessons from applying the framework, but changes to the author's own words are only proposed as exact wording for them to accept.

**Out of scope:** How the framework applies to a particular intent or project.

**Measures of success:** How often AI decides as the author would when acting from the instructions alone, across the moments and contexts where ESOI is applied.

**Milestones:**
- thirty-moments [metric=metric-design-framework-fidelity@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative moments.

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** author

**Inputs:**
- author_inputs (the author's design input in their own words or examples of the author's previous work)
- scope (which root the decision is about: philosophy, assumptions, or instruction)

**Outputs:**
- philosophy
- assumptions (the philosophy and its assumptions, in the author's words)
- instruction (SKILL.md)

**Application question:** What can the framework learn from the author to achieve its purpose?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Ideal ids:**
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-design-framework-fidelity](#metric-for-design-the-framework)

**Interface name:** Standards

**Implementations:**
- [standards](standards/SPECS.md#standards) (ESOI Standards)

**Selected:** [standards](standards/SPECS.md#standards) (ESOI Standards)

**Authoritative metric id:** [metric-design-framework-fidelity](#metric-for-design-the-framework)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### communicate-intent

<!-- esoi-base: name=d7cd76b1 approach=b10eb300 purpose=2acd05aa description=2c4b02c0 out_of_scope=33cafa51 measures_of_success=103f3d59 milestones=583d7864 knowledge=99d1acf6 tags=d60c1c2c parameters=39093f1f inputs=108643a1 outputs=89308945 application_question=f287c05c problem_ids=64813caa ideal_ids=b3d4a189 metric_ids=3e7ef42c interface_name=6bec5244 implementations=04214cad selected=04214cad authoritative_metric_id=14f44a54 metric_ids_limitations=43a45c9f ideal_ids_limitations=45192cc7 milestones_sentence=a40a6048 -->

> Chosen now: [Pragmatic Understanding](understanding/SPECS.md#understanding) (it is the one selected).

**Name:** Communicate intent

**Approach:** Leverage the framework's structure to optimize the writing of intents.

**Purpose:** Convey the intent owner's meaning to all who carry out the intent.

**Description:** Context is lost whenever an intent is passed from its owner to those who carry it out. The framework's fields each ask for one angle of the intent, which shows what's missing and allows the writing to be measured and improved like any other implementation. Specifications are AI-written from the owner's words by default and corrected by the owner, and each correction is recorded as knowledge for the next specification. Existing solutions, and more foundational ones that could exist, are considered before a new solution is written. Quality is the precision of a scientist, the efficiency of a poet and the clarity of a teacher.

**Out of scope:** Deciding what the intent should be.

**Measures of success:** How often those who act from the specification alone decide as the intent owner would.

**Milestones:**
- thirty-intents [metric=metric-intent-fidelity@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative intents.

**Knowledge:**
- People coordinate without constant communication when they hold the same model of the task, so the job of a specification is to build that shared model. *(theory; Shared mental models: Cannon-Bowers, Salas and Converse, Shared Mental Models in Expert Team Decision Making, 1993)* <!-- k-communicate-intent-1 -->
- Stating the purpose behind an instruction lets those who carry it out act well in situations the instruction did not foresee, so a specification says why before how. *(perspective; Commander's intent: Klein, Sources of Power, 1998)* <!-- k-communicate-intent-2 -->
- Someone who knows a thing underestimates what others need to be told, so the clarity of a specification is judged by a reader who has only the specification. *(evidence; The curse of knowledge: Camerer, Loewenstein and Weber, 1989)* <!-- k-communicate-intent-3 -->
- A reader can attend to only a few things at once, so understanding improves when each reader is given only what is relevant to their task. *(theory; Cognitive load theory: Sweller, Cognitive Load During Problem Solving, 1988)* <!-- k-communicate-intent-4 -->
- A listener assumes that what is said is as much as is needed and no more, truthful, relevant and clear, and reads a meaning into any departure, so each word of a specification that is unneeded or unclear risks a meaning its owner did not intend. *(theory; Grice, Logic and Conversation, 1975)* <!-- k-communicate-intent-5 -->
- A person knows more than they can tell, so a specification is completed by correcting what delegates do with it and not only by adding words. *(theory; Tacit knowledge: Polanyi, The Tacit Dimension, 1966)* <!-- k-communicate-intent-6 -->
- Pragmatic understanding is achieved only through the precision of a scientist, the efficiency of a poet and the clarity of a teacher together. *(assumption; Chosen by the author; principle 13 in the skill)* <!-- k-communicate-intent-7 -->

**Tags:** [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}, {"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** owner (whose meaning is represented)

**Inputs:**
- owner_inputs (the intent owner's words)
- corrections (the owner's corrections to earlier specifications)
- area_of_intention (according to how the owner distinguishes it in their consciousness; this is a solution, unless we're at a top intent)

**Outputs:** intent_specification

**Application question:** What do you intend?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-duplicate-solution](#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](#prob-existing-solution-unused) (Existing solution unused)
- [prob-solution-misused](#prob-solution-misused) (Solution misused)

**Ideal ids:**
- [ideal-explicit-intent](#ideal-explicit-intent) (Understood intent)
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)
  - **Limitations:** Whether existing solutions are leveraged is seen only in the decisions that turn on it, of which each evaluated task includes at least one.

**Metric ids:**
- [metric-intent-fidelity](#metric-for-communicate-intent-intent-fidelity)
  - **Limitations:** Whether fidelity rises through the intent owner's corrections is seen only where a mismatch is corrected and re-evaluated in tier 5, and whether each reader is given only what is relevant is seen only through the attention spent.
- [metric-solution-coherence](#metric-for-communicate-intent-solution-coherence)
  - **Limitations:** It measures one field of an intent specification, whether an intent's solutions are explained as they truly connect; whether delegates then act as the owner would is measured by Intent fidelity.

**Interface name:** Understanding

**Implementations:**
- [understanding](understanding/SPECS.md#understanding) (Pragmatic Understanding)

**Selected:** [understanding](understanding/SPECS.md#understanding) (Pragmatic Understanding)

**Authoritative metric id:** [metric-intent-fidelity](#metric-for-communicate-intent-intent-fidelity)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### ensure-structure

<!-- esoi-base: name=e358d7c9 approach=def1789d purpose=5912cbbd description=9d26388c out_of_scope=da440186 measures_of_success=28eb7976 milestones=0568940c knowledge=b3178940 tags=7f0bd032 parameters=96579941 inputs=92937b53 outputs=22532d7a application_question=3d041612 problem_ids=080c9699 ideal_ids=d5f7596d metric_ids=59ef9aff interface_name=624b82ed implementations=9b55ede6 selected=520cdb56 authoritative_metric_id=3845908f metric_ids_limitations=c3982bc4 ideal_ids_limitations=48547ae2 milestones_sentence=04cb5fea -->

> Chosen now: [Structure Tools](structure/SPECS.md#structure) (it is the one selected).

**Name:** Ensure structure

**Approach:** Establish solutions that distinguish structure and system recursively.

**Purpose:** Provide every intent a stable foundation that evolves with it.

**Description:** Structure is what stays relatively stable for other things to build on, and system is what runs on it and changes. A solution and its interface are structure and its implementations are system; an implementation that is a sub-intent makes the same distinction within it. Specifications are kept as one source of truth next to what's built, and everything built falls under a solution. The framework's rules are checked automatically whenever the structure changes. Projects adopt the library's solutions and standards instead of copying them, so improvements to the standards reach every project.

**Out of scope:** Choosing which implementation of a solution is best.

**Measures of success:** How much of the benefit of what was built remains after a change of intent, and how much effort the change takes.

**Milestones:**
- thirty-changes [metric=metric-evolvability@tier-4]
  - **Sentence:** Tier 4 of Evolvability on 30 representative changes of intent.
- scenarios-walked [metric=metric-structure-completeness@tier-2]
  - **Sentence:** Tier 2 of Structure completeness on the 28 scenarios of the Apply ESOI flow.

**Knowledge:**
- Complex systems evolve far faster when built from stable intermediate forms, so a structure that stays stable is what lets everything built on it change. *(theory; Simon, The Architecture of Complexity, 1962)* <!-- k-ensure-structure-1 -->
- The parts of a lasting structure change at different rates, and it endures when the slow parts don't obstruct the fast ones, so choosing what is stable and what is changeable is the design. *(perspective; Shearing layers: Brand, How Buildings Learn, 1994)* <!-- k-ensure-structure-2 -->
- Dividing a design by stable rules creates the option to improve each part independently, and those options hold much of a design's value. *(theory; Baldwin and Clark, Design Rules: The Power of Modularity, 2000)* <!-- k-ensure-structure-3 -->
- A system in use must keep changing or it becomes less useful, and its complexity rises unless work is done to reduce it, so a structure has to improve itself continually. *(evidence; Lehman, Programs, Life Cycles, and Laws of Software Evolution, 1980)* <!-- k-ensure-structure-4 -->
- Why each part exists stays known only when the link from a need to what fulfills it is kept as the work is done, since it is rarely recovered afterwards. *(evidence; Gotel and Finkelstein, An Analysis of the Requirements Traceability Problem, 1994)* <!-- k-ensure-structure-5 -->
- AI makes structure practical to establish first: the effort of initial design that once outweighed its benefit is now small, unless it is human effort. *(assumption; Chosen by the author; principle 1 in the skill)* <!-- k-ensure-structure-7 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:**
- project
- standards_version (the version of the library's standards a project follows; latest by default)

**Inputs:**
- intent_specification
- built_work (what's built toward the intent)

**Outputs:**
- esoi_status (the intent's specifications checked against the standards, with everything built tied to a solution)
- next_priority (the next unmet milestone)

**Application question:** Where is your intent's work kept, and which version of the standards does it follow?

**Problem ids:**
- [prob-work-does-not-last](#prob-work-does-not-last) (Short-lived work)
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Unseen dependencies)

**Ideal ids:**
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-sustaining progress)
  - **Limitations:** Evolvability sees that the next improvement is clear without further instruction; whether it is then made without human input is seen only where real changes are followed, in tier 5 and the final tier.
- [ideal-declared-once](#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-evolvability](#metric-for-ensure-structure-evolvability)
  - **Limitations:** Whether everything implemented falls under a solution is seen only by the form tier, and whether the next highest priority improvement is clear is seen only from tier 3 on.
- [metric-structure-completeness](#metric-for-ensure-structure-structure-completeness)

**Interface name:** Structuring

**Implementations:**
- [structure](structure/SPECS.md#structure) (Structure Tools)
- [blind_agent_walk](#ensure-structureblind_agent_walk) (Blind agent walk of the scenarios)

**Selected:** [structure](structure/SPECS.md#structure) (Structure Tools)

**Authoritative metric id:** [metric-evolvability](#metric-for-ensure-structure-evolvability)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### optimize-intent

<!-- esoi-base: name=73221520 approach=1fb09786 purpose=9b4a516c description=6b0dfccd out_of_scope=f3cb85bb measures_of_success=020ca4fe milestones=a7fde76b knowledge=f50d8cb0 tags=5bcba984 parameters=6e268d11 inputs=96786f52 outputs=bce5ed14 effects=224033b9 application_question=ac7393a8 problem_ids=8db30cca ideal_ids=c43ff6c8 metric_ids=31632b05 interface_name=18cdfeaa implementations=be92e94a selected=be92e94a authoritative_metric_id=31632b05 milestones_sentence=11e424b3 -->

> Chosen now: [Pragmatic Optimization](optimization/SPECS.md#optimization) (it is the one selected).

**Name [human]:** Optimize intent

**Approach [human]:** Establish structure that optimizes a metric's representation of the intent owner and then optimizes the operation of the intent through the metric.

**Purpose [human]:** Scale the value of the intent owner's contributions.

**Description [human]:** Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. A solution's components are not implementations playing different roles at once: They are solutions within a single implementation, which is a sub-intent. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics. Because optimizing on a metric makes implementations converge, every solution's authoritative metric differs from every other's, though the difference may lie only in the parameters of a shared metric solution. Real world value is prioritized through immediate improvement upon learning and a pragmatic balance of exploration vs decision. Automation supports all of these points. Full policies and connotations for pragmatic optimization are described at ESOI's SKILL.md file.

**Out of scope [human]:** The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

**Measures of success [human]:** The estimated efficiency of intent owner value provided through ESOI's structure.

**Milestones [human]:**
- simulated-ai-intent [metric=metric-intent-owner-value-efficiency@tier-4]
  - **Sentence:** All of 7 simulated AI intent owners have measurable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines.
- humans-indicate-same [metric=metric-intent-owner-value-efficiency@tier-5]
  - **Sentence:** All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available.
- formal-research-study [metric=metric-intent-owner-value-efficiency@tier-final]
  - **Sentence:** A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

**Knowledge:**
- Whether to keep exploring alternatives or act on the best known one is a trade-off with a mathematical treatment, so the balance can be reasoned about instead of guessed. *(theory; Exploration versus exploitation in multi-armed bandits: Robbins 1952; Sutton and Barto, Reinforcement Learning, 2018)* <!-- k-optimize-intent-1 -->
- A measurement is worth running only when what it could change in the decision is worth more than it costs. *(theory; Value of information: Howard, Information Value Theory, 1966)* <!-- k-optimize-intent-2 -->
- A measure used as a target drifts from what it stood for, so a metric's representation of the intent owner must itself keep being improved. *(theory; Goodhart 1975; Campbell 1979)* <!-- k-optimize-intent-3 -->
- Screening many alternatives cheaply and spending more only on those that survive finds the best one at a fraction of the cost of measuring all of them fully. *(evidence; Successive halving and Hyperband: Jamieson and Talwalkar 2016; Li et al. 2018)* <!-- k-optimize-intent-4 -->
- Decisions hold up better against one combined criterion fixed before alternatives are compared than against several metrics weighed after the results are seen. *(evidence; Overall evaluation criterion: Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments, 2020)* <!-- k-optimize-intent-5 -->
- Those who depend on a part can trust its interface while what is inside it changes. *(theory; Information hiding: Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, 1972)* <!-- k-optimize-intent-6 -->
- A system's structure can be guided over time by automated measures of what it is meant to achieve. *(perspective; Fitness functions: Ford, Parsons and Kua, Building Evolutionary Architectures, 2017)* <!-- k-optimize-intent-7 -->
- What an intent owner values for one solution can be approximated well enough by a single weighted metric to choose between implementations. *(assumption; Chosen by the author; principle 2 and the Metric definition in the skill)* <!-- k-optimize-intent-8 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** switching_tier (The lowest tiers of solution metrics that determine switching to the best implementations.)

**Inputs:**
- intent
- intent_owner (An intent, an intent owner.)

**Outputs:** best_implementations (The current best implementations of intent solutions.)

**Effects:** owners_informed (Solution owners are informed of implementation gaps), intent_owners_informed (Intent owners are informed where their contribution would be most valuable)

**Application question [human]:** What intent do you want to make progress on, and who will own its progress?

**Problem ids:**
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids:**
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-sustaining progress)

**Metric ids:**
- [metric-intent-owner-value-efficiency](#metric-for-optimize-intent)

**Interface name:** Optimizing

**Implementations:**
- [optimization](optimization/SPECS.md#optimization) (Pragmatic Optimization)

**Selected:** [optimization](optimization/SPECS.md#optimization) (Pragmatic Optimization)

**Authoritative metric id:** [metric-intent-owner-value-efficiency](#metric-for-optimize-intent)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### operate-esoi

<!-- esoi-base: name=195fdbe2 approach=f5d0a861 purpose=7b308d9c description=0bf15a8d out_of_scope=c38d7317 measures_of_success=b897bbdc milestones=42e98a9c knowledge=80a0fe05 tags=c48320b0 parameters=53239f58 inputs=1062ae85 outputs=f9a3db1d effects=770a1482 problem_ids=c96d5a96 ideal_ids=31cf60cb metric_ids=91b1ec72 interface_name=01cac221 implementations=d92c6a81 selected=d92c6a81 authoritative_metric_id=91b1ec72 metric_ids_limitations=852a942d ideal_ids_limitations=cfc3682d milestones_sentence=a98616e2 -->

> Chosen now: [ESOI Runtime](runtime/SPECS.md#runtime) (it is the one selected).

**Name:** Operate ESOI

**Approach:** Establish stable interfaces through which end users are served the best implementation for their context automatically.

**Purpose:** Deliver every improvement to all who depend on a solution.

**Description:** Dependents call a solution through its interface, which stays the same while implementations change, and they get each improvement without doing anything. The implementation that serves a call is chosen for the caller's context from the metric's results. After a switch, the implementations that use the solution can be rerun on their own solutions' metrics up to the confirmation tier, to confirm none goes from passing to failing.

**Out of scope:** Deciding which implementation is best.

**Measures of success:** The share of a solution's dependents that get an improvement to it without changing anything themselves.

**Milestones:**
- every-known-dependent [metric=metric-contribution-reach@tier-2]
  - **Sentence:** Tier 2 of Contribution reach on every dependent the library knows of.

**Knowledge:**
- What depends on an abstraction, and not on a particular implementation, is unaffected when the implementation changes. *(theory; Martin, The Dependency Inversion Principle, 1996)* <!-- k-operate-esoi-1 -->
- One implementation can replace another only when it honors everything dependents rely on in the interface, so substitution is defined by behavior and not by name. *(theory; Liskov and Wing, A Behavioral Notion of Subtyping, 1994)* <!-- k-operate-esoi-2 -->
- With enough dependents, every observable behavior of an implementation is relied on by someone, so a failure after a change must be made evident at once and never assumed absent. *(perspective; Hyrum's Law: Winters, Manshreck and Wright, Software Engineering at Google, 2020)* <!-- k-operate-esoi-3 -->
- Most people keep what they are given by default, so an improvement reaches all who depend on a solution only when it arrives as the default. *(evidence; Johnson and Goldstein, Do Defaults Save Lives?, 2003)* <!-- k-operate-esoi-4 -->
- Left to each person's own adoption, an improvement spreads slowly and unevenly among those who could benefit. *(evidence; Rogers, Diffusion of Innovations, 1962)* <!-- k-operate-esoi-5 -->
- Changes that are small, frequent and reversible reach those who depend on them with less risk than large, rare ones. *(evidence; Humble and Farley, Continuous Delivery, 2010)* <!-- k-operate-esoi-6 -->
- A web of solutions that depend on each other through interfaces refines itself over time as each part improves. *(assumption; Chosen by the author; principle 2 in the skill)* <!-- k-operate-esoi-7 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:**
- switching_tier (the first tier whose results the caller accepts for switching; tier 4 by default)
- confirmation_tier (tier required to run on the implementation that applies it after a switch, to ensure it doesn't go from passing to failing; optional, tier 3 by default)

**Inputs:**
- solution_name
- call_inputs
- call_parameters (what the caller gives the solution)
- context (the caller's context)

**Outputs:** outputs (from the implementation selected as best for that context)

**Effects:** implementation_effects (The effects of that implementation)

**Problem ids:**
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Unseen dependencies)

**Ideal ids:**
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Scaled value)
  - **Limitations:** How much each dependent gains is outside the measurement, which counts whom an improvement reaches.

**Metric ids:**
- [metric-contribution-reach](#metric-for-operate-esoi)
  - **Limitations:** Whether each context is served what is best for it is seen only where the systems evaluated have contexts whose best implementations differ.

**Interface name:** RuntimeServing

**Implementations:**
- [runtime](runtime/SPECS.md#runtime) (ESOI Runtime)

**Selected:** [runtime](runtime/SPECS.md#runtime) (ESOI Runtime)

**Authoritative metric id:** [metric-contribution-reach](#metric-for-operate-esoi)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Usage notes, Application question, Parent problem ids, Parent ideal ids, Governs metric ids.

### apply-framework

<!-- esoi-base: name=3ce9e407 approach=db563e9e purpose=054b52b5 description=992b1a47 out_of_scope=ac6f6f53 measures_of_success=04b134e4 milestones=0b66a345 knowledge=5881d246 tags=7f0bd032 parameters=36ec7d7e inputs=d2fd3dc2 outputs=0ec22664 problem_ids=9631c403 ideal_ids=1d98189b metric_ids=954550da interface_name=77bca628 implementations=1a4e1548 selected=d3ef7de5 authoritative_metric_id=954550da metric_ids_limitations=6539bfd6 ideal_ids_limitations=ee6231cd milestones_sentence=fbfdbb3c -->

> Chosen now: [ESOI User Interface](ui/SPECS.md#ui) (it is the one selected).

**Name:** Apply the framework

**Approach:** Walk an intent owner through the most efficient path to sufficient specification such that every next effort leverages the past.

**Purpose:** Increase the value of the design framework.

**Description:** The framework only has value where it's applied, and intent owners start from different places: a whole life to design, a new intention, or a project already under way. The path starts where they are, asks only for what's sufficient for the next step, and keeps what each step established for the next one to build on. The path is made of the framework's own solutions, so it improves as their metrics improve them.

**Out of scope:** Specifying more than the owner's next step needs.

**Measures of success:** The time and attention an intent owner spends from first stating an intent until it's sufficiently specified and a later effort builds on it, compared to the best alternative path.

**Milestones:**
- thirty-simulated-owners [metric=metric-adoption-effort@tier-4]
  - **Sentence:** Tier 4 of Application effort on 30 simulated intent owners.

**Knowledge:**
- A complex system that works is found to have evolved from a simple system that worked, so application begins with the simplest form that serves the intent. *(perspective; Gall's Law: Gall, Systemantics, 1975)* <!-- k-apply-framework-1 -->
- An innovation is adopted sooner when it can be tried in part, is simple to grasp and shows its advantage early. *(evidence; Rogers, Diffusion of Innovations, 1962)* <!-- k-apply-framework-2 -->
- A handful of people trying a thing reveals most of the obstacles everyone will meet, so evidence from a few people is worth gathering before a formal study. *(evidence; Nielsen and Landauer, A Mathematical Model of the Finding of Usability Problems, 1993)* <!-- k-apply-framework-3 -->
- Applying practical, evolvable structure first improves the likelihood of an intent being optimally fulfilled in the optimal timeframe. *(assumption; Chosen by the author; principle 1 in the skill)* <!-- k-apply-framework-4 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** starting_point (where the owner enters: whole life, new intention, or project under way; whole life by default)

**Inputs:**
- owner (the intent owner)
- current_focus (what they want now or the area of their life they want to improve)

**Outputs:**
- next_step
- intent (the intent the step starts or continues, framed as structure that prioritizes the long-term)

**Problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)
  - **Limitations:** Whether what was learned under one intent is applied under another, and how far the ideals that rest on the foundation are then reached, are outside the measurement, which observes one establishment at a time.
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)
  - **Limitations:** It follows one later change, so starting over that a second or later change would require is not measured.

**Interface name:** ApplyingEsoi

**Implementations:**
- [ui](ui/SPECS.md#ui) (ESOI User Interface)
- [documents-only](#apply-frameworkdocuments-only) (Documentation Applied by Hand)

**Selected:** [ui](ui/SPECS.md#ui) (ESOI User Interface)

**Authoritative metric id:** [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Effects, Usage notes, Application question, Parent problem ids, Parent ideal ids, Governs metric ids.

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 approach=40800dcd purpose=10b23abc description=55b8dfcc out_of_scope=24f6e30e measures_of_success=39733653 milestones=ead9b0bd knowledge=e6b23920 parameters=38f71004 inputs=3e34f899 outputs=641c35cd effects=436e9d2b problem_ids=acb0441c ideal_ids=26a989c7 metric_ids=b1f8e4ae implementations=b4a4c2f9 selected=b4a4c2f9 authoritative_metric_id=b1f8e4ae milestones_sentence=695a5fa1 -->

> Chosen now: [esoi next](#understand-next-focusesoi-next) (it is the one selected).

**Name:** Understand next focus

**Approach:** Take the recipient and the intent, find the next milestone of the intent's solutions and the first measurement toward it that this recipient can make, and return it as a solution interface to apply; choose by ESOI's ideals and metric, not by guess.

**Purpose:** Direct present attention where it's most useful.

**Description:** Whoever needs to know what to do next, a person or an AI, should get it by asking for the next step, and the answer is always a solution interface or a measurement to make, never an open list of options. Whose intent is served and who acts on it are different, so a request names the recipient whose attention is directed and, separately, the intent the focus advances, and the same interface answers what the owner should focus on and what an actor should focus on to advance the owner's intent. A person with no intent yet asks through the entry question of start-where-owner-is. `esoi next` is its command line.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

**Measures of success:** The share of requests for a next focus in which the recipient judges the focus returned to be the best use of their attention for the intent named, for humans and for AIs.

**Milestones:**
- thirty-asks [metric=metric-understand-next-focus@tier-4]
  - **Sentence:** Tier 4 of Next focus on 30 requests, for humans and for AIs.

**Knowledge:**
- The focus a person or AI has now may itself be suboptimal, so it is optional context for deciding the next focus and never the starting point or the answer. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-1 -->
- Whose intent is served and who acts on it are different questions, so a request for a next focus names both and does not fold them into one. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-2 -->
- What is next to focus on differs for an AI and a human: the same intent has next foci that suit what each can do, so the answer depends on who is to act. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-3 -->
- The same solution can answer both 'what should the owner focus on' and 'what should the actor focus on to advance the owner's intent', so one interface serves both and they are not two solutions. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-4 -->
- Compared against the ideals of Understand next focus (Rooted intention: every focus traces to an intent; Lasting progress: the answer holds when someone else acts) and its metric (the recipient judges the focus best for them): intent owner alone fails when an AI or another person acts; person alone leaves open whether it means the owner or the actor; actor alone loses whose intent the focus advances, so it is not rooted; a recipient with the intent as a separate input answers both questions with one interface. The recipient is written type or type:name; it is separate from the perspective parameter of measure-by-perspective, which says from which perspective a measure is applied. Chosen: recipient plus intent as separate inputs. *(best guess; the AI that wrote it, comparing the four candidate inputs against the ideals and the metric of this solution; for the author to confirm. The author's notes of 2026-12-18 name the input focuser (an intent owner, an actor of a solution, or both))* <!-- k-understand-next-focus-5 -->
- The intent owner serves as a perspective, which the specifications represent: what the owner wants is held in the intent's specifications and the focus is judged against them. A metric can be applied from that perspective. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-6 -->
- The actor serves as someone responsible for improving results on a metric, so the actor's focus is on measurable results; an actor is one perspective a metric can be applied from. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-7 -->
- Both the owner's perspective and the actor's involve creativity, but they are a different type of focus: the owner's is on what is wanted, the actor's on what moves a measure. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-8 -->

**Parameters:** scope (the areas of attention or projects considered; the whole person by default)

**Inputs:**
- recipient (whose attention is directed and who acts, written type or type:name, for example ai, human or a named person; an intent owner by default)
- intent (whose intent the focus advances, separate from the recipient; optional, the recipient's own intents by default)
- current_focus (optional context only: what the recipient focuses on now, which may itself be suboptimal)

**Outputs:** next_focus (the solution interface to apply, or the measurement to make, that is best for the recipient and the intent)

**Effects:** None: it reads the specifications and returns a focus; the recipient does the act.

**Problem ids:**
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-understand-next-focus](#metric-for-understand-next-focus)

**Implementations:**
- [esoi-next](#understand-next-focusesoi-next) (esoi next)

**Selected:** [esoi-next](#understand-next-focusesoi-next) (esoi next)

**Authoritative metric id:** [metric-understand-next-focus](#metric-for-understand-next-focus)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Usage notes, Application question, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

### interpret-a-request

<!-- esoi-base: name=d58d4e15 approach=1cf52018 purpose=903ffc29 description=1c7a2fac out_of_scope=5b0b2131 measures_of_success=71e486ba milestones=ddd9ee1c parameters=45c21090 inputs=9ef1b1e9 outputs=be1adee7 effects=7536ee86 application_question=e5dc2159 problem_ids=38c8dced ideal_ids=82e33341 metric_ids=ac9f14e8 implementations=d8a59809 authoritative_metric_id=ac9f14e8 milestones_sentence=39999155 -->

> Chosen now: [One question with the candidates as commands](#interpret-a-requestquestion-with-commands) (it is the one selected).

**Name:** Interpret a request

**Approach:** Give the text and the candidates to the caller's classifier, accept only an answer that names a candidate, and otherwise ask one question whose choices are exact commands.

**Purpose:** Take a request in the person's own words to the act or solution it means, without ESOI reading the words.

**Description:** A person says what they want in their own words, and the same request worded another way should reach the same place. ESOI does not read the words: it hands the text, with the candidates (the acts open for the person, and the intents and solutions of the project as ids, names and purposes), to a classifier the caller supplies and records which arm answered. With no classifier, or when the classifier is a paid one that was not approved, or its answer names nothing offered, it asks one question with every candidate as an exact command, which reads nothing of the words.

**Out of scope:** Understanding the words (the classifier's), and doing what the request asks (the chosen act's).

**Measures of success:** The share of requests that reach the act the person meant, and the share of reworded requests that reach the same one as the first wording.

**Milestones:**
- model-free-question
  - **Sentence:** A request worded two ways gets the same question, with every candidate as an exact command.
- classifier-arm
  - **Sentence:** A caller's classifier chooses among the candidates and its arm is recorded.

**Parameters:**
- classifier (module:function named by ESOI_CLASSIFIER; none by default)
- paid_ok (a classifier declared PAID = True is refused without it)

**Inputs:**
- person (an opaque key supplied by the caller)
- text (the person's words)
- candidates (the open acts, and the intents and solutions, as ids, names, purposes and commands)

**Outputs:**
- chosen (a candidate and its command) or question (the candidates as exact commands)
- arm (which arm answered)

**Effects:** Writes one line to the person's interaction record: when, the arm, what it chose and a digest of the text (not the text).

**Application question:** Which of these do you mean?

**Problem ids:**
- [prob-progress-waits-on-people](#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-interpret-a-request](#metric-for-interpret-a-request)

**Implementations:**
- [question-with-commands](#interpret-a-requestquestion-with-commands) (One question with the candidates as commands)

**Authoritative metric id:** [metric-interpret-a-request](#metric-for-interpret-a-request)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### review-the-impact-of-a-change

<!-- esoi-base: name=ce4777be approach=b0b85cae purpose=41da53d4 description=0bd9a281 out_of_scope=03d58f44 measures_of_success=ea1095e0 milestones=3fc90efc parameters=0c5467d2 inputs=5baff6d2 outputs=044e70a3 effects=ae2da795 application_question=250c6917 problem_ids=278041e9 ideal_ids=357834a0 metric_ids=580f354e implementations=3be59171 authoritative_metric_id=580f354e milestones_sentence=271dec79 -->

> Chosen now: [Link walk with recorded reviews](#review-the-impact-of-a-changelink-walk) (it is the one selected).

**Name:** Review the impact of a change

**Approach:** Walk the links from the changed specification to what depends on it, nearest first, record a review on each dependent solution and intent with why, and close each with what was decided.

**Purpose:** Make sure what depends on a specification is looked at when it changes.

**Description:** A change to an ideal, a problem, a solution or a metric can leave what depends on it no longer fitting, and nobody sees which dependents. The dependency walk lists them by distance with the command that reviews each, records a review on each with why it changed, so `esoi next` returns it, and closes it with what the owner decided. Nothing is rewritten for the owner.

**Out of scope:** Deciding what to change in a dependent, and the change itself.

**Measures of success:** The share of changes after which every dependent was reviewed, and the share of reviews closed with a recorded decision.

**Milestones:**
- walk-and-record
  - **Sentence:** Walk and record.
- reviews-closed
  - **Sentence:** Reviews closed.

**Parameters:**
- change (the specification that changed)
- why (why it changed)

**Inputs:**
- change
- why

**Outputs:**
- dependents (nearest first, each with its review command)
- review (a record on each dependent until closed)

**Effects:** Writes a REVIEW item as knowledge on each dependent solution and intent, and a REVIEWED item when it is closed.

**Application question:** Which specification changed, and why?

**Problem ids:**
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Unseen dependencies)

**Ideal ids:**
- [ideal-lasting-progress](#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-review-the-impact-of-a-change](#metric-for-review-the-impact-of-a-change)

**Implementations:**
- [link-walk](#review-the-impact-of-a-changelink-walk) (Link walk with recorded reviews)

**Authoritative metric id:** [metric-review-the-impact-of-a-change](#metric-for-review-the-impact-of-a-change)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### import-existing-material

<!-- esoi-base: name=731ae7fd approach=1b83b26d purpose=31bb4503 description=c7bebd25 out_of_scope=35efb41f measures_of_success=f4e9df29 milestones=34e2e9ad parameters=937cbfe0 inputs=d5e82ac2 outputs=583c4550 effects=588f34b6 application_question=f5859ac5 problem_ids=db1e4c34 ideal_ids=82e33341 metric_ids=81dcf83a implementations=6312ebba authoritative_metric_id=81dcf83a milestones_sentence=abab0063 -->

> Chosen now: [Paragraphs as knowledge](#import-existing-materialparagraphs-as-knowledge) (it is the one selected).

**Name:** Import existing material

**Approach:** Split the document at blank lines, keep each paragraph as knowledge on the intent with its source, and write no specification.

**Purpose:** Bring what already exists into an intent as material to specify from, without writing specifications for the owner.

**Description:** An owner often has a document that already says what they want. Importing keeps its paragraphs as knowledge attached to the intent, each with the file, a digest and the paragraph number, so the Specify loop can read them when it proposes the first one-liners; it reads nothing for meaning, writes no specification and never overwrites held text.

**Out of scope:** Proposing problems, ideals or solutions from the material (a model or the owner), and importing code (retrofit).

**Measures of success:** The share of imported paragraphs that the owner keeps as useful material, and nothing overwritten.

**Milestones:**
- paragraphs-with-source
  - **Sentence:** Paragraphs with source.
- material-used
  - **Sentence:** Material used.

**Parameters:**
- intent
- source (a document)

**Inputs:**
- intent
- source

**Outputs:** material (knowledge with its source on the intent)

**Effects:** Writes knowledge items on the intent; nothing else.

**Application question:** Which document, for which intent?

**Problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-import-existing-material](#metric-for-import-existing-material)

**Implementations:**
- [paragraphs-as-knowledge](#import-existing-materialparagraphs-as-knowledge) (Paragraphs as knowledge)

**Authoritative metric id:** [metric-import-existing-material](#metric-for-import-existing-material)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### retrofit-an-existing-project

<!-- esoi-base: name=bc2cd0d6 approach=aa458c68 purpose=0a7b3424 description=53777011 out_of_scope=de0ae63c measures_of_success=1a7c30ee milestones=a2ca2ac8 parameters=255f88cc inputs=4b934cad outputs=aa6d43ce effects=6cba7665 application_question=3cd1c839 problem_ids=db1e4c34 ideal_ids=82e33341 metric_ids=9e264fb7 implementations=e6322d89 authoritative_metric_id=9e264fb7 milestones_sentence=29de742d -->

> Chosen now: [One component per folder](#retrofit-an-existing-projectone-component-per-folder) (it is the one selected).

**Name:** Retrofit an existing project

**Approach:** Write only what is missing: a clean configuration, an empty intent file and one component per top-level folder with its path and no role, and say what the owner and a model must supply.

**Purpose:** Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

**Description:** A project already built has files and folders but no intent or components. The retrofit gives every top-level folder a component row with its path and leaves the role empty, because what a folder is for is the owner's to say; it never overwrites an existing file or row, and records the source. Which solution each part serves, in depth, is for a model or the owner.

**Out of scope:** In-depth retrofit: what the code is for and which solution each part serves.

**Measures of success:** The share of folders given a component and the share of roles the owner later fills.

**Milestones:**
- components-from-folders
  - **Sentence:** Components from folders.
- roles-filled
  - **Sentence:** Roles filled.

**Parameters:**
- path
- intent (an existing intent to record the source on)

**Inputs:**
- path
- intent

**Outputs:**
- components (one per top-level folder)
- configuration (clean, no example)

**Effects:** Writes esoi.toml, esoi/intent.csv (header only) and components.csv rows where missing, and a source item as knowledge when an intent is named.

**Application question:** Which project, already built?

**Problem ids:**
- [prob-structure-reinvented](#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-retrofit-an-existing-project](#metric-for-retrofit-an-existing-project)

**Implementations:**
- [one-component-per-folder](#retrofit-an-existing-projectone-component-per-folder) (One component per folder)

**Authoritative metric id:** [metric-retrofit-an-existing-project](#metric-for-retrofit-an-existing-project)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### apply-framework:documents-only

<!-- esoi-base: name=c8c56f07 description=f69642c2 advantages=8feb8a38 disadvantages=ba12752c artifacts=68aa3635 solution_id=1c678717 uses_solution_ids=9a2b7a2e -->

**Name:** Documentation Applied by Hand

**Description:** The intent owner, or an AI on their behalf, establishes the framework by following its guidance and filling in its specification templates. Only Pragmatic understanding is used as built; the rest of the framework is kept by hand in the intent specification, which is the structure that what is built is placed under, the place where each comparison of alternatives is written down, and the statement of which implementation those who depend on a solution are to use. Specifications are kept wherever the intent already keeps its writing, and no tool is required.

**Advantages:** Because no tool is required, it applies to any intent, technical or not, and can begin at once. Because a person or an AI applies each practice with judgement, it bends to situations no tool anticipated.

**Disadvantages:** Consistency depends on the diligence of whoever applies it: nothing verifies that specifications stay connected and current as the intent changes. Selection of the best implementation and awareness of what exists are carried by attention alone, which costs more as the intent grows.

**Artifacts:**
- [implementations/python/esoi/ui/apply_esoi.py::DocumentsOnly](ui/apply_esoi.py) | reports how far an intent applied by hand has come
- [docs/how-to/](../../../docs/how-to) | the steps a person or an AI follows, beginning with apply-by-hand
- [docs/reference/templates/](../../../docs/reference/templates) | the specification templates to fill in

**Solution id:** [apply-framework](#apply-framework) (Apply the framework)

**Uses solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### ensure-structure:blind_agent_walk

<!-- esoi-base: name=9cf706f3 description=d493db04 advantages=e82e2877 disadvantages=3619eb97 artifacts=adf8f717 solution_id=664cb3d9 -->

**Name:** Blind agent walk of the scenarios

**Description:** An agent that has only the repository walks each scenario people can carry out through the Apply ESOI flow with the real next command and specifications, and says for each whether every step has a named handler, nothing is ambiguous and nothing contradicts.

**Advantages:** It finds a gap by walking it, not by a person who already knows where to look, and each failure names the step, the document section, the missing handler and a fix.

**Disadvantages:** It sees only the scenarios defined, and one agent's reading of an ambiguity may differ from another's.

**Artifacts:**
- [implementations/python/evaluation/components/structure_completeness/impls/blind_agent_walk.py](../evaluation/components/structure_completeness/impls/blind_agent_walk.py)

**Solution id:** [ensure-structure](#ensure-structure) (Ensure structure)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### understand-next-focus:esoi-next

<!-- esoi-base: name=02624ba2 description=4021bed4 advantages=50d660f1 disadvantages=ddb1a0b3 artifacts=24d76d9f solution_id=5bb54ed3 -->

**Name:** esoi next

**Description:** The command line `esoi next [solution | intent | milestone id]` is the interface: it finds the subject, its first milestone not met, and the first measurement toward it, and prints it, with --json for an AI. No code changes for this specification.

**Advantages:** It exists and is already used as the next step by people and AIs, and every act it returns names its solution, its parameters, the parts still to do and who is to do them.

**Disadvantages:** It takes a solution, an intent or a milestone and not yet a recipient and an intent as separate inputs, and it prints a milestone and a measurement, not the solution's application form.

**Artifacts:**
- [implementations/python/esoi/optimization/keep_metric_record/next_milestone.py](optimization/keep_metric_record/next_milestone.py)

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### interpret-a-request:question-with-commands

<!-- esoi-base: name=709bd679 description=542bd095 advantages=db0696b0 disadvantages=910c42c2 artifacts=ec9fb740 solution_id=73f7580f -->

**Name:** One question with the candidates as commands

**Description:** `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands.

**Advantages:** Nothing in ESOI reads the words, so a wrong guess from a word list cannot happen, and a classifier can be swapped without changing ESOI.

**Disadvantages:** Without a classifier the person picks from the whole list, which is long in a large project; the classifier arm needs a model the caller pays for.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/interpret_a_request/interpret.py](structure/intent_registry/interpret_a_request/interpret.py)

**Solution id:** [interpret-a-request](#interpret-a-request) (Interpret a request)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### review-the-impact-of-a-change:link-walk

<!-- esoi-base: name=09213d83 description=9ea71c85 advantages=9fe509dd disadvantages=a718936d artifacts=680ab517 solution_id=cc2c9d21 -->

**Name:** Link walk with recorded reviews

**Description:** `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act.

**Advantages:** It needs no new store (the reviews are knowledge on the dependent) and works on any specification.

**Disadvantages:** It follows declared links only, so a dependency nobody wrote down is not found, and it does not look at recorded results made stale.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/review_the_impact_of_a_change/trace.py](structure/intent_registry/review_the_impact_of_a_change/trace.py)

**Solution id:** [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### import-existing-material:paragraphs-as-knowledge

<!-- esoi-base: name=db11e1a3 description=d187749b advantages=1e17554f disadvantages=6f0ca848 artifacts=9d07c482 solution_id=f7f41436 -->

**Name:** Paragraphs as knowledge

**Description:** `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the paragraphs and the digest; `esoi next INTENT` then shows the material.

**Advantages:** It needs no reading of the words and keeps the owner's own text with its source.

**Disadvantages:** Paragraphs are the document's, not ESOI's understanding: what they mean is for a model or the owner.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py](structure/intent_registry/import_existing_material/import_material.py)

**Solution id:** [import-existing-material](#import-existing-material) (Import existing material)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### retrofit-an-existing-project:one-component-per-folder

<!-- esoi-base: name=e43f582b description=36cf67cc advantages=30406bf3 disadvantages=ba2bddad artifacts=9d07c482 solution_id=94955012 -->

**Name:** One component per folder

**Description:** `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles.

**Advantages:** It makes `esoi check` quiet about ownership at once and invents nothing.

**Disadvantages:** The roles are empty until the owner writes them, which `esoi check` reports (S2), and the grouping is by top-level folder only.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py](structure/intent_registry/import_existing_material/import_material.py)

**Solution id:** [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Apply the framework

<!-- esoi-base: purpose=4e65096f cascading_conditionals=23f25ecd expiration=32788479 solution_ids=2b482729 measuring_solution_ids=8e9649c6 cascading_conditionals_instruction=d9cc0fc6 cascading_conditionals_rating=b2a231ec cascading_conditionals_pass=e818a402 cascading_conditionals_when=08262f7f -->

**Metric id:** metric-adoption-effort · **Measures:** [apply-framework](#apply-framework)

> **Formula:** The time and attention an intent owner spends from first stating an intent until ESOI is its root structure and one later change of the intent is carried through, divided by what the same owner spe...

**Formula:**

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The time and attention an intent owner spends from first stating an intent until ESOI is its root structure and one later change of the intent is carried through, divided by what the same owner spends to bring the same intent to the same state and through the same change with the best available baseline framework, averaged over all intent owners evaluated (below 1 is better). ESOI is the root structure of an intent when four statements hold: The intent is specified so that others can begin to carry it out. Everything built toward it falls under one of its solutions. Each solution has an authoritative metric and a selected implementation. Those who depend on a solution use that selection.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner establish ESOI as the root structure of their intent with little of their own time and attention, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that the implementation's guidance covers every field of every specification template and each of the four statements, so that an intent established by following it can be complete.
  - **Pass:** Every field and every statement is covered.
  - **When:** After the idea tier passes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI intent owner takes one intent from its first statement until ESOI is its root structure and then carries one change of the intent through, once with the implementation and once to the same state with the best available baseline framework, and the time and attention of each is recorded.
  - **Rating:** Time and attention are the intent owner's own, observed where possible and otherwise estimated by the owner, and include anything established that the later change required starting over. Each statement holds for an intent when the form tier of the metric that measures it passes there: Intent fidelity for the first, Evolvability for the second, Intent owner value efficiency for the third and Contribution reach for the fourth. One rater judges the four statements for the baseline by the same questions.
  - **Pass:** The value is below 1.
  - **When:** After the form tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated AI intent owners do the same, stopping at the first failure.
  - **Rating:** Time and attention are the intent owner's own, observed where possible and otherwise estimated by the owner, and include anything established that the later change required starting over. Each statement holds for an intent when the form tier of the metric that measures it passes there: Intent fidelity for the first, Evolvability for the second, Intent owner value efficiency for the third and Contribution reach for the fourth. One rater judges the four statements for the baseline by the same questions.
  - **Pass:** All thirty are below 1.
  - **When:** After one owner passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-people [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction:** Seven people each take an intent of their own until ESOI is its root structure through the implementation, and their time and attention is recorded. Where a person does not also attempt a baseline, the divisor is their estimate of what the best alternative they know would have taken to reach the same state, and the result is marked as estimated. Any obstacle one of them met is addressed and re-evaluated with the same person where available.
  - **Rating:** Time and attention are the intent owner's own, observed where possible and otherwise estimated by the owner, and include anything established that the later change required starting over. Each statement holds for an intent when the form tier of the metric that measures it passes there: Intent fidelity for the first, Evolvability for the second, Intent owner value efficiency for the third and Contribution reach for the fourth. One rater judges the four statements for the baseline by the same questions.
  - **Pass:** All seven are below 1.
  - **When:** After thirty owners pass, when people with intents of their own are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** A formal research study of thirty or more participants, each attempting both, measures the same quantity against top alternative frameworks.
  - **Rating:** Time and attention are the intent owner's own, observed where possible and otherwise estimated by the owner, and include anything established that the later change required starting over. Each statement holds for an intent when the form tier of the metric that measures it passes there: Intent fidelity for the first, Evolvability for the second, Intent owner value efficiency for the third and Contribution reach for the fourth. One rater judges the four statements for the baseline by the same questions.
  - **When:** After seven people pass, when a study is worth its cost.

**Expiration:** Results expire when what an intent owner does to establish ESOI changes; a tier's result otherwise stands.

**Solution ids:**
- [apply-framework](#apply-framework) (Apply the framework)
- [the-standard](standards/the_standard/SPECS.md#the-standard) (Convey framework guidance)

**Measuring solution ids:**
- [measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.

### Metric for Communicate intent (intent-fidelity)

<!-- esoi-base: purpose=90cde0eb cascading_conditionals=73be1e1d expiration=066e22ec solution_ids=9a2b7a2e measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=74c5ca5c cascading_conditionals_rating=9574cbf5 cascading_conditionals_pass=637c230b cascading_conditionals_when=27b37b3a -->

**Metric id:** metric-intent-fidelity · **Measures:** [communicate-intent](#communicate-intent)

> **Formula:** The average rate at which delegates' decisions match the intent owner's, divided by the normalized attention the owner and delegates spent to reach understanding, over all intents evaluated.

**Formula:**

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Purpose:** The average rate at which delegates' decisions match the intent owner's, divided by the normalized attention the owner and delegates spent to reach understanding, over all intents evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let delegates act as the intent owner would from the specification alone, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every specification answers each required field of its template and that every connection between specifications resolves.
  - **Pass:** Every specification is complete and connected.
  - **When:** After the idea tier passes.
- one-delegate [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One AI delegate, given only the intent specification of one simulated AI intent owner, makes the decisions of a representative task, and the owner rates each decision; the same is done from the best available baseline documentation of that intent. The task includes at least one decision that turns on whether an existing solution is reused, adapted or left alone.
  - **Rating:** The intent owner rates each decision as how they would have decided (1), partly so (0.5) or not so (0); a delegate's rate is the average over its decisions. Attention is the time the owner spent specifying and answering questions plus the time the delegate spent reading, normalized against the same for the baseline documentation of that intent.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-delegates [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse pairs of simulated AI intent owner and AI delegate do the same, stopping at the first failure.
  - **Pass:** All thirty are above their baseline.
  - **When:** After one delegate passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-owners [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction:** Seven people rate, in the same way, the decisions of delegates given only the ESOI specification of an intent of their own, and of delegates given the documentation that person had of it before (AI delegates, and human delegates where available); each mismatch improves the specification that allowed it and is re-evaluated with the same person where available.
  - **Pass:** All seven are above their baseline.
  - **When:** After thirty delegates pass, when people with intents of their own are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** A formal research study of thirty or more intent owners compares ESOI specifications with top alternative forms of specification.
  - **When:** After seven owners pass, when a study is worth its cost.

**Expiration:** Results expire when the specification templates or the guidance for writing specifications change; a tier's result otherwise stands.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)

**Measuring solution ids:**
- [measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parent metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Run policy ids.

### Metric for Ensure structure (evolvability)

<!-- esoi-base: purpose=1b3b1bc6 cascading_conditionals=4de74584 expiration=746bfcf6 solution_ids=664cb3d9 measuring_solution_ids=276845af parent_metric_ids=954550da cascading_conditionals_instruction=b62a4373 cascading_conditionals_rating=b30b1fe9 cascading_conditionals_pass=8e92e21c cascading_conditionals_when=1573f1c7 -->

**Metric id:** metric-evolvability · **Measures:** [ensure-structure](#ensure-structure)

> **Formula:** The average share of prior benefit retained through a change of intent, divided by the normalized human input the change required, over all changes evaluated.

**Formula:**

> **Measured by:**
>
> - **Measure evolvability** ([measure-evolvability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability)): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Purpose:** The average share of prior benefit retained through a change of intent, divided by the normalized human input the change required, over all changes evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a structure retain the benefits of its past through a change of intent, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that everything implemented falls under a solution and that every solution connects to a problem, an ideal and a metric.
  - **Pass:** Everything is placed and connected.
  - **When:** After the idea tier passes.
- one-change [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated change of intent is carried through one structure built with the implementation, and through the best available baseline structure for the same intent. After the change, a delegate given only the structure names its next highest priority improvement, and the intent owner says whether it is theirs.
  - **Rating:** Benefit retained: Of everything the structure fulfilled before the change that the changed intent still wants, the share it still fulfills after the change, as the intent owner estimates it. Human input is the time and attention people spent to carry the change through, normalized against the same for the baseline structure.
  - **Pass:** The value is above the baseline's, and the delegate names the owner's next priority.
  - **When:** After the form tier passes.
- thirty-changes [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated changes across seven or more diverse intents are carried through in the same way, stopping at the first failure.
  - **Pass:** All thirty are above their baseline, and the owner's next priority is named in each.
  - **When:** After one change passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-owners [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction:** Seven people carry real changes to intents of their own through structures built with the implementation, and the same quantity is recorded against what each estimates the change would have retained and required in the structure they had before; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Pass:** All seven are above what they had before.
  - **When:** After thirty changes pass, when people whose intents are changing are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** A formal research study follows thirty or more intents through real changes and compares ESOI with top alternative frameworks.
  - **When:** After seven owners pass, when a study is worth its cost.

**Expiration:** Results expire when the specification templates or the ways specifications connect change; a tier's result otherwise stands.

**Solution ids:**
- [ensure-structure](#ensure-structure) (Ensure structure)

**Measuring solution ids:**
- [measure-evolvability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability) (Measure evolvability)

**Parent metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Run policy ids.

### Metric for Optimize intent

<!-- esoi-base: purpose=fc993df2 cascading_conditionals=23f25ecd expiration=702e376a solution_ids=990c65f7 measuring_solution_ids=49ce2692 parent_metric_ids=954550da cascading_conditionals_instruction=d6de6e82 cascading_conditionals_rating=0e6b8af6 cascading_conditionals_pass=a9549e45 cascading_conditionals_when=be32b227 -->

**Metric id:** metric-intent-owner-value-efficiency · **Measures:** [optimize-intent](#optimize-intent)

> **Formula:** The average normalized increase in intent fulfilment divided by the normalized resources spent by the intent owner, over all intent owners evaluated (each intent owner represented as average of mul...

**Formula:**

> **Measured by:**
>
> - **Intent owner value efficiency** ([measure-intent-owner-value-efficiency](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency)): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Purpose [human]:** The average normalized increase in intent fulfilment divided by the normalized resources spent by the intent owner, over all intent owners evaluated (each intent owner represented as average of multiple intents where applicable).

**Cascading conditionals [human]:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner's contributions fulfill as much of their intent as possible for the resources they spend, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that each solution has one authoritative metric and that its best-scoring implementation is the one selected.
  - **Pass:** All pass.
  - **When:** After the idea tier passes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI intent owner pursues one intent with ESOI's structure and with the best available baseline.
  - **Rating:** Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated AI intent owners do the same, stopping at the first failure, so the first seven passing is reached on the way.
  - **Rating:** Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass:** All improve.
  - **When:** After one owner passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-people [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction:** Seven people use ESOI's structure and indicate whether the efficiency and value of their contributions improved; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Rating:** Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass:** All seven indicate improvement.
  - **When:** After thirty owners pass.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** A formal research study of thirty or more participants compares ESOI with top alternative frameworks.
  - **Rating:** Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **When:** After seven people pass.

**Expiration [human]:** Results expire when the structure's standard changes how an intent owner contributes or how solutions are optimized; a tier's result otherwise stands.

**Solution ids:**
- [optimize-intent](#optimize-intent) (Optimize intent)

**Measuring solution ids:**
- [measure-intent-owner-value-efficiency](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency) (Intent owner value efficiency)

**Parent metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Run policy ids.

### Metric for Operate ESOI

<!-- esoi-base: purpose=f2c829f2 cascading_conditionals=7f729d0b expiration=4fc6fcec solution_ids=0bff53ea measuring_solution_ids=63f816a1 parent_metric_ids=954550da cascading_conditionals_instruction=1bc9de6c cascading_conditionals_rating=31dc5a7c cascading_conditionals_pass=5f0b8147 cascading_conditionals_when=72922c40 -->

**Metric id:** metric-contribution-reach · **Measures:** [operate-esoi](#operate-esoi)

> **Formula:** The share of a solution's known dependents that benefit from an improvement to it without changing themselves, minus the share that fail because of it, averaged over all improvements evaluated.

**Formula:**

> **Measured by:**
>
> - **Measure contribution reach** ([measure-contribution-reach](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-contribution-reach)): Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Purpose:** The share of a solution's known dependents that benefit from an improvement to it without changing themselves, minus the share that fail because of it, averaged over all improvements evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an improvement benefit all who depend on a solution without them changing, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every dependent reaches each solution through its interface, and that a selection naming an implementation that does not exist is refused at once.
  - **Pass:** Every dependent connects through an interface, and such a selection is refused.
  - **When:** After the idea tier passes.
- one-improvement [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One improvement to one solution is put into use in a simulated system whose dependents are connected as the rated implementation connects them, and again in the same system connected in the best available baseline way; each dependent is observed.
  - **Rating:** A dependent benefits when its own metric rises with the improvement in use and it changed nothing; where results differ by context, it benefits only if it is served the implementation with the best result for its own context. It fails when it stops working or its own metric falls. A dependent whose metric holds neither benefits nor fails.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-improvements [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse improvements across seven or more diverse simulated systems are observed in the same way, stopping at the first failure.
  - **Pass:** All thirty are above their baseline.
  - **When:** After one improvement passes; extended beyond thirty where that is worth its cost before real systems are observed.
- seven-systems [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction:** In seven systems that people operate for real purposes, improvements are observed as they reach dependents, and compared with how earlier improvements reached the same dependents before the implementation was in use; any failure a change caused among dependents is addressed and re-evaluated in the same system.
  - **Pass:** All seven are above what they had before, and no failure remains unaddressed.
  - **When:** After thirty improvements pass, when systems in real operation are available.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** A formal research study of thirty or more systems in operation compares ESOI with top alternative frameworks.
  - **When:** After seven systems pass, when a study is worth its cost.

**Expiration:** Results expire when the way dependents connect to solutions changes; a tier's result otherwise stands.

**Solution ids:**
- [operate-esoi](#operate-esoi) (Operate ESOI)

**Measuring solution ids:**
- [measure-contribution-reach](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-contribution-reach) (Measure contribution reach)

**Parent metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Run policy ids.

### Metric for Communicate intent (solution-coherence)

<!-- esoi-base: purpose=a2354019 cascading_conditionals=33780c5d expiration=aba6bcd9 solution_ids=9a2b7a2e measuring_solution_ids=f9af250c parameters=ac44f4e6 command=3c4131ac parent_metric_ids=14f44a54 cascading_conditionals_instruction=6bd50301 cascading_conditionals_pass=db0094c2 cascading_conditionals_when=6c7a24d3 -->

**Metric id:** metric-solution-coherence · **Measures:** [communicate-intent](#communicate-intent)

> **Formula:** The share of intents whose solution coherence and solution diagram state every connection their solutions declare, and no connection they do not.

**Formula:**

> **Measured by:**
>
> - **Check promises with scripts** ([scripted-check](optimization/measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Purpose:** The share of intents whose solution coherence and solution diagram state every connection their solutions declare, and no connection they do not.

**Cascading conditionals:**
- stated [sample=full | real=no | gate=all-pass | tier=final]
  - **Instruction:** A check with no cost, for every intent: its solution coherence names each of its solutions and states every declared use, with no use that is not declared; its solution diagram draws the same connections with what is transferred on each; and each use is found in what is built.
  - **Pass:** Every intent passes.
  - **When:** Whenever a solution, a declared use, the solution coherence or the solution diagram of an intent changes.

**Expiration:** Per intent, when its solutions, their declared uses, its solution coherence or its solution diagram change.

**Solution ids:**
- [communicate-intent](#communicate-intent) (Communicate intent)

**Measuring solution ids:**
- [scripted-check](optimization/measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)

**Parameters:**

- **Check promises with scripts** ([scripted-check](optimization/measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** Which written promises must be checked by script?
  - **Answer:** Promises: every connection the solutions of an intent declare is stated in its solution coherence and its solution diagram, and no connection they do not declare is stated. Scripts: python3 -m esoi.structure.structure_check.coherence --gate, run over every intent, where repeated runs must agree. Ensures: Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented. Limits: A connection exists for it only where a selected implementation declares that it uses another solution, so a flow that is real and undeclared is not seen. A paragraph can state every connection and still not read as one line of thought toward the vision statement; only a rating of that field on Specification quality sees that.

**Command:** python3 -m esoi.structure.structure_check.coherence --gate

**Parent metric ids:**
- [metric-intent-fidelity](#metric-for-communicate-intent-intent-fidelity)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Run policy ids.

### Metric for Design the framework

<!-- esoi-base: cascading_conditionals=750b66bd formula=20e8c6a2 expiration=c0f8b451 solution_ids=ce7fcfb0 measuring_solution_ids=41a3f478 parameters=10b5fbd2 parent_metric_ids=954550da cascading_conditionals_instruction=74be6fd7 cascading_conditionals_pass=bdac303e cascading_conditionals_when=10b6f63c -->

**Metric id:** metric-design-framework-fidelity · **Measures:** [design-framework](#design-framework)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every specification answers each required field of its template and that every connection between specifications resolves.
  - **Pass:** Every specification is complete and connected.
  - **When:** After the idea tier passes.
- one-case [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One case is decided from the specification alone, and the judge rates the decision against what the owner or the panel would settle on.
  - **Pass:** The decision matches what the owner or the panel would settle on.
  - **When:** After the form tier passes.
- thirty-cases [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty representative cases are decided and rated in the same way, stopping at the first failure.
  - **Pass:** All thirty match.
  - **When:** After one case passes.

**Expiration:** Results expire when the interpretive framework or the specification of the solution changes; a tier's result otherwise stands.

**Solution ids:**
- [design-framework](#design-framework) (Design the framework)

**Measuring solution ids:**
- [measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** Which decisions do delegates make, and what does the owner count as the same decision?
  - **Answer:** Owner: the author. Specification: the root instruction, SKILL.md. Decisions: the decisions AI makes at moments and contexts where ESOI is applied, each rated by the author against what they would have decided.

**Parent metric ids:**
- [metric-adoption-effort](#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.

### Metric for Ensure structure (structure-completeness)

<!-- esoi-base: purpose=14ec81aa limitations=b0f66d7e cascading_conditionals=0a579aed formula=4072f37d expiration=abdc263e solution_ids=664cb3d9 measuring_solution_ids=5f3fcc5f command=a804ec30 parent_metric_ids=3845908f cascading_conditionals_instruction=a3055350 cascading_conditionals_rating=7e4aed06 cascading_conditionals_pass=884bcdc0 cascading_conditionals_when=df64547b -->

**Metric id:** metric-structure-completeness · **Measures:** [ensure-structure](#ensure-structure)

**Formula:** [(measure-structure-completeness, 1)]

> **Measured by:**
>
> - **Measure structure completeness** ([measure-structure-completeness](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-structure-completeness)): Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.
> - **Measure by an agent trial** ([measure-by-agent-trial](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-agent-trial)): Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.
> - **Measure from a perspective** ([measure-by-perspective](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-perspective)): Ensures everyone who applies a measuring solution is told from which perspective and by whom.

**Purpose:** The share of the scenarios people can carry out through the Apply ESOI flow that complete through the flow's own specifications, each step with a named handler and nothing ambiguous or contradictory.

**Limitations:** Only the scenarios defined are walked, so a gap no scenario reaches is not seen, and a step marked proposed or not built passes when what the person sees is fully specified.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the flow's specifications and answers how likely every step of everything people can do has a named handler. Each answer is a level from Absent to Full. The scripted checks of completeness run in `esoi check`.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before the flow is built.
- scenario-walks [applies=measure-structure-completeness | sample=full | real=yes | gate=all-pass | tier=2]
  - **Instruction:** An agent that has only the repository walks each of the held-out scenarios through the Apply ESOI flow with the real next command and the real specifications (`esoi run structure_completeness --impl blind_agent_walk --brief`), and submits a trial result for each (`--submit`).
  - **Rating:** Passed share: the scenarios whose trial result is a pass, out of all scenarios; a scenario not walked counts as not passed.
  - **Pass:** Every scenario passes.
  - **When:** After the scripted tier passes, and whenever the Apply ESOI flow or its documents change.
- seeded-gaps [sample=full | real=no | gate=all-pass | tier=3]
  - **Instruction:** Known gaps are injected into a copy of the structure (an implementation removed, a problem orphaned, an unlisted model call) and the share the metric detects is counted; a known-good structure must pass.
  - **Pass:** Most seeded gaps are detected and the known-good structure passes.
  - **When:** After the scenario walks pass.
- real-use [sample=sample:30 | real=yes | tier=4 | by=human]
  - **Instruction:** Gap incidents per hundred uses, where an incident is a person stuck or an AI filling a gap that next should have covered.
  - **When:** After the seeded gaps are detected, when people are using the structure.

**Expiration:** Results expire when the Apply ESOI flow, its documents or the scenarios change; a tier's result otherwise stands.

**Solution ids:**
- [ensure-structure](#ensure-structure) (Ensure structure)

**Measuring solution ids:**
- [measure-structure-completeness](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-structure-completeness) (Measure structure completeness)
- [measure-by-agent-trial](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-agent-trial) (Measure by an agent trial)
- [measure-by-perspective](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-perspective) (Measure from a perspective)

**Command:** esoi run structure_completeness --impl blind_agent_walk

**Parent metric ids:**
- [metric-evolvability](#metric-for-ensure-structure-evolvability)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Parameters:** text` to fill one): Parameters, Run policy ids.

### Metric for Understand next focus

<!-- esoi-base: purpose=658ad702 cascading_conditionals=ffbd6653 formula=20e8c6a2 expiration=f6404f4b solution_ids=5bb54ed3 measuring_solution_ids=41a3f478 cascading_conditionals_instruction=a055f7ac cascading_conditionals_when=d711c93d -->

**Metric id:** metric-understand-next-focus · **Measures:** [understand-next-focus](#understand-next-focus)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Purpose:** The share of requests for a next focus in which the recipient judges the focus returned to be the best use of their attention for the intent named, over all requests evaluated, for humans and for AIs.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would direct attention where it is most useful.
  - **When:** Before an implementation is built.
- one-ask [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction:** One request is answered and the recipient says whether the focus is the best use of their attention.
  - **When:** After the idea tier passes.
- thirty-asks [sample=sample:30 | real=yes | tier=4]
  - **Instruction:** Thirty diverse requests, some for AIs and some for humans, are answered the same way.
  - **When:** After one request passes.

**Expiration:** Results expire when the way a focus is chosen changes; a tier's result otherwise stands.

**Solution ids:**
- [understand-next-focus](#understand-next-focus) (Understand next focus)

**Measuring solution ids:**
- [measure-intent-fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.

### Metric for Interpret a request

<!-- esoi-base: purpose=2a9a4a1f cascading_conditionals=9b27496d formula=740fdc59 expiration=d21eac61 solution_ids=73f7580f measuring_solution_ids=f9028ead cascading_conditionals_instruction=beb974e3 -->

**Metric id:** metric-interpret-a-request · **Measures:** [interpret-a-request](#interpret-a-request)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of requests that reach the act the person meant, with reworded requests reaching the same act as the first wording.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would take a request to what it means without ESOI reading the words.
- question [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One request worded two ways is asked of the model-free arm and gets the same question.
- thirty [sample=sample:30 | real=yes | tier=4 | perspective=domain-expert]
  - **Instruction:** Thirty requests, each worded two ways, are classified by the caller's classifier and each is read back by the person who made it.

**Expiration:** Results expire when the candidates or the question change; a tier's result otherwise stands.

**Solution ids:**
- [interpret-a-request](#interpret-a-request) (Interpret a request)

**Measuring solution ids:**
- [measure-success-share](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.

### Metric for Review the impact of a change

<!-- esoi-base: purpose=9822b6dd cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=cc2c9d21 measuring_solution_ids=f9028ead cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-review-the-impact-of-a-change · **Measures:** [review-the-impact-of-a-change](#review-the-impact-of-a-change)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of dependents of a changed specification that were reviewed with a recorded decision.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)

**Measuring solution ids:**
- [measure-success-share](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.

### Metric for Import existing material

<!-- esoi-base: purpose=4cac1d7b cascading_conditionals=4c72a453 formula=731bf5b1 expiration=fd3abcb9 solution_ids=f7f41436 measuring_solution_ids=8e9649c6 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-import-existing-material · **Measures:** [import-existing-material](#import-existing-material)

**Formula:** [(measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The time and attention an owner spends from a document to a first set of one-liners, against writing them without it.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [import-existing-material](#import-existing-material) (Import existing material)

**Measuring solution ids:**
- [measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.

### Metric for Retrofit an existing project

<!-- esoi-base: purpose=d4d18e9d cascading_conditionals=4c72a453 formula=731bf5b1 expiration=fd3abcb9 solution_ids=94955012 measuring_solution_ids=8e9649c6 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-retrofit-an-existing-project · **Measures:** [retrofit-an-existing-project](#retrofit-an-existing-project)

**Formula:** [(measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The time and attention from a built project to every file having an owning component and a first intent.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

**Measuring solution ids:**
- [measure-adoption-effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.
