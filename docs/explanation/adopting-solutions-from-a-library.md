# Adopting solutions from a library

An application often needs solutions a shared library of ESOI specifications already defines. Picture an application adopting a shared hub of AI
solutions: the hub defines how to route a request to a model, how to remember a conversation, how to judge an answer. The application needs
all of that, and it also needs things only it has: its own users, its own data, its own metrics. If it copies the hub's solution specifications, it
ends up with about seventy-four specifications of which many restate the hub's. Each copy has its own vision, problems and ideals, so the
structure is large, two places say the same thing in different words, and the copies drift as the hub changes.

## The principle

A solution is defined once, in the repository that owns the job. A repository that needs the same job **adopts** the solution: it records a
reference to the library's solution and nothing else the library already says. What the application adds is only what differs: its own
arms (implementations) that compete under the library's metric, its own metrics, ports and components, its own binding and configuration, and
the solutions that are its own.

An adopted solution is a solution of the application in every way except its words. Its id resolves wherever a solution id resolves: an
arm, a metric, a port in `interface_name`, a component, a waiver, a tracker row or another arm's `uses_solution_ids` may name it, and the
run-time selection, the lock file and `esoi run --stale` treat it like any solution. Only what the library already says (description,
purpose, approach, scope, milestones, problems, ideals and role) is inherited, so the rules that read those words (the template fields,
problems and ideals of S26 and S20, S46) do not apply to an adopted row.

This is [override only what differs](override-only-what-differs.md) applied to specifications, with [a metric building on its
foundation](a-metric-builds-on-its-foundation.md) as the way the two measure together and [dependence by name](cross-dependency-by-name.md)
as the way the reference is written.

## Three kinds of specification

| Kind | What the library has | What the application records | Where its vision, problems, ideals and role come from |
|---|---|---|---|
| **Adopted** | The solution is defined | A reference (`adopts`), its binding, and its own arms, metrics, ports and components | The library, never copied |
| **Specialized** | A general solution, of which this is a narrower kind | What differs, naming the one library solution it specializes (`specializes`) | Problems and ideals are its own; every field it leaves empty, its metric and its best implementation come from the library's |
| **Own** | Nothing for this job | Full specifications: problems, ideals, role, metrics and code | Its own |

A plain id in `specializes` names a solution of the same repository. What is taken over, and what isn't:
[A solution inherits from the one it specializes](a-solution-inherits-from-the-one-it-specializes.md). A library solution that an implementation makes use of to
do another job is applied, not specialized: it is among the implementation's dependencies (`uses_solution_ids`).

A solution specializes one other at most. The test: it does the same job for a smaller range of cases, and everything promised about the general solution also holds for this
one. If it is only true of the job, such as that it handles personal data, it is a tag:
[Specialize or tag?](../how-to/navigate-standards-by-risk-tag.md#specialize-or-tag)

### The test for choosing

Ask of the job in front of you: would a stranger's use of the library need this?

1. **Yes, and the library already has it**: adopt it. Do not write a vision, problems or ideals.
2. **It is the library's job, and only the data is this application's** (its documents, its users, its vocabulary): apply it, with these as the arguments.
3. **It is the library's job, but another implementation is likely to be best here, or success means something different here**: specialize it. The
   specialized solution says in one short sentence what is different, and inherits the rest. See
   [When to specialize](a-solution-inherits-from-the-one-it-specializes.md#when-to-specialize).
4. **Only this application has the need**: it is your own solution. It carries its own metrics, customization and code.

An own solution that proves general, because a second application wants it, is proposed back to the library, which then owns it and the
application adopts it. Until then it stays yours.

## What an adopted specification holds

An adopted solution is one row in the application's `solutions.csv`. It has an id, a name and an `adopts` cell written
`@<library>/<solution id>`, the same form a specification already uses to name another project's solution in `uses_solution_ids`. Everything the
library defines stays empty in the row: the description, purpose, approach, scope, milestones, knowledge, measures of success, problems,
ideals, delegation and change driver. The row may carry what is the application's: the implementations it adds, which one is selected,
and the interface name.

Which repository `<library>` means is configuration, not a specification: `[adopts.<library>] repo = "../hub"` in `esoi.toml`, with an optional
`url` that the generated pages link to instead of a relative path.

### Chains: a library that itself adopts

A library's row may itself adopt from another library (the application adopts the hub's row, which adopts the framework's). The reference is still
one `adopts` cell; the words are the **root row's**, the first row down the chain with no `adopts` cell. Each hop's `@library` name is read in the
configuration of the repository the row lives in, so the hub says where the framework is, not the application. Every reader of an adopted row's
words (the measuring name, purpose and limitations of a metric, the generated page, rule S53's comparison) follows the chain through one function,
`follow` in `esoi.structure.library_adoption.resolve`. Adopting from the library that defines the method itself remains the better habit, because
it makes the application depend on one fewer hop, but a chain is not an error. A chain that does not reach a root row is an S53 finding that names it:
a cycle, a library or solution missing at some hop, or more than `MAX_CHAIN_DEPTH` hops (8).

### How the application's own arms register

An arm the application adds to an adopted solution is an ordinary row in `implementations.csv` whose `solution_id` is the adopted
solution. Its code declares `@implementation("<the library's solution id>", "<arm name>")` and follows the library's interface, because the
library's metric and selection call it through that interface. It competes with the library's own arms on the library's metric: the
application does not write a second set of cases for a job the library already measures.

### How the application's metric builds on the library's

The metric that scores the adopted solution in the application is declared with `[builds_on]`, so the library's recorded per-case results
are reused when current and the application runs only the cases that are its own (its real requests, its own data). The application's
number is one balanced score at rising fidelity, never a second criterion. The rules of that mechanism are in [A metric builds on its
foundation](a-metric-builds-on-its-foundation.md); adoption adds only the specification that says which solution the metric is about.

## What the checks say

`esoi check` informs (rule S53) and never fails:

- an adoption that does not resolve: the library is not configured, cannot be read, or has no such solution, at any hop of the chain, and a chain that cycles or is longer than `MAX_CHAIN_DEPTH`;
- an adopted specification that restates what the library already says (a description, problems or ideals of its own);
- an own solution whose purpose and description say the same job as a library solution, with the next action: adopt it, specialize it, or
  record why the job differs;
- an arm under an adopted solution whose code does not declare the library's solution id, so the library's interface does not reach it.

The generated page of an intent shows an adopted solution as a link to the library's page with the root row's description of it, read
from the library at generation time and never written into the application's specifications. Specialized and own solutions appear as any
solution does.

## What this does not do

It does not copy, vendor or snapshot the library's specifications. It does not decide that two solutions are the same job: a person does, and
the check only points at likely cases. It does not make the library a dependency of the application's runtime: adoption is about specifications,
and how the code reaches the library's arms is [assembly by name](cross-dependency-by-name.md).

How to adopt a solution is in [Adopt a solution from a library](../how-to/adopt-a-solution-from-a-library.md). What is general and what
stays in an application is in [What belongs where](what-belongs-where.md).
