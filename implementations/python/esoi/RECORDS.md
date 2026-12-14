# Records of esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/RECORDS.md#esoi)

## Problems

### prob-intent-lost-between-person-and-code

<!-- esoi-base: name=a6b800c9 description=48e64119 who_has_it=a6de0441 significance=fc96abb9 impediment=dced0048 workarounds=878da8c7 solution_ids=000c1e8f ideal_ids=ade3d4a6 -->

**Name**: Intent lost between person and code

**Description**: What someone meant when they asked for a capability lives in their head, a chat or a task, and the code that answers it carries little of that meaning. Months later it is hard for anyone, human or AI, to tell what a module was for, which use cases it must serve, or what "better" would mean for it.

**Who has it**: The person who set the direction (Joshua, a Director), the developers and AI agents who change the code later, and anyone deciding whether a part is still needed.

**Significance**: Code drifts from its purpose, work is redone, and judging a change usually means reading the implementation, which does not scale with AI writing most of the code.

**Impediment**: Words only approximate intent, intent changes over time, and many agents with no memory between sessions change the code faster than any document is kept current.

**Workarounds**: Product requirement documents, architecture decision records, issue trackers, CLAUDE.md files and playbooks, code comments. They hold intent as prose that is rarely checked against the code.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Apply ESOI to a Project)
- [intent-registry](structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [ownership-map](structure/ownership_map/RECORDS.md#ownership-map) (Ownership Map)
- [esoi-understanding](#esoi-understanding) (Understanding)
- [esoi-structure](#esoi-structure) (Structure)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.

### prob-best-alternative-unknown

<!-- esoi-base: name=e3c750dc description=e7695439 who_has_it=f230220f significance=b31dba77 impediment=cb9c15b6 constraints=0bd06ea9 workarounds=d6cdc396 solution_ids=e7da8ac0 ideal_ids=f08313ee parent_problem_ids=4013cee1 -->

**Name**: Best alternative unknown

**Description**: There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.

**Who has it**: Intent owners and those who rely on the product of their intention.

**Significance**: On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative.

**Impediment**: It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement, and the pragmatic balance of exploration vs decision could differ according to the likelihood of gains from further exploration, measurement costs, and the priorities at hand.

**Constraints**: Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent. Explore efficiently through incremental updates to applied knowledge. Leverage a pragmatic balance of exploration cost, opportunity cost, and long-term benefits that are also served by short-term benefits.

**Workarounds**: Brainstorming, debate, seeking alternative perspectives, and comparison on metrics.

**Solution ids**:
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)
- [measurement-harness](optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [leaderboard](optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)

**Ideal ids**:
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-best-available-implementation](optimization/RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-switching-means-editing-code

<!-- esoi-base: name=8b54085e description=cd0293b5 who_has_it=992ae377 significance=de7492de impediment=bc3a48b3 workarounds=09dcd7c3 solution_ids=681e5a2f ideal_ids=31cf60cb parent_problem_ids=aae851f8 -->

**Name**: Switching means editing code

**Description**: Switching a provider, runner or backend means finding and editing the call sites, often an `if` chain, and an embedding system cannot switch without forking.

**Who has it**: Developers, operators configuring a deployment, and systems that embed a library built on this structure.

**Significance**: Measuring an alternative is pointless if adopting it is risky and slow, so a measured winner often does not ship.

**Impediment**: Implementations need different configuration and optional dependencies, and a typo in a name must fail loudly rather than fall back silently.

**Workarounds**: Dependency-injection containers, plugin entry points, feature-flag services, factory functions.

**Solution ids**:
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assemble Parts by Name)
- [esoi-runtime](#esoi-runtime) (Runtime)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Effortless substitution)

**Parent problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-metric-measures-a-stand-in

<!-- esoi-base: name=4bc5ce1f description=0f8a3ce5 who_has_it=b914153d significance=cd0e1f71 impediment=e6877d69 workarounds=52dcf1f1 solution_ids=05f1eae6 ideal_ids=f7567552 parent_problem_ids=aae851f8 -->

**Name**: Metric measures a stand-in

**Description**: A metric scores a scripted judge, a mocked model or a canned answer instead of the real thing, so its number measures the plumbing around the thing and not the thing. A scripted judge that passes everything scores perfectly, and a decision built on the number has no evidence about the real thing behind it.

**Who has it**: Anyone choosing between alternatives by a metric, and the people who review the metric instead of the implementations.

**Significance**: Review by metric only works if the metric is real; a stand-in number looks like evidence and sends a person to adopt, or keep, the wrong implementation.

**Impediment**: A stand-in is the easy way to make a model-backed metric cheap, fast and repeatable, and a scripted run does test something real (the plumbing), so the number looks respectable.

**Workarounds**: Declaring the arm SIMULATED so the harness does not rank it as paid; unit tests of the plumbing. Neither stops a stand-in from being a solution's only metric.

**Solution ids**:
- [measurement-harness](optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [structure-check](structure/structure_check/RECORDS.md#structure-check) (Structure Check)

**Ideal ids**:
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-duplicate-solution

<!-- esoi-base: name=6578cc69 description=aba6c0d2 who_has_it=0e30c809 significance=1deded8a impediment=e9c3de07 constraints=554587d9 workarounds=50eff0d3 solution_ids=d96dea04 ideal_ids=62a48992 parent_problem_ids=4013cee1 -->

**Name**: Duplicate solution

**Description**: A new solution can duplicate an existing one, so two solutions do the same job and their alternatives do not compete on one metric.

**Who has it**: Anyone adding a solution to an intent, and the owner who keeps each job in one place.

**Significance**: Two solutions for one job split its measurements and double its upkeep, and neither shows which implementation is best.

**Impediment**: A solution is added for the task in front of its author, who rarely knows every solution already in the tree.

**Constraints**: A solution is new only when no sibling holds its purpose.

**Workarounds**: Reading the folders before adding one; asking the owner.

**Solution ids**:
- [spec-search](understanding/spec_search/RECORDS.md#spec-search) (Spec Search)

**Ideal ids**:
- [ideal-found-structure](understanding/local_application_index/RECORDS.md#ideal-found-structure) (Found structure)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-existing-solution-unused

<!-- esoi-base: name=831812b0 description=71ebc4b3 who_has_it=b1cd19ca significance=a6af2440 impediment=f87239b3 constraints=e5bcd5f9 workarounds=c86252eb solution_ids=6b704032 ideal_ids=b05b800b parent_problem_ids=4013cee1 -->

**Name**: Existing solution left unused

**Description**: An existing solution that serves part of a need can go unused because its purpose only partly overlaps the need, so work is rebuilt that the solution would have improved.

**Who has it**: Anyone building something that an existing solution partly serves, and the owner of that solution.

**Significance**: The solution misses the cases it was not shown, and a second way of doing the same thing grows beside it.

**Impediment**: A partial overlap of purpose is easy to miss when the need is described in other words than the solution's.

**Constraints**: The need and the solution's purpose are compared in the words of each record.

**Workarounds**: Asking a colleague; searching file names.

**Solution ids**:
- [solution-relevance](understanding/solution_relevance/RECORDS.md#solution-relevance) (Solution Relevance)

**Ideal ids**:
- [ideal-no-solution-skipped](understanding/solution_relevance/RECORDS.md#ideal-no-solution-skipped) (No relevant solution skipped)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-dependents-unaware-of-change

<!-- esoi-base: name=ca2b02e8 description=3d7dd545 who_has_it=9ec35c38 significance=355ff5b8 impediment=79094e5e constraints=df787329 workarounds=9fbdc568 solution_ids=ebae0942 ideal_ids=31cf60cb parent_problem_ids=4013cee1 -->

**Name**: Dependents unaware of a change

**Description**: A solution can change its definition or implementation without the solutions that depend on it being aware, so they keep assumptions that no longer hold.

**Who has it**: Owners of solutions that build on another, and the people who rely on them.

**Significance**: A dependent breaks or gives a wrong result at the moment of use, far from the change that caused it.

**Impediment**: A dependency is written in code or prose where little reads it back to the solution it names.

**Constraints**: A dependency is stated once, where it can be read in both directions.

**Workarounds**: Remembering who uses a solution; searching the code for its name.

**Solution ids**:
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assemble Parts by Name)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Effortless substitution)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-solution-misused

<!-- esoi-base: name=85c09862 description=43232bd8 who_has_it=343cc357 significance=00eb96d4 impediment=1241375c constraints=d25322fd workarounds=e44e8ce7 solution_ids=f0784809 ideal_ids=a874d6ad parent_problem_ids=4013cee1 -->

**Name**: Solution used where it does not fit

**Description**: A solution can be used for a case it was not defined for, so its result looks sound and is wrong for that case.

**Who has it**: People and agents who pick a solution for a use case, and those who rely on the result.

**Significance**: A mistaken use is found late, after its output has been built on.

**Impediment**: A solution is chosen by its name, and its exclusions are in records that were not read at the moment of choosing.

**Constraints**: A solution's exclusions are read against the use case before it is used.

**Workarounds**: Reading the solution's description; asking its owner.

**Solution ids**:
- [solution-consideration](understanding/solution_consideration/RECORDS.md#solution-consideration) (Solution Consideration)

**Ideal ids**:
- [ideal-each-solution-considered](understanding/solution_consideration/RECORDS.md#ideal-each-solution-considered) (Each solution considered on its own records)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-explicit-intent

<!-- esoi-base: name=a76e23d1 principle=5cc8fc7e state_description=1cf66af8 hints_of_measurement=2ad575ca problem_ids=d0d500e3 solution_ids=bd03d1bc -->

**Name**: Explicit intent

**Principle**: Every built part traces to the problems it addresses and the ideals it pursues.

**State description**: Opening any file, you can see which solution it serves, why that solution exists and what better would mean for it, without asking anyone.

**Hints of measurement**: Every file reaches a solution and every solution reaches a problem and an ideal.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)
- [prob-purposeless-oversized-code](structure/RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)
- [prob-review-not-recorded](structure/intent_registry/RECORDS.md#prob-review-not-recorded) (Who reviewed a record is not recorded)

**Solution ids**:
- [apply-esoi](#apply-esoi) (Apply ESOI to a Project)
- [esoi-understanding](#esoi-understanding) (Understanding)
- [esoi-structure](#esoi-structure) (Structure)
- [intent-registry](structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [ownership-map](structure/ownership_map/RECORDS.md#ownership-map) (Ownership Map)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### ideal-metric-chosen-defaults

<!-- esoi-base: name=4554c16e principle=543a7fa9 state_description=41fd8c67 hints_of_measurement=049f9392 problem_ids=fe211049 solution_ids=5406cb5c parent_ideal_ids=ade3d4a6 -->

**Name**: Metric-chosen defaults

**Principle**: The implementation that runs is the one the solution's authoritative metric ranks best.

**State description**: When an alternative measures better it becomes the default without debate; when results tie, the record says so and why the default was kept.

**Hints of measurement**: Every selected implementation is the measured winner or a declared tie.

**Problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](optimization/promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Winner not adopted)
- [prob-selection-default-kept-twice](runtime/implementation_selection/RECORDS.md#prob-selection-default-kept-twice) (Selection default kept twice)

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [leaderboard](optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [promote-the-winner](optimization/promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

**Parent ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)

### ideal-trustworthy-evidence

<!-- esoi-base: name=b60bfbae principle=3a3a362e state_description=c7b87ef9 hints_of_measurement=e3395bbf problem_ids=33177c7d solution_ids=a4d7a605 parent_ideal_ids=161e6357 -->

**Name**: Trustworthy evidence

**Principle**: Every number can be reproduced from the code and the cases that produced it, and only like is compared with like.

**State description**: Seeing a result, you know exactly what code and cases produced it and can rerun it; numbers live in one place and are never retyped.

**Hints of measurement**: Every result carries its commit and case hash on clean code, and no number appears outside the results.

**Problem ids**:
- [prob-measurements-untrusted](optimization/RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)
- [prob-one-run-decides-a-ranking](optimization/RECORDS.md#prob-one-run-decides-a-ranking) (One run decides a ranking)
- [prob-simulated-arm-false-loss](optimization/RECORDS.md#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)
- [prob-any-lead-replaces-the-selected-arm](optimization/RECORDS.md#prob-any-lead-replaces-the-selected-arm) (Any lead replaces the selected arm)

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [keep-metric-record](optimization/keep_metric_record/RECORDS.md#keep-metric-record) (Keep a Metric Record)
- [leaderboard](optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [measurement-harness](optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [structure-check](structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [public-evidence](optimization/when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Grade Public Evidence)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)

### ideal-effortless-substitution

<!-- esoi-base: name=cde52bd3 principle=c86052c7 state_description=38675dd7 hints_of_measurement=579c9eea problem_ids=40b1b61d solution_ids=47df29cb parent_ideal_ids=161e6357 -->

**Name**: Effortless substitution

**Principle**: Switching the implementation of a solution changes no code that depends on it.

**State description**: An operator or an embedding system picks a different implementation by name, and a mistyped name stops with the valid choices.

**Hints of measurement**: Switching needs no call-site edit and an unknown name always fails loudly.

**Problem ids**:
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Switching means editing code)
- [prob-swappable-needs-ceremony](runtime/RECORDS.md#prob-swappable-needs-ceremony) (Swappable needs ceremony)
- [prob-dependents-unaware-of-change](#prob-dependents-unaware-of-change) (Dependents unaware of a change)

**Solution ids**:
- [esoi-runtime](#esoi-runtime) (Runtime)
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assemble Parts by Name)
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)

### ideal-review-by-metric

<!-- esoi-base: name=4769c47a principle=c06161c7 state_description=1cfdb7bf hints_of_measurement=779ebb28 problem_ids=264c116c solution_ids=953af4f0 parent_ideal_ids=ade3d4a6 -->

**Name**: Optimized human value

**Principle**: An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.

**State description**: I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems. At the center is a component labeled metric, and all other components are solutions. A drive gear in the center of the metric component moves the whole system. I notice that outer edges of the metric's gear system are causing a connecting gear between the metric and a solution to get stuck, and I can easily slide gears around and change their speed and size. I change configurations of the metric's gears until it doesn't cause gears connecting components to get stuck. Then I notice I can move around components and create or remove components, and some solutions are built of connecting components surrounding an inner metric. I notice some gears in solutions that aren't making a difference and make changes to the gears to improve their contribution to the overall system. Then I find my perspective zooming out until I see the gear system inside a heart, and then zoom out further to see a body of connected gear components. I realize it's my own body.

**Hints of measurement**: Posterior probabilities of the likelihood of a normalized unit of value of the intent owner's contribution across all specifications and implementations' artifacts, move towards a higher ranking of metrics, with root metrics having the highest eventual value.

**Problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-review-needs-implementations](understanding/review_tracker/RECORDS.md#prob-review-needs-implementations) (Review needs implementations)
- [prob-winner-not-adopted](optimization/promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Winner not adopted)

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [promote-the-winner](optimization/promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)
- [review-tracker](understanding/review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Parent ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)

### ideal-faithful-measurement

<!-- esoi-base: name=30baa0d1 principle=05ef544d state_description=e22b067d hints_of_measurement=e2077dd1 problem_ids=cf415b61 solution_ids=f801c930 parent_ideal_ids=bb0687e8 -->

**Name**: Faithful measurement

**Principle**: What is measured is what ships.

**State description**: Every evaluation drives the live code path, so a better score means better behaviour for users.

**Hints of measurement**: Every measured implementation calls shipped code, and every case set can tell a broken implementation from a sound one.

**Problem ids**:
- [prob-evaluation-detached-from-shipped-code](optimization/measurement_harness/RECORDS.md#prob-evaluation-detached-from-shipped-code) (Evaluation detached from shipped code)
- [prob-measurements-untrusted](optimization/RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)
- [prob-simulated-arm-false-loss](optimization/RECORDS.md#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Solution ids**:
- [keep-metric-record](optimization/keep_metric_record/RECORDS.md#keep-metric-record) (Keep a Metric Record)
- [measurement-harness](optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [discriminating-cases](optimization/measurement_harness/discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating Cases)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

### ideal-declared-once

<!-- esoi-base: name=184f7b88 principle=b38b4e66 state_description=bc0317a8 hints_of_measurement=98a7720d problem_ids=f8d14142 solution_ids=baafc5d5 parent_ideal_ids=ade3d4a6 -->

**Name**: Declared once

**Principle**: Each fact is stated once, where it belongs, and every place that shows it agrees with it without anyone keeping a copy in step.

**State description**: Adding an alternative is writing it: the records, the measurement and the default know of it without retyping, and a person writes only what the code cannot say.

**Hints of measurement**: No decision is written in two files by hand, and what the code declares is in the records without being retyped.

**Problem ids**:
- [prob-records-copy-the-code](structure/intent_registry/specify_from_code/RECORDS.md#prob-records-copy-the-code) (Records copy the code)
- [prob-selection-default-kept-twice](runtime/implementation_selection/RECORDS.md#prob-selection-default-kept-twice) (Selection default kept twice)
- [prob-swappable-needs-ceremony](runtime/RECORDS.md#prob-swappable-needs-ceremony) (Swappable needs ceremony)

**Solution ids**:
- [assemble-by-name](runtime/assemble_by_name/RECORDS.md#assemble-by-name) (Assemble Parts by Name)
- [implementation-selection](runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)
- [specify-from-code](structure/intent_registry/specify_from_code/RECORDS.md#specify-from-code) (Specify from the Code)

**Parent ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)

## Solutions

### apply-esoi

<!-- esoi-base: name=8335cf4a description=9bc9893c purpose=28626db9 approach=1ca846e2 out_of_scope=0b68d4b2 measures_of_success=5fe030a4 milestones=b7ea5988 knowledge=55d8b8f1 parameters=7c1163b4 inputs=2ae96916 outputs=e6a50b22 effects=740a28d4 usage_notes=cb3ff700 problem_ids=9658c47c ideal_ids=afdfa7e4 metric_ids=ef266b58 interface_name=77bca628 implementations=7dff7d0e selected=fb41eb6d authoritative_metric_id=954550da delegates_to=140bedbf -->

> Chosen now: [Through the four containers](#apply-esoithrough-the-four-containers) (it is the one selected).

**Name**: Apply ESOI to a Project

**Description**: ESOI is a way to turn what someone means into a structure that keeps serving that meaning while both change. People and agents learn it and find their way around it; a project's records and code stay true and lean; evidence decides which way of doing each job is best; and that choice reaches the programs that run, without anyone rewriting them. A project can apply it with documents alone or add the tools, which check the records and move each selection to the measured winner.

**Purpose**: Turn a project's intent into specifications that are checked, measured and selected by metric, so the structure keeps evolving with the intent.

**Approach**: Start from plain documents and templates that anyone can fill in by hand (Understanding), then add checks (Structure), measurement and selection (Optimization) and the carrying of the choice into running programs (Runtime), so the records stay true to the intent.

**Out of scope**: Deciding what a project is for: that is the project's own top intent.

**Measures of success**: A newcomer applies ESOI from the documents alone with few questions, and a project's records pass the structure check. Standing conditions: A person or an agent can specify an intent, compare the alternatives of each solution by metric and let the best one be used, with every part reachable from the specifications.

**Milestones**: 1. Adoption effort: one recorded newcomer trial applying ESOI from the documents only, and one with the tools.

**Knowledge**:
- The author's skill: its definitions, the intent specification, the five specification templates and the principles. *(best guess; the solution's knowledge field of apply-esoi, migrated 2026-11-08)* <!-- k-apply-esoi-1 -->
- the adopters' experience. *(best guess; the solution's knowledge field of apply-esoi, migrated 2026-11-08)* <!-- k-apply-esoi-2 -->

**Parameters**: The project's own top intent, and which implementations of the building blocks to use.

**Inputs**: A project's intent, in its owner's words.

**Outputs**: Specifications for the project (an intent folder with its five record types), checks and metric results.

**Effects**: None beyond the files the project keeps.

**Usage notes**: Start from the documents and templates; add the Python tools where checks, measurement and selection should run by themselves.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)
- [prob-others-cannot-adopt](understanding/the_standard/RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)
- [ideal-adoptable-structure](understanding/the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

**Metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Adoption effort)
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: ApplyingEsoi

**Implementations**:
- [through-the-four-containers](#apply-esoithrough-the-four-containers) (Through the four containers)
- [documents-only](#apply-esoidocuments-only) (Documents only, applied by hand)

**Selected**: [through-the-four-containers](#apply-esoithrough-the-four-containers) (Through the four containers)

**Authoritative metric id**: [metric-adoption-effort](#metric-adoption-effort) (Adoption effort)

**Delegates to**:
- none

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

### esoi-understanding

<!-- esoi-base: name=6bec5244 description=6e5d8920 purpose=c481b0a7 approach=bbd321db out_of_scope=fcca9969 measures_of_success=862a2fd7 milestones=5b841e0c knowledge=18879ac3 parameters=f88af4b8 inputs=0286872d outputs=7ec1c255 effects=f9150805 usage_notes=40ebcd73 problem_ids=4013cee1 ideal_ids=afdfa7e4 metric_ids=e40a6d7a interface_name=6bec5244 implementations=04214cad selected=04214cad authoritative_metric_id=e40a6d7a delegates_to=2da691a4 change_driver=59e094f3 -->

> Chosen now: [How People and Agents Come to Apply ESOI](understanding/RECORDS.md#understanding) (it is the one selected).

**Name**: Understanding

**Description**: This is where ESOI meets people and agents. It holds the explanation and templates someone needs to start by hand, the order to work in, the published skill, the standing instructions that make an agent act by the principles, and the pages and searches that put the right records in front of a reader. It improves when the author refines what ESOI says or when readers need something different, even if no code changes.

**Purpose**: Bring ESOI to the people and agents who apply it, in the author's own words, and let each of them find, read and steer the part of a structure in front of them.

**Approach**: Compose the standard, the standing instructions for agents, the readable pages, the review tracker, the search and the local index, each measured and replaceable on its own. It stands apart from its siblings because its scores (adoption effort, steps followed, behaviour adherence, judge agreement, glanceability, review coverage, search correctness, index lookup) move when the author changes the skill or when readers need something different, even if no line of code changes; it is the only container whose metric is agreement with a person.

**Out of scope**: Keeping records true to the code; measuring alternatives and choosing between them; serving an implementation inside a running program.

**Measures of success**: A newcomer applies ESOI from what Understanding gives alone, an agent acts by the principles, and a reader finds the part of a project that bears on their work. Standing conditions: each part reports on a project in one read-only call.

**Milestones**: 1. The coherence of this container's intent: one paragraph and one diagram that explain its parts as the code builds them (metric-solution-coherence).

**Knowledge**:
- The author's skill and its principles. *(best guess; the solution's knowledge field of esoi-understanding, migrated 2026-11-08)* <!-- k-esoi-understanding-1 -->
- the documentation standard that `esoi docs check` enforces. *(best guess; the solution's knowledge field of esoi-understanding, migrated 2026-11-08)* <!-- k-esoi-understanding-2 -->

**Parameters**: The project folder.

**Inputs**: A project folder.

**Outputs**: One read-only report from each part: what each says about the project.

**Effects**: Reads the project's records and documents; writes nothing.

**Usage notes**: `esoi.run("esoi-understanding", ".")` returns the report of each part.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)
- [ideal-adoptable-structure](understanding/the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

**Metric ids**:
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: Understanding

**Implementations**:
- [understanding](understanding/RECORDS.md#understanding) (How People and Agents Come to Apply ESOI)

**Selected**: [understanding](understanding/RECORDS.md#understanding) (How People and Agents Come to Apply ESOI)

**Authoritative metric id**: [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Delegates to**:
- [esoi-structure](#esoi-structure) (Structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Runtime)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-structure

<!-- esoi-base: name=7203c2b3 description=81ed7607 purpose=9ac844d1 approach=da1b47e4 out_of_scope=3126252c measures_of_success=a513d103 milestones=5b841e0c knowledge=3b89e714 parameters=f88af4b8 inputs=0286872d outputs=624478d0 effects=e5f60373 usage_notes=4d032a90 problem_ids=5d94d254 ideal_ids=6c85cff0 metric_ids=e40a6d7a interface_name=624b82ed implementations=520cdb56 selected=520cdb56 authoritative_metric_id=e40a6d7a delegates_to=b9697668 change_driver=f0371d4d -->

> Chosen now: [A Project's Records and Code as One Structure](structure/RECORDS.md#structure) (it is the one selected).

**Name**: Structure

**Description**: This is the project's own form: the linked records, the template they follow, the map from every file to its purpose, the rules that keep it all in shape, and the budget that keeps the structure from costing more than it returns. It changes when the project's records, template or code change.

**Purpose**: Keep a project's records and code one true and lean structure that says why every part exists and improves itself where it falls short.

**Approach**: Compose the registry of records, the map from files to solutions, the structural check and the budget that keeps the structure proportionate. It stands apart from its siblings because its scores (record completeness, navigable records, template agreement, trace completeness, violation detection, cost against catches) move when a project's records, its template or its code change: a new file, a drifted row, a refined field.

**Out of scope**: Teaching ESOI and showing records to readers; measuring and selecting implementations; choosing at run time.

**Measures of success**: Every file reaches a solution, every record is complete and every link resolves both ways, and the structural check passes. Standing conditions: each part reports on a project in one read-only call.

**Milestones**: 1. The coherence of this container's intent: one paragraph and one diagram that explain its parts as the code builds them (metric-solution-coherence).

**Knowledge**:
- The intent template in the author's skill. *(best guess; the solution's knowledge field of esoi-structure, migrated 2026-11-08)* <!-- k-esoi-structure-1 -->
- requirements traceability practice. *(best guess; the solution's knowledge field of esoi-structure, migrated 2026-11-08)* <!-- k-esoi-structure-2 -->
- architecture tests and linters. *(best guess; the solution's knowledge field of esoi-structure, migrated 2026-11-08)* <!-- k-esoi-structure-3 -->

**Parameters**: The project folder.

**Inputs**: A project folder.

**Outputs**: One read-only report from each part: records counted, files unowned, findings by rule and the budget.

**Effects**: Reads the project's records and code; writes nothing.

**Usage notes**: `esoi.run("esoi-structure", ".")` returns the report of each part and whether the coherence gate passes.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](#prob-intent-lost-between-person-and-code) (Intent lost between person and code)
- [prob-purposeless-oversized-code](structure/RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)

**Ideal ids**:
- [ideal-explicit-intent](#ideal-explicit-intent) (Explicit intent)
- [ideal-purposeful-code](structure/RECORDS.md#ideal-purposeful-code) (Purposeful code)
- [ideal-self-evolving-structure](structure/structure_check/RECORDS.md#ideal-self-evolving-structure) (Self-evolving structure)

**Metric ids**:
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: Structuring

**Implementations**:
- [structure](structure/RECORDS.md#structure) (A Project's Records and Code as One Structure)

**Selected**: [structure](structure/RECORDS.md#structure) (A Project's Records and Code as One Structure)

**Authoritative metric id**: [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Delegates to**:
- [esoi-understanding](#esoi-understanding) (Understanding)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Runtime)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-optimization

<!-- esoi-base: name=b37f3bf2 description=ab2a492f purpose=9b4a516c approach=122a3b19 application_question=28d7bf1e out_of_scope=f3cb85bb measures_of_success=020ca4fe milestones=fa07d03f knowledge=079c4b11 tags=5bcba984 parameters=f88af4b8 inputs=50a6c91f outputs=8c37a741 effects=77b0bd19 usage_notes=20a2d61a problem_ids=ecdc89ab ideal_ids=7bbe1706 metric_ids=63a6b56f interface_name=18cdfeaa implementations=be92e94a selected=be92e94a authoritative_metric_id=31632b05 delegates_to=dabe0dce change_driver=fdf9ba08 -->

> Chosen now: [ESOI library's optimization tools](optimization/RECORDS.md#optimization) (it is the one selected).

**Name**: Pragmatic optimization

**Description**: Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. Components within a solution are solutions within an implementation that is a sub-intent, not different implementations playing different roles at the same time. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics; since metrics result in convergence, all solutions differ in authoritative metric, but this difference can be through parameters of the same metric solution. ESOI's library of tools supports the automation of all of these points.

**Purpose**: Scale the value of the intent owner's contributions.

**Approach**: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention.

**Application question**: What structure would pragmatically scale the value of the intent owner's contribution?

**Out of scope**: The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

**Measures of success**: The estimated efficiency of intent owner value provided through ESOI's structure.

**Milestones**:
1. All of 7 simulated AIs have measureable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines.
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

**Parameters**: The project folder.

**Inputs**: An intent owner, an intent

**Outputs**: The optimal fulfilling of the intent

**Effects**: Reads the project's records and results; writes nothing.

**Usage notes**: `esoi.run("esoi-optimization", ".")` returns the report of each part.

**Problem ids**:
- [prob-best-alternative-unknown](#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](optimization/RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

**Ideal ids**:
- [ideal-review-by-metric](#ideal-review-by-metric) (Optimized human value)
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](optimization/RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Metric ids**:
- [metric-intent-owner-value-efficiency](#metric-intent-owner-value-efficiency) (Intent owner value efficiency)
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: Optimizing

**Implementations**:
- [optimization](optimization/RECORDS.md#optimization) (ESOI library's optimization tools)

**Selected**: [optimization](optimization/RECORDS.md#optimization) (ESOI library's optimization tools)

**Authoritative metric id**: [metric-intent-owner-value-efficiency](#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Delegates to**:
- [esoi-structure](#esoi-structure) (Structure)
- [esoi-runtime](#esoi-runtime) (Runtime)
- [esoi-understanding](#esoi-understanding) (Understanding)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

### esoi-runtime

<!-- esoi-base: name=10931158 description=a01541a5 purpose=1d8e7689 approach=81fda9de out_of_scope=6785f775 measures_of_success=c14e559a milestones=5b841e0c knowledge=4009562e parameters=51fd5509 inputs=f431498b outputs=3f739db2 effects=10a3ee72 usage_notes=a3b6989c problem_ids=6b2c3d7d ideal_ids=31cf60cb metric_ids=e40a6d7a interface_name=01cac221 implementations=d92c6a81 selected=d92c6a81 authoritative_metric_id=e40a6d7a delegates_to=d265272f change_driver=82edf9a2 -->

> Chosen now: [ESOI Inside Other People's Running Code](runtime/RECORDS.md#runtime) (it is the one selected).

**Name**: Runtime

**Description**: This is ESOI inside programs that are running for someone. A program declares its alternatives where its code defines them; each call is served by the selected one; whole programs are assembled from named parts with their environment needs checked; and a system built on the library can show that it meets the library's standard and see how far behind it is.

**Purpose**: Carry ESOI into other people's running programs, so a better measurement changes what runs without anyone editing a call site.

**Approach**: Compose the selection of an implementation per call, the assembly of whole programs from named parts and the check of a consumer's system against the library. It stands apart from its siblings because its scores (resolution correctness, assembly cases, consumer soundness) move when the embedding programs, their environments or their pinned versions change, all outside this repository.

**Out of scope**: Deciding which implementation is best; keeping the records; teaching.

**Measures of success**: Every switch of an implementation works from configuration alone, a program is assembled from names, and a consumer sees how far its pins trail. Standing conditions: each part reports in one read-only call.

**Milestones**: 1. The coherence of this container's intent: one paragraph and one diagram that explain its parts as the code builds them (metric-solution-coherence).

**Knowledge**:
- Ports and adapters. *(best guess; the solution's knowledge field of esoi-runtime, migrated 2026-11-08)* <!-- k-esoi-runtime-1 -->
- plugin registries. *(best guess; the solution's knowledge field of esoi-runtime, migrated 2026-11-08)* <!-- k-esoi-runtime-2 -->
- dependency injection containers. *(best guess; the solution's knowledge field of esoi-runtime, migrated 2026-11-08)* <!-- k-esoi-runtime-3 -->
- lazy loading of optional dependencies. *(best guess; the solution's knowledge field of esoi-runtime, migrated 2026-11-08)* <!-- k-esoi-runtime-4 -->

**Parameters**: A solution id to show the parts on.

**Inputs**: A solution id.

**Outputs**: One read-only report from each part: the choice for the solution, the names it assembles and the ids a consumer knows.

**Effects**: Imports the chosen implementation lazily; writes nothing.

**Usage notes**: `esoi.run("esoi-runtime", "structure-check")` returns the report of each part.

**Problem ids**:
- [prob-switching-means-editing-code](#prob-switching-means-editing-code) (Switching means editing code)

**Ideal ids**:
- [ideal-effortless-substitution](#ideal-effortless-substitution) (Effortless substitution)

**Metric ids**:
- [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Interface name**: RuntimeServing

**Implementations**:
- [runtime](runtime/RECORDS.md#runtime) (ESOI Inside Other People's Running Code)

**Selected**: [runtime](runtime/RECORDS.md#runtime) (ESOI Inside Other People's Running Code)

**Authoritative metric id**: [metric-solution-coherence](#metric-solution-coherence) (Solution coherence)

**Delegates to**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-structure](#esoi-structure) (Structure)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### apply-esoi:documents-only

<!-- esoi-base: solution_id=c87117c2 name=ef4cd88d description=a5eb3b08 advantages=c6f3a4a5 disadvantages=9ca15c97 artifacts=3fdc84f4 uses_solution_ids=34704295 -->

**Solution id**: [apply-esoi](#apply-esoi) (Apply ESOI to a Project)

**Name**: Documents only, applied by hand

**Description**: Understanding alone: the same explanation, templates and steps, with records kept as documents, a sheet or a board by a person or an agent, and metrics read from whatever notes someone keeps. Nothing is installed.

**Advantages**: Needs no code or install, works in any place records can be written, and is the quickest start (the one-hour guide).

**Disadvantages**: Nothing checks the records, links drift unnoticed, and nothing selects the best implementation, so reviewers fall back to reading implementations.

**Artifacts**:
- [implementations/python/esoi/apply_esoi.py::DocumentsOnly](apply_esoi.py)

**Uses solution ids**:
- [esoi-understanding](#esoi-understanding) (Understanding)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### apply-esoi:through-the-four-containers

<!-- esoi-base: solution_id=c87117c2 name=995e5441 description=10984f43 advantages=039e1866 disadvantages=d01a4635 artifacts=104a911d uses_solution_ids=38ca7b3f -->

**Solution id**: [apply-esoi](#apply-esoi) (Apply ESOI to a Project)

**Name**: Through the four containers

**Description**: The root calls Understanding, Structure, Optimization and Runtime, each through its one-line entry, in the order the work happens: explanation and templates, steps and the author's skill, read by people and agents, with the esoi tools beside them. The records are checked on every change, alternatives are measured, and the implementation the metric ranks best is the one selected. The documents carry what a person must decide; the tools carry what can be checked.

**Advantages**: Records are checked rather than trusted, so humans need only review metrics (and can still add value to implementations); the documents still work for anyone who never installs the tools. Selected because: a declared decision pending measurement: with the tools the records are checked and the best implementation is selected by metric (principle 4), where documents only leave both to the reader

**Disadvantages**: The tools are Python and cost upkeep; a reader who skips the documents still builds records the tools cannot judge.

**Artifacts**:
- [implementations/python/esoi/apply_esoi.py::ThroughTheFourContainers](apply_esoi.py)

**Uses solution ids**:
- [esoi-understanding](#esoi-understanding) (Understanding)
- [esoi-structure](#esoi-structure) (Structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Runtime)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-adoption-effort

<!-- esoi-base: name=a43d780f purpose=cf98273e record=e46d8dc5 solution_ids=f368998a -->

**Name**: Adoption effort

**Purpose**: Steps and files needed for a newcomer, following only the standard, to add a passing solution or a passing new repository. It cannot yet separate the two ways of applying ESOI, from the documents only or with the tools, because no trial of either is recorded.

**Record**: The steps and files a newcomer needs, following only the standard, to add a passing solution or a passing new repository, noted per trial.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Apply ESOI to a Project)
- [the-standard](understanding/the_standard/RECORDS.md#the-standard) (The Standard)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals, Expiration, Command, Parent metric ids, Run policy ids.

### metric-solution-coherence

<!-- esoi-base: name=f09adaf9 purpose=0e1a8ed7 record=d1a6fa5b limitations=1b4d1387 solution_ids=83c8631e command=3c4131ac parent_metric_ids=954550da -->

**Name**: Solution coherence

**Purpose**: Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.

**Record**: Per intent, from `python3 -m esoi.structure.structure_check.coherence --json`: whether solution_coherence names every solution and states every uses edge in one sentence, the roots and the solutions no edge reaches, whether solution_diagram draws exactly the uses edges with what each passes, the share of uses edges with both ends in code that the code shows, the share of import edges between the intent's solutions that a uses path covers, the largest fan-out and the depth.

**Limitations**: Reads the selected implementation's uses only; the code evidence is an import, a named id or interface, or an Assembler over declared seats, not a proof that one part calls the other; whether the paragraph reads as one line of thought is left to a later model-judged stage, run only when a reader finds a passing paragraph unclear.

**Solution ids**:
- [apply-esoi](#apply-esoi) (Apply ESOI to a Project)
- [esoi-understanding](#esoi-understanding) (Understanding)
- [esoi-structure](#esoi-structure) (Structure)
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)
- [esoi-runtime](#esoi-runtime) (Runtime)

**Command**: python3 -m esoi.structure.structure_check.coherence --gate

**Parent metric ids**:
- [metric-adoption-effort](#metric-adoption-effort) (Adoption effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Run policy ids.

### metric-intent-owner-value-efficiency

<!-- esoi-base: name=69ceda95 purpose=07d48be6 record=fc993df2 limitations=9d2e39f1 cascading_conditionals=23f25ecd expiration=702e376a solution_ids=2d995142 cascading_conditionals_instruction=bb3b62f5 cascading_conditionals_pass=33eefb0d cascading_conditionals_when=be32b227 -->

**Name**: Intent owner value efficiency

**Purpose**: Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.

**Record**: The average normalized increase in intent fulfilment divided by the normalized resources spent by the intent owner, over all intent owners evaluated (each intent owner represented as average of multiple intents where applicable).

**Limitations**: Value and contribution are estimates, so the metric inherits the judgement of whoever estimates them. A simulated owner contributes differently from a person. Value that arrives after the measured period is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that each solution has one authoritative metric and that its best-scoring implementation is the one selected.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI intent owner pursues one intent with ESOI's structure and with the best available baseline.
  - **Pass**: The value is above the baseline's.
  - **When**: After the form tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AI intent owners do the same, stopping at the first failure, so the first seven passing is reached on the way.
  - **Pass**: All improve.
  - **When**: After one owner passes; extended beyond thirty where that is worth its cost before people are asked.
- seven-people [sample=sample:7 | real=yes | gate=all-pass | tier=5 | by=human]
  - **Instruction**: Seven people use ESOI's structure and indicate whether the efficiency and value of their contributions improved; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Pass**: All seven indicate improvement.
  - **When**: After thirty owners pass.
- study [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: A formal research study of thirty or more participants compares ESOI with top alternative frameworks.
  - **When**: After seven people pass.

**Expiration**: Results expire when the structure's standard changes how an intent owner contributes or how solutions are optimized; a tier's result otherwise stands.

**Solution ids**:
- [esoi-optimization](#esoi-optimization) (Pragmatic optimization)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.
