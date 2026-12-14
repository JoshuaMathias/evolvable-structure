# esoi

Breadcrumb: [Top](../../../esoi/README.md) > esoi

Part of [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)

## Apply ESOI to a Project (`apply-esoi`)

Turn a project's intent into specifications that are checked, measured and selected by metric, so the structure keeps evolving with the intent.

- Out of scope: Deciding what a project is for: that is the project's own top intent.
- Entry call: `esoi.run("apply-esoi", '.')`
- Selected implementation: Through the four containers (`through-the-four-containers`)
- Metric: Adoption effort, Solution coherence
- Implemented by: [`implementations/python/esoi/apply_esoi.py`](apply_esoi.py), [`implementations/python/esoi/esoi_selection.json`](esoi_selection.json), [`implementations/python/esoi/optimization/__init__.py`](optimization/__init__.py), [`implementations/python/esoi/optimization/keep_metric_record/__init__.py`](optimization/keep_metric_record/__init__.py), [`implementations/python/esoi/optimization/leaderboard/__init__.py`](optimization/leaderboard/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/__init__.py`](optimization/measurement_harness/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/__init__.py`](optimization/measurement_harness/discriminating_cases/__init__.py), [`implementations/python/esoi/optimization/promote_the_winner/__init__.py`](optimization/promote_the_winner/__init__.py) and 79 more

### Top implementations of Apply ESOI to a Project

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Adoption effort. Steps and files needed for a newcomer, following only the standard, to add a passing solution or a passing new repository.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Understanding (`esoi-understanding`)

Bring ESOI to the people and agents who apply it, in the author's own words, and let each of them find, read and steer the part of a structure in front of them.

- Out of scope: Keeping records true to the code; measuring alternatives and choosing between them; serving an implementation inside a running program.
- Delegates to: esoi-structure, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-understanding", '.')`
- Selected implementation: How People and Agents Come to Apply ESOI (`understanding`)
- Metric: Solution coherence
- Implemented by: [`implementations/python/esoi/understanding/flow.py`](understanding/flow.py), [`implementations/python/esoi/understanding/interface.py`](understanding/interface.py)

### Top implementations of Understanding

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Solution coherence. Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Structure (`esoi-structure`)

Keep a project's records and code one true and lean structure that says why every part exists and improves itself where it falls short.

- Out of scope: Teaching ESOI and showing records to readers; measuring and selecting implementations; choosing at run time.
- Delegates to: esoi-understanding, esoi-optimization, esoi-runtime
- Entry call: `esoi.run("esoi-structure", '.')`
- Selected implementation: A Project's Records and Code as One Structure (`structure`)
- Metric: Solution coherence
- Implemented by: [`implementations/python/esoi/structure/flow.py`](structure/flow.py), [`implementations/python/esoi/structure/interface.py`](structure/interface.py)

### Top implementations of Structure

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Solution coherence. Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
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

**How it is scored:** Solution coherence. Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Runtime (`esoi-runtime`)

Carry ESOI into other people's running programs, so a better measurement changes what runs without anyone editing a call site.

- Out of scope: Deciding which implementation is best; keeping the records; teaching.
- Delegates to: esoi-optimization, esoi-structure
- Entry call: `esoi.run("esoi-runtime", 'structure-check')`
- Selected implementation: ESOI Inside Other People's Running Code (`runtime`)
- Metric: Solution coherence
- Implemented by: [`implementations/python/esoi/runtime/flow.py`](runtime/flow.py), [`implementations/python/esoi/runtime/interface.py`](runtime/interface.py)

### Top implementations of Runtime

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Solution coherence. Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [ESOI library's optimization tools](optimization/README.md) (sub-intent): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- [ESOI Inside Other People's Running Code](runtime/README.md) (sub-intent): Projects continuously use the best implementations without having to change what depends on them.
- [A Project's Records and Code as One Structure](structure/README.md) (sub-intent): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- [How People and Agents Come to Apply ESOI](understanding/README.md) (sub-intent): Documentation ensures that an intent is optimally carried out.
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
    s0["Apply ESOI to a Project<br/><i>apply-esoi</i>"]
    s1["Understanding<br/><i>esoi-understanding</i>"]
    s2["Structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Runtime<br/><i>esoi-runtime</i>"]
    s1 -->|"One read-only report from each part: what each says about the project"| s0
    s2 -->|"One read-only report from each part: records counted, files unowned, findings by rule and the budget"| s0
    s3 -->|"The optimal fulfilling of the intent"| s0
    s4 -->|"One read-only report from each part: the choice for the solution, the names it assembles and the ids a consumer knows"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Documents only, applied by hand | `apply-esoi:documents-only` | Understanding alone: the same explanation, templates and steps, with records kept as documents, a sheet or a board by a person or an agent, and metrics read from whatever notes someone keeps. Nothing is installed. | [`apply_esoi.py`](apply_esoi.py) |  |
| Through the four containers | `apply-esoi:through-the-four-containers` | The root calls Understanding, Structure, Optimization and Runtime, each through its one-line entry, in the order the work happens: explanation and templates, steps and the author's skill, read by people and agents, with the esoi tools beside them. The records are checked on every change, alternatives are measured, and the implementation the metric ranks best is the one selected. The documents carry what a person must decide; the tools carry what can be checked. | [`apply_esoi.py`](apply_esoi.py) | selected |

## Metrics

- Adoption effort (`metric-adoption-effort`): Steps and files needed for a newcomer, following only the standard, to add a passing solution or a passing new repository. It cannot yet separate the two ways of applying ESOI, from the documents only or with the tools, because no trial of either is recorded.
- Solution coherence (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.

## Problems

- Intent lost between person and code (`prob-intent-lost-between-person-and-code`): What someone meant when they asked for a capability lives in their head, a chat or a task, and the code that answers it carries little of that meaning. Months later it is hard for anyone, human or AI, to tell what a module was for, which use cases it must serve, or what "better" would mean for it.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Switching means editing code (`prob-switching-means-editing-code`): Switching a provider, runner or backend means finding and editing the call sites, often an `if` chain, and an embedding system cannot switch without forking.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric scores a scripted judge, a mocked model or a canned answer instead of the real thing, so its number measures the plumbing around the thing and not the thing. A scripted judge that passes everything scores perfectly, and a decision built on the number has no evidence about the real thing behind it.
- Duplicate solution (`prob-duplicate-solution`): A new solution can duplicate an existing one, so two solutions do the same job and their alternatives do not compete on one metric.
- Existing solution left unused (`prob-existing-solution-unused`): An existing solution that serves part of a need can go unused because its purpose only partly overlaps the need, so work is rebuilt that the solution would have improved.
- Dependents unaware of a change (`prob-dependents-unaware-of-change`): A solution can change its definition or implementation without the solutions that depend on it being aware, so they keep assumptions that no longer hold.
- Solution used where it does not fit (`prob-solution-misused`): A solution can be used for a case it was not defined for, so its result looks sound and is wrong for that case.

## Ideals

- Explicit intent (`ideal-explicit-intent`): Every built part traces to the problems it addresses and the ideals it pursues.
- Metric-chosen defaults (`ideal-metric-chosen-defaults`): The implementation that runs is the one the solution's authoritative metric ranks best.
- Trustworthy evidence (`ideal-trustworthy-evidence`): Every number can be reproduced from the code and the cases that produced it, and only like is compared with like.
- Effortless substitution (`ideal-effortless-substitution`): Switching the implementation of a solution changes no code that depends on it.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Faithful measurement (`ideal-faithful-measurement`): What is measured is what ships.
- Declared once (`ideal-declared-once`): Each fact is stated once, where it belongs, and every place that shows it agrees with it without anyone keeping a copy in step.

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
