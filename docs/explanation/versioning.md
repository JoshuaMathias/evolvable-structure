# Versioning

Three things have a version here, and they move for different reasons.

| What | Where it is written | Changes when |
|---|---|---|
| The `esoi` package | `version` in `implementations/python/pyproject.toml` (and `__version__` in `esoi/__init__.py`, the package's front door, which a test keeps equal) | a release, by the rule below |
| The skill the library follows | the `skill` part of the stamp | `esoi skill sync` copies a changed skill |
| The intent template | the `template` part of the stamp: a whole number, the template version | a field is added, removed or renamed in the template, once per push to the main branch (see below) |

## The package: semantic versioning

`MAJOR.MINOR.PATCH`. A change to the template, to what a rule reports, to a specification column or to a command's behavior
is at least a minor bump, because an adopting repository may need to act on it. A patch fixes a defect without changing
what a repository must do. A major bump removes or renames something an adopter relies on without a migration.

Each `CHANGELOG.md` release section opens with the skill commit its template came from and the template version, so a
reader can tell which wording of ESOI a release carries. An entry says one change in at most 700 characters, with what a project has to do; the reasons stay in the commit. `## Unreleased` collects entries until a release; releasing means
renaming it to the version, adding that opening line, bumping `pyproject.toml` and `__version__` in the same commit, and
starting a new empty `## Unreleased`. A commit is tagged once the tests of what was changed, `esoi check` and `esoi hygiene` passed, and the tag is what publishes:
pushing the tag `v<version>` (`git tag v0.7.0 && git push origin v0.7.0`) runs `.github/workflows/publish.yml`, which
refuses a tag that is not the package version, builds and checks the package, and uploads it to
[PyPI](https://pypi.org/project/esoi/). It runs on version tags only. PyPI trusts that workflow directly (Trusted
Publishing), so no token is kept in the repository or on a machine. A PyPI version can never be changed or uploaded again,
so a correction is a new version; 0.6.1 (the 0.6.0 code with a corrected README) was uploaded by hand before the workflow
existed, so the next release is numbered above it.

### What a feature that adds specification files changes for an adopter

Seeing a difference by circumstance (see [the guide](../how-to/measure-per-circumstance.md)) is the example of a minor bump that
adds structure. An adopter that does nothing sees only these:

- **One optional specification file.** `circumstances.csv` is read when it exists, in any intent folder. It is not one of the five
  template entities, and every cell is an id, a link or a condition a machine reads, so it carries no prose field. A prose field
  on a circumstance (a `description`) is not added by the library: the owner of the specification proposes and approves fields,
  as for any field (rule R7). A repository without the file gets no slice rows (it does get `per_case.csv`, which the leaderboard's paired test reads).
- **The results log.** A recorded run of a component that has circumstances also appends derived rows whose `sample` is
  `slice:<id>`, and writes `per_case.csv` beside the log. Both are excluded from the staleness test of the measured code; the
  table's hash is part of it, so editing `circumstances.csv` makes the derived rows stale until `esoi run --stale` derives them
  again.
- **A behavior change in the default verdict.** Only a row that scored a whole run (the full set or `sample:N`) decides it. A row
  recorded with `--only` no longer does, which is the defect that made a recorded subset the newest key two arms share. A
  repository whose only shared rows were `only:` rows now reads UNMEASURED until the arms are run on the same sample, and a rival
  recorded only on named cases is listed as `not comparable: named cases only`.
- **Names.** An implementation name may be a variant, `name@key=value`; the metric command pattern accepts it.

Routing a call by circumstance (a map written by `esoi select --promote` and applied at run time) is designed and not built.

## The stamp: which skill and template this library follows

`implementations/python/esoi/data/skill_version.json` is generated, never edited. It holds commits and hashes only, no
path or name, and syncing again from the same source changes nothing.

- `skill`: the git `commit` that last touched the synced skill files in their source repository, `committed` (false when
  the source had uncommitted changes, as the author's working copy often has), the `date` (the commit's date, else the day
  it was first stamped), `skill_md_sha256` (a hash of the source `SKILL.md`, so it identifies the content without git)
  and `copy_sha256` (a hash of the shipped copy).
- `template`: the current `version`, the first 12 digits of the `sha256` of the parsed template, the `skill_commit`
  and `skill_md_sha256` it came from, the `date`, and `changes`: the fields added, removed, made optional or required,
  moved between the specify and interface groups, or reworded since the released template. A field's key comes from its question,
  so rewording a question shows as one field removed and one added.
- `history`: the earlier released template versions, oldest first, in the same shape.

The template version is compared with the **released** template: the stamp and the bundled template CSV as the upstream default
branch holds them (`git show origin/<default>:<path>`, the default being what `refs/remotes/origin/HEAD` names, else
`origin/main`). It goes up, to the released version plus one, only when a field is added, removed or renamed (the set of
entity and field key differs from the released template), however many syncs happen before the push. Rewording a question or
making a field optional or required never bumps it: the entry keeps the released number, while its `sha256` and `changes`
describe the content now, listed against the released template. The `history` holds released versions only, no
unreleased intermediates. Without git or the remote ref, the released state is the previous stamp on disk. Version 1 is the
first recorded one; its change list says so.

`esoi version` prints the package version, the skill commit and date, and the template version.

## A repository records the template version its specifications follow

```toml
[records]
template_version = 1
```

`esoi version --record` writes the line (`esoi init` writes it for a new repository). Rule **S34** compares it with the
library's:

- recorded older than the library's: `esoi check` fails and names, for each newer version, its date, the skill commit and
  the fields that changed, then the way forward. If `esoi fields migrate` would change the repository's specifications, it says to
  run `esoi fields migrate --apply`; otherwise the specifications are updated by hand where a change affects them. After that,
  `esoi version --record` records the new version.
- recorded newer than the library's: the installed `esoi` is older than the repository expects; upgrade it.
- nothing recorded: no failure. `esoi check` prints one note suggesting `esoi version --record`.

Recording a version says the specifications follow that template; it does not check that they do. `esoi check` still reports
the fields the specifications lack under R1 and R2.
