# Navigate standards by risk tag

A standards index that every author must read fails twice: it is too long to read, and a rule nobody met is a rule that was
not applied. Tag each standard with the risk it mitigates and the paths it applies to, and show an author only the matching
rules at the moment they edit, then check the commit against them. The skill's tags work this way: a tag names the risk it
mitigates, and here the risk is low quality code.

## Specialize or tag?

Ask: can you do this job by itself?

- **Yes, and mine is a narrower kind of it: specialize it.** "Evolve our Postgres schema" is "Evolve a data model" for less. It keeps everything promised about
  the general job, and what follows from that (its standards, its settings) arrives without a tag.
- **Yes, and mine makes use of it to do a different job: apply it.** Name it among the dependencies of the implementation (`uses_solution_ids`). The tags and
  settings of an approach to staying changeable (a solution that specializes `evolve-without-breaking-dependents`, directly or through others) arrive that way too.
- **No, it is only true of the job: tag it.** "Personal data" or "cannot be undone" is a circumstance that many different jobs share.

Never write a tag that says a solution specializes something: `specializes` already says it. A tag on a general solution also reaches every solution
that specializes it, and a tag on an approach every solution whose implementation applies it, so it is written once. `esoi check` names a tag that is written again, and a tag that changes nothing.

## Write a standard so it can be found

The standards folder is `esoi/standards/`, beside the other specifications, or `docs/standards/` when people already read the project's standards in
`docs/`. When both exist, `docs/standards/` is read. Write one small file per standard. These header lines make it take part:

```
**Tags:** request-path-cost, low-quality-code
**Paths:** app/api/endpoints/**/*.py; app/api/routes/**/*.py
**Rule:** One sentence an author can act on without opening the file.
**Check:** regex:\bembed_text\( => Why this is a problem and what to do instead.
**Check:** undecorated-def => A route module holds handlers only.
**Check:** needs-test:tests/api/** => A route change ships with a test.
```

A file without Tags, Paths and Rule is skipped, so a repository adopts the convention one standard at a time. Each tag is
a row of `tags.csv` in the same folder, naming the problem in the repository's specifications it mitigates, so a tag is a handle on a
risk. A topic or a technology can be a tag too, as long as its row names the risk it brings.

## How a tag is found and what it does

Two solutions, so either can be changed without the other:

| Solution | Answers | Selected implementation |
|---|---|---|
| Find the risk tags (`find-risk-tags`) | Which tags does this solution or file carry, and why? | what is written on the solution, on what it specializes, on the approaches its implementation applies, and what the tag's own conditions match |
| Apply the risk tags (`apply-risk-tags`) | What does each tag call for? | what the tag's row and the standards say |

A tag can bring three things: the standards that list it, the settings in its row, and the measuring solutions in its row. Another library can offer a
finder that reads meaning with a model. It is one more implementation of `find-risk-tags`, compared on the same cases. Until a person or an author writes such a
tag down, treat it as a reason for care and never as permission.

## Match reliably: path, content, then task words

Matching uses no model, so it is cheap, repeatable and measurable. Three signals, cheapest first:

1. **Path** (`Paths:`), a glob on the file being edited. It decides whether a standard can apply at all.
2. **Content** (`When:`, optional), a regex on the file's text. A standard that only matters when a file embeds, calls a
   model or loops over records says so, and stays silent in a file that does none of that. This is what keeps three lines
   from becoming twelve.
3. **Task words** (the tag's `keywords`), for the moment before any file exists. `for-task "<what you are about to build>"`
   scores each standard by the keywords of its tags (one point each) and by words found in its own rule (half a point), and
   shows nothing under one point, so a vague task gets silence and not a guess.

The field that makes tag matching work is the tag's row in `tags.csv`:

| Column | Holds | Used for |
|---|---|---|
| `tag` | kebab-case name of the risk | the handle standards list under `Tags:` |
| `mitigates` | id of the problem in the repository's specifications | keeps a tag tied to a risk |
| `meaning` | one sentence starting "Risk of ... because ..." | what the tag protects, in the words of the failure |
| `keywords` | `;`-separated task-language words and synonyms | `for-task` matching before code exists |
| `applies_when` | optional, `;`-separated path globs, or words of code in backticks | carrying the tag without anyone writing it |
| `settings` | optional, `;`-separated `name=value`, such as `keep=never` | setting how a solution with this risk runs, with nobody choosing it |
| `measuring_solution_ids` | optional, the measuring solutions a change with this risk is judged by | [judging a change](judge-a-change.md) |

`esoi check` reports a setting or a measuring solution that does not exist (rule S76), since a misspelled `keep=never` would take the caution away without anyone knowing.

Keep an umbrella tag (such as `low-quality-code`) to a keyword that rarely occurs, or it matches every task. When a standard
is missed or shown in vain, the fix is a keyword, a `When:` regex or a path, and the miss becomes a labelled case (task or
file, expected standards) so precision and recall can be recorded as the metric of this matching.

## Write the text so it can be used

`python -m esoi.understanding.spec_search.standards_nav lint` checks these, and the commit hook runs it whenever the standards folder changes:

- A **Rule** is one sentence of at most 40 words, ending in a full stop, that states what to do (an imperative, no hedges
  such as "should", "consider", "ideally"). Its job is to be acted on without opening the file.
- A **Check** message says what is wrong and what to do instead, in at most 45 words.
- A **tag meaning** starts "Risk of" and names the failure, not the subject area.
- No em dashes, and a rule lives in one standard only; detail goes below the header, never into the Rule line.
- Add a standard when a mistake has happened twice; never grow an existing file.

## See the rules while editing

`python -m esoi.understanding.spec_search.standards_nav for-file <path>` prints the rules whose paths match, at most four, as one line each with the
file to open for detail. A hook on the agent's edit tool calls it, so an author sees three lines for the file in hand and
not the index.

## Check the commit

`python -m esoi.understanding.spec_search.standards_nav check-staged <repo>` runs every `Check:` line over the lines the staged change adds. Old code
is never flagged, so a repository with a long history adopts a standard without a waiver per old violation. It exits 1 on a
finding; a hook on `git commit` turns that into a block. Five kinds of check exist: `regex:` over added lines,
`undecorated-def` (a top-level function with no decorator in a module that should hold handlers only),
`general-logic:<packages>` (a new module of functions that imports none of the project's own packages, or an added function that
ranks without using them: it would serve any project, so it belongs in the layer that others can use, see
[what belongs where](../explanation/what-belongs-where.md)), `needs-test:<glob>` (a change under the paths with no staged file
matching the glob), and `rated:<folder>` (a changed screen with no current passing rating, see [judge a screen](judge-a-screen.md)). `general-logic` reads structure only: a general rule that takes the project's own types passes unseen.

`python -m esoi.understanding.spec_search.standards_nav check-tree <standard> [repo]` reads one standard over the whole repository, old code included, and
prints the share of files that meet it. It is a measure of the distance left, never a gate.

`python -m esoi.understanding.spec_search.standards_nav install-hook [repo]` writes a `pre-commit` hook where git looks for hooks (it honours
`core.hooksPath` and never overwrites another hook). It blocks on findings and, when there are none, lists the rules for
the staged lines that have no automatic check so the author confirms them by hand. It does nothing when esoi is not
importable, so a server checkout still commits.

A finding is waived at its line with `standards-waive: <standard id> <reason of three or more words>`. The reason stays in
the code for review, which is the point: the author has to say why this case differs.

## When to add a rule

Add one when a mistake has happened twice, as [apply with tools](apply-with-tools.md) says. Write the standard, give it the
tag of the risk, and write the `Check:` line that would have stopped it. A rule with no check still earns its place when
the one-line rule shown at the edit is enough.

## Choose how tasks are matched by measuring it

Whether task words pick the right standards is a claim, so measure it on work already done. Build a case file (a JSON list of
`{id, task, commit, files}`, newest first; one case per past commit, the task being its message or the real task that led to
it) and run `python -m esoi.understanding.spec_search.standards_nav compare cases.json`. A standard counts as needed for a case when its own `Check:`
flags the lines that commit added, so no one labels anything and the label is recomputed as standards change. Each way of
choosing is scored by F1 on the newest 30 percent of cases, with everything it learns taken from the older 70 percent only,
next to a baseline that shows the first four standards whatever the task. The table gives a 95 percent bootstrap interval for
each arm's gain over the baseline; an interval that excludes zero is a significant gain, any other result is a best guess.

What the first measurement taught, and likely holds elsewhere: the words of a task say little about which rule the work will
break, a matcher that learns words from history memorises it (high on old commits, lower on new), and matching by the files
being edited does far better. So the task step shows what past work broke most often (`python -m esoi.understanding.spec_search.standards_nav train
cases.json --date YYYY-MM-DD` writes `rates.csv` beside the standards) and keeps two of its four slots for standards whose
tag keywords the task names, so a rule broken rarely but at great cost stays reachable. Pin such a failure with a test that
asserts the task shows that standard. The score cannot say whether showing a rule prevented the break; only an A/B of agents
with and without the rules can, and that calls a model, so it needs a cost estimate and approval first.
