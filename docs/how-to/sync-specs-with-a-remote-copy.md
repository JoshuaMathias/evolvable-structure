# Keep an intent's specifications in step with a remote copy

Use this when people edit an intent's specifications in another system (a shared document, a database, a hosted tool) and the repository must stay in step
with them. The contract and the merge rules are in [the remote sync reference](../reference/remote-sync.md).

1. **Write an adapter in your own repository**: a module with `factory(options, root)` that returns an object with `columns`, `read`, `create`,
   `update`, `remove` and `update_intent`. `FolderAdapter` in `esoi.understanding.remote_copy_sync.remote_adapter` is a complete small example; copy its shape.
   Let `read` return the local id a specification was created from (`local_id`) when your system can store it: that makes a lost state file recoverable.
2. **Name it** in `esoi.toml`: `[remote] adapter = "yourpackage.remote:factory"` and its options under `[remote.options]`. Check that the state file
   (default `.esoi_remote_state.json`) is in `.gitignore`.
3. **Look first**: `esoi remote status` prints what differs and what each direction would do, and writes nothing. With no state yet it prints the
   matches it made (by recorded local id, then by type and name).
4. **Pull what people changed**: `esoi remote pull`; review the diff of the CSV files and commit it. A deletion on the remote is only reported until you add `--delete`.
5. **Push or sync**: `esoi remote push` sends what changed here; `esoi remote sync` does both. A field changed on both sides keeps the remote text and
   is listed with the local text in `.esoi_remote_conflicts.md`; `--prefer local` keeps ours.
6. **First sync of a copy that already exists**: run `esoi remote status`, read the matches, then `esoi remote sync --accept-matches` when a match was by name.

Columns your system does not hold stay in the CSV files untouched; columns it computes are listed by `derived_columns` and are only pulled.
