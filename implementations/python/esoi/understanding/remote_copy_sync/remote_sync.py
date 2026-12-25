"""Keep the specifications of one intent in step, both ways, with a remote copy that people edit elsewhere (``esoi remote status|pull|push|sync``).

The general stages live here; the system that holds the remote copy is an adapter (``remote_adapter``). One run reads the intent's specifications (its
``intent.csv`` row and its problems, ideals, solutions, implementations and metrics, wherever its folders keep them) and the remote copy, then:

1. **Match.** The remote has its own ids. A map of local id to remote id is kept in the state file. A first sync with no map matches each remote specification
   by the local id it was created from (the adapter's ``local_id``), then by type and name, and prints what it matched before writing; a match by name needs ``--accept-matches``.
2. **Merge per field** against the hash of each field at the last sync (``field_merge``): a field changed only remotely is written locally, one changed only
   here is pushed, one changed on both sides is a conflict. By default the remote edit (the person's) wins, the local value is printed and written to the
   conflicts report; ``--prefer local`` pushes the local value instead. Columns the remote does not hold stay local; derived columns are pulled, never pushed.
3. **Link columns** (``problem_ids``, ``solution_id``, ...) are translated through the map both ways.
4. **New and deleted specifications.** A specification created on one side is created on the other (a remote one gets an id in the repository's naming form and lands in
   the intent's folder that holds that kind of file). A specification deleted on one side and unchanged on the other is deleted on the other; one changed there is kept.
   Nothing is deleted without ``--delete``: the run says what it would delete.

``pull`` writes only local files, ``push`` writes only the remote, ``sync`` both, ``status`` neither. The state file holds real remote ids: keep it out of git.
Standard library only.
"""
from __future__ import annotations

import datetime
import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import authorship, edges, intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.review_the_impact_of_a_change import rests_on
from esoi.structure.intent_registry.rowedit import KINDS, Located, add_row, edit_row, new_id, remove_row, review_mark
from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.structure.intent_registry.tables import ids, read_csv, read_header
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.remote_copy_sync import remote_values
from esoi.understanding.review_tracker import field_merge
from esoi.understanding.remote_copy_sync.remote_adapter import RevisionChanged

ORDER = ("problem", "ideal", "solution", "implementation", "metric")
DEFAULT_STATE = ".esoi_remote_state.json"
CONFLICTS_FILE = ".esoi_remote_conflicts.md"
Row = Dict[str, str]


@dataclass
class Local:
    """One local specification: where it lives and its row."""
    kind: str
    ident: str
    folder: Path
    header: List[str]
    row: Row

    @property
    def name(self) -> str:
        return KINDS[self.kind][0]

    @property
    def key(self) -> str:
        return KINDS[self.kind][1]

    def located(self) -> Located:
        return Located(self.ident, self.kind, self.folder, self.name, self.key, self.row, tuple(self.header))


@dataclass
class Result:
    """What a run did (or would do): the printed lines, the conflicts, and whether it needs the person."""
    lines: List[str] = field(default_factory=list)
    conflicts: List[Tuple[str, str, str, str, str]] = field(default_factory=list)   # (specification, field, local, remote, kept)
    counts: Dict[str, int] = field(default_factory=dict)
    stopped: bool = False

    def count(self, what: str, n: int = 1) -> None:
        self.counts[what] = self.counts.get(what, 0) + n


def state_path(config: Config) -> Path:
    return config.root / str(config.remote.get("state_file", DEFAULT_STATE))


def load_state(config: Config) -> Dict[str, Any]:
    path = state_path(config)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def top_intent(config: Config) -> str:
    found = intents.discover(config)
    return found[0].intent_id if found else ""


class Run:
    """One sync of one intent. ``mode`` is status, pull, push or sync; ``write`` is False for a status or a dry run."""

    def __init__(self, config: Config, adapter, intent_id: str, mode: str, write: bool, prefer: str = "remote", delete: bool = False,
                 accept_matches: bool = False, by: str = "person"):
        self.config, self.adapter, self.intent_id, self.mode, self.write = config, adapter, intent_id, mode, write
        self.prefer, self.delete, self.accept, self.by = prefer, delete, accept_matches, by
        self.out = Result()
        self.can_local = mode in ("pull", "sync") and write
        self.can_remote = mode in ("push", "sync") and write
        self.template = load_for(config)
        stored = load_state(config).get("intents", {}).get(intent_id, {})
        self.first = not stored.get("map")
        self.l2r: Dict[str, str] = dict(stored.get("map", {}))
        self.base: Dict[str, Dict[str, str]] = {k: dict(v) for k, v in stored.get("base", {}).items()}
        self.intent_base: Dict[str, str] = dict(stored.get("intent_base", {}))
        self.r2l = {v: k for k, v in self.l2r.items()}
        self.sent: Dict[str, Dict[str, Any]] = {}
        self.by_name = 0

    @staticmethod
    def call(method, *args, authors: Optional[Dict[str, str]] = None):
        """Call an adapter method, passing ``authors`` (``{field: "person" | "ai"}``) only when the method takes it, so older adapters keep working."""
        import inspect
        params = inspect.signature(method).parameters
        takes = "authors" in params or any(p.kind == p.VAR_KEYWORD for p in params.values())
        return method(*args, authors=authors) if takes and authors else method(*args)

    def say(self, line: str) -> None:
        self.out.lines.append(line)

    # reading ---------------------------------------------------------------------------------------------------------------
    def read_local(self) -> None:
        self.folders = [f for iid, f, _ in intents.located(self.config) if iid == self.intent_id]
        self.own = next((f for f in self.folders if (f / "intent.csv").is_file()), self.folders[0] if self.folders else self.config.structure)
        self.local: Dict[str, Dict[str, Local]] = {k: {} for k in ORDER}
        for kind in ORDER:
            name, key = KINDS[kind]
            for folder in self.folders:
                if (folder / name).is_file():
                    header = read_header(folder / name)
                    for row in read_csv(folder / name):
                        if row.get(key, "").strip():
                            self.local[kind][row[key].strip()] = Local(kind, row[key].strip(), folder, header, row)
        rows = read_csv(self.own / "intent.csv")
        self.intent = Local("intent", self.intent_id, self.own, read_header(self.own / "intent.csv"), rows[0]) if rows else None
        self.taken = {i for _, folder in intents.folders(self.config) for k, (n, key) in KINDS.items() for r in read_csv(folder / n) for i in [r.get(key, "")] if i}

    def read_remote(self) -> None:
        snapshot = self.adapter.read()
        self.remote_intent: Dict[str, Any] = snapshot.get("intent", {}) or {}
        self.remote: Dict[str, Dict[str, Any]] = {r["remote_id"]: r for r in snapshot.get("records", [])}
        here = {i for kind in ORDER for i in self.local[kind]}
        for lid, rid in list(self.l2r.items()):
            if rid not in self.remote and lid not in here:
                self.forget(lid)   # gone from both sides: forget it

    # matching ----------------------------------------------------------------------------------------------------------------
    def match(self) -> None:
        if not self.first:
            return
        free = {k: [i for i in self.local[k] if i not in self.l2r] for k in ORDER}
        for rid, rec in self.remote.items():
            if rid in self.r2l or rec["type"] not in free:
                continue
            kind = rec["type"]
            lid = (rec.get("local_id") or "").strip()
            how = "the local id it was created from"
            if lid not in free[kind]:
                same = [i for i in free[kind] if rf.norm(self.local[kind][i].row.get("name", "")).lower() == rf.norm(rec["fields"].get("name", "")).lower() != ""]
                twins = [r for r, o in self.remote.items() if o["type"] == kind and r not in self.r2l and rf.norm(o["fields"].get("name", "")).lower() == rf.norm(rec["fields"].get("name", "")).lower()]
                lid, how = (same[0], "its type and name") if len(same) == 1 and len(twins) == 1 else ("", "")
                self.by_name += 1 if lid else 0
            if lid:
                self.l2r[lid], self.r2l[rid] = rid, lid
                free[kind].remove(lid)
                self.say(f"Matched {kind} {lid} with remote {rid} by {how}")

    def assign(self) -> None:
        """A local id for every remote specification the map does not know, in the naming form of its kind."""
        self.fresh: List[str] = []
        for kind in ORDER:
            for rid, rec in self.remote.items():
                if rec["type"] != kind or rid in self.r2l:
                    continue
                row = {"name": rf.norm(str(rec["fields"].get("name", ""))), "description": rf.norm(str(rec["fields"].get("description", "")))}
                sol = rec["fields"].get("solution_id", "")
                row["solution_id"] = self.r2l.get(str(sol), str(sol))
                lid = new_id(kind, row, self.taken)
                self.taken.add(lid)
                self.l2r[lid], self.r2l[rid] = rid, lid
                self.fresh.append(rid)

    # per specification --------------------------------------------------------------------------------------------------------------
    def held(self, kind: str, header: List[str]) -> List[str]:
        key = KINDS[kind][1] if kind in KINDS else "intent_id"
        return [c for c in self.adapter.columns(kind) if (c in header or edges.split_column(c)) and c != key]

    def derived(self, kind: str) -> set:
        return set(getattr(self.adapter, "derived_columns", lambda k: [])(kind))

    def local_cells(self, rec: Local, held: List[str]) -> Dict[str, str]:
        return {c: self.canonical(c, rf.norm(rec.row.get(c, ""))) for c in held}

    @staticmethod
    def canonical(column: str, text: str) -> str:
        """An edge cell compared with its keys sorted, so the order of ids does not make two equal cells differ."""
        return json.dumps(edges.read(text), ensure_ascii=False, sort_keys=True) if edges.split_column(column) and text else text

    def remote_cells(self, kind: str, key: str, fields: Dict[str, Any], held: List[str]) -> Dict[str, str]:
        return {c: rf.norm(remote_values.to_cell(c, key, fields.get(c), self.r2l)) for c in held}

    def decide(self, ident: str, kind: str, held: List[str], mine: Dict[str, str], theirs: Dict[str, str], base: Dict[str, str]):
        """``(fields to write here, fields to send)`` for one specification: the per-field three-way merge, conflicts settled by ``--prefer`` and listed.
        A derived column is the remote's: it is taken from there when the remote has a value and never sent."""
        derived = self.derived(kind)
        own = [c for c in held if c not in derived]
        merged = field_merge.merge_fields(own, mine, theirs, base, prefer=field_merge.OTHER if self.prefer == "remote" else field_merge.LOCAL)
        pull = {c: theirs[c] for c in merged.took_other}
        push = {c: mine[c] for c in merged.kept_local}
        for c in merged.conflicts:
            kept = self.prefer
            self.out.conflicts.append((ident, c, mine[c], theirs[c], kept))
            if kept == "remote":
                pull[c] = theirs[c]
            else:
                push[c] = mine[c]
        pull.update({c: theirs[c] for c in derived if c in held and theirs[c] and theirs[c] != mine[c]})
        return pull, push

    def merge_pair(self, rec: Local, remote: Dict[str, Any]) -> None:
        held = self.held(rec.kind, rec.header)
        mine = self.local_cells(rec, held)
        theirs = self.remote_cells(rec.kind, rec.key, remote["fields"], held)
        base = self.base.get(rec.ident, {})
        pull, push = self.decide(rec.ident, rec.kind, held, mine, theirs, base)
        after = dict(mine)
        who = remote.get("author") or "a person"
        if pull:
            self.say(f"{rec.kind} {rec.ident}: {', '.join(rf.label_of(c) for c in pull)} changed on the remote" + (f" (by {who})" if remote.get("author") else ""))
            if self.can_local:
                marks, skipped = authorship.stamp_remote(rec.row, pull, remote.get("authors") or {}, self.by)
                for c in skipped:
                    pull.pop(c)
                    self.say(f"  {rec.ident}: {rf.label_of(c)} was written by a person here; not replaced by an AI pull")
                edit_row(rec.folder, rec.name, rec.key, rec.ident, {**self.ordered(pull, rec.row), **review_mark(rec.located(), self.by), **marks})
                rests_on.changed(self.config, rec.kind, rec.ident, rec.row, pull, self.by)
                after.update(pull)
                self.out.count("local updates", len(pull))
        if push:
            self.say(f"{rec.kind} {rec.ident}: {', '.join(rf.label_of(c) for c in push)} changed here")
            if self.can_remote:
                values = {c: remote_values.to_remote(c, rec.key, push[c], self.l2r) for c in push}
                try:
                    self.call(self.adapter.update, remote["remote_id"], values, remote.get("revision"), authors=authorship.authors_of(rec.row, push))
                    theirs.update(push)
                    self.out.count("remote updates", len(push))
                except RevisionChanged:
                    self.say(f"  {rec.ident}: the remote specification changed again while this ran; left for the next run")
        self.remember(rec.ident, held, after, theirs, base)

    @staticmethod
    def ordered(cells: Dict[str, str], row: Dict[str, str]) -> Dict[str, str]:
        """``cells`` with each edge column written in the order of its link column (the one the cells carry, else the row's)."""
        out = dict(cells)
        for column, text in cells.items():
            split = edges.split_column(column)
            if split:
                out[column] = edges.write(edges.read(text), ids(cells.get(split[0], row.get(split[0], ""))))
        return out

    def remember(self, ident: str, held: List[str], mine: Dict[str, str], theirs: Dict[str, str], old: Dict[str, str]) -> None:
        """The base after this run: the hash of every field both sides now hold equal, and the old hash of those still apart."""
        new = dict(old)
        for c in held:
            if mine[c] == theirs[c]:
                if mine[c]:
                    new[c] = field_merge.text_hash(mine[c])
                else:
                    new.pop(c, None)
        self.base[ident] = new

    def unchanged(self, ident: str, held: List[str], cells: Dict[str, str]) -> bool:
        base = self.base.get(ident)
        return base is not None and all(field_merge.text_hash(cells[c]) == base.get(c, field_merge.EMPTY) for c in held)

    # new and deleted ----------------------------------------------------------------------------------------------------------
    def folder_for(self, kind: str) -> Path:
        name = KINDS[kind][0]
        return next((f for f in self.folders if (f / name).is_file()), self.own)

    def create_local(self, kind: str, rid: str, lid: str) -> None:
        rec = self.remote[rid]
        folder, name = self.folder_for(kind), KINDS[kind][0]
        key = KINDS[kind][1]
        header = read_header(folder / name) if (folder / name).is_file() else declarations.table_rows(folder, name, key, self.template, kind)[0]
        held = [c for c in self.adapter.columns(kind) if c in header and c != key]
        cells = self.remote_cells(kind, key, rec["fields"], held)
        self.say(f"{kind} {lid}: new on the remote" + (f" (by {rec['author']})" if rec.get("author") else "") + ("; created here" if self.can_local else "; `pull` would create it here"))
        if self.can_local:
            header = header + [c for c in cells if c not in header]
            header = header + [c for c in authorship.stamp_remote({}, cells, rec.get("authors") or {}, self.by)[0] if c not in header]
            add_row(folder, name, header, {key: lid, **self.ordered(cells, {}), **review_mark(Located(lid, kind, folder, name, key, {}, tuple(header)), self.by),
                                           **authorship.stamp_remote({}, cells, rec.get("authors") or {}, self.by)[0]})
            self.out.count("local creates")
            self.base[lid] = {c: field_merge.text_hash(v) for c, v in cells.items() if v}
        else:
            self.l2r.pop(lid, None), self.r2l.pop(rid, None)

    def create_remote(self, rec: Local) -> None:
        held = [c for c in self.held(rec.kind, rec.header) if c not in self.derived(rec.kind)]
        cells = self.local_cells(rec, held)
        self.say(f"{rec.kind} {rec.ident}: new here" + ("; created on the remote" if self.can_remote else "; `push` would create it there"))
        if self.can_remote:
            values = {c: remote_values.to_remote(c, rec.key, v, self.l2r) for c, v in cells.items() if v}
            rid = self.call(self.adapter.create, rec.kind, values, rec.ident, authors=authorship.authors_of(rec.row, values))
            self.l2r[rec.ident], self.r2l[rid] = rid, rec.ident
            self.sent[rid] = {"kind": rec.kind, "local": rec, "values": values}
            self.base[rec.ident] = {c: field_merge.text_hash(v) for c, v in cells.items() if v}
            self.out.count("remote creates")

    def fix_links(self) -> None:
        """Specifications created remotely early in the run may name specifications created after them: send the translated links again."""
        for rid, info in self.sent.items():
            rec: Local = info["local"]
            fresh = {c: remote_values.to_remote(c, rec.key, rec.row.get(c, ""), self.l2r) for c in info["values"] if remote_values.is_link(c, rec.key)}
            changed = {c: v for c, v in fresh.items() if v != info["values"][c]}
            if changed:
                self.adapter.update(rid, changed, None)

    def deleted_remotely(self, rec: Local) -> None:
        held = [c for c in self.held(rec.kind, rec.header) if c not in self.derived(rec.kind)]
        if self.unchanged(rec.ident, held, self.local_cells(rec, held)):
            ok = self.delete and self.can_local
            self.say(f"{rec.kind} {rec.ident}: deleted on the remote, unchanged here; " + ("deleted here" if ok else "would be deleted here (--delete)"))
            if ok:
                remove_row(rec.folder, rec.name, rec.key, rec.ident)
                self.forget(rec.ident)
                self.out.count("local deletes")
        else:
            self.say(f"{rec.kind} {rec.ident}: deleted on the remote but changed here: kept, and created there again")
            self.forget(rec.ident)
            self.create_remote(rec)

    def deleted_locally(self, kind: str, lid: str, rid: str) -> None:
        rec = self.remote[rid]
        header = [c for c in self.adapter.columns(kind) if c != KINDS[kind][1] and c not in self.derived(kind)]
        cells = self.remote_cells(kind, KINDS[kind][1], rec["fields"], header)
        if self.unchanged(lid, header, cells):
            ok = self.delete and self.can_remote
            self.say(f"{kind} {lid}: deleted here, unchanged on the remote; " + ("deleted there" if ok else "would be deleted there (--delete)"))
            if ok:
                self.adapter.remove(rid)
                self.forget(lid)
                self.out.count("remote deletes")
        else:
            self.say(f"{kind} {lid}: deleted here but changed on the remote: kept, and created here again")
            self.r2l[rid], self.l2r[lid] = lid, rid
            self.create_local(kind, rid, lid)

    def forget(self, lid: str) -> None:
        self.r2l.pop(self.l2r.pop(lid, ""), None)
        self.base.pop(lid, None)

    # the intent's own specification ------------------------------------------------------------------------------------------------
    def merge_intent(self) -> None:
        if self.intent is None:
            return
        held = self.held("intent", self.intent.header)
        mine = self.local_cells(self.intent, held)
        theirs = {c: rf.norm(remote_values.to_cell(c, "intent_id", self.remote_intent.get(c), self.r2l)) for c in held}
        pull, push = self.decide(self.intent_id, "intent", held, mine, theirs, self.intent_base)
        after = dict(mine)
        if pull:
            self.say(f"Intent {self.intent_id}: {', '.join(rf.label_of(c) for c in pull)} changed on the remote")
            if self.can_local:
                marks, skipped = authorship.stamp_remote(self.intent.row, pull, self.remote_intent.get("authors") or {}, self.by)
                for c in skipped:
                    pull.pop(c)
                    self.say(f"  Intent {self.intent_id}: {rf.label_of(c)} was written by a person here; not replaced by an AI pull")
                edit_row(self.own, "intent.csv", "intent_id", self.intent_id, {**pull, **review_mark(self.intent.located(), self.by), **marks})
                after.update(pull)
                self.out.count("local updates", len(pull))
        if push:
            self.say(f"Intent {self.intent_id}: {', '.join(rf.label_of(c) for c in push)} changed here")
            if self.can_remote:
                self.call(self.adapter.update_intent, {c: push[c] for c in push}, authors=authorship.authors_of(self.intent.row, push))
                theirs.update(push)
                self.out.count("remote updates", len(push))
        self.remember_intent(held, after, theirs)

    def remember_intent(self, held: List[str], mine: Dict[str, str], theirs: Dict[str, str]) -> None:
        """The intent's base after this run (see ``remember``)."""
        for c in held:
            if mine[c] == theirs[c]:
                if mine[c]:
                    self.intent_base[c] = field_merge.text_hash(mine[c])
                else:
                    self.intent_base.pop(c, None)

    # the run ------------------------------------------------------------------------------------------------------------------
    def go(self) -> Result:
        self.read_local()
        self.read_remote()
        self.match()
        if self.first and self.by_name and not self.accept and self.write:
            self.say("Matched by type and name only: check the lines above, then run again with --accept-matches (nothing was written)")
            self.out.stopped = True
            return self.out
        self.assign()
        for kind in ORDER:
            for lid, rec in list(self.local[kind].items()):
                rid = self.l2r.get(lid)
                if rid and rid in self.remote:
                    self.merge_pair(rec, self.remote[rid])
                elif rid:
                    self.deleted_remotely(rec)
                else:
                    self.create_remote(rec)
            for rid, remote in self.remote.items():
                lid = self.r2l.get(rid)
                if remote["type"] != kind or lid in self.local[kind]:
                    continue
                if rid in self.fresh:
                    self.create_local(kind, rid, lid)
                else:
                    self.deleted_locally(kind, lid, rid)
        if self.can_remote:
            self.fix_links()
        self.merge_intent()
        if self.out.conflicts:
            for ident, c, mine, theirs, kept in self.out.conflicts:
                self.say(f"CONFLICT {ident}, {rf.label_of(c)}: changed on both sides; the {kept} text is kept.\n  Here:   {mine[:120]}\n  Remote: {theirs[:120]}")
        if not self.out.lines:
            self.say("Nothing differs")
        if self.write:
            self.finish()
        return self.out

    def finish(self) -> None:
        state = load_state(self.config)
        state.setdefault("intents", {})[self.intent_id] = {"map": self.l2r, "base": self.base, "intent_base": self.intent_base,
                                                          "synced": datetime.date.today().isoformat()}
        path = state_path(self.config)
        path.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        if self.out.conflicts:
            report = ["# Conflicts of the last remote sync", "", "Generated. Each conflict shows both texts; the one marked kept is in the specifications now.", ""]
            for ident, c, mine, theirs, kept in self.out.conflicts:
                report += [f"## {ident}: {rf.label_of(c)} (kept: {kept})", "", f"**Here**: {mine}", "", f"**Remote**: {theirs}", ""]
            (self.config.root / CONFLICTS_FILE).write_text("\n".join(report), encoding="utf-8")
        ignored = subprocess.run(["git", "check-ignore", "-q", str(path.relative_to(self.config.root))], cwd=self.config.root, capture_output=True)
        if ignored.returncode == 1:
            self.say(f"Note: {path.name} holds real remote ids and is not ignored by git; add it to .gitignore")


def run(config: Config, adapter, intent_id: str, mode: str, **options: Any) -> Result:
    """One sync of ``intent_id`` (``status``, ``pull``, ``push`` or ``sync``); ``write=False`` reads and reports only."""
    options.setdefault("write", mode != "status")
    return Run(config, adapter, intent_id or top_intent(config), mode, **options).go()
