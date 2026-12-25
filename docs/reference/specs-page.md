# The specifications page

Every folder that holds specs (the structure folder, each intent folder, each solution folder beside the code) has a `SPECS.md`: all of
its specs as one document that a person reads, follows links through and edits. The CSV files stay what code reads; the page is generated
from them and written back to them by `esoi specs apply`. The solution is `specification-correction` (its implementation `specs_page`).

## What a page holds

```
# Specifications of <folder>
**Go to**: overview README, parent intent, sub-intents (links)
## Intent          the intent's spec (only where the folder holds intent.csv)
## Problems  ## Ideals  ## Solutions  ## Implementations  ## Metrics     only the kinds the folder has rows for
### <spec id>    one section per spec: the heading is the id, so a link to a spec never changes
<!-- esoi-base: name=1a2b3c4d ... -->    hidden: the hash of each field the page last made equal to the specs
**Name**: text
**Solution ids**:
- [some-solution](../other/SPECS.md#some-solution) (Its name)
> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Impediment.
```

## One field

A field is `**Name**: text`, its name the column with spaces (`who_has_it` is `Who has it`), in the order of the CSV header, which is the template's order.
Reading is case blind and takes `**Name:**` as well, a leading `-` or `*`, and a name on a line of its own with the text below it.

| The cell | On the page |
|---|---|
| One line of text | `**Name**: text`. A person may reflow it over several lines: the lines are joined with one space, so a line break never reaches the one-paragraph cell. |
| Several lines (a `knowledge` cell grows one dated line at a time) | A bullet list, one line per item; a bullet (`-`, `*`, `+`) is removed on reading, a line starting `1.` is kept as written. |
| A list column (`*_ids`, `implementations`) | A bullet list of links, each id a link to its spec when the spec exists, with its name in parentheses (ignored on reading). A plain id, several ids in one item separated by `;`, or a list written on one line are read too. |
| A single id column (`solution_id`, `selected`, `sub_intent`, `implements` ...); `artifacts` is a list of references (see [artifacts](artifacts.md)) | The id as a link when it names a spec or a file. |
| `milestones` (`1. a 2. b`) and `cascading_conditionals` (`a > b`) | One item per milestone or stage, joined back with the separator. |
| Empty and required by the template | The name with nothing after it, so a person sees what can be filled. |
| Empty and optional | Named in one `>` line at the end of the spec; write `**Name**: text` to fill it. |
| Not filled in and then removed from the page | An absent field is an empty one. |

Reading a page back gives every cell exactly (the tests read every spec of this repository and compare), so an untouched page is never a change.

## Links and generated lines

Every id that names another spec is a relative link to its heading, on the same page (`#id`) or another (`../x/SPECS.md#id`); GitHub's
anchor rules apply (lower case, punctuation dropped, so `a:b` is `#ab`). An intent page links its parent and sub-intents. A sub-intent that
implements a solution is linked from the solution's implementation list to the sub-intent's section. Each solution shows a line

```
> Chosen now: [Implementation name](link) (it leads the metric, 10 of 10 cases).
```

the implementation its metric ranks first when that is one of its implementations, else the one its `selected` cell names, else "No
implementation is selected yet." When an intent's page lists its solutions, each shows its approach and that line. A line that starts with
`>` is generated: it is regenerated with the page and never read back as an edit.

## Knowledge and edge fields

A solution's **Knowledge** is shown as a short list, one bullet per item, the claim first and a compact tail `*(kind; source)*`, with the item's id in a hidden
comment; editing a bullet edits its row of `knowledge.csv` (the standard for writing an item is in [knowledge specs](knowledge-specs.md)).

An **edge field** belongs to one link, not to either spec: the template gives a solution's link to a metric, and its link to an ideal, an optional
*Limitations*. On the page it is a nested bullet under the linked item:

```
**Metric ids**:
- [metric-a](../x/SPECS.md#metric-a) (Its name)
  - **Limitations**: What about the solution's measures of success this metric does not measure.
```

In the CSV file an edge field of a link column is a column named `<link column>_<field>`, here `metric_ids_limitations` (and `ideal_ids_limitations`), whose
cell is a JSON object from a linked id to its text, written exactly as `json.dumps(values, ensure_ascii=False)` with the ids in the order of the link column,
or empty when no linked id has text: `{"metric-a": "It cannot see tone."}`. An id with no text has no key; a key that is not in the link column is a finding (R3).
The column may be left out of a file until the first text is written. Which links carry edge fields is read from the template (`esoi.structure.intent_registry.edges`),
so a later edge field on another link needs no new code: whatever stands beneath a link under "Connects to" is one, by its place. A solution's link to an intent it is applied to is a [row of its own](../how-to/apply-a-solution-to-an-intent.md#the-row), and its fields are columns there. Through [the remote adapter](remote-sync.md) the same column travels as a dict from remote id to text.

## Applying edits

`esoi specs apply` compares, for each field of each spec, three values: the CSV cell, the page text and the hash in the hidden comment (what the two
were when the page was last made). A field changed on the page only is a person's edit and is written to the CSV file (only that cell; the file's
`reviewed_by` column, when it has one, is set to `person <date>`, or `ai <date>` with `--by ai`). A field changed in the specs only is a stale
page, regenerated. A field changed on both sides is a conflict: neither side is changed, both texts are listed, and `--prefer page` or
`--prefer records` settles it. `--dry-run` writes nothing. A section headed `### new` (or `### New: a name`) under a kind's heading is a new spec: it
gets an id in the naming form of its kind (`prob-<name>`, `ideal-<name>`, `metric-<name>`, a solution's name, an implementation's `<solution>:<name>`),
a row in that kind's file in this folder, and a new implementation is listed in its solution's `implementations`. A field name that is not a column,
a heading that is neither an id of the page nor `new`, and text outside any field are reported by name and line and are not applied.

## Commands

| Command | Does |
|---|---|
| `esoi specs where ID` | the file, row and page section of a spec (an intent id too) |
| `esoi specs show ID [--out FILE]` | the spec as a document, the form of a page section |
| `esoi specs set ID FIELD VALUE` | change one field wherever the row lives (`--from-file FILE` for long text; an unknown field is refused with the valid ones; `;` between the entries of a list) |
| `esoi specs edit ID [--file FILE]` | change a spec in `$VISUAL` or `$EDITOR`, or from the document `show --out` wrote; only the fields changed in the text are written |
| `esoi specs pages [--check]` | write the pages the specs changed (never over an unapplied edit), or list what is out of date |
| `esoi specs apply [--prefer page\|records] [--dry-run] [--by person\|ai] [--replace-human]` | write a person's edits on the pages into the CSV files, then regenerate. Left out, `--by` is `ai` when an AI agent runs the command, else `person` |

After `set` and `edit` the cheap spec checks that name the spec are printed; advisory findings never undo the write. The row locator and writer
are one public module, `esoi.structure.intent_registry.rowedit` (`locate`, `edit_row`, `add_row`, `remove_row`, `set_fields`, `new_id`), shared with
`esoi select --promote` and `esoi admit`.

## What `esoi check` reports (rule S8)

| Finding | Meaning | Run |
|---|---|---|
| `has N change(s) a person made that are not applied to the specs` | the page was edited | `esoi specs apply` |
| `field(s) changed on the page and in the specs` | a conflict | `esoi specs apply --prefer page` or `--prefer records` |
| `out of date, the specs changed` | the page is stale | `esoi check --write-docs` |
| `missing` | the folder has specs and no page yet | `esoi check --write-docs` |
| a line naming a field, heading or text it cannot apply | unreadable text | fix it on the page |

`esoi check --write-docs` applies clean one-sided edits first, then regenerates; conflicts are listed and left.
