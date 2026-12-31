# Specifications of structure

**Structure Tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

**Sub-intents**:
- [evolvability](provide_evolvable_approaches/evolvability/SPECS.md#evolvability) (Evolvable Approaches)
- [theory-guided-strategy](reach_an_intended_state/theory-guided-strategy/SPECS.md#theory-guided-strategy) (Theory-guided Strategy)

## Intent

### structure

<!-- esoi-base: name=e7e1f186 vision_statement=a38ed4ad opportunities=cecec44a solution_coherence=43c18ec0 solution_diagram=9074288b implements=664cb3d9 description=298be656 advantages=ac512d41 disadvantages=62d9ca2e artifacts=e6f31a83 uses_solution_ids=266719e3 -->

**Name:** Structure Tools

**Vision statement:** ESOI projects automatically benefit from ESOI standards.

**Opportunities:** A structure that verifies and measures itself could be kept almost entirely by AI. A library of reusable problems, ideals, solutions and metrics, each adaptable to the intent that takes it up, could let an intent begin from what other intents have specified. Metrics may gain the most from a library of their own, in which measures used across an industry are matched to solutions by meaning and each metric's implementations keep improving. Ideals could be shared as values and truths. A shared problem is the least certain to be worthwhile, since a problem is tied closely to the intent that has it.

**Solution coherence:** An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Hold intent specifications holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Follow the specification template, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Derive facts from what is built, so no one specifies them a second time. Adopt solutions defined elsewhere lets an intent build on solutions defined under another intent, and resolves each reference against the specifications in Hold intent specifications. Map parts to purposes gives every part of what is built a solution it serves, which it reads from Hold intent specifications, so a change of intent shows the parts it touches. Check the structure rules verifies on every change that the whole is still sound. It reads the network from Hold intent specifications, the fields a specification must have from Follow the specification template, and the solution each part serves from Map parts to purposes. It then reports where the work is divided worst, which it learns from Assess how a structure divides work, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Display specifications readably, Correct specifications in place and Review intents with their results. It verifies each metric's tiers through Compare implementations by metric, and each selected implementation through Select implementations by context. Distribute guidance delivers the author's current guidance, whole and safe to share, to every project that adopts the library's standards, so a project benefits from the standards without copying them. Weigh structure against its cost keeps all of this worth its cost by weighing each rule that Check the structure rules runs against the mistakes the rule prevents. Provide evolvable approaches gives each solution an approach that lets its implementations change without disturbing those who depend on it, and Adopt solutions defined elsewhere follows each solution to the approach it names. Reach an intended state is the job that every strategy in any field carries out, so an intent of any kind can apply it from here.

**Solution diagram:** flowchart LR; n0["Distribute guidance"]; n1["Hold intent specifications"]; n2["Follow the specification template"]; n3["Derive facts from what is built"]; n4["Adopt solutions defined elsewhere"]; n5["Map parts to purposes"]; n6["Check the structure rules"]; n7["Assess how a structure divides work"]; n8["Display specifications readably"]; n9["Correct specifications in place"]; n10["Review intents with their results"]; n11["Compare implementations by metric"]; n12["Select implementations by context"]; n13["Weigh structure against its cost"]; n2 -->|"The fields of each specification template"| n1; n3 -->|"The facts that what is built states of itself"| n1; n1 -->|"The specifications a reference resolves to"| n4; n1 -->|"The solutions a part may serve"| n5; n1 -->|"The network to verify"| n6; n2 -->|"The fields a specification must have"| n6; n5 -->|"The solution each part serves"| n6; n7 -->|"How well the work is divided, and where it is worst"| n6; n8 -->|"The pages people read"| n6; n9 -->|"The corrections people make on a page"| n6; n10 -->|"The tables people review"| n6; n11 -->|"The tiers of each metric"| n6; n12 -->|"The implementation selected for each solution"| n6; n6 -->|"The rules run and the exceptions granted"| n13

**Implements:** [ensure-structure](../SPECS.md#ensure-structure) (Ensure structure)

**Description:** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again.

**Advantages:** Because verification is automatic and names the next action, AI can keep a structure consistent and improving with little human input. Because the same tools serve any intent whose specifications are kept in the library's layout, what one use teaches improves the tools for all.

**Disadvantages:** It verifies form and connection, not meaning: a structure can pass every check and still specify the wrong thing. Its tracing of what is built to solutions works on the files of a repository; what an intent holds elsewhere is structured by hand. An intent must take up its conventions and layout, and the rules it enforces can constrain a structure that would be better shaped differently.

**Artifacts:**
- [implementations/python/esoi/structure/flow.py::StructureFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("ensure-structure", ".")
- [implementations/python/esoi/structure/](.) | the tools themselves, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- $ esoi structure-quality | measures how well the work is divided into solutions
- $ esoi template sync | follows the specification templates as they change
- [esoi/standards/](../../../../esoi/standards) | the rules, each with the risk it mitigates

**Uses solution ids:**
- [readable-specs](../understanding/readable_specs/SPECS.md#readable-specs) (Display specifications readably)
- [specification-correction](../understanding/specification_correction/SPECS.md#specification-correction) (Correct specifications in place)
- [review-tracker](../understanding/review_tracker/SPECS.md#review-tracker) (Review intents with their results)
- [implementation-selection](../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [leaderboard](../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [evolve-python-code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Definitions:** text` to fill one): Definitions.

## Problems

### prob-purposeless-oversized-code

<!-- esoi-base: name=fd98e69a description=b08e668e who_has_it=8f6db646 significance=f7379bcd impediment=0c5278c8 constraints=d857bd9e workarounds=cf4c4e25 solution_ids=5cd4ed89 ideal_ids=35f225b7 parent_problem_ids=4013cee1 -->

**Name:** Purpose untraceable

**Description:** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.

**Who has it:** Intent owners, and those who must understand what is built in order to change it.

**Significance:** On one extreme, everything is kept, and each part without a purpose costs attention, upkeep and risk while hiding the parts that matter; on the other extreme, a part is removed whose purpose was real but unstated, and what depended on it fails.

**Impediment:** What is built accumulates faster than it is pruned, and a purpose that was not specified when a part was made is rarely recovered afterwards.

**Constraints:** Trace every part of what is built to a solution it serves, as the part is made. Make a part that serves no solution evident, so that removing it is a routine decision. Require less effort to keep the trace than the trace returns.

**Workarounds:** Asking whoever made a part, periodic clean-up, naming a person responsible for each part, and leaving in place whatever is not understood.

**Solution ids:**
- [ownership-map](ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [structure-check](structure_check/SPECS.md#structure-check) (Check the structure rules)

**Ideal ids:**
- [ideal-explicit-intent](../SPECS.md#ideal-explicit-intent) (Understood intent)
- [ideal-purposeful-code](#ideal-purposeful-code) (Evident purpose)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-change-reach-unknown

<!-- esoi-base: name=12e62cb0 description=bda97815 who_has_it=0650d07f significance=90f92893 impediment=50e04790 constraints=d1c6891e workarounds=5cc130b6 solution_ids=4a2f97e3 ideal_ids=357834a0 parent_problem_ids=0b42a250 -->

**Name:** Reach of a change unknown

**Description:** When an intent changes, what the change touches among everything specified and built is not known.

**Who has it:** Intent owners whose intent changes, and those who carry the change through what is built.

**Significance:** On one extreme, everything is examined again at each change, so a change costs as much as the whole; on the other extreme, only what is remembered is changed, and the rest keeps serving an intent that no longer exists.

**Impediment:** The connections between a purpose and what serves it are made one at a time as the work is done, and stay in the memory of whoever did it.

**Constraints:** Lead from any specification to everything that depends on it or exists for it. Keep those connections current as the work is done. Leave untouched what a change does not reach.

**Workarounds:** Searching for every mention, asking those who built it, and testing everything again after each change.

**Solution ids:**
- [intent-registry](intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [ownership-map](ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [evaluate-a-condition](intent_registry/SPECS.md#evaluate-a-condition) (Evaluate a condition)
- [review-the-impact-of-a-change](intent_registry/review_the_impact_of_a_change/SPECS.md#review-the-impact-of-a-change) (Review the impact of a change)
- [provide-evolvable-approaches](provide_evolvable_approaches/SPECS.md#provide-evolvable-approaches) (Provide evolvable approaches)

**Ideal ids:**
- [ideal-lasting-progress](../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Parent problem ids:**
- [prob-work-does-not-last](../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-existing-material-retyped

<!-- esoi-base: name=6255ce9b description=839841d1 who_has_it=56b7074d significance=35031c28 solution_ids=f811a3f1 ideal_ids=82e33341 parent_problem_ids=db1e4c34 -->

**Name:** Existing material retyped

**Description:** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.

**Who has it:** Intent owners and projects that began before they applied ESOI.

**Significance:** On one extreme, nothing is brought in and the owner starts from nothing, repeating what already exists; on the other, material is turned into specifications without the owner saying what it is for, and the structure states what nobody meant.

**Solution ids:**
- [import-existing-material](intent_registry/import_existing_material/SPECS.md#import-existing-material) (Import existing material)
- [retrofit-an-existing-project](intent_registry/import_existing_material/SPECS.md#retrofit-an-existing-project) (Retrofit an existing project)

**Ideal ids:**
- [ideal-adoptable-structure](../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Parent problem ids:**
- [prob-structure-reinvented](../SPECS.md#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Impediment, Constraints, Workarounds, Parent ideal ids.

### prob-request-reaches-no-act

<!-- esoi-base: name=ddb9eb68 description=749b3b4c who_has_it=0ed8cc76 significance=4958c239 solution_ids=73f7580f ideal_ids=82e33341 parent_problem_ids=38c8dced -->

**Name:** Request reaches no act

**Description:** A person says what they want in their own words, and the same request worded another way lands somewhere else or nowhere, because nothing connects the words to the act or solution that serves it.

**Who has it:** Intent owners and the AI that serve them.

**Significance:** On one extreme, only exact commands work and the people who do not know them are stopped; on the other, software guesses at the meaning of words and acts on a wrong reading.

**Solution ids:**
- [interpret-a-request](intent_registry/interpret_a_request/SPECS.md#interpret-a-request) (Interpret a request)

**Ideal ids:**
- [ideal-adoptable-structure](../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Parent problem ids:**
- [prob-progress-waits-on-people](../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Impediment, Constraints, Workarounds, Parent ideal ids.

### prob-effort-apart-from-intention

<!-- esoi-base: name=709895c6 description=b2a747e8 who_has_it=323b41d3 significance=65bc2e4b impediment=e80540c7 constraints=103afb1a workarounds=4c8fae72 solution_ids=3e4e0e92 ideal_ids=624188dc -->

**Name:** Effort apart from intention

**Description:** What someone wants to be different and what they do each day are decided apart, so much of the effort goes to what the result hardly depends on.

**Who has it:** People and organizations with something they want to change.

**Significance:** On one extreme, people work hard for years and stay where they were; on the other extreme, they wait for a perfect plan and don't begin.

**Impediment:** An intention is a state, and a day is made of actions. The connection between them runs through several levels of cause, and few people have those in view when they choose what to do.

**Constraints:** Let someone begin today with what they know. Leave what is worth intending to them.

**Workarounds:** Goals, task lists, programs made by others, and working harder.

**Solution ids:**
- [reach-an-intended-state](reach_an_intended_state/SPECS.md#reach-an-intended-state) (Reach an intended state)

**Ideal ids:**
- [ideal-every-step-has-its-reason](reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason) (Reasoned action)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-purposeful-code

<!-- esoi-base: name=87e8d4e8 principle=e47ef25f state_description=8194f109 hints_of_measurement=057a3d7f problem_ids=e9c04d89 solution_ids=d453eae8 parent_ideal_ids=ade3d4a6 -->

**Name:** Evident purpose

**Principle:** Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.

**State description:** I step aboard a ship I did not rig and take the nearest rope in my hand. I follow it upward, and it ends at a sail. I try another, and another: a spar, an anchor, a lantern. Each time, I know what would happen if I pulled. Near the stern I find one rope that climbs the mast and comes back down to a cleat, holding nothing. I loosen it and coil it on the dock without asking anyone. When we cast off, the ship answers the helm more lightly, and I find I can name every line aboard.

**Hints of measurement:** The share of what exists that is traced to a solution it serves approaches one, while the resources spent to learn why a given part exists, or to remove one that serves no solution, decline toward none.

**Problem ids:**
- [prob-purposeless-oversized-code](#prob-purposeless-oversized-code) (Purpose untraceable)

**Solution ids:**
- [ownership-map](ownership_map/SPECS.md#ownership-map) (Map parts to purposes)

**Parent ideal ids:**
- [ideal-explicit-intent](../SPECS.md#ideal-explicit-intent) (Understood intent)
