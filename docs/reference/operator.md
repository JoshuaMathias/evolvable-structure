# Operator: who carries a solution out

The optional field `operator` of a solution says who normally carries it out by providing its inputs. It is written `name (type)`.

| Written | Means |
|---|---|
| (empty) | Nothing is said. This is fine everywhere and never a finding. |
| `Ana (human)` | Ana normally does it, and anyone can. |
| `Ana (human, required)` | It can't be carried out without Ana. |
| `Ana (human); nightly run (automation)` | A list: any one of them, and anyone else can. |
| `Ana (human, required); Ben (human, required); intern (human)` | Ana and Ben are both needed. |
| `[Ana (human); Ben (human)]; [auditor (entity)]` | Lists in a list: every inner list is needed, by at least one of it, or by all of it that are marked required. |

The name only has to tell the operator apart within the intent. Lists may hold lists again. The innermost ones count.

## Types

`AI`, `human`, `entity` and `automation`. A project adds its own in `esoi.toml`:

```toml
[records]
operator_types = ["guild"]
```

## Set it and see it

```bash
esoi specs set plan-the-week operator "Ana (human)"
```

An intent that applies a solution can name its own operator for that use (the field `Applied solution: Operator`), in the `operator` column of its `applied_solutions.csv` (or with `esoi answer`). It holds in place of the solution's. So who does a step of ESOI's own flow can be said too, such as who chooses what to do next: [who does a step](../explanation/how-a-solution-is-applied-from-start-to-finish.md#from-what-somebody-says-to-somebody-doing-it).

It is shown on the solution's page, by `esoi spec show ID --tier 2`, and by `esoi next`, with the command that shows what the operator should know first
([one solution's prompt](../how-to/give-each-solution-its-own-consideration.md)). For a program, `next_focus` gives it as the `operator` of each candidate.

A field that can't be read is a finding of `esoi check` (R9) that says why and how to write it.
