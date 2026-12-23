# Where each part of esoi lives

The top of `implementations/python/esoi/` shows six folders (one sub-intent each), the public entry points and the registry of the top intent's six
solutions. Everything else sits beneath the solution it implements, next to the specifications that describe it.

```
implementations/python/esoi/
  standards/         ESOI Standards: the philosophy, the assumptions and the instruction the framework follows
  understanding/     Pragmatic Understanding: how ESOI reaches the people and agents who apply it
  structure/         Structure Tools: a project's specifications and code as one true and lean structure
  optimization/      Pragmatic Optimization: running the implementation the evidence shows is best
  runtime/           ESOI Runtime: ESOI inside other people's running programs
  ui/                ESOI User Interface: the owner's way in; apply_esoi.py holds the solution apply-framework's interface and its two arms
  __init__.py        the public API (solution, implementation, override, register, run, Assembler, ...)
  __main__.py        the `esoi` command: it collects the commands.py of each container
  data/              the bundled skill copy, the template CSV and the version stamp
  solutions.csv implementations.csv metrics.csv problems.csv ideals.csv   the top intent's six solutions
```

The top intent's own specification is `esoi/intent.csv`; its problems, ideals, solutions, implementations and metrics are the rows in the package
folder above (the top intent's six solutions), and in each solution's folder below it, because every specification lives once, beside the
code it describes. The `esoi/` folder therefore holds no specification file besides `intent.csv`. `esoi specs where ID` names the file and row of any
specification, `esoi specs show ID` prints it as a document, and each folder's `SPECS.md` shows and edits all of its specifications (see
[the specifications page reference](../reference/specs-page.md)). A person who only reads the wiki starts at [Edit the specifications where you work](edit-the-specs-where-you-work.md).

## The rule

A container folder holds one folder for each of its second-level solutions, an `intent.csv` (the container is a sub-intent of
the top intent), its own `solutions.csv` and the other specification files where they have rows, the generated `README.md` (an intent page lists its children with their kinds; a leaf solution page lists only its implementations) and
`diagram.md`, its `interface.py` (the Protocol of the container, entry `review`) and its `flow.py`, which holds the container's
arm named by the sub-intent's id (the sub-intent is the implementation of its parent's solution): the order in which it calls its parts, each one a typed `Lazy` need on the part's interface.

A solution's folder holds its specifications, the generated `README.md`, its `interface.py` (the Protocol the solution declares with
`@solution`, and the arm it ships) and the code of its arms, beside the specifications that name them in `artifacts`. A solution that a
second-level solution's selected implementation names in `uses_solution_ids` is a third-level solution and has its own folder
inside it: `esoi_for_ai/esoi_behaviour_judge`,
`spec_search/word_ranking`, `intent_registry/template_sync`, `intent_registry/specify_from_code`, `measurement_harness/discriminating_cases`,
`when_metrics_are_run/know_what_a_result_measures` and `when_metrics_are_run/public_evidence`.

- A top solution's id is a verb phrase (`design-framework`, `communicate-intent`, `ensure-structure`, `optimize-intent`, `operate-esoi`,
  `apply-framework`) and differs from the id of the sub-intent that implements it, whose folder name is its id (rule S29: the id of a
  specification may not equal an intent id).
- Each container has a `commands.py` that holds the command-line behaviours of its parts; `__main__.py` only collects them.
- Helper code that belongs to no arm of its own sits in the lowest folder that all its users share, with a plain name
  (`runtime/assemble_by_name/environment_needs/`, `runtime/assemble_by_name/installation/`).
- Evaluation components stay in `implementations/python/evaluation/components/`, and a specification whose arm lives there stays in the
  folder of its solution. The fixtures several components share (synthetic repositories, model arms) have one home,
  `implementations/python/evaluation/components/shared_fixtures/`, with `interface.py` as the way in.
- The rules of Structure Check stay together under `structure/structure_check/rules/`, because Structure Check owns the rule
  set.

## Four merges

| Was | Is |
|---|---|
| `docs-and-templates` (Documentation and Templates) | an arm of `the-standard`, with its metric |
| `structure-rules` (Structure Rules) | `structure-check` holds the rule set, `structure-budget` holds rule admission and pruning; `structure-check` is again named Structure Check |
| `spec-index` (Specification Index) | the hook of Find an applicable solution (`find_applicable_solution/find_applicable.py`) through which the staged search of `spec-search` calls the implementation the repository adopts; ESOI specifies only its interface and measure, and the index stays in `spec_search/spec_index.py` |
| `runtime-selection` (Selection at Run Time) | `implementation-selection`, with its selector as an arm and its metric merged into resolution correctness |

## Where things went

Modules moved without a change of behaviour, and the single `interfaces.py` became one `interface.py` per solution, beside its
code. Modules that were later split into several files keep their first name as the main file.

| Was | Is |
|---|---|
| `interfaces.py` | one `interface.py` per solution, `ui/apply_esoi.py` for Apply the framework, and `<container>/interface.py` with `<container>/flow.py` for each container |
| `esoi-runtime/` (sub-intent) | `runtime/` (the ESOI Runtime sub-intent) |
| `docs.py` | `standards/the_standard/docs.py` |
| `scaffold.py` | `standards/the_standard/scaffold.py` |
| `skill.py` | `structure/skill_distribution/skill.py` |
| `readme.py` | `understanding/readable_specs/readme.py` |
| `diagram.py` | `understanding/readable_specs/diagram.py` |
| `tracker.py` | `understanding/review_tracker/tracker.py` |
| `sheets.py` | `understanding/review_tracker/sheets.py` |
| `spec_search.py` | `understanding/spec_search/spec_search.py` |
| `spec_index.py` | `understanding/spec_search/spec_index.py` |
| `standards_nav.py` | `understanding/spec_search/standards_nav.py` |
| `standards_measure.py` | `understanding/spec_search/standards_measure.py` |
| `projects.py` | `understanding/local_application_index/projects.py` |
| `behaviour.py` | `understanding/esoi_for_ai/behaviour.py` |
| `config.py` | `structure/intent_registry/config.py` |
| `records.py` | `structure/intent_registry/specs.py` |
| `registry.py` | `structure/intent_registry/registry.py` |
| `tables.py` | `structure/intent_registry/tables.py` |
| `fields.py` | `structure/intent_registry/fields.py` |
| `intents.py` | `structure/intent_registry/intents.py` |
| `besidecode.py` | `structure/intent_registry/besidecode.py` |
| `implementedby.py` | `structure/intent_registry/implementedby.py` |
| `migrate.py` | `structure/intent_registry/migrate.py` |
| `admit.py` | `structure/intent_registry/admit.py` |
| `template.py` | `structure/intent_registry/template_sync/template.py` |
| `templates.py` | `structure/intent_registry/template_sync/templates.py` |
| `versioning.py` | `structure/intent_registry/template_sync/versioning.py` |
| `declarations.py` | `structure/intent_registry/specify_from_code/declarations.py` |
| `newsolution.py` | `structure/intent_registry/specify_from_code/newsolution.py` |
| `check.py` | `structure/structure_check/check.py` |
| `coherence.py` | `structure/structure_check/coherence.py` |
| `hygiene.py` | `structure/structure_check/hygiene.py` |
| `ratchet.py` | `structure/structure_check/ratchet.py` |
| `harness.py` | `optimization/measurement_harness/harness.py` |
| `hermetic.py` | `optimization/measurement_harness/hermetic.py` |
| `expect.py` | `optimization/measurement_harness/expect.py` |
| `cassette.py` | `optimization/measurement_harness/cassette.py` |
| `run_log.py` | `optimization/when_metrics_are_run/run_log.py` |
| `balance.py` | `optimization/measurement_harness/balance.py` |
| `access.py` | `optimization/measurement_harness/access.py` |
| `run_guards.py` | `optimization/when_metrics_are_run/run_guards.py` |
| `staleness.py` | `optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py` |
| `attest.py` | `optimization/when_metrics_are_run/know_what_a_result_measures/attest.py` |
| `evidence.py` | `optimization/when_metrics_are_run/public_evidence/evidence.py` |
| `leaderboard.py` | `optimization/leaderboard/leaderboard.py` |
| `stats.py` | `optimization/leaderboard/stats.py` |
| `cascade.py` | `optimization/leaderboard/cascade.py` |
| `circumstances.py` | `structure/intent_registry/circumstances.py` |
| `evidence_table.py` | `optimization/leaderboard/evidence_table.py` |
| `promote.py` | `optimization/promote_the_winner/promote.py` |
| `metric_meter.py` | `optimization/keep_metric_record/metric_meter.py` |
| `metric_results.py` | `optimization/keep_metric_record/metric_results.py` |
| `iteration.py` | `optimization/keep_metric_record/iteration.py` |
| `spec_slice.py` | `optimization/keep_metric_record/spec_slice.py` |
| `select.py` | `runtime/implementation_selection/select.py` |
| `variants.py` | `runtime/implementation_selection/variants.py` |
| `lock.py` | `runtime/implementation_selection/lock.py` |
| `assemble.py` | `runtime/assemble_by_name/assemble.py` |
| `entry.py` | `runtime/assemble_by_name/entry.py` |
| `hierarchy.py` | `runtime/assemble_by_name/hierarchy.py` |
| `requirements.py` | `runtime/assemble_by_name/requirements.py` |
| `installer.py` | `runtime/assemble_by_name/installer.py` |
| `consumer.py` | `runtime/consumer_check/consumer.py` |
| `follow.py` | `runtime/consumer_check/follow.py` |
| `foundation.py` | `optimization/measurement_harness/foundation_parts.py`, `optimization/when_metrics_are_run/know_what_a_result_measures/builds_on.py` and `optimization/leaderboard/inherited_gate.py` |
| `runtime.py` | `runtime/implementation_selection/declare.py` |
| `rules/` | `structure/structure_check/rules/` |

## Why it is shaped this way

Specifications beside code (`esoi specs place --apply`) put each specification in the folder of the code its row names, so moving code moves
its specification with it. The six containers are the kinds of change that move a solution's scores: the author's own
decisions (Standards), the author or the readers (Understanding), the project's own specifications and code (Structure), new evidence
(Optimization), the programs that embed the library (Runtime) and the intent owners who meet the framework (User Interface). A reader who opens a solution's folder finds what it is for, how it is measured and what runs it, in one
place, and the top of the package shows only what an outsider meets first. The `[records] beside_code` and `arm_folders` settings
of `esoi.toml` list the nested folders.

## Places a change can go

- **Standards** (`standards/`): the philosophy, the assumptions, the instruction, the documentation and the templates.
- **Pragmatic Understanding** (`understanding/`): how people and agents reach and apply what is specified: readable pages, search, finding and considering solutions.
- **Structure Tools** (`structure/`): keeping specifications and code one true and lean structure: the registry of specifications, the check and its rules, the structure budget, distributing the skill.
- **Pragmatic Optimization** (`optimization/`): measuring solutions, running metrics, comparing results, ratings, choosing and promoting implementations.
- **ESOI Runtime** (`runtime/`): selecting and assembling implementations inside other people's running programs, and what they need installed.
- **ESOI User Interface** (`ui/`): the owner's way in.
- **A solution's own folder**: its specifications, interface, arms and tests. A new behaviour is first a case, a metric stage, an arm or a flow step of an existing solution.
- **The adopting application**: its own domain, names, prompts, settings and the arms that only it needs. The library holds only what any adopter could use.
