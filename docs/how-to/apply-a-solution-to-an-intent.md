# Apply a solution to an intent

An intent that needs what a solution already does applies it instead of writing it again. The intent keeps one row per use in `applied_solutions.csv`, beside its `solutions.csv`. The row says only what is the intent's own; the solution's name, purpose, approach, interface, problems and ideals are read from where the solution lives.

## The row

| Column | Meaning |
|---|---|
| `applied_id`, `intent_id` | The row's id and the applying intent |
| `kind` | `solution` (one of the intent's solutions) or `measure` (carries one measuring solution's parameters for the solution in `serves_solution_id`) |
| `origin` | `@<library>/<solution>` (the same grammar and chains as `adopts`), `@esoi/<solution>` (a solution of the installed package) or `@intent:<intent>/<solution>` |
| `version_policy` | `latest`, or `pinned:<version>`. Empty means `latest`; use `pinned` for a solution another person shared outside a library |
| `implementation_id` | Empty: selection picks the best implementation for the context |
| `parameters` | JSON: the value of each interface item, `{"pace": "weekly", "abilities": {"from": "abilities"}}`; `{"from": name}` passes down a parameter of the solution that contains the intent |
| `sources`, `by`, `certainty`, `application_answer` | The per-use answer, shaped like an ESOI application's use record: where each value came from (`stated`, `known`, `default`, `inferred`), who gave it (`person` or `ai draft`), how sure the person is (a level of the named scale `certainty`; none for a draft the person has not seen), and the answer in their words |
| `serves_problem_ids`, `serves_ideal_ids` | Which of the intent's own problems and ideals this use serves |
| `knowledge_ids` | Reserved |

A metric may name a `measure` row in its `measuring_solution_ids`.

## Check it

`esoi check` reports rule S70: the origin resolves, a pinned version exists, each binding names a real item of the origin's interface, a pass-down names a parameter of the containing solution, every required parameter is bound (a parameter whose description says optional or default is not required), `serves_*` ids exist in the intent, an answer exists only where the origin has an application question, a person's answer has a certainty on the scale, and the row copies nothing the origin says. An origin that cannot be read is informed, not failed.

The intent's page shows each applied solution in its code view as a call of its origin.

## From code, with plain dicts

```python
import esoi

lookup = esoi.apply_solution_lookups(my_library_lookup, esoi.esoi_solution_lookup)
applied = esoi.apply_solution(row, lookup, scope=esoi.ApplyIntentScope(problem_ids, ideal_ids, solution_ids), containing_parameters=["abilities"])
applied.ok, applied.problems, applied.read_through, applied.update_available
```

A lookup is a function `lookup(origin, version) -> row or None` returning the origin solution's columns (it may raise `esoi.ApplyOriginError`). `esoi.SolutionDictLookup(libraries={...}, intents={...}, versions={...})` builds one from dicts, and `esoi.esoi_solution_lookup` answers `@esoi/<solution>` from the package. `esoi.apply_solution_code(list_of_applied)` returns the code view lines.

The interface of this solution is declared in `implementations/python/esoi/understanding/apply_solution/interface.py`, and its arm reads each applied row through to its origin with the code above.
