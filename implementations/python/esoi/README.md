# esoi

Breadcrumb: [Top](../../../esoi/README.md) > esoi

Part of [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)

## Framework application (`apply-esoi`)

Establish ESOI as the root structure of any intent.

- Out of scope: What the intent is for; the intent owner decides that, and this solution begins once there is an intent to specify. It's also not a one-time setup: application continues as the intent and its structure evolve together.
- Entry call: `esoi.run("apply-esoi", '.')`
- Selected implementation: ESOI library applied throughout (`through-the-four-containers`)
- Metric: Application effort, Solution coherence
- Implemented by: [`implementations/python/esoi/apply_esoi.py`](apply_esoi.py), [`implementations/python/esoi/esoi_selection.json`](esoi_selection.json), [`implementations/python/esoi/optimization/__init__.py`](optimization/__init__.py), [`implementations/python/esoi/optimization/keep_metric_record/__init__.py`](optimization/keep_metric_record/__init__.py), [`implementations/python/esoi/optimization/leaderboard/__init__.py`](optimization/leaderboard/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/__init__.py`](optimization/measurement_harness/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/__init__.py`](optimization/measurement_harness/discriminating_cases/__init__.py), [`implementations/python/esoi/optimization/promote_the_winner/__init__.py`](optimization/promote_the_winner/__init__.py) and 79 more

### Top implementations of Framework application

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Application effort. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Pragmatic understanding (`esoi-understanding`)

Convey the intent owner's meaning to all who carry out the intent.

- Out of scope: The content of any particular intent; this solution is how an intent is specified and understood, not what is intended. It's also not agreement with the intent: an intent that is understood may or may not be worthwhile.
- Delegates to: esoi-structure, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-understanding", '.')`
- Selected implementation: ESOI library's understanding tools (`understanding`)
- Metric: Intent fidelity, Solution coherence
- Implemented by: [`implementations/python/esoi/understanding/flow.py`](understanding/flow.py), [`implementations/python/esoi/understanding/interface.py`](understanding/interface.py)

### Top implementations of Pragmatic understanding

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Intent fidelity. Ensures those who carry out an intent act as its owner would, from the intent specification alone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Root structure (`esoi-structure`)

Provide every intent a stable foundation that evolves with it.

- Out of scope: What fills the structure; this solution is the form that specifications and their connections take, not what any of them say. It's also not structure for its own sake: where the disadvantages of a structure outweigh its advantages for a purpose, less is applied.
- Delegates to: esoi-understanding, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-structure", '.')`
- Selected implementation: ESOI library's structure tools (`structure`)
- Metric: Evolvability, Solution coherence
- Implemented by: [`implementations/python/esoi/structure/flow.py`](structure/flow.py), [`implementations/python/esoi/structure/interface.py`](structure/interface.py)

### Top implementations of Root structure

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Evolvability. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Pragmatic optimization (`esoi-optimization`)

Scale the value of the intent owner's contributions.

- Out of scope: The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.
- Delegates to: esoi-structure, esoi-runtime, esoi-understanding
- Entry call: `esoi.run("esoi-optimization", '.')`
- Selected implementation: ESOI library's optimization tools (`optimization`)
- Metric: Intent owner value efficiency, Solution coherence
- Implemented by: [`implementations/python/esoi/optimization/flow.py`](optimization/flow.py), [`implementations/python/esoi/optimization/interface.py`](optimization/interface.py)

### Top implementations of Pragmatic optimization

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Intent owner value efficiency. Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Adaptable operation (`esoi-runtime`)

Deliver every improvement to all who depend on a solution.

- Out of scope: The interfaces and implementations themselves; this solution is how they connect in operation. It's also not assurance that a selected implementation is good, only that what is selected is what is used.
- Delegates to: esoi-optimization, esoi-structure
- Entry call: `esoi.run("esoi-runtime", 'structure-check')`
- Selected implementation: ESOI library's runtime tools (`runtime`)
- Metric: Contribution reach, Solution coherence
- Implemented by: [`implementations/python/esoi/runtime/flow.py`](runtime/flow.py), [`implementations/python/esoi/runtime/interface.py`](runtime/interface.py)

### Top implementations of Adaptable operation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Contribution reach. Ensures an improvement to a solution benefits all who depend on it, without them changing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [ESOI library's optimization tools](optimization/README.md) (sub-intent): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- [ESOI library's runtime tools](runtime/README.md) (sub-intent): Projects continuously use the best implementations without having to change what depends on them.
- [ESOI library's structure tools](structure/README.md) (sub-intent): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- [ESOI library's understanding tools](understanding/README.md) (sub-intent): Documentation ensures that an intent is optimally carried out.
- [Keep a Metric Record](optimization/keep_metric_record/README.md) (solution with implementations): Keep the relevant metric's value before and after each piece of work, so the change can be judged later.
- [Implementation Leaderboard](optimization/leaderboard/README.md) (solution with implementations): Decide from recorded results which implementation is best, or whether they tie.
- [Measurement Harness](optimization/measurement_harness/README.md) (solution with implementations and parts below it): Run each implementation against its solution's cases through the shipped code, and record each result with its provenance.
- [Promote the Winner](optimization/promote_the_winner/README.md) (solution with implementations): Switch the selection to the rival that clearly wins on the solution's own metric, with the evidence recorded, or propose it when a person must approve.
- [When Metrics Are Run](optimization/when_metrics_are_run/README.md) (solution with implementations and parts below it): Decide when each metric is run, in what stages, with what limit, who approves the spend, and when its result stops counting.
- [Assemble Parts by Name](runtime/assemble_by_name/README.md) (solution with implementations): Build a program's parts from validated names in dependency order, so each part depends on a solution and never on one implementation, and check what each needs from its environment.
- [Consumer Check](runtime/consumer_check/README.md) (solution with implementations): Let a system built on the library show which library solution each part serves, score its parts on the library's cases by building on the library's metric, and see how far its pins trail.
- [Implementation Selection](runtime/implementation_selection/README.md) (solution with implementations): Choose which implementation serves a call, by a per-call name, an override, the environment, the lock or the recorded default, and refuse an unknown name by listing the valid choices.
- [Intent Registry](structure/intent_registry/README.md) (solution with implementations and parts below it): Record every problem, ideal, solution, implementation and metric of a project as linked records that people and checks both read, and that a person can change one field at a time.
- [Library Adoption](structure/library_adoption/README.md) (solution with implementations): Let a repository refer to a solution that another library's records define, and tell the adopted, the specialized and its own solutions apart, so no job is described twice.
- [Ownership Map](structure/ownership_map/README.md) (solution with implementations): Assign every file to exactly one component and every component to the solutions it serves, so code with no purpose cannot hide.
- [Structure Budget](structure/structure_budget/README.md) (solution with implementations): Keep the structure's own cost in view: admit a rule, record or sub-intent only with what it prevents, and prune what stops paying.
- [Structure Check](structure/structure_check/README.md) (solution with implementations): Run every structural rule on each change and report each finding by rule and path with its next action, quickly enough that nobody skips it.
- [Structure Quality](structure/structure_quality/README.md) (solution with implementations): Measure how well a project divides its work into solutions and parts, as one balanced number with the worst offenders named, before and after code exists.
- [ESOI Applied to AI Behaviour](understanding/esoi_for_ai/README.md) (solution with implementations and parts below it): Make an AI agent act by the evolvable-structure principles when designing, building, writing and advising.
- [Local ESOI Index](understanding/local_application_index/README.md) (solution with implementations): Find which projects ESOI is applied to, how they relate and where to look first in each.
- [Readable Records](understanding/readable_records/README.md) (solution with implementations): Give every intent folder a page, made from its records, that says at a glance what the intent is and how its parts fit, and a page of the whole records that a person reads, follows links through and edits.
- [Remote Copy Sync](understanding/remote_copy_sync/README.md) (solution with implementations): Keep the records of one intent in step, both ways, with a copy that people edit in another system.
- [Review Tracker](understanding/review_tracker/README.md) (solution with implementations): Put the whole intent network and its current results in front of a reviewer, and carry their edits back to the records.
- [Solution Consideration](understanding/solution_consideration/README.md) (solution with implementations): Give each relevant solution its own consideration, with a prompt formed from the records it connects to, for any pass of AI that judges work against it.
- [Solution Relevance](understanding/solution_relevance/README.md) (solution with implementations): Name, for any change, candidate or request, the solutions that need their own consideration, so none is skipped.
- [Spec Search](understanding/spec_search/README.md) (solution with implementations): Find the records, standards and product items that a request concerns, cheapest first, each with the records it links to.
- [Specification Writing](understanding/specification_writing/README.md) (solution with implementations): Help any writer of specifications, an AI above all, say exactly what the owner means, briefly, so a reader can act on it alone.
- [The Standard](understanding/the_standard/README.md) (solution with implementations and parts below it): Teach anyone, person or AI, how a solution is shaped and how a project adopts it, with explanation and fill-in templates that need no code.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Framework application<br/><i>apply-esoi</i>"]
    s1["Pragmatic understanding<br/><i>esoi-understanding</i>"]
    s2["Root structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Adaptable operation<br/><i>esoi-runtime</i>"]
    s1 -->|"The intent as its owner means it, understood by all who carry it out"| s0
    s2 -->|"A consistent structure in which the intent and what is built from it evolve"| s0
    s3 -->|"The optimal fulfilling of the intent"| s0
    s4 -->|"Each improvement in use by all who depend on the solution"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Documentation applied by hand | `apply-esoi:documents-only` | The intent owner, or an AI on their behalf, specifies the intent by filling in ESOI's specification templates as its documentation guides, and applies understanding, structure, optimization and operation as practices. Specifications are kept wherever the intent already keeps its writing, and metrics are judged and recorded by whoever does the work. Nothing is installed. | [`apply_esoi.py`](apply_esoi.py) |  |
| ESOI library applied throughout | `apply-esoi:through-the-four-containers` | The intent is specified from the same documentation and specification templates, and the open-source ESOI library carries out what can be automated in each part of the framework. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. The documentation carries what a person decides; the library carries what can be verified and repeated. | [`apply_esoi.py`](apply_esoi.py) | selected |

## Metrics

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone.
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Solution coherence (`metric-solution-coherence`): Ensures the solutions of every intent are explained as one coherent whole that matches how they truly connect.

## Problems

- Intent lost in translation (`prob-intent-lost-between-person-and-code`): An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- Structure reinvented (`prob-structure-reinvented`): Each system and intent designs its own way to hold its purpose and judge its work, so what is learned in one does not carry to another.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): A contribution benefits only the place where it was made, while others who could benefit must each discover it and change what they do.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged where it could serve, such as where its purpose partially overlaps a need.
- Dependents unaware of change (`prob-dependents-unaware-of-change`): A solution's definition or implementation changes, and the solutions that need to change as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is used for a use case it should not be used for.

## Ideals

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.
- Consistent structure (`ideal-adoptable-structure`): A consistent structure, applied across systems and contexts, is a source of truth through which what is learned in one place benefits every other. A structure serves longest when it balances what is stable with what is changeable for its purpose.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. Where solutions depend on each other's interfaces and not on how each is carried out, one contribution benefits all who depend on it.
- Self-evolving structure (`ideal-self-evolving-structure`): A structure that makes clear how it can improve, and what its next highest priority improvement is, continues to progress without waiting for instruction. Progress over time comes from iterating on the same things.
- Leveraged structure (`ideal-declared-once`): What already exists is the most valuable material for what comes next, when it is known where it is useful and where it is not. Effort that builds on existing structure compounds, effort that duplicates it divides, and what is built upon stays sound while those who depend on it are aware of its changes.

## Where to go next

- Intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)
- Down: [implementations/python/esoi/optimization/keep_metric_record](optimization/keep_metric_record/README.md)
- Down: [implementations/python/esoi/optimization/leaderboard](optimization/leaderboard/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness](optimization/measurement_harness/README.md)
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
- Down: [implementations/python/esoi/understanding/esoi_for_ai](understanding/esoi_for_ai/README.md)
- Down: [implementations/python/esoi/understanding/local_application_index](understanding/local_application_index/README.md)
- Down: [implementations/python/esoi/understanding/readable_records](understanding/readable_records/README.md)
- Down: [implementations/python/esoi/understanding/remote_copy_sync](understanding/remote_copy_sync/README.md)
- Down: [implementations/python/esoi/understanding/review_tracker](understanding/review_tracker/README.md)
- Down: [implementations/python/esoi/understanding/solution_consideration](understanding/solution_consideration/README.md)
- Down: [implementations/python/esoi/understanding/solution_relevance](understanding/solution_relevance/README.md)
- Down: [implementations/python/esoi/understanding/spec_search](understanding/spec_search/README.md)
- Down: [implementations/python/esoi/understanding/specification_writing](understanding/specification_writing/README.md)
- Down: [implementations/python/esoi/understanding/the_standard](understanding/the_standard/README.md)
- Repository: [top README](../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
