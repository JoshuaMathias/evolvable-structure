# Judge whether a change enables progress over time

A metric says how good a result is. It does not say whether the work sits in the right place, or whether the next change can build on it. One measuring solution, Measure structure fit
(`measure-structure-fit`), answers that for every metric, so an improvement to it reaches all of them.

## How thirteen principles became two questions

Ask three things of each principle, and stop at the first that settles it:

1. **What does it judge?** The change, the text of a specification, or a metric. Specifications and metrics already have a rating of their own.
2. **Can code check it?** Then a rule of `esoi check` applies it, at no cost.
3. **Could it change a decision that no question already asked would change?** If not, it is merged into that question.

| Principle | Free check | What judges the rest |
|---|---|---|
| 1 Practical, evolvable structure first | | Belongs |
| 2 A coherent set of solutions | S1, S6, S11, S19, S30 | Belongs |
| 3 A source of truth | S7, S20 | Builds |
| 4 The best implementation in use | S10, S33 | the `metric-fit` rating |
| 5 Improved over time | | Builds |
| 6 Applied to principles, gaps covered | S20, S26 | nothing more is asked |
| 7 Be humble | S62 | the `metric-fit` rating |
| 8 Leverage existing structure | S69 | Builds |
| 9 No duplication | S18, S29, S57 | Builds |
| 10 Long-term outcomes cascade down | S32 | the `metric-fit` rating |
| 11 Useful long-term | | Builds |
| 12 Minimalism | | the `specification-quality` rating |
| 13 Clarity | S46 | the `specification-quality` rating |

The table is kept in code (`structure_fit/principles.py`), and a test compares this page with it.

## The two questions

**Belongs:** is it in the place whose stated purpose it serves, inside the scope of its solution, and toward the next priority?
**Builds:** does it use what exists, leave one source of truth for each thing, and let the next change build on it without rework?

| Level | Belongs | Builds |
|---|---|---|
| 0 | Misplaced | Restated |
| 0.25 | Out of scope | Dead end |
| 0.5 | Split | Partly reusable |
| 0.75 | Placed | Extendable |
| 1 | At home | Foundation |

Both have to reach 0.75. Belongs decides before Builds. `esoi.named_scale("structure-fit")` holds the full meaning of each level.

## Steps

1. **Decide whether to rate at all.** Rate work that creates specifications or structure, and results a metric cannot tell apart. `worth_rating` answers this, and stops at a free check that already found a fault.
2. **Write the brief:** the change, the places and what each is for, the solution it serves, the next priority, and what a search found that already exists. The other implementations of the same solution are left out: they are alternatives a metric chooses between, never duplicates. A brief without the last part is not rated,
   because whoever repeats something is the one who does not know it exists.
3. **Rate it.** The library calls no model, so give it yours, or answer the two questions yourself with `fit`:
   ```python
   from esoi import structure_fit
   found = structure_fit.rate(structure_fit.Brief(change=..., places=..., solution=..., next_priority=..., exists=...), ask_model)
   ```
   It is one call. Pass `structure_fit.defined_levels_prompt` as `words` for a stricter reading that defines every level for each question: it costs twice the words and refuses more sound changes.
4. **Act on it.** A refusal names the part to mend. Mend that part and rate again.
5. **Settle a near tie** with `structure_fit.settle(contenders, in_use, variation)`. The higher result wins, however small its lead. A lower one with better structure wins only when the higher one
   is not significantly better and leads by no more than the metric's run-to-run variation (the same implementation run more than once). If variation was never measured, the higher result stays
   and the reason says structure could not be applied. One that has only passed a lower tier becomes the direction of the work, and what is in use stays until the new one passes that tier. The
   rating is never added to a metric's score. You don't have to remember this: when a recorded
   run, `esoi cascade` or `esoi check` meets a near tie with a rating missing, it prints the `esoi structure-fit` command for each one, and what is in use stays until they are rated. Once they are,
   the tie is settled without anything more to do.

## Keep the rating of an implementation

State once where changes can go, in `esoi.toml`: `[consider] places = "docs/layers.md#Where each piece goes"` (a file, or one section of it). Then:

```bash
esoi structure-fit <solution>:<name>                    # prints the prompt, its brief filled from the specifications and the project's search
esoi structure-fit <solution>:<name> --answer '<json>'  # keeps the reply
```

The rating stops counting when the implementation's specification changes, and a person's rating (`--judge human --by NAME --evidence WHERE`) counts over an AI's. Once a project keeps a rating,
`esoi check` lists, as advice, every solution whose selected implementation has none, once the project keeps any rating (rule S75; it never fails the check, and a waiver says why a solution does not apply it).
