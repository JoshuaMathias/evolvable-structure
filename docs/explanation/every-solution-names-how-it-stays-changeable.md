# Every solution names how it stays changeable

A solution promises that its implementations can change without effort or risk for whoever depends on it. A function keeps that promise by
nature: callers use its interface, and the code behind it can be swapped. A table, a screen design, a page or a routine has no interface unless
someone gives it one, so calling it a solution does not make it changeable. What keeps the promise differs with what the solution is made of.

So each way of keeping it is itself a solution, an **approach**. Building with an approach is applying it: an implementation applies `evolve-python-code`, and
its Dependencies (`uses_solution_ids`) name it, as they name every other solution the implementation applies.

```csv
implementation_id,uses_solution_ids
order-history:event-table,evolve-our-postgres-schema
order-history:monthly-files,evolve-data-model
```

The implementation holds it because the material is the implementation's choice: another implementation of the same solution may be made of something else and
apply another approach.

## The approaches

All of them are narrower kinds of *Evolve without breaking dependents* (`evolve-without-breaking-dependents`), which asks the same five things of any
material: what stays stable, what is free to change, how dependents are bound to the stable part alone, how a change reaches them, and what
shows that they still work.

| Approach | What stays stable | What is free to change |
|---|---|---|
| `evolve-philosophy` | the names of the assumptions a judgement cites | the assumptions, and the judgements made again from them |
| `evolve-design` | the role of each element and value | the values, components and layout that fill the roles |
| `evolve-data-model` | the questions readers ask and the facts writers state | the stored shape, moved by a migration |
| `evolve-code` | the interface callers name | every implementation behind it |
| `evolve-python-code` (specializes `evolve-code`) | what `@solution` declares | what `@implementation` declares |
| `evolve-documentation` | a page's address, its question and the source of each fact | the words and the arrangement |
| `evolve-way-of-working` | what is handed in, what comes back and when | the steps, the tools and who does them |
| `evolve-research` | the question and the stated certainty | the method, the sources and the conclusion |

They are held under the solution *Provide evolvable approaches*, in the intent *Evolvable Approaches*
(`implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/`), as measures are held under *Provide measuring solutions*.
`measure-by-perspective` is not one of them: it is the general form of a measure, and an implementation of a measure applies an approach like any other.

## A data model, the hardest case

Nothing in a table stops a reader from naming a column, so the code has to supply the interface that the data lacks. In Python that is one function,
`evolve_data_model`. This is how ESOI keeps the definitions of an intent, whose stored shape changed with template 15:

```python
stored_definitions = evolve_data_model(
    shapes=(Shape("a line for each term", recognises=..., read=read_lines),
            Shape("a term with labelled lines", recognises=..., read=read_entries, write=write_entries)),
    examples={"Intent: A future state.": (Definition("Intent", "A future state."),)})

stored_definitions.read(cell)        # the same facts, whichever shape the cell is in
stored_definitions.disturbed()       # [] while every reader still gets what it got before
```

The pages that show definitions ask for a `Definition` and never see the text it was stored as. When the shape changed, none of them had to be edited to keep
working. What the function asks for is the approach:

1. **Name the facts and the questions asked of them.** Readers call `open_orders(customer)`, never `SELECT ... WHERE status = 2`. This is the solution's interface.
   Add a fact with a default and rename none: a reader of the old name would be disturbed.
2. **Treat each stored shape as an implementation** of those questions and facts. Two shapes can be compared on the same cases, like any two
   implementations.
3. **Move between shapes in steps that can each be undone:** add the new shape beside the old, fill it from the old, write to both, move the
   readers over, and remove the old when nothing reads it.
4. **Let a check find what goes around the interface,** such as a query outside the module that owns the shape.

The other materials follow the same form. A design's interface is its named roles, a page's is its address and its question.

## Where a more specific approach goes

It specializes the broader one (`specializes`); it is not a part of it. A part (a sub-solution) does some of the whole's job, while a narrower kind does the
same job for a smaller range of cases: `evolve-python-code` is all of `evolve-code`, for Python. This is the only use of `specializes` here. Ask of any two solutions: is the
first a narrower kind of the second, doing the same job for a smaller range of cases? Then it specializes it. Does it, or its implementation, make use of the second to do a
different job? Then it depends on it. Keeping an order history is no kind of evolving a schema, so it applies the approach. What a narrower kind takes over is in
[A solution inherits from the one it specializes](a-solution-inherits-from-the-one-it-specializes.md).

Its file lives with the intent that needed it. ESOI holds the kinds that anyone could use. An approach for the database or the frontend
framework an application uses lives in that application and names the general one:

```csv
solution_id,name,specializes
evolve-our-postgres-schema,Evolve our Postgres schema,@esoi/evolve-data-model
```

`@esoi/...` needs no configuration: the installed package carries its own specifications.

A solution counts as an approach when what it specializes leads to `evolve-without-breaking-dependents`, here or through a library. Its id says nothing: an ordinary solution may be called
`evolve-our-pricing`. That is why a project written before version 16 of the template moves its approaches to the dependencies (`esoi migrate approaches`) before it records the version: until then a
solution that names an approach in `specializes` is read as one that applies it, and from then on as a narrower approach. `--keep ID` leaves the approaches of the project's own where they are.

Go one level deeper only when the narrower kind has a different definition of best, or a different way to bind its dependents. When it only fixes
a parameter, use the broader approach.

## Tracked, never required

Naming an approach brings its tags and settings, and changes no code. An implementation carries one out when its code uses the approach's function: `@solution("id")` on the interface for
Python code, `evolve_data_model(...)` for stored data. An implementation made of several materials can apply several.

`esoi evolvability` lists the approach that the implementation in use of every solution applies, whether its code carries it out or only names it, and the solutions that name none.
`esoi evolvability ID` shows one, and for an approach that is only named it puts the approach's questions, to be answered by whoever builds it. `esoi check` says the
count in one information line once a project names its first approach. Nothing fails. A solution that finds no approach that fits is the sign that
one is missing.

A dependency is used and not a tag, because it also says which approach, and what that approach asks. The approaches that are functions so far are the ones for
Python code and for data models. The others are questions until someone builds them.

## When your project named approaches in `specializes`

Before version 16 of the template, this page taught to name the approach in the solution's `specializes`. That was a mistake: it said that keeping an order
history is a kind of evolving a data model. A project written that way keeps working, with the same tags and settings, and `esoi check` says in one
information line how many solutions it concerns. Move them with one command:

```bash
esoi migrate approaches --dry-run    # which implementation will name which approach
esoi migrate approaches
```

It adds the approach to the dependencies of the selected implementation, or of all while none is selected, and takes it out of `specializes`. It lists the
solutions that have no implementation yet, since nothing applies an approach for them.

## Objects with parts

A solution often uses or changes one part of something larger. Take a person, `self`, who has goals and a schedule, and a solution that plans the week:

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Schedule:                      # declared by the solution that owns schedules
    monday: str = ""
    tuesday: str = ""

@dataclass(frozen=True)
class Self:                          # declared by the solution that owns the person
    goals: tuple = ()
    schedule: Schedule = Schedule()

def plan_week(goals: tuple, schedule: Schedule) -> Schedule:
    return replace(schedule, monday=goals[0])

me = Self(goals=("write", "rest"))
me = replace(me, schedule=plan_week(me.goals, me.schedule))
```

The last line shows everything: planning reads the goals and the schedule, and only the schedule changes.

- **An object is typed, not a dictionary.** Its fields and their types are declared once, in a frozen dataclass. A misspelled field is an error where it is
  written, and an editor knows the names. A dictionary or JSON is one way the object can be stored or sent. It is turned into the object where it comes in.
- **The solution that owns the object declares its fields.** When the object is stored, that solution carries out `evolve-data-model`, so an older stored
  shape still gives the same object. A new field comes with a default, so nobody who makes or reads the object has to change.
- **The object has no behaviour.** What can be done with it is in functions, and each function that is worth replacing is a solution with its own
  implementations. In a class with methods, planning could only be replaced through the class that holds it.
- **A solution takes only the parts it uses.** It depends on those and not on the whole, so the rest of the object can change without reaching it. A solution
  that takes all of `self` says plainly that any change to it may matter.
- **What changes is an output.** The object that was there before is not altered, so what was kept from an earlier step stays true.

There are three kinds of module, then: small types that make up larger ones, functions that make up larger functions, and the solution that owns each. A project
that needs more fields makes a type that contains this one, and does not subclass it.

The cost is that an implementation that needs one more part needs a new parameter, and the flows that call it have to pass it. Give the parameter a default, so
that they keep working until they do.

In a specification, an input or output names the part: `self.schedule (what is planned for each day)`. A flow kept as data reads and writes a part in the same
way, with the object as a mapping there:

```json
{"id": "plan", "call": "plan-week", "input": {"goals": "self.goals", "schedule": "self.schedule"}, "as": "self.schedule"}
```
