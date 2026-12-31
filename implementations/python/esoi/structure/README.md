# Structure Tools

**Vision statement:** ESOI projects automatically benefit from ESOI standards.

Breadcrumb: [Top](../../../../esoi/README.md) > Structure Tools

This sub-intent is an implementation of the solution `ensure-structure` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** A structure that verifies and measures itself could be kept almost entirely by AI. A library of reusable problems, ideals, solutions and metrics, each adaptable to the intent that takes it up, could let an intent begin from what other intents have specified. Metrics may gain the most from a library of their own, in which measures used across an industry are matched to solutions by meaning and each metric's implementations keep improving. Ideals could be shared as values and truths. A shared problem is the least certain to be worthwhile, since a problem is tied closely to the intent that has it.

**Description:** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again.

**Advantages:** Because verification is automatic and names the next action, AI can keep a structure consistent and improving with little human input. Because the same tools serve any intent whose specifications are kept in the library's layout, what one use teaches improves the tools for all.

**Disadvantages:** It verifies form and connection, not meaning: a structure can pass every check and still specify the wrong thing. Its tracing of what is built to solutions works on the files of a repository; what an intent holds elsewhere is structured by hand. An intent must take up its conventions and layout, and the rules it enforces can constrain a structure that would be better shaped differently.

**Artifacts:** [implementations/python/esoi/structure/flow.py::StructureFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("ensure-structure", "."); [implementations/python/esoi/structure/](.) | the tools themselves, one folder per solution; $ esoi check | verifies an intent's specifications and what is built from them; $ esoi structure-quality | measures how well the work is divided into solutions; $ esoi template sync | follows the specification templates as they change; [esoi/standards/](../../../../esoi/standards) | the rules, each with the risk it mitigates

## How the solutions fit together

An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Hold intent specifications holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Follow the specification template, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Derive facts from what is built, so no one specifies them a second time. Adopt solutions defined elsewhere lets an intent build on solutions defined under another intent, and resolves each reference against the specifications in Hold intent specifications. Map parts to purposes gives every part of what is built a solution it serves, which it reads from Hold intent specifications, so a change of intent shows the parts it touches. Check the structure rules verifies on every change that the whole is still sound. It reads the network from Hold intent specifications, the fields a specification must have from Follow the specification template, and the solution each part serves from Map parts to purposes. It then reports where the work is divided worst, which it learns from Assess how a structure divides work, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Display specifications readably, Correct specifications in place and Review intents with their results. It verifies each metric's tiers through Compare implementations by metric, and each selected implementation through Select implementations by context. Distribute guidance delivers the author's current guidance, whole and safe to share, to every project that adopts the library's standards, so a project benefits from the standards without copying them. Weigh structure against its cost keeps all of this worth its cost by weighing each rule that Check the structure rules runs against the mistakes the rule prevents. Provide evolvable approaches gives each solution an approach that lets its implementations change without disturbing those who depend on it, and Adopt solutions defined elsewhere follows each solution to the approach it names. Reach an intended state is the job that every strategy in any field carries out, so an intent of any kind can apply it from here.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Structure Tools connect
    accDescr: 9 solutions and 10 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Hold intent specifications<br/>(intent-registry)"]
    s1["Adopt solutions defined elsewhere<br/>(library-adoption)"]
    s2["Map parts to purposes<br/>(ownership-map)"]
    s3["Provide evolvable approaches<br/>(provide-evolvable-approaches)"]
    s4["Weigh structure against its cost<br/>(structure-budget)"]
    s5["Check the structure rules<br/>(structure-check)"]
    s6["Assess how a structure divides work<br/>(structure-quality)"]
    s7["Derive facts from what is built<br/>(specify-from-code)"]
    s8["Follow the specification template<br/>(template-sync)"]
    s0 -->|"specification_network"| s1
    s0 -->|"specification_network"| s2
    s0 -->|"specification_network"| s5
    s1 -->|"unresolved_references, root_descriptions"| s3
    s2 -->|"part_ownership, solution_parts"| s5
    s5 -->|"departures"| s4
    s6 -->|"quality_number, quality_scores, flagged_qualities, worst_places"| s5
    s7 -->|"unspecified_facts, written_specifications"| s0
    s8 -->|"field_lists, mismatch_report"| s0
    s8 -->|"field_lists, mismatch_report"| s5
```

The same in words:

- Hold intent specifications gives specification network to Adopt solutions defined elsewhere
- Hold intent specifications gives specification network to Map parts to purposes
- Hold intent specifications gives specification network to Check the structure rules
- Adopt solutions defined elsewhere gives unresolved references, root descriptions to Provide evolvable approaches
- Map parts to purposes gives part ownership, solution parts to Check the structure rules
- Check the structure rules gives departures to Weigh structure against its cost
- Assess how a structure divides work gives quality number, quality scores, flagged qualities, worst places to Check the structure rules
- Derive facts from what is built gives unspecified facts, written specifications to Hold intent specifications
- Follow the specification template gives field lists, mismatch report to Hold intent specifications
- Follow the specification template gives field lists, mismatch report to Check the structure rules

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
specification_network = intent_registry(intent, specifications, specification_location=specification_location)
result, names_read, findings = evaluate_a_condition(expression, values, time_limit=time_limit, size_limit=size_limit, allowlist=allowlist)
unresolved_references, root_descriptions = library_adoption(adopting_solutions, library_specifications, libraries=libraries, library_locations=library_locations)
part_ownership, solution_parts = ownership_map(parts, groups, built_parts=built_parts)
evolvable_approach = provide_evolvable_approaches(material, solution=solution)
state = reach_an_intended_state(state, intended_state=intended_state, owner=owner)
shared_copies, installed_copy = skill_distribution(author_guidance, maintenance_location, source=source, shared_files=shared_files, private_content=private_content)
cost_returned, unreturning_elements = structure_budget(elements, change_costs, prevented_mistakes)
departures = structure_check(intent, rules=rules, rule_settings=rule_settings)
quality_number, quality_scores, flagged_qualities, worst_places = structure_quality(built_work, specifications, tests, change_history, structure=structure, history_read=history_read, tightened_limits=tightened_limits, perspective=perspective, holder=holder)
material = import_existing_material(intent, source)
components, configuration = retrofit_an_existing_project(path, intent)
chosen, arm = interpret_a_request(person, text, candidates, classifier=classifier, paid_ok=paid_ok)
sheet, correction = label_cases(component, case, field, value, why, by)
archived, links = retire_a_specification(id, into, why)
selected, record = override_a_selection(solution, implementation, why)
record, answer = record_the_latest_interaction(person, act, choice, focus=focus, store=store)
dependents, review = review_the_impact_of_a_change(change, why)
restored, record = roll_back_a_change(id, field, why, by)
unspecified_facts, written_specifications = specify_from_code(built_work, specifications, specification_location=specification_location)
field_lists, mismatch_report = template_sync(templates, template_location=template_location)
```

## Problems and ideals

**Problems**

- **[Purpose untraceable](SPECS.md#prob-purposeless-oversized-code):** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
- **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
- **[Existing material retyped](SPECS.md#prob-existing-material-retyped):** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.
- **[Request reaches no act](SPECS.md#prob-request-reaches-no-act):** A person says what they want in their own words, and the same request worded another way lands somewhere else or nowhere, because nothing connects the words to the act or solution that serves it.
- **[Effort apart from intention](SPECS.md#prob-effort-apart-from-intention):** What someone wants to be different and what they do each day are decided apart, so much of the effort goes to what the result hardly depends on.
- **[Reason and result apart](intent_registry/SPECS.md#prob-spec-far-from-code):** Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
- **[Authorship unknown](intent_registry/SPECS.md#prob-review-not-recorded):** A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- **[Borrowed solutions restated](library_adoption/SPECS.md#prob-copied-library-solutions):** An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
- **[Guidance unsafe to share](skill_distribution/SPECS.md#prob-skill-cannot-be-reached-safely):** Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.
- **[Structure costs more than it returns](structure_budget/SPECS.md#prob-structure-costs-more-than-it-returns):** Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- and 11 more: all 21 are in [structure_budget/SPECS.md](structure_budget/SPECS.md#problems)

**Ideals**

- **[Evident purpose](SPECS.md#ideal-purposeful-code):** Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
- **[Navigable specification](intent_registry/SPECS.md#ideal-navigable-specs):** A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- **[Clear provenance](library_adoption/SPECS.md#ideal-own-specs-only):** An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
- **[Faithful guidance](skill_distribution/SPECS.md#ideal-installable-skill):** Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.
- **[Proportionate structure](structure_budget/SPECS.md#ideal-proportionate-structure):** Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- **[Justified rules](structure_budget/SPECS.md#ideal-rules-earn-their-place):** A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- **[Structural integrity](structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- **[Well-divided work](structure_quality/SPECS.md#ideal-well-divided-work):** A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- **[Consistent facts](intent_registry/specify_from_code/SPECS.md#ideal-single-statement):** A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.
- **[Living template](intent_registry/template_sync/SPECS.md#ideal-living-template):** The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

## Solutions

### [Hold intent specifications](intent_registry/README.md) ([`intent-registry`](intent_registry/SPECS.md#intent-registry))

**Purpose:** Hold an intent's specifications as one source of truth for all who work on it.

**Approach:** Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network.

**Application question:** Where do you want what you decide here to be kept?

**Out of scope:** What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not a store of measured results.

- **Problems:**
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Authorship unknown](intent_registry/SPECS.md#prob-review-not-recorded):** A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
  - **[Reason and result apart](intent_registry/SPECS.md#prob-spec-far-from-code):** Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
  - **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
- **Ideals:**
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
  - **[Navigable specification](intent_registry/SPECS.md#ideal-navigable-specs):** A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- **Uses:** [Follow the specification template](intent_registry/template_sync/README.md), [Derive facts from what is built](intent_registry/specify_from_code/README.md), [Evolve a data model](provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model), [Sync remote copies](../understanding/remote_copy_sync/README.md)
- **Used by:** [Understand next focus](../optimization/keep_metric_record/README.md), [Compare implementations by metric](../optimization/leaderboard/README.md), [Promote the best implementation](../optimization/promote_the_winner/README.md), [Assemble systems by interface](../runtime/assemble_by_name/README.md), [Select implementations by context](../runtime/implementation_selection/README.md), [Adopt solutions defined elsewhere](library_adoption/README.md), [Map parts to purposes](ownership_map/README.md), [Check the structure rules](structure_check/README.md), [Ground problems in context](../understanding/problem_context/README.md), [Sync remote copies](../understanding/remote_copy_sync/README.md), [Correct specifications in place](../understanding/specification_correction/README.md), [Write specifications](../understanding/specification_writing/README.md), [Optimize intent](../README.md), [Operate ESOI](../README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("intent-registry", '.')`
- **Selected implementation:** **[Specifications beside What Is Built](intent_registry/SPECS.md#intent-registrybeside_code):** Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for.
- **Latest result:** `live_checker`, 100% (14 of 14 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](intent_registry/SPECS.md#metric-for-hold-intent-specifications-spec-completeness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: sample networks of an intent's specifications, each whole or holding exactly one known gap. Pass rule: a network passes when exactly the gap present is reported, and a whole network is reported as whole. Ensures: Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole. Limits: It sees that a field is answered and a connection held, not that either is right. A connection that should exist and was never made is not seen. The sample networks hold only the gaps foreseen.
- **Metric:** **[Measure implementations on real cases](intent_registry/SPECS.md#metric-for-hold-intent-specifications-navigable-records):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: an intent's solutions with the two places a person starts from, what is built and the intent's entry, and the number of steps allowed. Pass rule: a solution passes when its specification is found within the steps allowed from both starts and is kept in one place only; arrangements compete on the share passed. Ensures: Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it. Limits: At the offline tier it reads only what an arrangement shows, so whether a person finds a specification sooner, and whether they can tell whose words it holds, are seen only in the tiers where readers look. A specification can be reached and still be wrong.

### [Evaluate a condition](intent_registry/README.md) ([`evaluate-a-condition`](intent_registry/SPECS.md#evaluate-a-condition))

**Purpose:** Let a flow, a cascade and a milestone state a condition once and get the same exact answer everywhere.

**Approach:** Check a pure Python expression against an allowlist, bind its named values, evaluate it, and return the result with the names it read.

**Out of scope:** Where the values come from, caching, and what is done with the result.

- **Problems:**
  - **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
  - **[Short-lived work](../SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **Ideals:**
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Allowlisted Python expression](intent_registry/SPECS.md#evaluate-a-conditionallowlisted-python-expression):** `conditions.evaluate(expression, values)` parses the expression, refuses any syntax or call outside the allowlist and any name not bound, evaluates the rest with no builtins but the pure ones, and returns the result, the names read and the findings; `evaluate_circumstance` answers the existing circumstances grammar in the same shape.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/SPECS.md#metric-for-evaluate-a-condition):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the expression is evaluated as a person expects, or is refused unrun when it is unsafe. Holder: code.

### [Adopt solutions defined elsewhere](library_adoption/README.md) ([`library-adoption`](library_adoption/SPECS.md#library-adoption))

**Purpose:** Let an intent build on solutions defined elsewhere while specifying only what is its own.

**Approach:** Refer to each solution an intent builds on at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated.

**Application question:** What have others already worked out that you want to build on?

**Out of scope:** The judgement that two solutions are the same; the intent owner makes it. It's also not the reuse of what is built or of its measured results, nor the verifying that what an intent built still works with a solution it depends on.

- **Problems:**
  - **[Borrowed solutions restated](library_adoption/SPECS.md#prob-copied-library-solutions):** An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Existing solution unused](../SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **Ideals:**
  - **[Clear provenance](library_adoption/SPECS.md#ideal-own-specs-only):** An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Hold intent specifications](intent_registry/README.md), [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Ensure structure](../README.md), [Provide evolvable approaches](provide_evolvable_approaches/README.md)
- **Entry call:** `esoi.run("library-adoption", '.')`
- **Selected implementation:** **[Reference Kept on the Specification](library_adoption/SPECS.md#library-adoptionreference-column):** Each solution an intent adopts or specializes names the solution it refers to and the library that defines it. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. A library's solution may itself adopt from another library: the reference is followed hop by hop, each read in the configuration of the library it lives in, to the root row that owns the words, and every reader of an adopted solution's words takes them from that root. A chain that cycles, has a missing link or runs past a documented depth bound is reported with the chain named. Where specifications are displayed, an adopted solution links to its page at the source.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](library_adoption/SPECS.md#metric-for-adopt-solutions-defined-elsewhere):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Each intent's solutions labelled by the intent owner as adopted, specialised or its own, with the names a reader may give for each, and any solution restated from a source marked; fixed before any reader answers, and no implementation learns from them. Ensures: Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source. Limits: Whether two solutions are truly the same is the intent owner's judgement, so a restatement in different words, made without a reference, is not seen. The sample intents cover the kinds of reference foreseen, not what real intents will invent. It does not see whether the library's solution suits the intent that adopts it.

### [Map parts to purposes](ownership_map/README.md) ([`ownership-map`](ownership_map/SPECS.md#ownership-map))

**Purpose:** Give every part of what is built a known purpose.

**Approach:** Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal.

**Application question:** What in your work counts as something that was built?

**Out of scope:** What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.

- **Problems:**
  - **[Purpose untraceable](SPECS.md#prob-purposeless-oversized-code):** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
- **Ideals:**
  - **[Evident purpose](SPECS.md#ideal-purposeful-code):** Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Hold intent specifications](intent_registry/README.md), [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](structure_check/README.md), [Measure change quality](../optimization/provide_measuring_solutions/measuring/change_quality/README.md), [Ensure structure](../README.md)
- **Entry call:** `esoi.run("ownership-map", '.')`
- **Selected implementation:** **[Written List of Groups](ownership_map/SPECS.md#ownership-mapcomponent-rows):** One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers.
- **Latest result:** `live_checker`, 100% (16 of 16 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](ownership_map/SPECS.md#metric-for-map-parts-to-purposes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents with the parts of what is built, some parts traced to a problem and an ideal through a solution they serve and some not. Pass rule: a part passes when it is traced, through a solution it serves, to a problem and an ideal; the value is the share of parts traced, averaged over intents. Ensures: Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident. Limits: It sees that a part is assigned, not that the assignment is true: a part can be traced to a solution it does not serve. A purpose that was never specified cannot be traced to. It weighs every part equally, however much each matters.

### [Provide evolvable approaches](provide_evolvable_approaches/README.md) ([`provide-evolvable-approaches`](provide_evolvable_approaches/SPECS.md#provide-evolvable-approaches))

**Purpose:** Give every solution an approach that lets its implementations change without effort or risk for those who depend on it.

**Approach:** Hold each approach to staying changeable once, as a solution that implementations apply, and show which solutions have an implementation that applies one and which do not.

**Application question:** What must stay free to change?

**Out of scope:** Requiring a solution to name an approach, and measuring how much of its benefit a structure keeps through a change, which Measure evolvability does.

- **Problems:**
  - **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
  - **[Change breaks dependents](provide_evolvable_approaches/evolvability/SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](provide_evolvable_approaches/evolvability/SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code), [Adopt solutions defined elsewhere](library_adoption/README.md), [Measure evolvability](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability), [Evolve without breaking dependents](provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents), [Evolve a philosophy](provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy), [Evolve a design](provide_evolvable_approaches/evolvability/SPECS.md#evolve-design), [Evolve a data model](provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model), [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code), [Evolve documentation](provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation), [Evolve a way of working](provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working), [Evolve research](provide_evolvable_approaches/evolvability/SPECS.md#evolve-research)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Approach Functions with a Report](provide_evolvable_approaches/SPECS.md#provide-evolvable-approachesapproach-functions-with-report):** An approach is a solution with an interface, and all approaches specialize a common one that asks what stays stable, what may change, how dependents are bound to the stable part, how a change reaches them and what shows that they still work. An approach's parameters are its own form of those questions. Where the solution is code, the approach is a function: filling in its parameters returns the changeable solution, ready to use, and the link between the two is read from that code. Where it isn't code, or the approach isn't built yet, the implementation names the approach among its dependencies, and the approach's questions are put to whoever builds it and its checks are applied to their answers. An implementation made of several materials applies several approaches. One report lists every solution with its approaches, whether each is carried out in code or only named, and the solutions that have none.
- **Latest result:** not measured yet
- **Metric:** **[Check promises with scripts](provide_evolvable_approaches/SPECS.md#metric-for-provide-evolvable-approaches):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every solution names an approach that exists; every approach reaches Evolve without breaking dependents. Scripts: `esoi evolvability`. A solution that names none lowers the share and fails no check.

### [Reach an intended state](reach_an_intended_state/README.md) ([`reach-an-intended-state`](reach_an_intended_state/SPECS.md#reach-an-intended-state))

**Purpose:** Move something from the state it is in to the state its owner intends.

**Approach:** Find what the intended state depends on, act on it in the direction that helps, and compare the state reached with the one intended.

**Application question:** What do you want to be different, and how will you know that it is?

**Out of scope:** Deciding what is worth intending, which belongs to the owner.

- **Problems:**
  - **[Effort apart from intention](SPECS.md#prob-effort-apart-from-intention):** What someone wants to be different and what they do each day are decided apart, so much of the effort goes to what the result hardly depends on.
- **Ideals:**
  - **[Reasoned action](reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Uses:** [Measure scientific utility](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility), [Measure fit with theory](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-fit-with-theory), [Brainstorm specifications](../understanding/brainstorm_specifications/README.md), [Compare implementations by metric](../optimization/leaderboard/README.md), [Explain a phenomenon](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-a-phenomenon), [Explain structure](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-structure), [Explain systems](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-systems), [Explain interaction](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-interaction), [Explain change](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-change), [Explain evolution](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-evolution), [Explain events](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-events), [Explain meaning](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-meaning), [Explain value](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-value), [Explain experience](reach_an_intended_state/theory-guided-strategy/SPECS.md#explain-experience), [Construct theory](reach_an_intended_state/theory-guided-strategy/SPECS.md#construct-theory)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Theory-guided Strategy](reach_an_intended_state/theory-guided-strategy/README.md):** A strategy and a theory are one ladder read in two directions. Explain a phenomenon asks what the intended state depends on, and a theory answers with laws. Each law that names something a person can act on is the principle of an ideal, and guides the choice of solutions that move it in the direction the law gives. Where it isn't clear yet how to do one of them, the cause it acts on becomes the next goal, with a theory and solutions of its own, so the effect of a law is always the cause named one level above it. The ladder ends where the person can simply do the step: they know how to begin, and have what it takes. Read downward it says how, and read upward it says why.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](reach_an_intended_state/SPECS.md#metric-for-reach-an-intended-state):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the state that the owner named beforehand is reached by the date they set. Period: from the start of the strategy to that date.

### [Distribute guidance](skill_distribution/README.md) ([`skill-distribution`](skill_distribution/SPECS.md#skill-distribution))

**Purpose:** Deliver an author's current guidance, whole and safe, to all who would apply it.

**Approach:** Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive.

**Application question:** What guidance of yours is for others, and what in it must stay private?

**Out of scope:** What the guidance says; its author decides that. It's also not where a shared copy is hosted, nor who may receive it.

- **Problems:**
  - **[Guidance unsafe to share](skill_distribution/SPECS.md#prob-skill-cannot-be-reached-safely):** Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.
- **Ideals:**
  - **[Faithful guidance](skill_distribution/SPECS.md#ideal-installable-skill):** Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.
- **Uses:** [Evolve documentation](provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Convey framework guidance](../standards/the_standard/README.md), [Follow application steps](../ui/the_steps/README.md), [Apply ESOI in AI behaviour](../understanding/esoi_for_ai/README.md), [Write specifications](../understanding/specification_writing/README.md), [Design the framework](../README.md), [Ensure structure](../README.md), [Apply the framework](../README.md)
- **Entry call:** `esoi.run("skill-distribution", '.')`
- **Selected implementation:** **[Generated Public Copy](skill_distribution/SPECS.md#skill-distributiongenerated-public-copy):** The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step.
- **Latest result:** `live_skill`, 100% (26 of 26 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](skill_distribution/SPECS.md#metric-for-distribute-guidance):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: copies of an author's guidance: sound, stale, differing from another copy, holding planted private content, and a fresh installation beside the published copy. Pass rule: a case passes when verification answers correctly: a sound copy passes, a copy that is stale, differs or holds private content is caught, and a fresh installation equals the published copy. Ensures: Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it. Limits: It sees only the kinds of difference and of private content its cases plant, so private content of a kind the author did not name is not seen. A copy already in someone's hands that has since fallen behind is not seen.

### [Weigh structure against its cost](structure_budget/README.md) ([`structure-budget`](structure_budget/SPECS.md#structure-budget))

**Purpose:** Keep a structure worth more than it costs those who contribute to it.

**Approach:** Admit each element of structure with the mistake or opportunity that justifies it, weigh what the structure costs each change against what it prevents or opens up, and remove what no longer returns its cost.

**Out of scope:** The worth of what a structure holds; only the structure's own cost and return are weighed. It's also not a ceiling: where more structure returns its cost, more is admitted.

- **Problems:**
  - **[Structure costs more than it returns](structure_budget/SPECS.md#prob-structure-costs-more-than-it-returns):** Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
  - **[Rules unjustified](structure_budget/SPECS.md#prob-rules-unjustified):** A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- **Ideals:**
  - **[Proportionate structure](structure_budget/SPECS.md#ideal-proportionate-structure):** Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
  - **[Justified rules](structure_budget/SPECS.md#ideal-rules-earn-their-place):** A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- **Uses:** [Check the structure rules](structure_check/README.md), [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** `esoi.run("structure-budget", '.')`
- **Selected implementation:** **[Written Weighing Rule](structure_budget/SPECS.md#structure-budgetwritten-weighing-rule):** A written rule of judgement, applied by whoever proposes an element of structure: before a rule, a specification or a sub-intent is added, its cost to build and to keep is weighed against what it would prevent or open up before the next highest priority milestone, and it is weighed again at each milestone. A count of the rules and exceptions the structure carries, and how that count has moved, informs the judgement.
- **Latest result:** not measured yet
- **Metric:** **[Measure structure return for cost](structure_budget/SPECS.md#metric-for-weigh-structure-against-its-cost):** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
  - **Formula:** [(measure-structure-cost-against-catches, 1)]
  - **Measured by:**
    - **[Measure structure return for cost](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-structure-cost-against-catches):** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

### [Check the structure rules](structure_check/README.md) ([`structure-check`](structure_check/SPECS.md#structure-check))

**Purpose:** Keep a structure true to its own rules as it changes.

**Approach:** Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies.

**Application question:** What rules should your structure keep?

**Out of scope:** Whether a rule deserves to exist. It's also not the mending of what it reports; it gives whoever mends direction.

- **Problems:**
  - **[Structure rules decay](structure_check/SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
  - **[Purpose untraceable](SPECS.md#prob-purposeless-oversized-code):** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
  - **[Progress waits on people](../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
  - **[Results untrusted](../optimization/SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](../optimization/SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Structural integrity](structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
  - **[Self-sustaining progress](../SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
  - **[Trustworthy evidence](../optimization/SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Hold intent specifications](intent_registry/README.md), [Map parts to purposes](ownership_map/README.md), [Follow the specification template](intent_registry/template_sync/README.md), [Assess how a structure divides work](structure_quality/README.md), [Display specifications readably](../understanding/readable_specs/README.md), [Correct specifications in place](../understanding/specification_correction/README.md), [Review intents with their results](../understanding/review_tracker/README.md), [Compare implementations by metric](../optimization/leaderboard/README.md), [Select implementations by context](../runtime/implementation_selection/README.md), [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Weigh structure against its cost](structure_budget/README.md), [Measure structure fit](../optimization/provide_measuring_solutions/measuring/structure_fit/README.md), [Ensure structure](../README.md)
- **Entry call:** `esoi.run("structure-check", '.')`
- **Selected implementation:** **[Whole-Intent Rule Runner](structure_check/SPECS.md#structure-checkrule-script):** One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported.
- **Latest result:** `live_checker`, 100% (76 of 76 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](structure_check/SPECS.md#metric-for-check-the-structure-rules-violation-detection):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: structures each holding one injected departure from a rule, sound structures, outdated exceptions, and a structure of hundreds of parts timed. Pass rule: a case passes when a departure is reported under the right rule and place, a sound structure is passed unreported, an outdated exception is reported, and verification finishes within the time a change allows. Ensures: Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change. Limits: At its first tiers it sees only the kinds of departure someone foresaw and injected, so how often real work departs in ways no rule names is not seen. It does not see whether a rule deserves to exist. Whether a report tells its reader what to do next is seen only when people are asked.
- **Metric:** **[Measure implementations on real cases](structure_check/SPECS.md#metric-for-check-the-structure-rules-check-dependability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: a structure of hundreds of parts, verified on a first run and on a repeated one. Pass rule: the result is the longer of the two times, and the case fails when it exceeds the bound. Ensures: Ensures verifying a structure stays quick enough that it is run on every change. Limits: A sample structure is smaller and simpler than a real one, so verification can take longer in real work. It does not see how often verification is skipped.
    - **[Meter case resources](../optimization/measurement_harness/resource_metering/README.md):** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.
      - **Parameters:** The seconds verification takes on a structure of hundreds of parts, first run and repeat, with the bound set at the time beyond which people begin to skip verification on a change; model calls and money are not spent.

### [Assess how a structure divides work](structure_quality/README.md) ([`structure-quality`](structure_quality/SPECS.md#structure-quality))

**Purpose:** Show those who shape a structure how well it divides its work, and where to improve it next.

**Approach:** Measure how well a structure divides its work as one number, by qualities and weights fixed beforehand, and name where the division is worst.

**Application question:** What part of your work has become hard to change?

**Out of scope:** Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a rule that stops a change: the number informs those who decide.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Scope and modularity drift](structure_quality/SPECS.md#prob-scope-and-modularity-drift):** A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- **Ideals:**
  - **[Well-divided work](structure_quality/SPECS.md#ideal-well-divided-work):** A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- **Uses:** [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](structure_check/README.md), [Ensure structure](../README.md)
- **Entry call:** `esoi.run("structure-quality", 'docs')`
- **Selected implementation:** **[Balanced Read-Only Scorer](structure_quality/SPECS.md#structure-qualitybalanced_static):** The structure is read as it stands, without running it and without AI. Seven measures of its division are taken: scope (one purpose for each part), size, coupling (what parts depend on beyond what is declared), reuse (repetition between parts), flow (whether parts call each other as the specifications say), public surface (whether what a part offers to others is used) and kept behavior. Each is scored against limits fixed beforehand, graded by how far a part exceeds its limit, and folded into one number by weights fixed before any structure was scored, so that no single measure can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each measure comes with its worst places named, and one that cannot be taken is reported as not measured, never as perfect.
- **Latest result:** Balanced Read-Only Scorer (`balanced_static`), score 1.00 (49 of 49 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](structure_quality/SPECS.md#metric-for-assess-how-a-structure-divides-work):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: structures of known quality, sound and faulty, from samples read statically, from history and from experts' reading. Pass rule: a structure passes when the scorer judges it as its known quality; a scorer's result is the share passed, combined with its cost and time by the weights fixed before any scorer was run (rightness 0.7, cost 0.15, time 0.15). Ensures: Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another. Limits: The sample structures show that a scorer sees each known kind of fault, not how often real structures have it. Reading a structure cannot show behavior that was removed; only running what depends on it can. The samples hold faults of form, so a division that is well formed and wrong for its subject is first met in the restructurings their owners judged.
    - **[Check answers against labels](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The structures and the known quality of each, labelled before any scorer is run, with each restructuring from history labelled by its owner's judgement; a scorer that learns is scored only on structures it did not learn from.
- **Metric:** **[Rate a measure's specification](../understanding/solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.

### [Import existing material](intent_registry/import_existing_material/README.md) ([`import-existing-material`](intent_registry/import_existing_material/SPECS.md#import-existing-material))

**Purpose:** Bring what already exists into an intent as material to specify from, without writing specifications for the owner.

**Approach:** Divide the document by its structure (blank lines, list marks, table rows, headings), split a long paragraph only where a sentence ends, keep each item whole as knowledge on the intent with its source, and write no specification.

**Out of scope:** Proposing problems, ideals or solutions from the material (a model or the owner), and importing code (retrofit).

- **Problems:**
  - **[Existing material retyped](SPECS.md#prob-existing-material-retyped):** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Understand next focus](../optimization/keep_metric_record/README.md), [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Paragraphs as knowledge](intent_registry/import_existing_material/SPECS.md#import-existing-materialparagraphs-as-knowledge):** `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the items and the digest; it reads text, Markdown and .docx, and says how to convert anything else; `esoi next INTENT` then shows the material.
- **Latest result:** not measured yet
- **Metric:** **[Measure application effort](intent_registry/import_existing_material/SPECS.md#metric-for-import-existing-material):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: a first set of one-liners from a document the owner has. Later change: one line of the set reworded. Baseline: writing the same lines without the document.

### [Retrofit an existing project](intent_registry/import_existing_material/README.md) ([`retrofit-an-existing-project`](intent_registry/import_existing_material/SPECS.md#retrofit-an-existing-project))

**Purpose:** Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

**Approach:** Write only what is missing: a clean configuration, an empty intent file and one component per top-level folder with its path and no role, and say what the owner and a model must supply.

**Out of scope:** In-depth retrofit: what the code is for and which solution each part serves.

- **Problems:**
  - **[Existing material retyped](SPECS.md#prob-existing-material-retyped):** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[One component per folder](intent_registry/import_existing_material/SPECS.md#retrofit-an-existing-projectone-component-per-folder):** `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles.
- **Latest result:** not measured yet
- **Metric:** **[Measure application effort](intent_registry/import_existing_material/SPECS.md#metric-for-retrofit-an-existing-project):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: a built project, until every file has an owning component and there is a first intent. Later change: a file added afterwards. Baseline: doing the same by hand.

### [Interpret a request](intent_registry/interpret_a_request/README.md) ([`interpret-a-request`](intent_registry/interpret_a_request/SPECS.md#interpret-a-request))

**Purpose:** Take a request in the person's own words to the act or solution it means, without ESOI reading the words.

**Approach:** Give the text and the candidates to the caller's classifier, accept only an answer that names a candidate, and otherwise ask one question whose choices are exact commands.

**Out of scope:** Understanding the words (the classifier's), and doing what the request asks (the chosen act's).

- **Problems:**
  - **[Request reaches no act](SPECS.md#prob-request-reaches-no-act):** A person says what they want in their own words, and the same request worded another way lands somewhere else or nowhere, because nothing connects the words to the act or solution that serves it.
  - **[Progress waits on people](../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Understand next focus](../optimization/keep_metric_record/README.md), [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[One question with the candidates as commands](intent_registry/interpret_a_request/SPECS.md#interpret-a-requestquestion-with-commands):** `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/interpret_a_request/SPECS.md#metric-for-interpret-a-request):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the request reaches the act the person meant, however it is worded. Perspective: the person who asked.

### [Label cases](intent_registry/label_cases/README.md) ([`label-cases`](intent_registry/label_cases/SPECS.md#label-cases))

**Purpose:** Let the people who know say what is right in a metric's cases, apart from the labels written first.

**Approach:** Show each case's label and whether a person has looked at it, and record a person's correction or confirmation with where their words are.

**Out of scope:** Deciding what is right (the person's), and measuring an implementation against labels (Check answers against labels).

- **Problems:**
  - **[Labels unverified](intent_registry/label_cases/SPECS.md#prob-labels-unverified):** The cases a metric scores are labelled once, often by the same AI that is measured, and nobody has looked at whether the labels are right, so the number it gives may measure the labels' mistakes.
- **Ideals:**
  - **[Optimized human value](../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve a data model](provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Review sheet and corrections](intent_registry/label_cases/SPECS.md#label-casesreview-sheet-and-corrections):** `esoi labels COMPONENT` prints the sheet, and `--correct CASE --field F --value V --why WHERE --by NAME [--apply]` or `--confirm CASE` records a person's judgement; a rerun uses it.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/label_cases/SPECS.md#metric-for-label-cases):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a person has looked at the case; how many of those they changed is shown beside it. Holder: code.

### [Retire a specification](intent_registry/lifecycle/README.md) ([`retire-a-specification`](intent_registry/lifecycle/SPECS.md#retire-a-specification))

**Purpose:** Let a specification that is no longer wanted, or is a duplicate, leave use without losing why.

**Approach:** Mark it archived with the date and the reason, and for a merge point every link to it at the specification that takes its place.

**Out of scope:** Deciding that two specifications are duplicates (the owner's, or the finder's).

- **Problems:**
  - **[Obsolete specification keeps steering](intent_registry/lifecycle/SPECS.md#prob-obsolete-specification-steers):** A specification no one wants any more stays in the structure, so it keeps being found, offered as a focus and chosen as an answer, and steers work toward what was dropped.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Archive with Repointed Links](intent_registry/lifecycle/SPECS.md#retire-a-specificationarchive-and-repoint):** `esoi retire ID --why TEXT [--into TARGET] [--apply]` is a dry run first and prints each link it would repoint; a retired intent is no longer offered by `esoi focus` or counted as having no parent.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/lifecycle/SPECS.md#metric-for-retire-a-specification):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the retired or merged specification has a reason and nothing is left linked to it. Holder: code.

### [Override a selection](intent_registry/lifecycle/README.md) ([`override-a-selection`](intent_registry/lifecycle/SPECS.md#override-a-selection))

**Purpose:** Let the owner choose an implementation the metric did not select, and keep the choice and why.

**Approach:** Write the owner's choice as the selected implementation, record who chose and why, and say how to stop the metric switching it back.

**Out of scope:** Deciding whether the owner is right (the metric and the owner's reasons are the judges).

- **Problems:**
  - **[Decision not the owner's](intent_registry/lifecycle/SPECS.md#prob-decision-not-owners):** The metric picks the implementation that runs, and the owner who knows something it does not has no way to choose another that is kept and explained, so the decision is not theirs.
- **Ideals:**
  - **[Optimized human value](../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** `esoi next SOLUTION`
- **Selected implementation:** **[Owner choice](intent_registry/lifecycle/SPECS.md#override-a-selectionowner-choice):** `esoi override SOLUTION --implementation NAME --why TEXT [--apply]` is a dry run first, a person only, and prints the command that keeps the choice from being promoted over.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/lifecycle/SPECS.md#metric-for-override-a-selection):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the override names who chose, what and why. Holder: code.

### [Record the latest interaction](intent_registry/record_the_latest_interaction/README.md) ([`record-the-latest-interaction`](intent_registry/record_the_latest_interaction/SPECS.md#record-the-latest-interaction))

**Purpose:** Keep what was last offered to a person, and what became of it, so nothing is asked twice and one authorized answer closes an act for everyone.

**Approach:** Record each act offered to a person key with the digest of the specifications it rests on; accept an answer by choice id only while that digest holds; close the act for everyone on the first authorized answer.

**Application question:** What do you want to be asked about first?

**Out of scope:** The conversation, the words, and who the person is (the caller's); interpreting free text.

- **Problems:**
  - **[Asked twice or answered stale](intent_registry/record_the_latest_interaction/SPECS.md#prob-asked-twice-or-stale):** A person is asked the same question again, or answers a question about specifications that have since changed, so effort is repeated and answers are applied to what they were not about.
- **Ideals:**
  - **[Lasting progress](../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve a data model](provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Share a session](../ui/share_a_session/README.md), [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[File store](intent_registry/record_the_latest_interaction/SPECS.md#record-the-latest-interactionfile-store):** One JSON file per person key in `esoi/interactions/`, beside the specifications and committed-optional, read and written through a small store interface (`load`, `save`, `keys`) so a deployment can name a durable store with ESOI_INTERACTION_STORE.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/record_the_latest_interaction/SPECS.md#metric-for-record-the-latest-interaction):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: an offered act is answered once and never offered again after the answer. Holder: code.

### [Review the impact of a change](intent_registry/review_the_impact_of_a_change/README.md) ([`review-the-impact-of-a-change`](intent_registry/review_the_impact_of_a_change/SPECS.md#review-the-impact-of-a-change))

**Purpose:** Make sure what depends on a specification is looked at when it changes.

**Approach:** Walk the links from the changed specification to what depends on it, nearest first, record a review on each dependent solution and intent with why, and close each with what was decided.

**Out of scope:** Deciding what to change in a dependent, and the change itself.

- **Problems:**
  - **[Reach of a change unknown](SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
  - **[Unseen dependencies](../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Lasting progress](../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Understand next focus](../optimization/keep_metric_record/README.md), [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Link walk with recorded reviews](intent_registry/review_the_impact_of_a_change/SPECS.md#review-the-impact-of-a-changelink-walk):** `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/review_the_impact_of_a_change/SPECS.md#metric-for-review-the-impact-of-a-change):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a dependent of a changed specification was reviewed and the decision recorded. Holder: code.

### [Roll back a change](intent_registry/roll_back_a_change/README.md) ([`roll-back-a-change`](intent_registry/roll_back_a_change/SPECS.md#roll-back-a-change))

**Purpose:** Put a specification back to what it said before a person's change, with why recorded.

**Approach:** Step one change back through the recorded corrections of the field, refuse when the text changed since, and record who rolled back and why; where nothing is recorded give the git commands to read the earlier text.

**Out of scope:** Undoing a selection or a link (they have no recorded history here), and any git write.

- **Problems:**
  - **[Change cannot be undone](intent_registry/roll_back_a_change/SPECS.md#prob-change-cannot-be-undone):** A change to a specification that turns out wrong cannot be put back by anyone except by reading the history of the files, so people avoid changing or lose what was right.
- **Ideals:**
  - **[Lasting progress](../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Recorded corrections history](intent_registry/roll_back_a_change/SPECS.md#roll-back-a-changecorrections-history):** `esoi rollback ID [--field F] [--by person] [--force] --why TEXT [--apply]` reads corrections.csv, steps further back on each use, and prints git commands (never run) where nothing is recorded.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](intent_registry/roll_back_a_change/SPECS.md#metric-for-roll-back-a-change):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the restored text equals the text before the change it undoes. Holder: code.

### [Derive facts from what is built](intent_registry/specify_from_code/README.md) ([`specify-from-code`](intent_registry/specify_from_code/SPECS.md#specify-from-code))

**Purpose:** Spare those who specify an intent from restating what is already stated by what is built.

**Approach:** Derive into each specification the facts that what is built already states of itself, and leave every written word untouched.

**Application question:** Where do you keep what you write down about your code?

**Out of scope:** The meaning of a specification: its problems, ideals, purposes and metrics are written, never derived. It's also not running or changing what it reads.

- **Problems:**
  - **[Specification restates what is built](intent_registry/specify_from_code/SPECS.md#prob-specs-copy-the-code):** A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- **Ideals:**
  - **[Consistent facts](intent_registry/specify_from_code/SPECS.md#ideal-single-statement):** A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.
- **Uses:** [Evolve Python code](provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Hold intent specifications](intent_registry/README.md), [Ensure structure](../README.md)
- **Entry call:** `esoi.run("specify-from-code", '.')`
- **Selected implementation:** **[Declarations Derived into Specifications](intent_registry/specify_from_code/SPECS.md#specify-from-codedeclarations-and-sync):** What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution can be begun with its declarations already in place: one command writes its specification, the skeleton of its code and a place for its evaluation. A function or class that is no solution needs nothing written at all: the first sentence of its docstring is its one-line specification, the rest is read from the code, and a list names the few parts where more is worth most.
- **Latest result:** `live_declarations`, 100% (14 of 14 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](intent_registry/specify_from_code/SPECS.md#metric-for-derive-facts-from-what-is-built):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: facts stated by what is built, each with the specification before and after the facts are carried over. Pass rule: a fact passes when it is present and true in the specification without a person writing it; a fact a person had to write, or a written word that was changed, fails. Ensures: Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed. Limits: It sees only what is declared in a way it can read, so a fact stated otherwise is not seen. It cannot tell whether a declaration is itself true of what is built. The meaning a person must still write is outside it.

### [Follow the specification template](intent_registry/template_sync/README.md) ([`template-sync`](intent_registry/template_sync/SPECS.md#template-sync))

**Purpose:** Keep every specification true to the specification templates as their author refines them.

**Approach:** Take the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the refined templates with their words intact.

**Application question:** Whose templates do you follow, and where are they kept?

**Out of scope:** Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.

- **Problems:**
  - **[Template copies drift](intent_registry/template_sync/SPECS.md#prob-template-copies-drift):** The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
  - **[Specifications stranded by a changed template](intent_registry/template_sync/SPECS.md#prob-specs-lag-template-renames):** When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.
- **Ideals:**
  - **[Living template](intent_registry/template_sync/SPECS.md#ideal-living-template):** The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.
- **Uses:** [Evolve a data model](provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Hold intent specifications](intent_registry/README.md), [Check the structure rules](structure_check/README.md), [Brainstorm specifications](../understanding/brainstorm_specifications/README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("template-sync", '.')`
- **Selected implementation:** **[Template Parser](intent_registry/template_sync/SPECS.md#template-synctemplate-parser):** The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification across with each word kept, new fields empty, and nothing changed when it runs again.
- **Latest result:** `live_parser`, 100% (17 of 17 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](intent_registry/template_sync/SPECS.md#metric-for-follow-the-specification-template):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: refinements to the specification templates, each applied to specifications that hold written words. Pass rule: a refinement passes when the fields in use equal the author's afterwards and every existing word is kept. Ensures: Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change. Limits: The refinements evaluated first are those foreseen, so a change of a kind no one imagined is not seen until it happens. The cases tier reads sample templates only, so words kept in existing specifications are observed in constructed specifications from the cases tier on, and in real ones first at the one-refinement tier. It sees that a field follows the templates, not that what is written in it answers the field's prompt.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Evolvable Approaches](provide_evolvable_approaches/evolvability/README.md)** (sub-intent): Anything a solution is made of can change without its dependents noticing.
- **[Theory-guided Strategy](reach_an_intended_state/theory-guided-strategy/README.md)** (sub-intent): Whoever wants something to change knows what to do next and why it works.
- **[Hold intent specifications](intent_registry/README.md)** (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- **[Evaluate a condition](intent_registry/README.md)** (solution with implementations and parts below it): Let a flow, a cascade and a milestone state a condition once and get the same exact answer everywhere.
- **[Adopt solutions defined elsewhere](library_adoption/README.md)** (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- **[Map parts to purposes](ownership_map/README.md)** (solution with implementations): Give every part of what is built a known purpose.
- **[Distribute guidance](skill_distribution/README.md)** (solution with implementations): Deliver an author's current guidance, whole and safe, to all who would apply it.
- **[Weigh structure against its cost](structure_budget/README.md)** (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- **[Check the structure rules](structure_check/README.md)** (solution with implementations): Keep a structure true to its own rules as it changes.
- **[Assess how a structure divides work](structure_quality/README.md)** (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.

## Specification files

- Specifications beside the code: [implementations/python/esoi/structure/intent_registry](intent_registry/README.md), [implementations/python/esoi/structure/library_adoption](library_adoption/README.md), [implementations/python/esoi/structure/ownership_map](ownership_map/README.md), [implementations/python/esoi/structure/provide_evolvable_approaches](provide_evolvable_approaches/README.md), [implementations/python/esoi/structure/reach_an_intended_state](reach_an_intended_state/README.md), [implementations/python/esoi/structure/skill_distribution](skill_distribution/README.md), [implementations/python/esoi/structure/structure_budget](structure_budget/README.md), [implementations/python/esoi/structure/structure_check](structure_check/README.md), [implementations/python/esoi/structure/structure_quality](structure_quality/README.md), [implementations/python/esoi/structure/intent_registry/import_existing_material](intent_registry/import_existing_material/README.md), [implementations/python/esoi/structure/intent_registry/interpret_a_request](intent_registry/interpret_a_request/README.md), [implementations/python/esoi/structure/intent_registry/label_cases](intent_registry/label_cases/README.md), [implementations/python/esoi/structure/intent_registry/lifecycle](intent_registry/lifecycle/README.md), [implementations/python/esoi/structure/intent_registry/record_the_latest_interaction](intent_registry/record_the_latest_interaction/README.md), [implementations/python/esoi/structure/intent_registry/review_the_impact_of_a_change](intent_registry/review_the_impact_of_a_change/README.md), [implementations/python/esoi/structure/intent_registry/roll_back_a_change](intent_registry/roll_back_a_change/README.md), [implementations/python/esoi/structure/intent_registry/specify_from_code](intent_registry/specify_from_code/README.md), [implementations/python/esoi/structure/intent_registry/template_sync](intent_registry/template_sync/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
