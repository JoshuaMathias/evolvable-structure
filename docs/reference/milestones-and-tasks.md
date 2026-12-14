# Milestones and tasks

A solution's **milestones** are its priorities in order, from the intent owner's perspective. They are how an intent owner or a delegate knows what to do next to carry the solution out. A **task** (an issue, a to-do, an AI session's assignment) is not stored in ESOI: it carries a milestone id and nothing more.

This page is the format of the structured milestones, the commands that read and change them, and how another system refers to a milestone.

## Terms

| Term | Meaning |
|---|---|
| Milestone | One priority of a solution: a value or tier of one or more metrics (not necessarily the authoritative one), in the owner's words. Order in the list is priority. |
| Key | A short stable name, unique in its solution (`tier-two`, `real-system`). The key never changes when the list is reordered. |
| Milestone id | `<solution id>#<key>`. What a task in another system carries. |
| Sentence | What is true when the milestone is reached, in the owner's words (also called the statement). Never reworded by a tool. |
| Metric and tier or value | The metric (or metrics) the milestone stands for, and the tier (`tier-3`, `tier-final`) or value (`value-80%`) of each. Optional until an AI translates the sentence: the owner states priorities, and the AI helps translate them into metrics and tiers. |
| Met | The date (or date and minute) it was reached. Absent while it is not. |
| End condition | Optional. The circumstance or date at which it stops being a priority. |
| Archived | The date its end condition occurred. An archived milestone is no longer a priority. |
| Target completion time | Optional. The planned completion, a date or a date and minute. Other milestones may depend on it. It is not an end condition: a missed target usually leaves the milestone a priority. |
| Next measurement | Derived, never stored: the first tier of the milestone's metric (up to the tier named) with no passing recorded result, and the command that runs it; or, when the selected implementation is a sub-intent, that it is carried out through that intent. |
| Latest work | The latest actor's own account, in its own words, of the latest work toward the milestone. Rewritten whole by each actor that works toward it, never appended; git keeps the history. |
| Latest artifacts | What the latest actor last edited or monitored toward the milestone, in exactly the `artifacts` field's format. Rewritten whole alongside Latest work. |
| Task | Work toward a milestone, kept in another system. ESOI stores none. |

## The format

The `milestones` column of `solutions.csv` is the ordered list, each item a key with its short parameters in brackets, joined by ` > ` (the form `cascading_conditionals` uses). The owner's words are two JSON cells beside it, each from key to text, in list order (`milestones_sentence`, `milestones_end_condition`; `esoi.structure.intent_registry.edges`). A person's words never go in the bracket, since prose can hold ` > `, ` | ` and `]`.

```
milestones:                 tier-two [metric=metric-fidelity@tier-2 | met=2026-10-26] > real-system [metric=metric-fidelity@tier-3 | target=2027-02-01T09:30] > people
milestones_sentence:        {"tier-two": "Sample structures covering every known fault are all caught.", "real-system": "...", "people": "..."}
milestones_end_condition:   {"people": "When the product ends."}
```

| Parameter | Value |
|---|---|
| `metric` | One or more of `<metric id>`, `<metric id>@tier-<N or final>`, `<metric id>@value-<text>`, joined by `,`. The text of a value holds no `,`, `|`, `>`, `[` or `]`. |
| `met` | `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM`. |
| `target` | `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM`. |
| `archived` | `YYYY-MM-DD`. |

The parameters are written in that order, so the cell is the same wherever it is written. On a `RECORDS.md` page each milestone is a list item, with the owner's words nested under it, and `esoi records pages apply` writes an edit back exactly:

```
**Milestones**:
- tier-two [metric=metric-fidelity@tier-2 | met=2026-10-26]
  - **Sentence**: Sample structures covering every known fault are all caught.
- people
  - **Sentence**: All of 5 people indicate the same.
  - **End condition**: When the product ends.
```

`esoi records show ID` prints the same. A person's edit lists `milestones` in the row's `human_written_fields`; the cell and both text columns count as that one field. An AI may translate and date what a person wrote (change `metric`, `met` and `archived` of milestones that already exist, keeping the keys, their order and the words), and needs `--replace-human` for anything else (`esoi.structure.intent_registry.milestones.ai_may_change`).

### The older prose form

A cell such as `1. Text [met: 2026-10-26] 2. Text. Met: Not yet.` is still read and still passes the check; `esoi next` and `esoi milestones migrate` point at it as not yet structured. Convert it with `esoi milestones migrate`.

## Commands

```
esoi next [SOLUTION | INTENT | MILESTONE_ID] [--json] [--all]
esoi next --target MILESTONE_ID DATE [--by person|ai] [--replace-human]
esoi next --met MILESTONE_ID DATE
esoi next --work TEXT [--artifacts ENTRIES] [MILESTONE_ID] [--by person|ai]
esoi milestones migrate [--apply]
```

`esoi` reads the project it is run in: the nearest `esoi.toml` (or `[tool.esoi]`) from the current folder upward. `--config PATH`, before the subcommand, names the file or the folder that holds it instead (`esoi --config ../other-project next`).

**`esoi next`** is computed on read from the records and the recorded results; nothing is stored. It prints one labelled block per level of the chain
described below: the intent and solution the milestone belongs to (by name), the milestone's sentence in full, what measures it, its target time, the
next measurement toward it, and the milestone id with what it is made of (a bare id is never printed on its own: see "Reference" below).

- A **solution**: its first milestone that is neither met nor archived, and the next measurement toward it.
- An **intent**: first the next milestone of the solution it implements in its parent intent (the containing solution), labelled "Informs priorities"
  because it informs which of the intent's own milestones to take first; then the next milestone among the intent's own solutions, earliest target
  completion time first (milestones with no target time follow, in the solutions' listed order). `--all` lists each solution's next in that order, the
  first headed "Next milestone" and the rest "Then milestone".
- No argument: the top intent.
- A **milestone id**: that milestone and its next measurement, whether or not it is the first open one.
- `esoi next SOLUTION` starts the same chain at that solution, skipping the "Informs priorities" step (a solution has no parent solution of its own).
- `--json` gives the same data, nested, with every block's names and ids.

**Recursion.** Whichever block is shown, when its solution's selected implementation is itself a sub-intent (an intent whose `implements` names the
solution: `docs/explanation/layout-of-esoi.md`), the next measurement reads "carried out through intent `<name>`", and the output descends: a further
block, indented one level, shows that sub-intent's own next milestone the same way. This repeats down through further sub-intents until a block's next
measurement is concrete (a tier with a command to run, a rating to give, or a translation to make).

The next measurement for a milestone that names a tier is read the way `esoi cascade` reads it: the first stage of that metric's cascade, up to the tier
named, that the selected implementation has no passing result for, with the `esoi run ... --record` line that records it (or the rating the owner gives,
for tier 1). With every tier up to the one named passing, the measurement is to record the milestone as met. A milestone with no metric yet is translated
first, and one whose selected implementation is a sub-intent descends as above instead of naming a command.

**Reference.** The id is `<solution id>#<key>` (see "Milestone id" in the Terms table); the "Reference" line always names the two parts it is made of
alongside it, so the id is never printed bare. A task in another system (an issue, a to-do) carries this id and nothing else; ESOI stores no task.

**`--target`** sets a milestone's target completion time (an empty date clears it); it goes through the same write as `esoi records set`, so a field a person wrote is protected from `--by ai`. The intent owner or a delegate (an AI, by default) sets target times in light of the containing solution's next milestone. **`--met`** records the date a milestone was reached.

**`esoi milestones migrate`** converts every prose cell, a dry run unless `--apply`. It splits the numbering, moves `[met: DATE]`, `Met: DATE` and `Met: Not yet` into `met`, reads `Tier N of <metric name> passes`, `Tier N passes`, `The final tier` and `The <stage> tier of <metric name> passes` into `metric`, makes a key from the first words of each sentence, and changes no word of any sentence. It prints each cell it could not parse (and leaves that cell alone) and each metric or tier it could not find (the milestone is converted without it).

## Logged work

Each milestone also carries what the latest actor (a person or an AI) last did toward it: **Latest work** (free-form, the actor's own words) and
**Latest artifacts** (what it last edited or monitored, joined by `;`, each a reference or `reference | note`, exactly the `artifacts` field's format;
`esoi.structure.intent_registry.artifacts`). Every actor that works toward a milestone rewrites both, whole, at the end of its work; neither is appended
(git keeps the history), and neither needs `--replace-human`, since any actor may rewrite an account of its own latest work.

This is kept in `milestone_work.csv`, one such table beside each `solutions.csv` (one row per milestone id, columns `milestone_id`, `latest_work`,
`latest_artifacts`, `by`, `at`), not as more columns of the milestone itself. A milestone's specification (its sentence, metric and tier) is the stable
part other things depend on; what was last done toward it changes with every piece of work, so keeping it in the row would mark the row's ratings and
results stale and churn the generated pages on every log, for something that is state about work, like a recorded result, not specification.

`esoi next --work "TEXT" [--artifacts "a | note; b"] [MILESTONE_ID]` writes it: `MILESTONE_ID` defaults to the next milestone the same arguments
(a solution, an intent, or nothing for the top intent) would show for plain `esoi next`; `--work` and `--artifacts` may be given alone, and each rewrites
only its own field. `--by` (default `person`) and the current date and minute are stamped automatically. `esoi next` then shows, after Target time:

```
  Latest work:       <text, as written>        (the line is left out when empty)
  Latest artifacts:  <first entry>
                     <each further entry on its own line, aligned under it>
  Updated:           <who>, <date and minute>
```

## The checks

Rule S66 reads a structured cell: keys unique in the solution, every key with its sentence, `met`, `target` and `archived` as dates, each named metric a metric record that is linked to the solution or reachable from its authoritative metric (through `parent_metric_ids` or `measures_metric_ids`), and each named tier one its metric's cascade has. A solution with no milestones is reported by the template's own rule, as before.

Rule S67 is the only check that reads `milestone_work.csv` (it is excluded from every other rule and from the generated pages, so logging work never makes
a result or a page out of date): each row's `milestone_id` still names a milestone that exists and is open (one that was removed, archived, or never
existed, is reported for removal), and `latest_artifacts` parses and resolves by the same artifact rules as any other artifacts field (a path entry that
does not exist is a finding; a URL or a command entry is always allowed, since neither is a repository path).

## How a task refers to a milestone

A task in another system stores the milestone id (`template-sync#tier-passes-real`) in whatever field it has for a link or a label. To know what the task is for, run `esoi next MILESTONE_ID --json`: the sentence, the metric and tier, the target time and the next measurement. To know whether the task is still wanted, read `met` and `archived` of that id. When the milestone is reordered or reworded the id still names it, because the key is stable; when it is removed, the id names nothing and the task has lost its purpose.

## Through a remote adapter

`esoi remote` passes a structured `milestones` cell as a **list of dicts in priority order**, each `{"key", "metrics": [{"metric_id", "tier", "value"}], "met", "target", "archived"}`, with each `metric_id` translated through the id map like any link; the adapter maps each to the other system's milestone and keeps the key (the milestone id is `<solution id>#<key>`). The owner's words pass as the two edge columns, each a dict from key to text (`milestones_sentence`, `milestones_end_condition`). An adapter that wants one object per milestone zips the list with the two dicts by key. A pull hands the same list back and the cell is written in its fixed form. A prose cell passes as text, as before. The merge is per column, so a change to a sentence on one side and a change of `met` on the other do not collide only when the adapter holds them as separate columns; an adapter that holds `milestones` whole decides the merge of the list itself. `authors` (`person` or `ai`) applies to the `milestones` field as a whole.

Logged work passes as its own item, keyed by milestone id (`esoi.structure.intent_registry.milestone_work.to_remote`): `{"latest_work", "latest_artifacts", "by", "at"}` per id, never merged into the milestone dict above. It maps to and from whatever the other system holds as its own notes or updates on the goal a milestone maps to (`docs/explanation/esoi-in-quest.md`'s goal updates, for example), not to the goal's own description or fields.

## Names in the author's own product

The terms follow the author's own product, a goal-planning application whose milestones are its goals of a week or longer. Where it has a name for the same thing, it is used here; where it has none, the term is the skill's.

| Term here | The product's name | Note |
|---|---|---|
| Milestone | milestone (a structured entry of a solution's `milestones`; a goal of a week or longer, judged by a metric of that solution) | the same thing |
| Key | `id` (the entry's stable key, never shown) | the milestone id adds the solution id |
| Sentence | `sentence` | what is true when it is reached |
| Metric | `metric_id` (`spec_metric_id` on a goal) | the solution's authoritative metric when none is named |
| Value of a metric | `target_value`, with `unit` and `direction` | here the value is text, so it can be a level or a range |
| Tier of a metric | none | ESOI's own: the cascade's standard tier |
| Met | `met_at` (a goal's completion) | a date here, set by the owner or by a result |
| End condition | the goal's description | the circumstance, not the date |
| Target completion time | the goal's period or deadline (`period_level`) | never the end condition |
| Archived | an abandoned or archived goal | the date the end condition occurred |
| Milestone id | the goal's id, with the solution it serves (`spec_solution_id`) | a task carries it |
| Task | a daily goal (a goal of a day) | not stored here |
| Final | `final` (the last entry of a solution's ladder; at most one) | here the last tier or the last milestone; not a separate flag |
| Optional | `optional` | not carried here; end condition and archived cover it |
| Strategy (how to reach it) | `strategy` | not carried here; it is the solution's approach |
