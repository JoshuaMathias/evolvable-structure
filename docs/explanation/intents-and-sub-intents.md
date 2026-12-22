# Intents and sub-intents

An **intent** is a container. In the author's words, "An intent is like a folder containing the files of the other five
specification types": problems, ideals, solutions, implementations and metrics. It has a name and a vision statement in
present tense (for example "The world is ..."), from the [intent template](../reference/templates/intent.md). The template says what
it is not: "A general category like "parenting" or "career." An intent is also not an organization itself, rather the
container of specification that clarifies why the organization exists (as a solution and implementation within an intent)."

## The top intent and its single top solution

A project's top intent is custom to the project: its name and vision statement say why the project exists, in the
project's own words. It is never "the structure", and it is not the folder that holds it. The evolvable structure a
project applies is a solution inside its top intent ("The structure itself is an implementation of a solution which
defines the purpose of the structure"), whose implementation may use the generic solutions kept in this repository. The
top intent need not sit in the top folder of a repository; a configuration says which folder holds it.

The author's bullet: "Start with one at the top: Every project, repository, organization, big goal, etc. has a single
solution which encapsulates sub-solutions for more specific components." Everything implemented falls under a solution.
The top solution's implementations are the ways of carrying it out: plain implementations, implementations that are
specified as sub-intents, and implementations that build on solutions of this or other intents.

## How a repository records intents

ESOI does not require folders. A repository records its intents in one of two layouts, both implementations of the `intent-registry`
solution and both measured by `metric-navigable-records`: the `esoi/` folder below, with every specification in the structure folder, or
[specifications beside the code](../reference/specs-beside-code.md), where each solution's specifications live once in the folder that holds its
code and each such folder has a generated README. The measurement selected specifications beside the code, and this repository's own
[specifications](../../implementations/python/esoi/README.md) use it; a repository whose build or framework fixes its folder structure keeps
the `esoi/` folder. Either way esoi helps keep the specifications and the code in step: the ownership map ties every file to a
solution, and the check names a file with no solution and a specification with no file. The layout of the `esoi/` folder:

```text
esoi/                       the folder that holds the top intent (the default; `structure/` and `docs/structure/` work when configured)
  intent.csv                its specification: name, vision statement
  problems.csv  ideals.csv  solutions.csv  implementations.csv  metrics.csv
  network.md                optional prose view
  review-sheets/            a sub-intent: a folder named by its intent_id, with its own intent.csv
    intent.csv              its specification, plus `implements`
    solutions.csv ...
```

- The top intent's folder is the configured structure folder.
- A sub-intent is a subfolder of its parent intent's folder that contains an `intent.csv`. Folders without one (a
  generated tracker, for example) are not intents.
- Naming convention: a sub-intent's folder is named by its `intent_id` (rule S28 checks it), so the folder name finds
  the intent and the intent id finds the folder.
- A sub-intent's `intent.csv` has `implements`, the full id of the implementation in the parent intent that it arises
  from. Its `opportunities` (a field of the intent template, as for every intent) state the opportunities that
  justify it. The top intent leaves `implements` empty.
- The parent's `implementations.csv` names the sub-intent in an optional `sub_intent` column, so the link can be followed
  from either side, and lists in `uses_solution_ids` the solutions, anywhere in the tree, that the implementation builds
  on through their interfaces.
- Ids are unique across the whole tree, so any link column can name a specification in another intent.

When to create one is in [when-to-create-a-sub-intent.md](when-to-create-a-sub-intent.md).

## How the solutions of an intent fit together

An intent operates through a coherent, evolving set of solutions, and says so in two fields of its `intent.csv`.

- **`solution_coherence`** (required): one paragraph on how all the intent's solutions fit together to accomplish its vision
  statement. Write it in your own words; `esoi check` prints a note (not an error) for each solution of the intent that the
  paragraph names neither by name nor by id (write the paragraph in display names; ids are optional handles), and a blank paragraph is reported like any other required field (S28).
- **`solution_diagram`** (optional): how the solutions connect in the intent's implementation, what is transferred on each edge and
  in which direction. The specifications already say most of it: an implementation builds on other solutions through their interfaces, so
  `esoi diagram` draws the intent's solutions as nodes and, from the solution that provides to the one that builds on it, an edge
  labelled with the provider's `outputs`, as Mermaid in `diagram.md` (GitHub renders it). Keep the hand-written field for what the
  interfaces do not say: a flow no implementation declares yet, or why the edges are shaped as they are.
- **`definitions`** (optional): the terms the intent's specifications use, one per line as `Term: definition`, ordered by when each term
  first appears in the intent's fields (implementation fields included). An intent inherits the definitions of every intent above it, so
  a term is written once, where it is introduced; a term written again lower down replaces the inherited meaning. Each README of an intent
  or solution folder lists the terms that apply to it in a `## Definitions` section, each inherited term linking to the intent that
  defines it, and an intent's `SPECS.md` page shows the inherited ones beside the editable field. The definitions of ESOI's own terms
  (Evolvable, Structure, Evolvable Structure, Adaptable, Intent) are the `definitions` of ESOI Standards, in the author's words.

Every solution is motivated by at least one problem of its own intent (rule R3 inside S26); it may also link problems of other
intents or of the parent's network, but not only those.

## What has no children

Problems, solutions, implementations, ideals and metrics have no direct children, except as a way to elaborate: a
problem can describe areas as sub-problems, an ideal can have sub-ideals, and a metric can have parts (the optional
`parent_problem_ids`, `parent_ideal_ids` and `parent_metric_ids` columns). There is no solution under a solution.
Structure between solutions is a dependency, written as `uses_solution_ids` on the implementation that builds on another
solution's interface.

## Reading the "Start with one at the top" bullet

The quoted bullet says the single top solution "encapsulates sub-solutions for more specific components". In the current
terms, the more specific components are what the top solution's implementations are made of: sub-intents (each with
solutions of its own) and the solutions those implementations build on. The words are the author's; the structure that
carries them is intents. In this repository the top intent has six solutions, each implemented by a sub-intent: `design-framework` (ESOI Standards), `communicate-intent`
(Pragmatic Understanding), `ensure-structure` (Structure Tools), `optimize-intent` (Pragmatic Optimization), `operate-esoi` (ESOI Runtime) and
`apply-framework` (ESOI User Interface), whose implementation builds on the other five.

## The legacy two-level layout

Earlier versions of ESOI described two levels: a short **overall solution network** written first from the owner's intent
(problems, ideals, one overall solution with areas, alternatives and top metrics), and **detailed specifications** that named the
part of it they served in `parent_problem_ids`, `parent_ideal_ids`, `overall_solution_ids` and `parent_metric_ids`.
Repositories that use `overall` in their configuration still load and check that way. It maps to intents like this:

| Legacy | Intent model |
|---|---|
| The overall network (a folder of specifications) | The top intent |
| The overall solution and its areas | The top solution; areas become implementations, sub-intents, or separate solutions in the intent |
| A detailed solution with `overall_solution_ids` | A solution of the top intent (same intent) or of a sub-intent (in a subfolder), with `uses_solution_ids` where it builds on another |
| Detailed problems and ideals with `parent_problem_ids` and `parent_ideal_ids` | Unchanged: sub-problems and sub-ideals elaborate a problem or an ideal |
| A top metric fed by `parent_metric_ids` | Unchanged: a metric's part |

A migration, step by step, is in [migrate-to-intents.md](../how-to/migrate-to-intents.md).
