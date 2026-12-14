# Artifacts

`artifacts` is the one field that says where an implementation exists in the real world. It is the template's optional field (references to the
implementation's tangible existence, not always technical), and it holds what the older `filepath` column held, the code the library pairs on, beside every other kind of
reference: a document, a service, a command, or, when there is no organized place, words that say where it is applied (a writing technique applied to different parts of an essay).
A sub-intent that implements a solution carries the same field on its `intent.csv` row.

## One cell, one line per entry

The cell lists entries joined by `;`. An entry is a reference and, when only an aspect of it is the implementation, a note after ` | `:

```
implementations/python/esoi/understanding/readable_specs/interface.py::AtAGlanceReadme
docs/how-to/apply-by-hand.md | the steps a person follows;https://example.org/guide | the published version;$ esoi run readable_specs --impl at_a_glance
The thesis paragraph and the opening of each section | where the technique is applied
```

(One cell: the lines above are joined with `;`.) An entry and its note do not contain `;`; a note may contain anything else.

## The kinds, read from their form

| Kind | Form | What reads it |
|---|---|---|
| code | a path with no space that names a file, optionally `::Symbol` (a class, a function, or a row id of a registry file): `src/greet.py::Greeter`, `registry.csv::stripe` | the library pairs on it: specifications beside the code, the declarations in code, staleness of results, the S rules |
| folder | a path with no space that ends with `/` | placement beside the code; a folder an implementation owns as a whole |
| url | starts with `http://` or `https://` | shown as a link |
| command | starts with `$ ` | shown as written; a person or a tool runs it |
| text | anything else, in words | shown as written: where it is applied when there is no organized place |

The **code reference** of an implementation is its first code or folder entry: the value the older `filepath` held. Every reader that paired on `filepath` reads that entry now (the
registry offers it as the read-only key `filepath` of each implementation row; it is never written). Several code entries are allowed: any of them pairs.
`esoi specs sync` adds the file an `@implementation` declaration is in to the artifacts of its specification when it holds no code entry.

## Optional, and when to fill it

An empty cell is valid for an idea not yet built and for a specification a person writes by hand (the template's own note). An implementation that its solution has selected and
that lists no artifacts is reported as information by the advisory rule S64 ("no artifacts yet"); it never fails the check, and it is waived by the implementation id.

## On the specifications page and in other systems

On `SPECS.md` each entry is a bullet, a link when it is a URL or resolves to a file or folder of the repository, then ` | note`. Through [a remote adapter](remote-sync.md) the cell is one
text value. Exports to other systems carry the cell as it is. Migrating a file that still has the column `filepath`: `esoi fields rename --apply` renames it `artifacts` (an
existing column of that name receives the cell when it is empty) and the check names the old column until then.
