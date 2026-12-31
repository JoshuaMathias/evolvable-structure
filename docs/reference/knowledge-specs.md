# Knowledge specs

One row per piece of knowledge a solution's definition or implementations rest on, in `knowledge.csv` in a specs folder beside
`problems.csv`. A row may serve several solutions; a solution's `knowledge` cell becomes the list of its rows
(`knowledge.csv: k-cards-1;k-cards-2`).

## Template

| Field | What to write |
|---|---|
| `knowledge_id` | a stable id, `k-<solution id>-<n>` by default |
| `claim` | one sentence |
| `kind` | assumption, best guess, evidence, theory, perspective, feedback or lesson |
| `source` | `result:<component>/<arm>@<date>`, `url:<address> grade <A-D>` (each letter as [the public evidence grade](../how-to/use-public-evidence.md#the-grade-in-short) defines it), `person:<who>, <date>: "<their words>"`, `mistake:<spec id>`, or free text (the weakest) |
| `perspective` | from whose perspective it holds, a person's or a domain's (a field of study or tradition, as for a dissertation or a research system) (optional; a row without it stays valid; a library field, defined here and not in the template) |
| `context` | in what context (population, conditions, time) it holds (optional; a library field, one question apart from the perspective) |
| `solution_ids` | the solutions it informs, `;`-separated |
| `status` | active, superseded, contradicted or expired |
| `status_by` | what superseded or contradicted it |
| `recorded` | the date it was recorded |
| `expiration` | the date it must be re-confirmed by (optional) |
| `investigation_id` | the investigation that found it, a row of `investigations.csv` (optional; [knowledge search standard](knowledge-search-standard.md)) |

A repository that lists its spec files in a component's `path` (rule S1) and excludes them from `code_paths` (so editing a spec
does not make a result stale) lists `**/knowledge.csv` the same way.

## How an item is written (the standard)

Knowledge is a short list for people: what is known that informs the solution, one item at a time. Each item holds one perspective, a person's or a
domain's (a field of study or tradition): similar claims from distinct perspectives are separate items, each worded from its own perspective, never merged
into one (a reader may show them together as agreement, and they stay separate rows). The fields have prompts like the template's, defined by the library
and not by `SKILL.md`: [the knowledge template](templates/knowledge.md). Write each item as:

1. **One claim sentence** that says what the knowledge implies for the solution, not only what it is a fact about ("A measurement is worth running only
   when what it could change in the decision is worth more than it costs", not "Value of information").
2. **A kind**: `assumption` (chosen, not shown), `best guess`, `evidence` (measured or observed), `theory` (what causes something), `perspective` (a view that informs without
   being shown), `feedback` (what someone said about this solution or its use; its source names who) or `lesson` (a recorded mistake that taught it). The template names assumptions, best guesses, evidence, theories and perspectives; `feedback` and
   `lesson` are the library's additions. A root assumption is an `assumption` whose source is the intent's owner.
3. **A source** a reader can follow: the author and year, a result, a link with its grade, a person's words, or "chosen by the author" for an assumption.

On the specs page a solution's knowledge is that list, one bullet per item, the claim first and a compact tail for the kind and source:

```
- A measurement is worth running only when what it could change in the decision is worth more than it costs. *(theory; Value of information: Howard, 1966)* <!-- k-example-2 -->
```

The comment holds the id of the item's row, so editing the claim, the kind or the source on the page changes that row; a bullet with no id is a new item
(`k-<solution id>-<n>`), and a bullet taken away is unlinked from the solution (the row stays, for other solutions and for history).
See [the specs page](specs-page.md).

An item added with `--solution ID` is listed in that solution's `knowledge` cell, so its page shows it after `esoi check --write-docs`. When the cell still holds free text the page shows only that, and
`esoi knowledge migrate --apply` turns the text into items beside the others.

A claim of kind `evidence` needs a source someone else can look up: a result, an address, a file or a recorded mistake, or at least a named person's words. With any other source the command adds it and
remarks on it. ESOI does not check whether a claim is true.

## Commands

```bash
esoi knowledge add --apply --solution cards-from-files --kind lesson --claim "A card per file is an index, not a card set." --source "mistake:M-12" [--perspective "..."] [--context "..."]
esoi knowledge list --solution cards-from-files    # `list` is what it does when you name no action
esoi knowledge migrate            # dry run: the items each free-text Knowledge cell holds
esoi knowledge migrate --apply    # write the rows and leave each cell as their ids
esoi knowledge cards --solution cards-from-files   # the stable part as a managed card and each item as a card, as JSON
```

A free-text cell is read as items until it is migrated: one per `[kind] claim (source: ...)` line, else one per sentence.

## In a prompt

`esoi spec prompt` and `esoi consider` take `--knowledge`:

- `candidates` (the default): the prompt is the solution's stable part, and its items come back beside it (`knowledge`, and
  `knowledge_inactive` for superseded, contradicted and expired ones) for the caller's own retrieval to choose from for the request.
- `ranked`: the fallback with no retriever, every item written in, ordered by status, the strength of its source and recency, the
  inactive ones labelled.
- `none`: no knowledge.

`knowledge.select(items, task)` is the reference retriever a repository with none of its own can use. A consumer with a card store
turns each item into a card (`knowledge cards`): the stable part is one managed card whose writer owns its digest, items are cards
tagged `solution:<id>` with their kind and source as fields, and an inactive item is moved aside rather than deleted.

## Rule S61

Each row has a source, a known kind, status and solution; the source of `feedback` names a person; an active row past its expiration is flagged; a row sourced on a result is
flagged when a newer result of the same arm departs from it by a tenth or more. Waive one row by its id.
