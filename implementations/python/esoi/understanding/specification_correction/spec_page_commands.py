"""The commands that find, show, change and edit one specification, and that keep the specifications pages in step (``esoi specs where|show|set|edit|pages|apply``).

``show`` writes a specification in the same form as its page section, ``edit`` reads that form back (from a file, or from your editor), and ``apply`` reads the
whole page: one format, one parser (``spec_fields``, ``spec_page_parse``), one three-way merge (``review_tracker.field_merge``), one row writer
(``structure.intent_registry.rowedit``). After a write the cheap specification checks run on the touched specification and print what they find; advisory findings
never undo the write. Standard library only.
"""
from __future__ import annotations

import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable, Dict, List, Optional

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import authorship, edges, intents, registry as registry_module
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import HUMAN_COLUMN
from esoi.structure.intent_registry.rowedit import KINDS, UnknownField, Located, locate, set_fields, valid_fields, write_changes
from esoi.structure.intent_registry.tables import read_csv
from esoi.structure.intent_registry.who_writes import agent_variable
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs import spec_knowledge
from esoi.understanding.specification_correction import spec_page as rp
from esoi.understanding.specification_correction import spec_page_metric as metric_view
from esoi.understanding.specification_correction import spec_page_sync as sync
from esoi.understanding.specification_correction.spec_page_parse import parse
from esoi.understanding.review_tracker import field_merge

Say = Callable[[str], None]


def where(config: Config, ident: str, say: Say = print) -> int:
    """Print the file, the row and the page section that hold a specification (an intent id too)."""
    found = locate(config, ident)
    if found is None:
        say(failure(f"No specification has the id {ident!r}{nearest_ids(config, ident)} (`esoi spec find TEXT` searches)"))
        return 2
    rows = [r.get(found.key, "").strip() for r in read_csv(found.path)]
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    gone = archived_ids(config).get(ident) or (found.row.get("archived") or "").strip()
    if gone:
        say(f"Retired {gone}")
    say(f"{found.kind} {ident}: {found.path.relative_to(config.root)} (row {rows.index(ident) + 1} of {len(rows)})")
    with intents.session():
        pages = rp.collect(config)
        target = rp.Index(config, pages).where.get(ident)
    if target:
        say(f"Page: {(target[0] / rp.PAGE).relative_to(config.root)}#{target[1]}")
    return 0


def section_text(text: str, ident: str) -> str:
    """The ``###`` section of one specification out of a page's text."""
    start = re.search(rf"^### {re.escape(ident)}\s*$", text, re.M)
    if start is None:   # a metric is headed by the solution it measures and gives its id on the line below
        start = metric_view.heading_of(text, ident)
    if start is None:
        return ""
    end = re.search(r"^##+ ", text[start.end():], re.M)
    return text[start.start(): start.end() + end.start() if end else len(text)].rstrip() + "\n"


def document(config: Config, ident: str) -> Optional[str]:
    """One specification as a small page: its kind heading and its section, the form ``show`` prints and ``edit`` reads."""
    found = locate(config, ident)
    if found is None:
        return None
    with intents.session():
        pages, texts = sync.expected_pages(config, registry_module.load(config))
    text = texts.get(found.folder, "")
    return f"## {rp.TITLES[found.kind]}\n\n{section_text(text, ident)}"


def show(config: Config, ident: str, out: str, say: Say = print) -> int:
    doc = document(config, ident)
    if doc is None:
        say(failure(f"No specification has the id {ident!r}{nearest_ids(config, ident)} (`esoi spec find TEXT` searches)"))
        return 2
    if out:
        Path(out).write_text(doc, encoding="utf-8")
        say(f"Wrote {out}; change the fields, then `esoi specs edit {ident} --file {out}`")
    else:
        say(doc.rstrip())
    return 0


def findings(problems: Callable[[], List[str]], idents: List[str], say: Say) -> None:
    """Say what is wrong on a touched specification (``problems`` runs the checks), in plain words, and how much of it is only not written yet. The write has already happened."""
    from esoi.structure.structure_check import plain_findings, to_write
    lines = [line for line in problems() if any(re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", line) for i in idents)]
    wrong, waiting, _ = to_write.divided([line if line.startswith("S") else f"S26 {line}" for line in lines], False)
    for line in plain_findings.once(wrong):
        say(f"  To look at: {line}")
    if waiting:
        say(f"  Saved. {amount(len(plain_findings.once(waiting)), 'thing')} about it can still be written, when it matters: `esoi check --findings`")
    elif not wrong:
        say("  Saved. Nothing is missing on it")


def nearest_ids(config: Config, ident: str) -> str:
    """`` Nearest ids: A, B`` for an id no specification has (similar spelling, or the same first word), or an empty string."""
    import difflib
    from esoi.understanding.spec_search import spec_index
    try:
        known = [e["id"] for e in spec_index.build(config)["entries"]]
    except Exception:
        return ""
    near = difflib.get_close_matches(ident, known, n=4, cutoff=0.5) or [k for k in known if ident.split("-")[0] in k][:4]
    return f". Nearest ids: {', '.join(near)}" if near else ""


def set_field(config: Config, ident: str, field: str, value: str, from_file: str, by: str, problems: Callable[[], List[str]], say: Say = print, replace_human: bool = False) -> int:
    found = locate(config, ident)
    if found is None:   # nothing is created by a set: the nearest ids are named instead
        import difflib
        from esoi.understanding.spec_search import spec_index
        known = [e["id"] for e in spec_index.build(config)["entries"]]
        near = difflib.get_close_matches(ident, known, n=4, cutoff=0.5) or [k for k in known if ident.split("-")[0] in k][:4]
        say(failure(f"No specification has the id {ident!r}; `esoi specs set` changes a field of one that exists and creates nothing" + (f". Nearest ids: {', '.join(near)}" if near else "") + " (`esoi spec find TEXT` searches; `esoi specs add INTENT TYPE \"TEXT\"` creates one)"))
        return 2
    column = rf.column_of(field, list(found.header)) or field
    text = Path(from_file).read_text(encoding="utf-8").rstrip("\n") if from_file else value
    try:
        _, done = set_fields(config, ident, {column: text}, by, replace_human)
    except (UnknownField, authorship.HumanFieldProtected) as exc:
        say(failure(f"{exc}"))
        return 2
    for name, (old, new) in done.items():
        ways = [f"`esoi specs set {ident} {name} {shlex.quote(old)} --by {whose_words(found, name, by)}`"] if len(old) <= 300 else []    # as it can be pasted; a long text is put back by its history
        ways += [f"`esoi rollback {ident} --field {name} --why TEXT{' --by NAME' if agent_variable() else ''} --apply`"] if old.strip() and by == "person" else []
        say(f"{ident}: {rf.label_of(name)} changed in {found.path.relative_to(config.root)} (`esoi specs set` writes at once)\n  Was: {old[:100]}\n  Now: {new[:100]}\n  To undo: " + " or ".join(ways))
        if (name.endswith("_ids") or ";" in old or ";" in new) and old.strip():   # a list is written whole: say so, so an entry is not lost unseen
            say(f"  Note: a list is replaced whole, not added to; to add an entry, write the old entries too ({old[:100]})")
        if name == "expiration":
            from esoi.optimization.leaderboard.cascade_stages import unwatched
            if note := unwatched(ident, new):
                say(f"  Note: {note}")
    if not done:
        say(f"{ident}: {rf.label_of(column)} already holds that text; nothing written")
        return 0
    findings(problems, [ident], say)
    return 0


def whose_words(found: Located, name: str, by: str) -> str:
    """What goes after ``--by`` to put a text back as whoever wrote it: its own author, never somebody it wasn't."""
    if name in authorship.listed(found.row.get(HUMAN_COLUMN)):
        return "NAME" if agent_variable() else "person"
    if not (found.row.get(name) or "").strip() or not authorship.is_text(name):      # nobody's words
        return "NAME" if agent_variable() and by == "person" else by
    return "ai" + (" --replace-human" if by == "person" else "")


def edit_text(config: Config, ident: str, text: str, prefer: str, by: str, problems: Callable[[], List[str]], say: Say, replace_human: bool = False) -> int:
    """Apply the fields a person changed in the ``show`` form of a specification: only those whose text differs from what the specification held when it was shown."""
    found = locate(config, ident)
    if found is None:
        say(failure(f"No specification has the id {ident!r}"))
        return 2
    keys = {k: v[1] for k, v in KINDS.items()}
    columns = {found.kind: [c for c in found.header if not edges.split_column(c) and c != HUMAN_COLUMN]}
    template = load_for(config)
    parsed = [p for p in parse(text, columns, keys, sync.edge_links_of(template)) if p.heading == ident]
    if not parsed:
        say(failure(f"The text has no `### {ident}` section (keep the heading as `show` wrote it)"))
        return 2
    spec = parsed[0]
    for line in spec.problems:
        say(failure(f"{line}"))
    names = [c for c in found.header if c not in (found.key, HUMAN_COLUMN) and not edges.split_column(c)] + edges.columns_of(template, found.kind)
    names = list(dict.fromkeys(names + [c for c in found.header if edges.split_column(c)]))
    mine = {c: rf.norm(found.row.get(c, "")) for c in names}
    if found.kind == "metric":
        mine["parameters"] = metric_view.page_form(found.row)   # compared as the page shows it
    kmap = spec_knowledge.load(config)
    shown = spec_knowledge.items_of(found.row.get("knowledge", ""), kmap) if found.kind == "solution" else None
    if shown is not None:
        mine["knowledge"] = spec_knowledge.view(shown)
    theirs = {c: rf.norm(spec.fields.get(c, "")) for c in names}
    merged = field_merge.merge_fields(names, mine, theirs, spec.base or {})
    changes = {c: theirs[c] for c in merged.took_other}
    for c in merged.conflicts:
        if prefer == "page":
            changes[c] = theirs[c]
        elif prefer != "records":
            say(f"  Conflict: {rf.label_of(c)} changed in the text and in the specification since it was shown; left as it is (`--prefer page` or `--prefer records`)")
    if spec.problems:
        return 2
    if not changes:
        say(f"{ident}: no field changed")
        return 0
    if "knowledge" in changes and spec.knowledge is not None:
        for line in spec_knowledge.change(config, ident, found.folder, found.row, spec.knowledge):
            say(f"  {line}")
        changes = {c: v for c, v in changes.items() if c != "knowledge"}
    if changes:
        try:
            write_changes(config, found, changes, by, "records edit", replace_human)
        except authorship.HumanFieldProtected as exc:
            say(failure(f"{exc}"))
            return 2
    for c in changes:
        say(f"{ident}: {rf.label_of(c)} changed in {found.path.relative_to(config.root)}")
    findings(problems, [ident], say)
    return 0


def edit(config: Config, ident: str, file: str, prefer: str, by: str, problems: Callable[[], List[str]], say: Say = print, replace_human: bool = False) -> int:
    if file:
        return edit_text(config, ident, Path(file).read_text(encoding="utf-8"), prefer, by, problems, say, replace_human)
    doc = document(config, ident)
    if doc is None:
        say(failure(f"No specification has the id {ident!r}{nearest_ids(config, ident)} (`esoi spec find TEXT` searches)"))
        return 2
    editor = os.environ.get("VISUAL") or os.environ.get("EDITOR")
    if not editor:
        say(failure("Set $VISUAL or $EDITOR, or use `esoi specs show ID --out FILE`, edit the file, then `esoi specs edit ID --file FILE`"))
        return 2
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / f"{ident.replace(':', '_')}.md"
        path.write_text(doc, encoding="utf-8")
        if subprocess.run([*editor.split(), str(path)]).returncode != 0:
            say(failure("The editor did not exit cleanly; nothing was changed"))
            return 2
        return edit_text(config, ident, path.read_text(encoding="utf-8"), prefer, by, problems, say, replace_human)


def pages(config: Config, check: bool, say: Say = print) -> int:
    """Write the pages whose specifications changed (never over a person's edit), or with ``check`` list what is out of date."""
    mode = "plan" if check else "write"
    found = sync.sync(config, lambda: registry_module.load(config), mode, say=say)
    lines = sync.problems_of(found, config)
    for line in lines:
        say(line)
    if check and not lines:
        say("Specification pages: ok")
    return 1 if lines and check else 0


def apply(config: Config, prefer: str, by: str, dry_run: bool, say: Say = print, replace_human: bool = False) -> int:
    """Write the changes a person made on the pages into the CSV files, then regenerate the pages; conflicts are listed and left unless ``prefer``."""
    found = sync.sync(config, lambda: registry_module.load(config), "plan" if dry_run else "apply", prefer, by, say, replace_human)
    for plan in found:
        for ident, column, mine, theirs in plan.conflicts:
            say(f"Conflict in {plan.rel} for {ident}, {rf.label_of(column)}:\n  Spec:    {mine[:100]}\n  Page:    {theirs[:100]}")
        for line in plan.problems:
            say(failure(f"{line}"))
        if dry_run and plan.human:
            say(f"{plan.data.path.relative_to(config.root)}: would apply {amount(plan.human, 'change')}")
    left = sum(len(p.conflicts) for p in found) + sum(len(p.problems) for p in found)
    if left:
        say(f"{amount(left, 'thing')} to settle: settle each conflict with `esoi specs apply --prefer page|records`, or edit the page")
    return 1 if left else 0
