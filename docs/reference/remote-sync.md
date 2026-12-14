# Remote sync

`esoi remote` keeps the records of one intent in step, in both directions, with a copy held by another system where people edit them. The
library holds the general stages; the system itself is an adapter that the repository names. The solution is `remote-copy-sync` (its implementation `adapter_sync`), a solution of the Understanding container beside `review-tracker`.

```
esoi remote status [--intent ID]    what differs and what each direction would do; writes nothing
esoi remote pull|push|sync [--intent ID] [--prefer remote|local] [--delete] [--dry-run] [--accept-matches]
```

`pull` writes only the local files, `push` only the remote copy, `sync` both. `--intent` defaults to the top intent. The records of an intent are its
`intent.csv` row and the problems, ideals, solutions, implementations and metrics in the folders it owns (a tree of sub-intents is followed by
running the command for each; the state is kept per intent). Exit code 1 when a conflict was found or a first sync waits for `--accept-matches`.

## Configuration

```toml
[remote]
adapter = "mypackage.remote:make_adapter"      # a module name, or a path ending .py, then : and the factory
state_file = ".esoi_remote_state.json"         # the default; keep it out of git
[remote.options]
anything = "the factory needs"                 # handed to the factory unchanged
```

The state file holds the real remote ids: it is in this repository's `.gitignore` and `esoi remote` says so when a repository does not ignore it. The conflicts report
is `.esoi_remote_conflicts.md` beside it (also ignored).

## The adapter contract

`factory(options: dict, root: pathlib.Path)` returns an object with these methods, in `esoi.understanding.remote_copy_sync.remote_adapter` as the
`RemoteAdapter` description. Record types are `intent`, `problem`, `ideal`, `solution`, `implementation`, `metric`; fields are CSV column names; a value is
text, and a list column (several ids) is a Python list.

| Method | Contract |
|---|---|
| `columns(record_type) -> list[str]` | the columns the remote holds; every other column stays local and untouched |
| `read() -> {"intent": {field: value}, "records": [{"remote_id", "type", "fields", "revision", "local_id"?, "author"?}, ...]}` | the remote copy now; `local_id` is the local id a record was created from (optional); `author` who last edited it (optional); `authors` (optional) is `{field: "person" \| "ai"}`, the source of each field's text there: a pull lists a person's fields in the local `human_written_fields` column and clears an AI's (the intent dict may carry `"authors"` too) |
| `create(record_type, fields, local_id[, authors]) -> remote_id` | make a record from a local one; `authors` is `{field: "person" \| "ai"}` from the row's `human_written_fields`, passed as a keyword only when the method declares it (or `**kwargs`): map it to the other system's person or AI source |
| `update(remote_id, changed_fields, revision[, authors]) -> None` | change only these fields (with `authors` as above); `revision` is the one read returned (None for a record created in this run); raise `RevisionChanged` when the record changed since |
| `remove(remote_id) -> None` | delete a record (called only with `--delete`) |
| `update_intent(changed_fields[, authors]) -> None` | change the intent's own fields |
| `derived_columns(record_type) -> list[str]` (optional) | columns the remote computes: pulled, never pushed |

`MemoryAdapter` (tests) and `FolderAdapter` (one `remote.json` in a folder, factory `esoi.understanding.remote_copy_sync.remote_adapter:folder_adapter`
with options `path`, `columns` and `derived`) are the worked examples. No adapter for a product lives in the library.

## What a run does

1. **Match.** A local id to remote id map is kept in the state file. With no map (a first sync, or a lost state file) each remote record is matched by the
   local id it was created from, then by type and name when exactly one of each exists, and the matches are printed before anything is written; a match by name
   needs `--accept-matches`.
2. **Merge per field** against the hash of each field at the last sync: a field changed only remotely is written here (marked as a person's change in `reviewed_by`
   when the file has that column), one changed only here is pushed, one changed on both sides is a conflict. By default the remote text wins, the local text is printed and
   written to the conflicts report; `--prefer local` pushes the local text instead. A derived column is taken from the remote when it has a value.
3. **Link columns** (`problem_ids`, `ideal_ids`, `solution_ids`, `solution_id`, `metric_ids`, ...) are translated through the map in both directions; an id the map does not
   know passes through.
4. **New and deleted records.** A record created on one side is created on the other; a remote one gets an id in the repository's naming form
   (`prob-<name>`, ...) and lands in the intent's folder that already holds that kind of file. A record deleted on one side and unchanged on the other is deleted on the other
   only with `--delete` (otherwise the run says what it would delete); a record deleted on one side and changed on the other is kept and created again.

An **edge field** of a link (see [the records page](records-page.md#knowledge-and-edge-fields)) is a column of its own, `metric_ids_limitations`: at the adapter interface
its value is a dict from remote id to text (the keys are translated through the map like any link), and the library stores it as the JSON cell of the local file.

A solution's structured **milestones** travel as a list of dicts in priority order, each with its key (see [milestones and tasks](milestones-and-tasks.md#through-a-remote-adapter)); their words are the edge columns `milestones_sentence` and `milestones_end_condition`, dicts from key to text.

State file format: `{"intents": {"<intent id>": {"map": {local id: remote id}, "base": {local id: {field: hash}}, "intent_base": {field: hash}, "synced": date}}}`.
The per-field merge is `esoi.understanding.review_tracker.field_merge`, shared with the sheet sync and the records pages.
