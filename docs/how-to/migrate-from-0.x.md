# Migrate a program from esoi 0.3 to 0.4

Version 0.4.0 moved every module of the package under four containers (`understanding`, `structure`, `optimization`, `runtime`) and
split the modules that were over 500 lines or did two jobs. A program that embeds esoi imports from the **public API**, `esoi/__init__.py`, which names
everything it may use and keeps those names stable when a module moves again. There are no aliases for the old paths, so each import
changes once.

## 1. Import from the public API

Replace each `from esoi.<module> import <name>` with `from esoi import <name>`, and each `from esoi import <module>` with the same name
(a namespace) unless the table below says otherwise:

| Was | Is |
|---|---|
| `from esoi import solution, implementation, override, register, resolve` | unchanged |
| `from esoi import runtime` | `from esoi import selection` (`selection.choose`, `selection.REGISTRY`, ...) |
| `from esoi.assemble import Assembler, AssemblyConfig, AssemblyError, Lazy` | `from esoi import Assembler, AssemblyConfig, AssemblyError, Lazy` |
| `from esoi.entry import Pending, Offline, EntryError` | `from esoi import Pending, Offline, EntryError` |
| `from esoi.entry import run` | `from esoi import run_entry` |
| `from esoi.entry import declared` | `from esoi import declared_entry` |
| `from esoi.requirements import env, api, binary, ...` | `from esoi import requirements`, then `requirements.env`, `requirements.api`, ... |
| `from esoi.tables import ids` | `from esoi import split_ids` |
| `from esoi.registry import load` | `from esoi import registry`, then `registry.load` |
| `from esoi.config import Config` | `from esoi import Config` |
| `from esoi.consumer import Options, cases_hash, library_dir` | `from esoi import ConsumerOptions, consumer_cases_hash, consumer_library_dir` |
| `import esoi.check` (`esoi.check.check`) | `from esoi import check_structure` |

`from esoi import config, registry, harness, leaderboard, cascade, evidence, evidence_table, intents, spec_search, spec_index, declarations, expect, hygiene, foundation,
access, lock, scaffold, standards_nav, entry` keep their names as namespaces; the attributes each one carries are listed in `esoi.NAMESPACES`.
The modules have moved again since, so no list of their places is kept here: the public API is what stays.

If a name you need is not public, it is internal: ask for it to be added to `PUBLIC` in `esoi/__init__.py` (with a case in
`tests/test_public_api.py`) instead of importing the module that holds it.

## 2. Commands

| Was | Is |
|---|---|
| `python -m esoi.coherence` | `python -m esoi.structure.structure_check.coherence` |
| `python -m esoi.standards_nav` | `python -m esoi.understanding.spec_search.standards_nav` |
| `python -m esoi.entry` | `python -m esoi.runtime.assemble_by_name.entry_cli` |
| `python -m esoi (the esoi command)` | unchanged |
| `esoi intent migrate` | last in 0.21.0: run it there, or follow [the guide by hand](migrate-to-intents.md) |

The `esoi` console script is now `esoi.__main__:main`; reinstall (`pip install -e implementations/python`, or upgrade the wheel) so the script
is regenerated, or run `python -m esoi` meanwhile.

## 3. A repository that adopts esoi's specifications

Nothing changes in the specifications format. A repository that lists esoi's `esoi-runtime` sub-intent as a parent by id now finds it as the
container `esoi-runtime` (its folder is `runtime/`). The merged solutions are `docs-and-templates` (now `the-standard`), `structure-rules`
(`structure-check`), `spec-index` (`spec-search`) and `runtime-selection` (`implementation-selection`).
