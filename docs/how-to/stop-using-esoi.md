# Stop using ESOI

Your code goes on working without it. Only a call of an `@solution` needs the package, which looks up what is selected.

1. **Choose for the last time**, where a solution has several implementations: `esoi select --promote`, or `esoi override ID --implementation NAME --why "..." --apply`.
2. **Write the choices as plain code**: `esoi select --standalone plain.py`. The file needs no package.
3. **Replace `from esoi import`** with `from plain import`, and take any `Assembler` or `entry` line out of `__init__.py`.
4. **Run your tests**, delete `esoi/`, `evaluation/components/`, `.esoi_cache/` and `esoi.toml`, and uninstall the package.

To ship without the `esoi/` folder, [pin the selections](pin-selections-for-production.md). When it was never code, just stop writing.

## Take out what somebody said

`esoi answer --cut` takes out a line, not the words.

1. Delete `esoi/interactions/`, which holds everybody's words whole.
2. Find the rest, once for each telling word: `grep -rlaiF "WORD" .`. In the CSV files replace the words and keep the row. Then `esoi check --write-docs`, and search again.
3. **Git keeps every old version.** We have tried no way that keeps the history. To give it up, delete the `.git` folder, then `git init`, `git add .` and `git commit -m "Start again"`.

Nothing here reaches other copies: clones, backups, what was pushed, or what an AI's company was sent.
