# Extend before adding a solution

A task that comes up is almost never a new solution. The solutions of an intent are its long-term jobs; a task is one occasion
that touches one of them. So extend what exists first, and create a solution only when one is genuinely missing and lasting.

## The one mechanism: consideration

A new solution, a measuring solution included, is considered before it is written, whatever it measures. Solution consideration lists the existing
solutions and the more foundational ones that could exist (those with more dependents than a solution in the intent the new one would join), in order of
the similarity of their problems first and then of their ideals, and the decision is recorded in the repository's consideration file (`[consider]
solutions` in the configuration; rule S69 flags a solution with no record): a new solution, a measure applied with parameters, or a solution placed
beneath a match (Place a new solution proposes the implementing intent). ESOI names no algorithm for finding them: Find an applicable solution is specified by its interface and measure, and the repository adopts an implementation
(`esoi.understanding.find_applicable_solution.find_applicable`), and with none adopted the consideration says so instead of ordering by words.

## The rule

When a new behaviour is wanted, look for the existing solution whose purpose it serves and extend that:

- **Add cases** to the solution's metric, so the new situation is measured.
- **Adjust the metric**, or its cascade, when the new situation needs a factor or a cheaper first stage.
- **Add an implementation** (an arm) when the new behaviour is another way of doing the solution's job, and one way is expected to be best for every use.
- **Add a flow step** in the composition arm when the behaviour is one more step in how siblings connect.

A switch that turns a behaviour on or off is an implementation or a variant of the solution that owns the behaviour, so the metric selects its default; never a flag whose default is decided apart from the metric. A caller that needs another arm
chooses it through the same selection cascade ([declare, call, measure, promote](graceful-selection.md)): a harness by `override()` to
compare arms on a metric, a deployment by `[selection]` to pin one for its users.

## The test for a genuinely missing solution

Create a solution only when all three hold:

1. It has a distinct purpose that no sibling holds.
2. Several alternatives could compete on one metric for that purpose.
3. It would still exist if the task that raised it were forgotten.

A group of failures on representative cases that keeps a definition of best of its own, and that rounds of change to a sibling's
arm do not fix, often passes it: that is depth a sibling cannot give ([breadth of cases, depth through the hierarchy](breadth-of-cases-depth-of-solutions.md)).
A one-off behaviour, a guard, a check or a step in a sibling's flow fails the test. It is an arm, a case set, a metric stage or a
flow step.

**A use case for which another implementation is expected to be best** also gets a solution of its own, as one that
[specializes](a-solution-inherits-from-the-one-it-specializes.md#when-to-specialize) the general one. Its distinct purpose is the narrower use, and it writes only
what differs, so it is the cheapest solution to add. The third condition still holds: it has to be a use that lasts.

## When you do create one

Write the justification against each sibling in its specification: its `purpose` carries its scope relative to its siblings, and its
`out_of_scope` says what it is not responsible for. A project can require the owner's approval for a new
top-level solution of its hierarchy by saying so in its own instructions; there, propose it as a decision rather than adding it.
Everywhere else, add it with that justification. Never hang a specification on an unrelated sibling to avoid creating the solution it
needs: the sibling's alternatives then stop competing on one metric.

## Two examples

- A check that an answer meets the goal condition it was asked for. A verifier solution already exists for judging answers, so
  the check is a new arm of it, and the situations it must catch become cases in its metric.
- A new source of data to take in. An intake solution already holds the ways of bringing data in, so the source is another arm of
  it, measured on the same cases.

See [the order of building](the-order-of-building.md), [when to create a sub-intent](when-to-create-a-sub-intent.md) and
[a solution holds alternatives of one job](a-solution-holds-alternatives-of-one-job.md).
