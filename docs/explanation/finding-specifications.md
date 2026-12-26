# Finding the specifications a new use case needs

A project's specifications grow past one reading. When a new use case or input arrives (a request, a bug, a design question), the
work that follows is only as good as the specifications it finds: the problems it concerns, the ideals that decide what
"better" means, the solutions and metrics already defined. Finding them is the first step of reusing ESOI, so it gets a
structure of its own.

## What this library does, and what it leaves to a system on top

Finding the right few specifications out of many is a natural-language problem, and a good pipeline has stages:

1. **Narrow cheaply** with words: index the specifications, score a request against them, keep the top candidates.
2. **Widen by meaning** where words differ: embeddings and a vector search.
3. **Choose finally** with a model that reads one-line descriptions of the candidates, often in parallel batches.
4. **Read in full** only what was chosen.

ESOI does stage 1 and the data model that makes stages 3 and 4 cheap, using the standard library only. The orchestration of
stages 2 and 3 (fusing the lists, a confidence gate, one judging call, links) is general and is in `esoi.understanding.spec_search.spec_search`; see
[One search for specifications and items](one-search-for-specs-and-items.md). The vector store, the embedding and the model call
are AI infrastructure and stay with the system built on ESOI (an agent runner that selects context is one), which injects
them. Putting a vector store here would make every adopter carry one.

## The specification index

`esoi spec index` builds a plain-JSON map of the specifications. It is generated from the specifications and never edited, so it cannot
disagree with them.

| Part | Holds |
|---|---|
| entry `id`, `kind`, `intent` | the specification's own id (stable across rebuilds), its type, the intent whose folder holds it |
| `title`, `summary` | tier 0 (one line) and tier 1 (a sentence or two), cut from fields every specification already has |
| `refs` | the specifications it links to, and the specifications that link to it, so a hit's neighbours can come with it |
| `n`, `digest` | the entry count, and a hash that says when a cached copy is stale |

Nothing is added to the template: the index is derived from the fields the five specification types already require, so a project
adopts it by running a command. Write specifications so their names and first sentences say what they are for; that is also what
makes them findable.

## Tiers: read only what the moment needs

The skill asks that the specifications themselves be structured to optimize the conceptual search tree, so a human or an AI only
has to review the information relevant to the task in the moment. The tiers below, intents and sub-intents as folders, and the
index and search above are how this library does it.

| Tier | What | Use |
|---|---|---|
| 0 | `kind id: title` | scan every specification; fits in a prompt |
| 1 | plus summary and linked ids | decide which candidates matter |
| 2 | the full specification row, read from the specifications | work from it |

## Commands

```
esoi spec find "a rival beats the default and nobody switches"   # top specifications, tier-0 lines
esoi spec find "..." -k 5 --expand 2                              # plus up to 2 linked specifications per hit
esoi spec show prob-winner-not-adopted --tier 2                   # one specification, progressively
esoi spec index --out spec_index.json                             # the JSON a consuming system reads
```

In code, `esoi.understanding.spec_search.spec_index.build(config)` returns the index and `find_specs(index, text, k, expand)` asks the finder passed to it, or the one the repository has adopted, for the entries that bear on the text (the text is the purpose of the job). The commands, `esoi find` and `esoi spec find` among them, use the lexical finder that comes with ESOI until you adopt another. A finder is adopted with `find_applicable.adopt(function)` or by naming `module:function` in `ESOI_FINDER`. Your own code that passes none and has adopted none gets `FinderNotAdopted`; `find_applicable.or_shipped()` gives it the one the commands use. A finder takes the purpose and optionally the approach, problems and ideals, and returns candidates best first, each with its likelihood of applying and the adapting parameter.

## What the metric does not show

Its cases are plain-words requests written against this repository's own specifications, so it shows that weighting and fields help
over bare overlap and that the scan is cheap; it does not show recall on a stranger's vocabulary. The pipeline above is why
that is acceptable: a miss at stage 1 is what stage 2 is for. A consumer should measure the whole pipeline on its own requests.

Finding the specifications is half of it. When a matter concerns several solutions, each one is given its own pass with a prompt its
network of specifications forms: [give each solution its own consideration](../how-to/give-each-solution-its-own-consideration.md).
