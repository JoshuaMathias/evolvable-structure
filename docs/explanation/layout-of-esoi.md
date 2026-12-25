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
