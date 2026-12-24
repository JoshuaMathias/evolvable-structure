# Specify small parts in one line

A full specification pays for a solution that others depend on and that alternatives compete for. For a helper of ten lines it costs more than the helper. So
how much is specified follows how much a part is worth, and it starts at one line that is written anyway.

| A part is | Its specification | What it costs |
|---|---|---|
| any function or class | the first sentence of its docstring: what it is for | nothing extra to write, nothing when it runs |
| replaceable: alternatives exist | `@solution` on its interface and `@implementation` on each alternative | a decorator, and about 1 to 3 microseconds for each call |
| worth improving on purpose | the fields of a solution: problems, ideals, a metric | the time to think them through |

The first level is standard: the [Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings) asks for that sentence, then the arguments and what is returned. The
code itself says the rest: what the part takes and gives, what it uses, what depends on it, and which solution it belongs to. No comment repeats a specification, because two copies of
one statement come to disagree.

`esoi parts` reads all of it, and `esoi parts FILE` shows one file's parts. It also names the few parts where more is worth most:

- a part that **many depend on and that has no purpose written**: write the sentence;
- a part that **several solutions use and that keeps changing**: consider making it a solution. That is a judgement. It needs a purpose no other solution holds, alternatives that could
  compete, and lasting use ([Extend before adding a solution](extend-before-adding-a-solution.md)).

The two counts, how many depend on a part and how often its file changed, only stand for value. The list is a place to look, never a finding.

What was learned about a small part goes in the `knowledge` of the solution it belongs to, or in the docstring when whoever calls the part has to know it.

## How this was chosen

Five designs were rated on the first tier of the metric by three raters (one AI model, from three perspectives). The other four were a row in the tables for every function with its id in a comment (0.28), the
full specification in the docstring (0.30), docstrings generated from the tables (0.35), and nothing at all below a solution (0.38). This one scored 0.74.
