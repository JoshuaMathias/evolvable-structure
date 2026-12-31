# evolvable-structure: index

`SKILL.md` is Joshua's own words and the authority; read it first. **AI never edits `SKILL.md`**, not even a typo:
propose exact wording to him, and put further guidance in the other files here. The template version goes up at most once
per push of the ESOI repository to main, and only when a field is added, removed or renamed (`esoi template sync`).

**Never add a specification field without the owner's approval.** An AI may add only technical columns that hold no prose
(ids, `*_id`/`*_ids` links, file paths, machine-run commands). A new, renamed or classifying field is proposed with its
name and question, and added only once the owner approves: in the project's configuration, or in `SKILL.md` for the
template itself. Every other file is AI-maintained detail that serves `SKILL.md`. Open a file only when its row matches
your task and stop once you have what you need; most tasks need `SKILL.md` plus one or two rows. "Pattern N" means row N
of the patterns table in `principles.md`, which gives its "reached when" test.

## First

If a local ESOI index exists (`$ESOI_HOME/INDEX.md`, or `~/.esoi/INDEX.md`), read it to find how ESOI is already applied to
the project you are in, and go where it says. If none exists and the user applies ESOI to several projects, offer to start
one (`esoi projects init` if the Python tools are in use, otherwise a `projects.csv` by hand; the layout is described in the ESOI repository at https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/explanation/local-index.md). This index deliberately does not
list projects: it routes by kind of task, and which projects exist is the user's own, so it lives in the local index.

## Which file, and when

| Read | When | Skip when |
|---|---|---|
| `steps.md` | defining or applying ESOI to anything new, or working through a project in order: the steps from purpose to selection by metric and where to loop back, and how the process itself is improved | you are only answering a narrow design question |
| `metrics.md` | you write or change a metric: start from a generic metric, reuse public results for public arms, build on a foundation metric when customizing, the checklist of what a metric includes, and how a tier's cases are worked | the metric already exists and you only read its result |
| `python_tools.md` | the work is a code repository where ESOI's checks and measurements could be automated, the user asks whether a tool exists, or you are about to push a public repository: the optional `esoi` Python package, when to suggest it, and how to ask whether to use it and whether the repo may become a development or runtime dependency | a first pass, or any non-code intent: do it by hand |
| `principles.md` | you need concrete design or review questions for the ideals (the 16 patterns), you are deciding whether to generalize at all, writing up a design, or editing this skill. It is a sub-index for `principles/` | `SKILL.md` already settles the question |
| `coding.md` | writing, reviewing or restructuring code, especially code AI writes. It is a sub-index for the project examples in `coding/` | the work is not code |
| `other-categories.md` | products and settings, research method, teaching, coaching and certification, team processes and governance, documents | the work is only code |
| `sources/INDEX.md` | you need the original evidence or a quote for a claim, or are adding evidence to the skill | ordinary design or review: the files above already summarize it |

## By task

| Your task | Read | Only if needed |
|---|---|---|
| Writing Application Questions, applying a spec to a person, ordering or generating solutions | `principles/application_questions.md` | |
| Writing or reviewing a solution's parameters, inputs, outputs or effects | `principles/interfaces.md` | |
| Writing or reviewing the fields of a problem, an ideal or a solution, and wanting the author's confirmed example of each | `principles/field_examples.md` | |
| Setting up, writing instructions for, or reviewing work an AI repeats unattended (an autopilot, a scheduled run), or dividing work between people and AI | `principles/standing_work.md` | |
| A data model, fields, where data lives | patterns 1, 4; `coding/pipelines_and_experiments.md` (examples 4, 5) | |
| Pipelines, stages, one function for notebook, CLI, pipeline and test | pattern 8; `coding/pipelines_and_experiments.md` (examples 3, 7); `coding/writealyze.md` (examples 13, 15) | |
| Experiments, tuning, evals, choosing the best implementation by a metric | pattern 9; `principles/documenting.md`; `coding/pipelines_and_experiments.md` (example 6) | `principles/patterns_change.md` |
| Writing or changing any specification (every specification type): rate it on the root metric before building on it | `principles/specification_quality.md` | |
| Judging evidence or choosing between alternatives; what counts as true or best; writing an intent's Background (the owner's positionality) | `principles/epistemology.md` | `principles/research.md` |
| Writing any value of a specification, or the text a tool prints: sentence case, ids beside names, no repeated instructions | `principles/writing_style.md` | |
| Writing, rewriting or proposing wording for a field of a specification: the lessons drawn from the owner's corrections of AI text, each with a before and after pair, including to write for what should be and to make the improvements a changed specification implies | `principles/specification_lessons.md` | |
| Defining, reviewing or ranking the set of problems of an intent: gather what happened first, write each problem's Context, find the problem that is missing | `principles/problem_context.md`; `steps.md` steps 5 to 7 | `principles/research.md` |
| Writing or reviewing problems and ideals: true and plain problems, ideals as states not solutions | `steps.md` steps 5 and 8; `principles/documenting.md` "A problem says what is true; an ideal says the state you want" | the ESOI repository's `docs/how-to/write-problems-and-ideals-that-hold-up.md` |
| Deciding whether a new need is a new solution or an extension of an existing one | `principles/documenting.md` "Extend before adding a solution"; step 11 of `steps.md` | the ESOI repository's `docs/explanation/extend-before-adding-a-solution.md` |
| One solution serves different people or use cases, and what is best or what counts as success may differ between them | `principles/documenting.md` "Specialize when best differs by use case" | the ESOI repository's `docs/explanation/a-solution-inherits-from-the-one-it-specializes.md` |
| Writing or changing a metric, fitting public benchmarks to it, building on another solution's metric, reusing a metric solution (a foundation scale such as `writing-quality` with each application's own meaning per value) | `metrics.md`; step 13 of `steps.md` | the ESOI docs page it links |
| Running a metric's cases while improving an implementation: which case is next, how often to repeat one, when to run them all | `metrics.md` "Working a tier" | `python_tools.md` (`esoi run`) |
| Parameters, config, defaults that vary by run, user or environment | patterns 3, 4; `coding/pipelines_and_experiments.md` (example 5); `coding/registry_and_templates.md` (example 12) | `principles/patterns_core.md`, `principles/patterns_people.md` |
| A component other systems will use; versions, swappable implementations, changing a shared interface | `coding/components.md`; patterns 2, 13, 15 | `coding/registry_and_templates.md` (example 1); `coding/writealyze.md` (examples 9, 13, 14); `sources/INDEX.md` "Functional components" |
| A new repo or package, CI, environments, a deployment or lane as config, a script rebuilding a library's wiring | `coding/registry_and_templates.md` (examples 2, 8); `coding/concept_ai_quest_qar.md` (example 16) | |
| AI writing or reviewing code; a module that keeps growing | `coding.md` "When AI writes the code" and "Checks for any codebase" | |
| A product feature or setting, per-user customization, automation, or another multi-role product | `other-categories.md` "Product and UI"; patterns 3, 6, 10, 11 | `coding/concept_ai_quest_qar.md` (example 11, an example of per-user customization with shared defaults) |
| How an AI behaves: personas, context it sees, standing rules, model tiers, prompts, domains defined as data over one engine | pattern 7; `coding/concept_ai_quest_qar.md` (examples 10, 16, examples of a shared engine with data-defined domains) | `other-categories.md` "Process, organization and documents" |
| A business offering: course, coaching program, certification, individual plans | `other-categories.md` "Teaching, coaching and certification"; pattern 5 | |
| A research method, comparing cases or theories | `other-categories.md` "Research method"; pattern 12 | |
| How people propose, check and decide (reviews, votes, approval gates), or a process that should improve itself | `other-categories.md` "Collaborative innovation and process"; `principles/purpose.md` "A process is a structure too" | |
| Writing or reviewing a CLAUDE.md or other always-loaded context file | `other-categories.md` "Context files (CLAUDE.md)" | `principles/difficulties.md` "Copies drift" |
| Starting a project, product, course or process with ESOI, or asking "what do I do first?" | `steps.md` | |
| Deciding whether a part of a project should become a sub-intent, a separate solution or just an implementation; an intent that has grown too large | `steps.md` step 11; `principles/documenting.md` "Hierarchy is intents, not solutions"; "When to create a sub-intent" at https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/explanation/when-to-create-a-sub-intent.md | `principles/difficulties.md` "The right level" |
| Where ESOI is already applied on this machine, how projects relate, or recording a new project | the local ESOI index (First, above); `python_tools.md` for `esoi projects` | |
| Automating ESOI's checks or measurements, a tool to check the specifications, or scanning a repository before a public push | `python_tools.md` (ask the user first) | |
| Who decides what in a structure (the owner, AI or the metric), acting on the owner's design suggestion, or where a standing rule or lesson is recorded | `principles/documenting.md` "Who decides what, and where a lesson is kept" | |
| Writing up a design, a doc template, a project board | `principles/documenting.md` | `other-categories.md` "Process, organization and documents" |
| Searching for knowledge (public evidence, alternatives, a registry refresh, a licence or adoption check, prior art before writing), or scoping a focused exploration (an experiment) | `principles/research.md` "Research standard"; `metrics.md` step 2 | the ESOI repository's `docs/reference/knowledge-search-standard.md` and `docs/reference/experiments-in-esoi.md` |
| Someone proposes an abstraction, or how much structure the task deserves is unclear | `principles/difficulties.md`; `principles/purpose.md` (sizing to the purpose) | `principles/research.md`; `sources/INDEX.md` "When NOT to generalize" |
| Deciding what stays stable and what is changeable | pattern 14; `principles/purpose.md` | `sources/INDEX.md` "Parts that change at different rates" |
| Carrying what one iteration learned into the next | `principles/purpose.md` | |
| Explaining the idea, choosing a word (adaptable, adaptive, evolvable, flexible) | `principles/vocabulary.md` | `sources/INDEX.md` "Definition and vocabulary" |
| Editing this skill | `principles.md` "Upkeep of this skill" | |
