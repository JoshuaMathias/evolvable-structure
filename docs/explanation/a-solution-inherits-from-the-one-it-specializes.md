# A solution inherits from the one it specializes

A narrower kind of a solution does the same job for a smaller range of cases. *Evolve code in Python* is all of *Evolve code*, for Python. Most of what is true of the general one
is true of the narrower one, and writing it twice lets the two drift apart. So the narrower one names the general one in `specializes` and states only what
differs. This is also known as subclassing.

```csv
solution_id,name,specializes,approach
greet-a-person,Greet a person,,Say hello by name.
greet-a-guest,Greet a guest,greet-a-person,
```

*Greet a guest* has the approach "Say hello by name", its metric and its best implementation, until it states its own.

## When to specialize

Think of a solution as a function, and of a new use case that comes along. Either you call the function, or you would copy it and edit it.

- **Call it** when it already does what the new use needs, given the right values. In ESOI this is [applying the solution](../how-to/apply-a-solution-to-an-intent.md) with arguments.
- **Copy and edit it** when something in it has to be different for this use: its interface, what is inside, or what counts as a good result. In ESOI this is
  specializing. You write only the edits. Everything you didn't edit stays connected to the original, so an improvement made there reaches you, as it never
  would with a real copy.

So **specialize a solution for a use case when you expect a different implementation to be best there, or when success means something different there.** A
solution has one authoritative metric, and that metric picks one best implementation. If the best one depends on the use, a single ranking answers only for the
average use, and may hand everyone something that is best for nobody.

| What you expect | What to do | As a function |
|---|---|---|
| The same implementation is best, with other values | Apply the one solution with arguments | Call it |
| Several ways to do the job, and one will prove best for every use | Keep them as alternative implementations of the one solution | Rewrite the inside for everyone |
| A different implementation is best depending on the use case | Specialize the solution for each such use case | Copy it and edit the inside |
| The use needs other parameters, inputs or outputs | Specialize it, or add an optional parameter when others would use it too | Copy it and edit the interface |
| Success means something different depending on the use case | Specialize the solution for each such use case | Copy it and change the test it has to pass |
| You don't know yet | Keep one solution and [measure per circumstance](../how-to/measure-per-circumstance.md). Specialize when a difference shows and matters | Call it, and watch the results |

**When the narrower solution stands for a whole category of uses,** what sets it apart has to hold for everything in the category: the same different idea of success, or
the same parameter, input or output that the general solution doesn't ask for. What differs only for some members belongs to them, or to a narrower category. Name the
full set of categories first, a name and a purpose each, before specifying any of them in detail: seeing the others is what shows where one ends.

The difference has to matter to the intent, and the use case has to be known before the work starts, so that everyone can tell which solution is theirs. Don't
specialize for a use that happens once.

### Each one is judged by its own success

Often every use case can be measured in the same way, with a different idea of success. Then each narrower solution states its own metric, which names the
shared measuring solution and fills in its own parameters. Take a training plan that many runners follow:

| Solution | Specializes | Measuring solution | What success is here |
|---|---|---|---|
| Follow a training plan | | Reach your own goal | Each runner reaches the goal they set, across all kinds of runners |
| Train for a first 10 km | Follow a training plan | Reach your own goal | Runs 10 km without stopping by the day of the race |
| Return after an injury | Follow a training plan | Reach your own goal | Runs three times a week for a month without pain |

- **A narrower solution** compares its implementations by its own idea of success. A plan of steady short runs can be best after an injury and lose for a first
  10 km, and both results are right.
- **When success means the same in every use,** the narrower solution states no metric. It inherits the general one and is measured on the cases of its own use. A
  checkout page for phones and one for desktops are both judged by orders completed, each on its own visitors.
- **The general solution** is measured by how well the individual uses succeed, each by its own idea of success, over a diverse set of them. This says whether
  what they share is any good. An average can hide a use that fails, so look at the lowest results as well.
- **The scale means the same everywhere.** Say for each use what 0, 0.5 and 1 stand for, and check that the goals are about equally demanding. Without that the
  results can't be combined.

A use case can be as narrow as one person. When everyone adapts a shared structure to themselves and is judged by a goal of their own, each of them has a
specialized solution, and the ways they try are its implementations. Someone who only fills in values, and is judged as everyone else is, applies the solution.

### What travels between them

An improvement to what they share is made once, in the general solution, and reaches all of them. Until a narrower solution has results of its own, it uses the
general one's best implementation. What proved best in one use case is a candidate for the others, and wins there only once it is measured there. When several
narrower solutions arrive at the same change, move it up into the general one. When two of them share the same idea of success and their results keep choosing
the same implementation, merge them, unless you still expect them to differ.

## Specialize or depend on

Is it a narrower kind of the other solution, doing the same job for a smaller range of cases? Then it specializes it. Does it, or its implementation, make use of the other solution
to do a different job? Then it depends on it, and the implementation names it among its Dependencies (`uses_solution_ids`). Nothing is inherited that way.

## What is inherited

| | From the solution it specializes | Its own |
|---|---|---|
| Fields | every field it leaves empty: description, purpose, approach, parameters, inputs, outputs, knowledge, milestones, operator and the rest | its name, its id, its interface name and what it states |
| Metric | the whole metric, when it states none | the whole metric, when it states one |
| Current best implementation | the one selected for the general solution | the one it selects itself |
| Other connections | none | its problems, ideals, implementations and dependents |

Tags and settings add up instead: a caution written on the general solution, such as "never reuse an answer", stays when the narrower one has tags of its own.

A solution specializes one other. That one may specialize another in turn, and what neither states comes from further up. `@library/solution` names a solution of
[a library](adopting-solutions-from-a-library.md).

## When it has its own metric

Stating a metric of its own does not by itself change which implementation is used. The best implementation of the general solution stays the narrower one's best until it selects its own, or
the results of its own metric choose another. It is shown as inherited and as not yet measured by the solution's own metric. The general solution's results never
count as the narrower one's: they answer another question.

## Where you see it

Nothing inherited is written into the narrower solution's files, so a change to the general one reaches it at once. Pages, `esoi spec show ID --tier 2`,
`esoi select ID` and `esoi why ID` show it with where it comes from. To state something yourself, write it: `esoi specs set ID FIELD "TEXT"`. To go back to the
inherited one, empty the field.

An inherited milestone is offered by `esoi next` once, at the solution that states it.

## When it can't be followed

`esoi check --findings` names a solution that specializes one that isn't there, several, or, in a circle, itself, and says how to correct it (rule S53). Until
then it inherits nothing and works with what it states.
