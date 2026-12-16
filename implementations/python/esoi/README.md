# esoi

Breadcrumb: [Top](../../../esoi/README.md) > esoi

Part of [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)

## Framework application (`apply-esoi`)

Establish ESOI as the root structure of any intent.

- Out of scope: What the intent is for: its owner decides that, and this solution begins once there is an intention to specify. It's also not what the framework does for an intent once it is established; this solution ends where ESOI is the intent's root structure.
- Delegates to: esoi-understanding, esoi-structure, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("apply-esoi", '.')`
- Selected implementation: ESOI library applied to every part (`through-the-four-containers`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/apply_esoi.py`](apply_esoi.py), [`implementations/python/esoi/esoi_selection.json`](esoi_selection.json), [`implementations/python/esoi/optimization/__init__.py`](optimization/__init__.py), [`implementations/python/esoi/optimization/keep_metric_record/__init__.py`](optimization/keep_metric_record/__init__.py), [`implementations/python/esoi/optimization/leaderboard/__init__.py`](optimization/leaderboard/__init__.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/__init__.py`](optimization/leaderboard/parent_confirmation/__init__.py), [`implementations/python/esoi/optimization/leaderboard/second_reading/__init__.py`](optimization/leaderboard/second_reading/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/__init__.py`](optimization/measurement_harness/__init__.py) and 86 more

### Top implementations of Framework application

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Application effort. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Pragmatic understanding (`esoi-understanding`)

Convey the intent owner's meaning to all who carry out the intent.

- Out of scope: The content of any particular intent; this solution is how an intent is specified and understood, not what is intended. It's also not agreement with the intent: an intent that is understood may or may not be worthwhile.
- Delegates to: esoi-structure, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-understanding", '.')`
- Selected implementation: ESOI library's understanding tools (`understanding`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/understanding/flow.py`](understanding/flow.py), [`implementations/python/esoi/understanding/interface.py`](understanding/interface.py)

### Top implementations of Pragmatic understanding

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Intent fidelity. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Evolvable structure (`esoi-structure`)

Provide every intent a stable foundation that evolves with it.

- Out of scope: What fills the structure; this solution is the form that specifications and their connections take, not what any of them say. It's also not structure for its own sake: where the disadvantages of a structure outweigh its advantages for a purpose, less is applied.
- Delegates to: esoi-understanding, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-structure", '.')`
- Selected implementation: ESOI library's structure tools (`structure`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/flow.py`](structure/flow.py), [`implementations/python/esoi/structure/interface.py`](structure/interface.py)

### Top implementations of Evolvable structure

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Evolvability. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Pragmatic optimization (`esoi-optimization`)

Scale the value of the intent owner's contributions.

- Out of scope: The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.
- Delegates to: esoi-structure, esoi-runtime, esoi-understanding
- Entry call: `esoi.run("esoi-optimization", '.')`
- Selected implementation: ESOI library's optimization tools (`optimization`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/flow.py`](optimization/flow.py), [`implementations/python/esoi/optimization/interface.py`](optimization/interface.py)

### Top implementations of Pragmatic optimization

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Intent owner value efficiency. Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Adaptable operation (`esoi-runtime`)

Deliver every improvement to all who depend on a solution.

- Out of scope: The interfaces and implementations themselves; this solution is how they connect in operation. It's also not the decision of which implementation is best, in general or for a context: each solution's metric decides that, and this solution ensures that what is decided is what is used.
- Delegates to: esoi-optimization, esoi-structure
- Entry call: `esoi.run("esoi-runtime", 'structure-check')`
- Selected implementation: ESOI library's operation tools (`runtime`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/runtime/flow.py`](runtime/flow.py), [`implementations/python/esoi/runtime/interface.py`](runtime/interface.py)

### Top implementations of Adaptable operation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Contribution reach. Ensures an improvement to a solution benefits all who depend on it, without them changing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Application effort (`measure-adoption-effort`)

Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Intent fidelity (`measure-intent-fidelity`)

Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Evolvability (`measure-evolvability`)

Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Intent owner value efficiency (`measure-intent-owner-value-efficiency`)

Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Contribution reach (`measure-contribution-reach`)

Ensures an improvement to a solution benefits all who depend on it, without them changing.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Coherence accuracy (`measure-solution-coherence`)

Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [ESOI library's optimization tools](optimization/README.md) (sub-intent): The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision.
- [ESOI library's operation tools](runtime/README.md) (sub-intent): Each use of a solution is served the best implementation for its context, with no change to what depends on it, and every dependence stays sound as implementations change.
- [ESOI library's structure tools](structure/README.md) (sub-intent): Every intent stands on a network of specifications that keeps the benefit of what is built as the intent changes, shows its next highest priority improvement, and improves by its own metrics.
- [ESOI library's understanding tools](understanding/README.md) (sub-intent): An intent is understood as its owner means it by everyone who carries it out.
- [Alternative exploration](optimization/alternative_exploration/README.md) (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- [Exploration yield](optimization/alternative_exploration/README.md) (solution with implementations): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- [Measured improvement](optimization/keep_metric_record/README.md) (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- [Improvement accounting](optimization/keep_metric_record/README.md) (solution with implementations): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.
- [Cascading comparison](optimization/leaderboard/README.md) (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- [Determination accuracy](optimization/leaderboard/README.md) (solution with implementations and parts below it): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.
- [Real measurement](optimization/measurement_harness/README.md) (solution with implementations and parts below it): Measure every implementation as it is truly used.
- [Measurement fidelity](optimization/measurement_harness/README.md) (solution with implementations and parts below it): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- [Metric refinement](optimization/metric_refinement/README.md) (solution with implementations and parts below it): Refine each metric toward what its intent owner values.
- [Owner representation](optimization/metric_refinement/README.md) (solution with implementations and parts below it): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
- [Automatic promotion](optimization/promote_the_winner/README.md) (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- [Promotion soundness](optimization/promote_the_winner/README.md) (solution with implementations): Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it.
- [Measurement policy](optimization/when_metrics_are_run/README.md) (solution with implementations and parts below it): Spend measurement only where what it teaches is worth its cost.
- [Measurement worth](optimization/when_metrics_are_run/README.md) (solution with implementations and parts below it): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.
- [Assembly by interface](runtime/assemble_by_name/README.md) (solution with implementations): Compose any system from parts that depend only on each other's interfaces.
- [Assembly soundness](runtime/assemble_by_name/README.md) (solution with implementations): Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.
- [Dependent verification](runtime/consumer_check/README.md) (solution with implementations): Show every system built on another's solutions whether its dependence on them is sound.
- [Verification fidelity](runtime/consumer_check/README.md) (solution with implementations): Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.
- [Contextual selection](runtime/implementation_selection/README.md) (solution with implementations): Serve every use of a solution with the implementation decided as best for its context.
- [Selection fidelity](runtime/implementation_selection/README.md) (solution with implementations): Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.
- [Intent registry](structure/intent_registry/README.md) (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- [Network wholeness](structure/intent_registry/README.md) (solution with implementations and parts below it): Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole.
- [Specification navigability](structure/intent_registry/README.md) (solution with implementations and parts below it): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.
- [Solution adoption](structure/library_adoption/README.md) (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- [Adoption clarity](structure/library_adoption/README.md) (solution with implementations): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.
- [Purpose map](structure/ownership_map/README.md) (solution with implementations): Give every part of what is built a known purpose.
- [Trace completeness](structure/ownership_map/README.md) (solution with implementations): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.
- [Structure weighing](structure/structure_budget/README.md) (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- [Structure return for cost](structure/structure_budget/README.md) (solution with implementations): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- [Structure check](structure/structure_check/README.md) (solution with implementations): Keep a structure true to its own rules as it changes.
- [Departure detection](structure/structure_check/README.md) (solution with implementations): Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.
- [Verification time](structure/structure_check/README.md) (solution with implementations): Ensures verifying a structure stays quick enough that it is run on every change.
- [Division quality](structure/structure_quality/README.md) (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.
- [Division quality agreement](structure/structure_quality/README.md) (solution with implementations): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.
- [Approach choice](understanding/approach_choice/README.md) (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- [Approach choice quality](understanding/approach_choice/README.md) (solution with implementations): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- [ESOI applied to AI behaviour](understanding/esoi_for_ai/README.md) (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- [Behaviour adherence](understanding/esoi_for_ai/README.md) (solution with implementations and parts below it): Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,.
- [Intent orientation](understanding/local_application_index/README.md) (solution with implementations): Orient those who carry out intents to where each intent is specified.
- [Orientation accuracy](understanding/local_application_index/README.md) (solution with implementations): Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.
- [Readable specifications](understanding/readable_specs/README.md) (solution with implementations): Display an intent specification for people to understand at a glance.
- [Page fidelity](understanding/readable_specs/README.md) (solution with implementations): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.
- [Understanding at a glance](understanding/readable_specs/README.md) (solution with implementations): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next.
- [Remote copy sync](understanding/remote_copy_sync/README.md) (solution with implementations): Let people correct an intent specification in the system where they already work.
- [Sync fidelity](understanding/remote_copy_sync/README.md) (solution with implementations): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
- [Review tracker](understanding/review_tracker/README.md) (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- [Review coverage](understanding/review_tracker/README.md) (solution with implementations): Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.
- [Solution consideration](understanding/solution_consideration/README.md) (solution with implementations): Inform every judgement about a solution with what that solution has already learned.
- [Consideration soundness](understanding/solution_consideration/README.md) (solution with implementations): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.
- [Metric fit](understanding/solution_consideration/README.md) (solution with implementations): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- [Solution relevance](understanding/solution_relevance/README.md) (solution with implementations): Identify every solution a matter concerns.
- [Relevance completeness](understanding/solution_relevance/README.md) (solution with implementations): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.
- [Specification search](understanding/spec_search/README.md) (solution with implementations and parts below it): Bring each reader the specifications that bear on their task.
- [Search relevance](understanding/spec_search/README.md) (solution with implementations and parts below it): Ensures each reader receives the specifications that bear on their task, and an indication when none do.
- [Specification correction](understanding/specification_correction/README.md) (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- [Specification editability](understanding/specification_correction/README.md) (solution with implementations): Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.
- [Specification writing](understanding/specification_writing/README.md) (solution with implementations): Represent the intent owner's meaning exactly in every specification.
- [Specification quality](understanding/specification_writing/README.md) (solution with implementations): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
- [Framework guidance](understanding/the_standard/README.md) (solution with implementations and parts below it): Enable anyone to apply ESOI without its author.
- [Guidance sufficiency](understanding/the_standard/README.md) (solution with implementations and parts below it): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Framework application<br/><i>apply-esoi</i>"]
    s1["Pragmatic understanding<br/><i>esoi-understanding</i>"]
    s2["Evolvable structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Adaptable operation<br/><i>esoi-runtime</i>"]
    s1 -->|"The intent specification, understood as its owner means it"| s0
    s2 -->|"A network in which every specification and everything implemented has its place"| s0
    s3 -->|"The current best implementations of intent solutions"| s0
    s4 -->|"The implementation selected as best, in use by all who depend on the solution"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Documentation applied by hand | `apply-esoi:documents-only` | The intent owner, or an AI on their behalf, establishes the framework by following its guidance and filling in its specification templates. Only Pragmatic understanding is used as built; the rest of the framework is kept by hand in the intent specification, which is the structure that what is built is placed under, the place where each comparison of alternatives is written down, and the statement of which implementation those who depend on a solution are to use. Specifications are kept wherever the intent already keeps its writing, and no tool is required. | [`apply_esoi.py`](apply_esoi.py) |  |
| ESOI library applied to every part | `apply-esoi:through-the-four-containers` | The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. | [`apply_esoi.py`](apply_esoi.py) | selected |

## Metrics

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Coherence accuracy (`metric-solution-coherence`): Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented.

## Problems

- Intent lost in translation (`prob-intent-lost-between-person-and-code`): An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- Missing root structure (`prob-structure-reinvented`): An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- Short-lived work (`prob-work-does-not-last`): What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- Unseen dependencies (`prob-dependents-unaware-of-change`): Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is applied to a case it was not meant for.

## Ideals

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- Rooted intention (`ideal-adoptable-structure`): An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- Lasting progress (`ideal-lasting-progress`): Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- Self-sustaining progress (`ideal-self-evolving-structure`): Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- Leveraged structure (`ideal-declared-once`): Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.

## Where to go next

- Intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)
- Down: [implementations/python/esoi/optimization/alternative_exploration](optimization/alternative_exploration/README.md)
- Down: [implementations/python/esoi/optimization/keep_metric_record](optimization/keep_metric_record/README.md)
- Down: [implementations/python/esoi/optimization/leaderboard](optimization/leaderboard/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness](optimization/measurement_harness/README.md)
- Down: [implementations/python/esoi/optimization/metric_refinement](optimization/metric_refinement/README.md)
- Down: [implementations/python/esoi/optimization/promote_the_winner](optimization/promote_the_winner/README.md)
- Down: [implementations/python/esoi/optimization/when_metrics_are_run](optimization/when_metrics_are_run/README.md)
- Down: [implementations/python/esoi/runtime/assemble_by_name](runtime/assemble_by_name/README.md)
- Down: [implementations/python/esoi/runtime/consumer_check](runtime/consumer_check/README.md)
- Down: [implementations/python/esoi/runtime/implementation_selection](runtime/implementation_selection/README.md)
- Down: [implementations/python/esoi/structure/intent_registry](structure/intent_registry/README.md)
- Down: [implementations/python/esoi/structure/library_adoption](structure/library_adoption/README.md)
- Down: [implementations/python/esoi/structure/ownership_map](structure/ownership_map/README.md)
- Down: [implementations/python/esoi/structure/structure_budget](structure/structure_budget/README.md)
- Down: [implementations/python/esoi/structure/structure_check](structure/structure_check/README.md)
- Down: [implementations/python/esoi/structure/structure_quality](structure/structure_quality/README.md)
- Down: [implementations/python/esoi/understanding/approach_choice](understanding/approach_choice/README.md)
- Down: [implementations/python/esoi/understanding/esoi_for_ai](understanding/esoi_for_ai/README.md)
- Down: [implementations/python/esoi/understanding/local_application_index](understanding/local_application_index/README.md)
- Down: [implementations/python/esoi/understanding/readable_specs](understanding/readable_specs/README.md)
- Down: [implementations/python/esoi/understanding/remote_copy_sync](understanding/remote_copy_sync/README.md)
- Down: [implementations/python/esoi/understanding/review_tracker](understanding/review_tracker/README.md)
- Down: [implementations/python/esoi/understanding/solution_consideration](understanding/solution_consideration/README.md)
- Down: [implementations/python/esoi/understanding/solution_relevance](understanding/solution_relevance/README.md)
- Down: [implementations/python/esoi/understanding/spec_search](understanding/spec_search/README.md)
- Down: [implementations/python/esoi/understanding/specification_correction](understanding/specification_correction/README.md)
- Down: [implementations/python/esoi/understanding/specification_writing](understanding/specification_writing/README.md)
- Down: [implementations/python/esoi/understanding/the_standard](understanding/the_standard/README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
