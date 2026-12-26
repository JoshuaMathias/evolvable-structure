# The README of an intent folder (standard)

Every intent folder holds a `README.md` that `esoi readmes` writes from its specs. It is for a person clicking through the folders of
any repository that applies ESOI, and it is the same for every repository, this one included. The page is never edited by hand: edit
the CSV files, then run the command. A person's own prose about the network stays in a file of their own (`network.md`).

## The layout (`glance`, the selected layout)

| Part | Heading | What it holds |
|---|---|---|
| 1 | the intent's name | `**Vision statement:** <the statement>` directly under the title, the breadcrumb line (`Top > Container > ... > this page`, each ancestor linked to its README), and, for a sub-intent, the implementation of the parent intent it arises from (linked to the parent); the opportunities are a line of their own |
| 1a | Stopped until somebody decides, Already decided | First each way with which something happened that must not, until a person decides about it. Then what a person decided and why, what was ruled out and why, and what must not happen, for up to 10 solutions. The top page lists those of the intents below it too. It is left out when nothing is decided. A way that only results chose isn't listed: better results replace it |
| 2 | How the solutions fit together | The solution coherence paragraph |
| 3 | Diagram | The Mermaid diagram of the solutions' connections, the same source as `diagram.md`, with a title and description for screen readers, and the same arrows as a plain list ("A gives X to B") |
| 3a | Code view | One line for each solution, `outputs = solution_id(inputs, parameter=parameter)`: inputs by position, parameters by name, from the names of the solution's interface items |
| 3b | One level below, Beside it | Beside it: other intents without a parent. Below: each child with a link and its kind: a sub-intent with its vision statement; a solution with its own page (`solution with implementations`, or `... and parts below it` when it has folders below) with its purpose; a solution with no page of its own with its purpose and a note that its implementations are in this intent's specs |
| 4 | Solutions at a glance | One row per solution: its one-line entry call (`package.run("id", example)`, or "no entry declared"), its selected implementation and its metrics |
| 5 | Problems and ideals | One line each: the id and the first sentence; at most 10 of each, with a link to the full list below |
| 6 | Metrics and their leaders | Each metric with the implementation that leads it in the results log and its score |
| 7 | Specification files | Links to the spec files and the diagram page (the sub-intents are in each solution's block and in One level below; the parent is in the breadcrumb) |
| 8 | The full spec | After a divider (`---`): the full problem, ideal, solution, implementation and metric tables |
| 9 | Generated note | The last line of the page: it was generated from the CSV files beside it by `esoi readmes`. It is not at the top because a reader needs the purpose first; rule S8 compares the whole page with its specs, so the note is part of what is checked |

A cell that holds only an `unconfirmed:` marker is an unwritten cell and is left out of the page, so a page states finished truth only.
No em dashes appear in generated text. `diagram.md` stays beside the specs: it is the diagram on a page of its own (with the
coherence paragraph), generated from the same lines as the diagram in the README, so the two cannot differ.

## Folders beside the code

Where a repository keeps its specs beside the code ([the standard](specs-beside-code.md)), the top intent's page lists the solution folders under "Specification files" ("Specifications beside the code"), a sub-intent beside its code gets the page above, and every solution folder gets its own generated page, described in the standard. The two kinds of page look different on purpose: an intent page lists its children ("One level below") with their kinds, and a leaf solution page, the bottom of the hierarchy, has no children section at all, only its implementations. It is never announced in words.

### Top implementations (standard for every solution page)

Every solution section of a solution folder's page is followed by `### Top implementations of <solution>`: a table of the best three
alternatives, best first (the selected one is always shown, with its place, even when it ranks lower), with each one's result on the
solution's metric (pass rate and cases, or the balanced score when the run has one), its cost per passing case and a mark for the one in use.
Below the table a "How it is scored" note gives the metric's name and the first sentence of its `purpose`. A solution whose metric has no
recorded run says so instead of showing an empty table. A solution whose spec sits on an intent page and has no folder page of its
own (not refined by a sub-intent) gets the table on that intent page, and a folder that holds only a solution's implementations shows
the table of that solution, so no solution is left without its comparison. It is generated by `readme_top_implementations.py` from the metric specs and the
results log, so it cannot disagree with them; the code is `esoi/understanding/readable_specs/`.

## The two rival layouts

`full` writes the spec tables only, in file order (the page before this standard). `links` writes the name, the vision statement
and links to everything else. They are implementations of the solution `readable-specs`, measured against `glance` and kept so a
repository can choose one: `[readme] layout = "full"` in `esoi.toml`. Without it the layout is the arm the measurement selected.

## What is measured

The metric `metric-readme-glanceability` (component `readme_at_a_glance`) runs one case per intent folder of this repository and of the
adopting repositories (named by `ESOI_GLANCE_ADOPTERS`, paths separated as `PATH` is). A case passes when:

- `vision`, `coherence` and `diagram` all end inside the first screen: 100 rendered lines (prose wraps at 110 characters, a Mermaid
  block counts as 20 lines);
- `solutions`: every solution of the intent has a row with its entry call (or the statement that none is declared) and its selected
  implementation (or "none selected");
- `links`: every relative link resolves, and the page links each sub-intent, the parent intent and the repository's top README;
- `finished`: no em dash, no `unconfirmed` marker and no machine path;
- `pure`: the text is identical when generated again from a fresh read of the specs (nothing hand-kept, no clock);
- `size`: the part above the divider stays within 320 rendered lines, and the long spec tables sit below the divider.

The first stage needs no model. A later stage, not run, has a person open three intent folders in each layout side by side and name
the one they would rather open first (`cascading_conditionals` of the metric).

## Commands

| Command | Does |
|---|---|
| `esoi readmes` | Writes the README of every intent folder that differs from what its specs generate |
| `esoi readmes --check` | Lists the stale pages and exits 1 when there are any |
| `esoi check --write-docs` | Writes the same pages (and the other generated files) |
| `esoi check` | Rule S8 reports a page that is out of date |

The page reads the results log for each metric's leader, so it changes when a result is recorded: run `esoi readmes` after recording.
