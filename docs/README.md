# ESOI: Evolvable Structure that Optimizes Intent

ESOI is a way to make sure what you intend actually happens, and keeps getting better. You put your intent into words
as a few short kinds of specification (the problem, the ideal you want, the solution, the ways of doing it, and how to measure
them), try more than one way, and let a measurement pick the best. The structure stays steady while the ways of doing
things improve, and it changes with you when your intent does.

Both AI and humans tend to not be very good at applying structure. With ESOI, AI and humans complement each other in a way that keeps getting better over time.

It works for any conscious intention with more than one way to serve it: a product, code, a course, a coaching program,
a team process, or a personal schedule. See [What ESOI is](explanation/what-is-esoi.md) and [what is shown so far](explanation/what-is-esoi.md#what-is-shown-so-far-and-what-isnt).

Not a programmer? Begin with [seven lines by hand](how-to/apply-by-hand.md).

![ESOI at a glance: an intent holds a problem, an ideal, a solution, its implementations and the metric that picks the best one](assets/esoi-structure.svg)

## Tutorials

Learn by doing; each one ends with something working.

- [Assemble a solution and get its environment ready](tutorials/get-an-assembly-ready.md): declare what an arm needs, see what
  is missing, generate the `.env` template and the install script.

## How-to guides

Steps for a task you already know you want to do.

- [Write code that can keep improving](how-to/write-code-that-can-keep-improving.md): the coding practices for a project that applies ESOI, and where not to use them, and the settings ESOI works out by itself.
- [Choose what comes first](how-to/choose-what-comes-first.md) when there is too much to do: fifteen minutes on paper, or one message to paste to an AI, with two worked examples.
- [See where a session with an AI stands](how-to/see-where-a-session-stands.md): one page mainly for the AI, one mainly for you.
- [Apply ESOI by hand](how-to/apply-by-hand.md): seven lines in ten minutes with no tools, an example from a life, and the longer form.
- [Start with one team](how-to/start-with-one-team.md): try it on one thing beside what the team already does, without anyone having to learn it.
- [Help someone see what to do next](how-to/help-someone-see-what-to-do-next.md): use ESOI on someone else's behalf, without them having to know it.
- [Apply ESOI with the Python tools](how-to/apply-with-tools.md)
- [Measure structure quality](how-to/measure-structure-quality.md): `esoi structure-quality` at stage one and two, comparing two structures, how to read the report, the rules S54 to S59, and tightening budgets.
- [Judge whether a change enables progress over time](how-to/judge-structure-fit.md): how the thirteen principles became free checks and two questions, the brief, the levels, and settling a near tie.
- [Tell whoever makes a change what it will be judged by](how-to/judge-a-change.md): whose solution its files are, the rules routed to the lines written, and the measures its tags call for.
- [Judge a screen before anyone is shown it](how-to/judge-a-screen.md): three questions asked of its pictures, and a commit check that a changed screen has a current passing rating.
- [Set the interpretive framework once](how-to/set-the-interpretive-framework.md): where the philosophy and assumptions are set (the caller's layer, else the project's, else the author's), how a call carries them, and how a changed assumption makes dependent judgements recompute.
- [Migrate to intents](how-to/migrate-to-intents.md): from the two-level overall layout.
- [Migrate from esoi 0.3 to 0.4](how-to/migrate-from-0.x.md): the public API and the commands.
- [Install the skill](how-to/install-the-skill.md): give an AI agent the principles.
- [Search specifications and items together](how-to/search-specs-and-items.md)
- [Use public evidence](how-to/use-public-evidence.md)
- [Search like a small review](how-to/search-like-a-small-review.md): the question and protocol first, counted screening, graded items, the decision per candidate, what it changed, and a refresh date; sized to the decision.
- [Run an experiment](how-to/run-an-experiment-as-a-trial.md): scope the exploration, run investigations inside it, record what was learned and what it changed.
- [Declare a solution's interface and call it with one function](how-to/declare-a-solutions-interface.md): kind, entry, example, `run(id, input)`, the outcomes, the opt-in checks.
- [Assemble the parts of a program by name](how-to/assemble-by-name.md): resolve, build in dependency order, fail early.
- [Adopt a solution from a library](how-to/adopt-a-solution-from-a-library.md): refer to a library's solution instead of copying its specifications (rule S53).
- [Apply a solution to an intent](how-to/apply-a-solution-to-an-intent.md): one row per use of a solution, read from its origin, with bindings and a certainty (rule S70).
- [Declare what an implementation needs from its environment](how-to/declare-environment-needs.md): variables, API keys, packages, binaries, services; generate the `.env` template and install script.
- [Install only what your solutions need](how-to/install-only-what-you-need.md): the closure, the plan, the resolution ladder, coherence in CI.
- [Build on another package's defaults and say why you differ](how-to/hierarchical-defaults.md): a parent's defaults, one `explain`, reasons for each override, rule S35.
- [Stop using ESOI](how-to/stop-using-esoi.md): what goes on working without it, and one command that turns the choices into plain code.
- [Pin selections for production and update on your schedule](how-to/pin-selections-for-production.md): when pip pinning is enough, when a lock helps, `esoi lock` and its diff.
- [Follow a parent repository's selections](how-to/follow-a-parent-repositorys-selections.md): `esoi follow` judges the parent's current arm on your own metric and says whether to adopt, keep or drop an override.
- [Iterate on an LLM arm without repeating model calls](how-to/iterate-on-an-llm-arm-without-repeating-model-calls.md): record model calls in a cassette, replay unchanged prompts for free, prove a variant costs nothing with `--cassette-only`.
- [Keep a consumer current with an AI agent](how-to/keep-a-consumer-current-with-an-ai-agent.md): run `esoi lock --status` on a schedule, resolve blockers, apply, verify.
- [Show whether a whole project is worth using](how-to/show-whether-a-project-is-worth-it.md): ask skeptics to try it for a task of their own, and compare it with what people would use otherwise.
- [Keep a metric's value before and after a piece of work](how-to/measure-before-and-after.md): find the slice of the specification, read the metric twice, keep the rows.
- [Fit public benchmarks into one generic metric](how-to/fit-public-benchmarks-into-one-generic-metric.md): define the metric by what matters, add one adapter per benchmark, fix each share before scoring, reuse public results for public arms.
- [Write a cascade that stays one number](how-to/write-a-cascade-that-stays-one-number.md): one balanced score at every stage, kinds of cases as case sources, floors marked, then `esoi check --findings`.
- [Learn from a correction](how-to/learn-from-a-correction.md): keep the before and after of an owner's change, name examples, and show both to the next writer.
- [Measure an implementation per circumstance](how-to/measure-per-circumstance.md): circumstances, variants, slice rows, and how to read a slice verdict as a proposal.
- [Keep specifications beside the code](how-to/keep-specs-beside-the-code.md): put each solution's specifications in the folder that holds its code, with a generated README in each.
- [Run the check in continuous integration](how-to/run-the-check-in-ci.md): an example workflow to copy if you want the tests, the check and the hygiene scan on every push.
- [Generate the README of every intent folder](how-to/generate-intent-readmes.md): write a page per intent folder that shows what it is, how its parts fit and where to go next.
- [Write problems and ideals that hold up](how-to/write-problems-and-ideals-that-hold-up.md): a problem true today in plain words, an ideal as the state you want and not a solution; rules S51 and S52.
- [Admit a technology that does not fit the structure](how-to/admit-a-technology-that-does-not-fit.md): the decision steps, what a specification change may touch, three worked examples, `esoi admit`.
- [Edit specifications on a page](how-to/edit-specs-on-a-page.md): find a specification by id, change a field in `SPECS.md` on GitHub or in an editor, apply it, settle a conflict, add a specification.
- [Keep an intent's specifications in step with a remote copy](how-to/sync-specs-with-a-remote-copy.md): write an adapter, configure it, check the status, pull, push and sync.
- [Generate the wiki from the docs](how-to/generate-the-wiki.md): check the four categories and publish a wiki that cannot drift.
- [Choose when a result is stale](how-to/choose-when-a-result-is-stale.md): which staleness rule a metric uses, and what each one calls stale.
- [Gate work by tier](how-to/gate-work-by-tier.md): hold a piece of work to the tier its metric names before it counts as done.
- [Give each solution its own consideration](how-to/give-each-solution-its-own-consideration.md): a prompt per solution, formed from its network of specifications.
- [Navigate standards by risk tag](how-to/navigate-standards-by-risk-tag.md): print only the rules that apply to a task or a file.

## Explanation

Why it is built this way. Start with the idea, then the pieces.

- [What ESOI is](explanation/what-is-esoi.md): the idea in five minutes.
- [The ESOI steps](../skill/evolvable-structure/steps.md): what to do, in order, from your purpose to choosing by a
  measurement.
- [The order of building with structure](explanation/the-order-of-building.md): hierarchy and visions, then interfaces with the paragraph, diagram, metrics, which implementations to build, implementing, running metrics, and the loop of improvement.
- [Extend before adding a solution](explanation/extend-before-adding-a-solution.md): cases, metric stages, arms and flow steps first; the three-part test for a genuinely missing solution.
- [Specify small parts in one line](explanation/specify-small-parts-in-one-line.md): the first sentence of a docstring is the specification of a function or class, and when to write more.
- [Breadth of cases, depth through the hierarchy](explanation/breadth-of-cases-depth-of-solutions.md): every level covers diverse representative cases of its own scope, and depth comes from the hierarchy; the loop for fast, low-cost progress.
- [Intents and the five specification types](explanation/intent-types.md): an intent as the container; problems, ideals,
  solutions, implementations and metrics.
- [How the specifications connect](explanation/how-they-connect.md)
- [ESOI in Quest](explanation/esoi-in-quest.md): how a quest maps to an intent, why tasks stay in Quest, and how the two are kept in step.
- [Edit the specifications where you work](explanation/edit-the-specs-where-you-work.md): where the specifications are, editing `SPECS.md` on GitHub, what `esoi specs apply` and `esoi check` then do, and keeping a copy in another system in step.
- [A problem says what is true; an ideal says the state you want](explanation/a-problem-says-what-is-true.md): no overstated absolutes or strawmen in problems; absolutes belong in ideals, which describe a state, never a means.
- [Intents and sub-intents](explanation/intents-and-sub-intents.md): the hierarchy, and the legacy two-level layout.
- [When to create a sub-intent](explanation/when-to-create-a-sub-intent.md)
- [Why a new technology needs a decision, not a slot](explanation/admitting-a-technology.md): what differs, in which of how, judged by, where it sits and what is wanted, and why a change is recorded.
- [The local ESOI index](explanation/local-index.md): where ESOI is applied on a machine.
- [Finding the specifications a new use case needs](explanation/finding-specifications.md): the specification index, tiers, and what a system on top adds.
- [One search for specifications and items, written once](explanation/one-search-for-specs-and-items.md): the stages around the index, with the vector search and judge supplied by the caller.
- [Judge public evidence like a scientist](explanation/judge-public-evidence-like-a-scientist.md): other people's evals are complementary; one is never enough, a vendor number is a claim.
- [Choosing by metric](explanation/choosing-by-metric.md)
- [What a metric includes](explanation/what-a-metric-includes.md): the checklist (outcome, cost, time, risk gates, robustness, abstention, freshness, evidence quality, checkable cascade, fixed weights) with nine examples, and three ways to lean on other metrics.
- [A metric must be meaningfully real](explanation/metrics-must-be-real.md): no scripted stand-ins; creative and limited measures are fine, fake ones are not (rule S31).
- [Code quality is structure quality](explanation/code-quality-is-structure-quality.md): scope, size, coupling, reuse, flow, surface and behavior as one balanced number, why a shared kernel is not coupling, the gaming moves tested, the history it was checked against, and what the number cannot tell a reviewer (rules S54 to S59).
- [A cascade runs one criterion](explanation/a-cascade-runs-one-criterion.md): every stage's metric is one number, kinds of cases are case sources, floors are marked (rules S41 to S44).
- [The first stage needs no model](explanation/first-stage-needs-no-model.md): start a metric's cascade with a free stage that proves the scorer.
- [Declare, call, measure, promote](explanation/graceful-selection.md): the graceful way to declare alternatives in code and let the metric pick.
- [When metrics are run](explanation/when-metrics-are-run.md): when to run each metric and who approves the spend.
- [Depend on other solutions by name](explanation/cross-dependency-by-name.md): why one solution needs another by name, not by import.
- [Declare environment needs beside the arm](explanation/environment-needs.md): why an arm states its variables, API keys and packages, and how assembly reports them.
- [Override only what differs, and say why](explanation/override-only-what-differs.md): why defaults are hierarchical and an override cites its own specifications.
- [Every solution names how it stays changeable](explanation/every-solution-names-how-it-stays-changeable.md): the approach for each kind of solution (data, design, code, documents and more), `esoi evolvability`, and objects with parts.
- [A solution inherits from the one it specializes](explanation/a-solution-inherits-from-the-one-it-specializes.md): when different use cases call for a specialized solution, how each is judged by its own success, what it takes over and what stays its own.
- [Adopting solutions from a library](explanation/adopting-solutions-from-a-library.md): adopted, specialized and own solutions, and why an application refers to a library's jobs instead of copying them.
- [What belongs in the library and what stays in an application](explanation/what-belongs-where.md): the test, with a table.
- [How a solution is applied, from start to finish](explanation/how-a-solution-is-applied-from-start-to-finish.md): the solution flow for the next interface with the specification writing flow nested in it, what is built, and the decisions waiting for the author.
- [Versioning](explanation/versioning.md): the package version, the skill and template stamp, and the template version a repository records (rule S34).
- [Where each part of esoi lives](explanation/layout-of-esoi.md): the six containers and the rule for a solution folder.
- [Applying ESOI beyond code](explanation/beyond-code.md)
- [ESOI applied to AI behaviour](explanation/esoi-for-ai.md)
- [The definitions, templates and principles, in Joshua Mathias's words](explanation/from-the-skill.md)
- [Where the template came from](explanation/project-documentation-board.md)
- [Related frameworks and designs](explanation/related-work.md)
- [A metric builds on its foundation](explanation/a-metric-builds-on-its-foundation.md): a consumer's metric reuses its library's recorded results and adds only its own cases.
- [Follow the parent, check with your own metric](explanation/follow-the-parent-check-with-your-own-metric.md): how a child repository follows its parent's selection and verifies it.
- [Glossary](explanation/glossary.md): each term once with what it is not, then the software words beside ESOI's.
- [Why prose is not evidence that code uses a solution](explanation/why-prose-is-not-code-evidence.md): what a check may and may not conclude from text.

## Reference

Facts to look up.

- [Requirements: every kind, its fields, and the commands](reference/requirements.md): includes `esoi install`.
- [The skill text API](reference/skill-text.md): `esoi.skill_text` and `esoi.skill_dir`, the packaged skill read from Python.
- [The lock: file, API, command line and exit codes](reference/lock.md): `esoi lock`, `esoi.runtime.implementation_selection.lock`, the status plan.
- [Scope the role of a solution](how-to/scope-the-role-of-a-solution.md): purpose, exclusions and what a solution uses; rule S49.
- [A strategy and its theory are one ladder](explanation/a-strategy-and-its-theory-are-one-ladder.md): what to do and why it works, read down as a strategy and up as a theory.
- [A solution holds alternatives of one job](explanation/a-solution-holds-alternatives-of-one-job.md): read the implementation list for purpose and specificity; split by purpose.
- [Start from the flow](how-to/start-from-the-flow.md): write the flow the coherence paragraph describes, in the medium of the implementation, then what it reaches; rule S50.
- [Operator: who carries a solution out](reference/operator.md): how the field is written, when nobody else can do it, and lists.
- [Names and ids](reference/names-and-ids.md): the name leads every generated output, the id is the handle; rule S46.
- [Exit codes](reference/exit-codes.md): what 0, 1 and 2 mean for a script or a nightly job, command by command.
- [`esoi attest`](reference/attest.md): a recorded, reasoned attestation that an arm's changed code did not move its result.
- [Component documents](reference/component-documents.md): the `documents` column of components.csv, whose document a file is, rule S1 for it.
- [Knowledge search standard](reference/knowledge-search-standard.md): one research standard: every knowledge search as a small systematic review, and trials, observations and interviews, in three sizes; the specification format (`investigations.csv`, `investigation_items.csv`) and the worked example.
- [Experiments in ESOI](reference/experiments-in-esoi.md): an experiment as a specification of an intent's current focused exploration: it directs attention, fixes choices for a trial period, ends in a reevaluation; the fields, how several coexist, how an AI uses it, what to check in a consumer application's own experiment feature.
- [A cascading conditional's fields](reference/cascading-conditional-fields.md): the template's three parts (the metric's parameters, the value required to move on, other conditions), which field is a setting and which is text, where each is stored, and how it is shown and edited on a SPECS.md page.
- [Specifications beside the code](reference/specs-beside-code.md): the layout, the folder kinds, where each specification lives, what is generated and what is measured.
- [The specifications page](reference/specs-page.md): `SPECS.md`, the format of a field, link and new specification, the hidden comment, the commands `esoi specs where|show|set|edit|pages|apply` and what `esoi check` reports.
- [Artifacts](reference/artifacts.md): the one field that says where an implementation exists: code, folder, URL, command or words, with an optional note, and what reads each.
- [Field examples](reference/field-examples.md): for each field of a problem, an ideal and a solution, the template's prompt and the author's confirmed example, quoted from the specifications.
- [Milestones and tasks](reference/milestones-and-tasks.md): the structured milestones of a solution, `esoi next`, `esoi milestones migrate`, the milestone id a task in another system carries, the check S66.
- [Remote sync](reference/remote-sync.md): `esoi remote`, the `[remote]` table, the adapter contract, the state file and the merge rules.
- [The roots page](reference/roots-page.md): `esoi/ROOTS.md`, what a root is, the `roots.csv` that names each type's creating and applying root, and the gaps it shows.
- [The README of an intent folder](reference/intent-readme.md): the layout every generated page follows, and how it is measured.
- [Detail for AI on how a solution is applied, for checking](reference/how-a-solution-is-applied-ai-detail.md): the companion of the short page, with the solution flow beside its code, the proposals and what the code can run automatically.
- [Docs commands](reference/docs-commands.md): `esoi docs check` and `esoi docs wiki`.
- [Consideration commands](reference/consider-commands.md): `esoi consider` and its options.
- [Knowledge specifications](reference/knowledge-specs.md): one row per piece of knowledge a solution rests on, in `knowledge.csv`.
- [All templates](reference/templates/README.md): what each one is for.
- [Problem](reference/templates/problem.md), [Ideal](reference/templates/ideal.md), [Solution](reference/templates/solution.md),
  [Implementation](reference/templates/implementation.md) and [Metric](reference/templates/metric.md)
- [Intent](reference/templates/intent.md)
- [Intent folder layout](reference/templates/intent-layout.md) and [Solution folder](reference/templates/solution-folder.md)
- [Overall solution network](reference/templates/overall-solution-network.md)
- [Repository standard](reference/templates/repository-standard.md)
- [Review sheet layout](reference/templates/review-sheet.md)
- [Metric run policy](reference/templates/metric-run-policy.md)

## About these pages

The author's own words (the definitions, the principles and the intent template) are quoted from the
evolvable-structure skill's `SKILL.md` and regenerated whenever it changes, in
[the definitions, templates and principles](explanation/from-the-skill.md) and [the pages to fill in](reference/templates/README.md). To change a
question, change `SKILL.md`, then run `esoi template sync`. The repository's wiki is generated from this folder, so
edit pages here, not on the wiki. Every page sits in exactly one of the four folders (tutorials, how-to, explanation, reference),
following the Diataxis framework; `esoi docs check` enforces it.
