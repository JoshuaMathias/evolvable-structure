# Choose when a result is stale

A recorded result is stale when the code, cases or circumstances it measures changed. By default the library judges that by what
each arm measures, so a commit to one component leaves the results of the others current. The reasoning is in
[When metrics are run](../explanation/when-metrics-are-run.md#staleness-and-expiration); this page is how to use it.

## See why a row is stale

```bash
esoi stale --explain <component>     # per arm: the files changed since its commit that count, and the ones ignored, with their owners
esoi stale --count                   # how many rows each rule calls stale now
esoi run --stale --plan              # each row: current, measured code changed (and not re-run, with the reason), or would run
```

A reason names the file and who owns it, for example `pkg/util.py, imported by the arm`, or `pkg/beta.py, owned by component beta`
(ignored for an arm that does not measure it).

## Choose the rule

Set `staleness_rule` in `esoi.toml` to one of:

| Rule | A row is stale when | Use when |
|---|---|---|
| `repo_wide` | any file of `code_paths` or the evaluation folder changed | you want the safest and simplest rule, or the repository has no ownership map |
| `component_paths` | a file the arm's solution and implementation own in `components.csv` changed, or a file no component owns, or the component's evaluation folder or a shared fixture | the arms are not Python, or you can declare every shared dependency in the ownership map |
| `import_closure` | the arm's own code changed: its implementation module (the wrapper in `impls/` and the file its specification names) or helper code it imports (transitively, found by reading the source) that belongs to no implementation and that no other implementation imports. A helper imported by two or more arms stales none of them. In a package's `__init__.py`, what the arm uses of it counts: the functions, classes and values it reaches there, not the names that file only hands on. Never a test or shared fixture, the scorer or datasets (see [When the scorer changed](#when-the-scorer-changed)), or another implementation's file, even if imported. For a changed file that is not Python, the `component_paths` test says so | the arms are Python modules inside the repository |

With no `staleness_rule`, the library uses the arm the repository's specifications select for the solution `know-what-a-result-measures`
if it has that solution, else the library default, `import_closure`, which is the arm the staleness precision metric selected.
Each rule falls back per arm to a safer one: `import_closure` becomes `component_paths` for an arm
that is not Python or that imports a module by a computed name (the files the scan did find still count, beside the component's own),
and either becomes `repo_wide` for a component with no entry in the ownership map.

Two limits to know. Under `import_closure`, a change in a helper that two or more arms import makes none of them stale, on purpose: it is nobody's own code, and
one shared edit would otherwise ask for every measurement again. The same holds for one name of a package's `__init__.py` that several arms use.
The comparison between them may still stand, but the numbers may have moved, so `esoi run --stale --plan`, `esoi stale --explain` and `esoi leaderboard` name the file and the command that measures again
(`esoi run <component> --impl <arm> --fresh --record`); nothing fails on it. `esoi run --stale --all` measures these again where the last run cost nothing and took at most a minute. And a module that an arm loads only by a name computed at run time, and that another component owns, is not seen by
either narrow rule. An arm that does this (a plugin loader, an implementation chosen from the specifications) is best served by
`staleness_rule = "repo_wide"` until the loader's targets are listed in the component that owns the arm.

## When git's history isn't there

Whether code changed is asked of git, which needs the commit a result was recorded at. A shallow clone doesn't have it, and a squash or a rebase can replace it. A result stores a
fingerprint of its code (`code_fingerprint` in the results log), so where the commit is unknown the fingerprint decides: the same code is current, other code is stale.

A result recorded before fingerprints were stored has none. It is then reported as "can't be compared with the code as it is now", never as unchanged: `esoi run --stale` treats it like a stale
one, and `esoi leaderboard --strict` fails when a verdict rests on it. What to do:

- In a shallow clone, get the whole history: `fetch-depth: 0` in a CI checkout, or `git fetch --unshallow`.
- After a squash or a rebase, fetch the branch that has the commit, or run the implementation again (`esoi run <component> --impl <arm> --record`). The new result stores its
  fingerprint, so the next squash doesn't matter.

## When the scorer changed

A changed scorer doesn't make the measured code stale: the implementation answers as before. But a number of the old scorer can't stand beside one of the new. So each result stores a fingerprint of
its scorer (`scorer_fingerprint`): `score.py`, the modules of the evaluation folder it imports, and what these use of the project's other modules, without comments and layout. Then:

- **Results of different scorers are not compared.** `esoi leaderboard` and `esoi select` use the newest pair that one scorer gave, and the leaderboard names what to score again. `--strict` fails on it.
- **`esoi run <component> --impl <arm> --record` scores the kept answers again**, without running the implementation. Answers are kept on the machine that ran, in `.esoi_cache`, for 30 days,
  when they are plain data. Where they are missing, the implementation is run again, and the output says why.
- **What may cost money waits for you.** When the scorer calls a model, or the implementation may and its answers are not kept, nothing runs until you add `--rescore`.
- **A result that doesn't store its scorer** is judged by git's history. What that shows is mentioned and never fails `--strict`.

A file that matches the metric's `rescore_ignores` is left out of the fingerprint.

## Let a metric say which changes need no rescoring

A metric may name, in `rescore_ignores` on `metrics.csv`, the file globs (joined by `;`) whose changes never require rescoring its
results, for example `pkg/prompts/*.md` when only the prompt's comments live there. Under any rule, a changed file matching one of
the globs of a metric whose command runs the component is not counted; every other change counts as the rule says.

## Make the narrow rules pay off

- Give every component of `components.csv` its path globs and its `solutions`, and keep each measured solution's implementation row's
  `artifacts` current; the rules read nothing else.
- A file in the code paths that no component owns counts for every arm. Add it to a component to say whom it belongs to.
- A data file the code reads at run time (a prompt, a table) is not found by the import scan. `esoi run` notes it when a case reads it, and once it holds
  something else, the result is stale, under every rule and wherever the file is kept (a SQLite database too).
- That note is in the log of runs (`runs_log`), which is kept on one machine unless you commit it. So that other machines see the change too, list the file in the component
  that reads it: a file outside `code_paths` that no component lists isn't seen by git's comparison alone.
- `esoi run` notes what each case read while it ran: files, folders, SQLite databases and modules of the project outside `code_paths`. A kept pass is reused only while
  all of that is the same, and never when the code uses the clock, random numbers, the network or another program. A case that called a model is the exception: it runs again only
  when a file or module it read changed, because running it costs money.
- Code the measurement depends on in a sibling repository still goes in `code_paths` (`../sibling/pkg`); it is judged by its own
  repository's commit, as before.

## What a stale row does

Where an implementation has a result that counts today, only such results are ranked, compared and chosen on. One of an earlier version on more cases is named under the ranking, with why it doesn't count.

Where it has none, its old result is still shown, marked `[doesn't count today]`. `esoi leaderboard` says it beside the verdict, for the selected implementation and for a rival the verdict rests on, and
`--strict` fails on both. A rival with a result that counts is chosen before one without, and `esoi select --promote` adopts nothing on a result that doesn't count.

Otherwise nothing, until it is worth acting on. `esoi run --stale` reports it as measured code changed and re-runs what is free and over in seconds (a minute in all), a selected arm that was
never measured, a selected arm whose declared expiration has passed, the selected arms a pending decision or release depends on
(`--for-decision`), or arms you name (`--include component/impl`). `--all` re-runs every stale arm. It ends with 1 when an arm in use fails a gate case ([exit codes](../reference/exit-codes.md)). `esoi check` never fails on a staleness fact
(a changed case file, "recorded on other cases"; changed measured code; a row recorded on uncommitted code; circumstances changed since
the slice rows were derived). Whether one is a to do depends on the situation:

| Situation | What `esoi check` prints |
|---|---|
| The result's metric (or the project's `[expiration] default`) declares an expiration and it has passed | a to do (`S20 ...: its metric declares an expiration of N days ...`), even when the code is unchanged |
| A decision or release depends on the results and you say so with `esoi check --for-decision` | a to do for each stale selected result, naming the re-run command |
| Anything else (the default: expiration is never) | one line outside the to-do count, such as `Info: 21 recorded results of older code; esoi run --stale --plan lists them` |

`esoi check --findings` and `--strict` list every stale result in full under that line, each with its reason and the next action
(`esoi run <component> --impl <arm> --record` when a decision depends on it). So editing a case file
never blocks a move, a commit or the check. A malformed row stays a problem: one with no `git_sha` (it cannot say what it measured),
one with no `cases_sha` (S16), or an unreadable `circumstances.csv`. No commit hook and no CI step runs metrics.

## Measure the rules in your own repository

The staleness precision metric ships with the library: `esoi run staleness_precision --impl <repo_wide|component_paths|import_closure>`
builds a small git repository in a temporary folder with several components and a sequence of commits, and scores each rule against a
verdict written by hand per component and commit. A false-fresh decision (a kept result whose measured code changed) disqualifies the
rule; among the rest, fewer needless re-runs win. Add cases of your own to the library's fixture when a repository has a dependency the
fixture does not model.

## When a change cannot move the number

A change to a Python file's docstrings or comments is not a change to the arm's own code (the two versions are compared as syntax trees with
docstrings removed; a file that does not parse in either version, and any file that is not Python, is compared as text). A rename or a refactor that keeps behaviour still changes the arm's own code, so its result goes stale. If you know it
does not change what the result measures, attest it instead of re-running:

```
esoi attest <component> <impl> --reason "renamed two locals; behaviour unchanged"
git add <evaluation>/attestations.csv && git commit
```

The result then counts as current for that commit range, `esoi leaderboard` says `current by attestation (reason)`, and the arm goes
stale again on any later change to its own code outside the range. The command refuses an empty reason, and refuses when the arm's
own code changed outside the range (an uncommitted edit, or a commit after `--through`). Staleness only informs: it never fails
`esoi check` or starts a re-run by itself. Details: [`esoi attest`](../reference/attest.md).
