"""``esoi specs add INTENT_ID TYPE "TEXT"`` and ``esoi specs move ID --to INTENT_ID``: add one problem, ideal or solution to an intent that already holds specifications (no page to
hand-edit), and move a specification to another intent. Both are a dry run unless ``--apply`` and print the before and after; both refuse an unknown id. They write through the row
helpers ``esoi specs set`` uses (``rowedit``) and the person's authorship stamp (``human_written_fields``)."""
from __future__ import annotations

import re
from pathlib import Path
from typing import List, Optional, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import authorship, intents, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import id_of, ids, read_csv, read_header, write_csv

TYPES = {"problem": ("problems.csv", "problem_id", "prob"), "ideal": ("ideals.csv", "ideal_id", "ideal"), "solution": ("solutions.csv", "solution_id", ""),
         "metric": ("metrics.csv", "metric_id", "metric")}


LINK_COLUMNS = {"problem": ["solution_ids", "ideal_ids"], "ideal": ["problem_ids", "solution_ids"],
                "solution": ["problem_ids", "ideal_ids", "metric_ids", "implementations", "selected"],
                "metric": ["purpose", "solution_ids", "measuring_solution_ids", "command"]}   # the columns the rules read, beside the template's fields
#: The field that holds the whole one-line text of each type, as its template has it (an ideal has no description: it says how things are once it is reached).
TEXT_FIELD = {"problem": "description", "ideal": "state_description", "solution": "description", "metric": "purpose"}
KEYS = {"problem": "problem_id", "ideal": "ideal_id", "solution": "solution_id", "metric": "metric_id"}


def header_for(kind: str) -> List[str]:
    """The header of a new problems, ideals or solutions file: the template's fields, the link columns the rules read, and the authorship column."""
    from esoi.structure.intent_registry.specify_from_code import declarations
    from esoi.structure.intent_registry.specs import fields as template_fields, load_template
    from pathlib import Path
    columns = [KEYS[kind]] + template_fields(load_template(), kind, True)
    return columns + [c for c in LINK_COLUMNS[kind] if c not in columns] + ["human_written_fields"]


def slug(text: str, limit: int = 8) -> str:
    """An id from the first words of the text, cut at a word and never inside one."""
    return id_of(text, limit)


def short(text: str, limit: int = 110) -> str:
    """The name: the whole one-liner when it fits, else up to the last whole word that fits, with an ellipsis so a cut is visible."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    out = ""
    for word in text.split():
        if len((out + " " + word).strip()) > limit - 3:
            break
        out = (out + " " + word).strip()
    return out + "..."


def cases_scaffold(config: Config, solution_id: str) -> Path:
    """The cases file of a solution's metric: ``<evaluation folder>/<solution id with underscores>/cases.json``, or the ``cases.csv`` (a sheet) that is there already."""
    folder = config.evaluation / solution_id.replace("-", "_")
    return folder / "cases.csv" if (folder / "cases.csv").exists() and not (folder / "cases.json").exists() else folder / "cases.json"


def is_coded(config: Config, solution_id: str) -> str:
    """The implementation of a solution its metric runs first: the selected one when the code declares it, else the first the code declares; empty when there is no code."""
    from esoi.structure.intent_registry.specify_from_code import declarations
    declared = sorted(name for sid, name in declarations.scan(config).implementations if sid == solution_id)
    located = rowedit.locate(config, solution_id)
    chosen = ((located.row if located else {}).get("selected") or "").split(":", 1)[-1]
    return chosen if chosen in declared else next(iter(declared), "")


def there_already(config: Config, intent_id: str, text: str) -> List[str]:
    """The solution that is closest to a new one's line, when it shares most of its words: applying it saves writing it again."""
    from esoi.structure.library_adoption import apply_in_project, apply_to_intent
    found = apply_to_intent.candidates_for([text], apply_in_project.Project(config).pool(), count=1)[0]["candidates"]
    return [f"  Perhaps it is there already: {c['name']} ({c['solution']}); `esoi apply {c['solution']} --to {intent_id}` shows what it asks, and applies it instead of writing it again"
            for c in found if c["likelihood"] >= SAME_JOB]


SAME_JOB = 0.5   # the likelihood from which a solution that exists is named to whoever writes a new one


def add(config: Config, intent_id: str, kind: str, text: str, by: str = "person", apply: bool = False, ident: str = "", name: str = "",
        solution: str = "") -> Tuple[List[str], Optional[str]]:
    """``(lines to print, error or None)`` for adding one specification of ``kind`` (problem, ideal or solution) whose one-liner is ``text`` to the intent."""
    found = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    if intent_id not in found:
        return [], f"{intent_id!r} is not an intent here; known: {', '.join(sorted(found)) or 'none'}"
    if kind not in TYPES:
        return [], f"the type is one of {', '.join(TYPES)}, not {kind!r}"
    if not (text or "").strip():
        return [], "a specification needs its one-liner text"
    from esoi.optimization.leaderboard import closed_answers, left_open
    if closed_answers.unknown(text):      # it is no text of a specification: what is open is kept, and isn't asked again by itself
        return (left_open.leave(config, solution if kind == "metric" and solution else intent_id, kind) if apply else [f"Would keep that the {kind} isn't known yet (add --apply)"]), None
    measured = rowedit.locate(config, solution) if kind == "problem" and solution else None
    if kind == "problem" and solution and (measured is None or measured.kind != "solution"):
        return [], f"{solution!r} is not a solution here"
    file, key, prefix = TYPES[kind]
    new_id = ident or "-".join(p for p in (prefix, slug(text)) if p)
    taken = {r.get(key) for i in found.values() for r in read_csv(i.folder / file)} | {r.get(key) for r in rowedit_all(config, key)}
    if not new_id or new_id in taken:
        return [], f"a {kind} {new_id!r} already exists; word the text differently or edit it with `esoi specs set {new_id} description TEXT`"
    folder = found[intent_id].folder
    wanted = header_for(kind)
    path = folder / file
    held = read_header(path) if path.is_file() else []
    if kind == "ideal" and held and "solution_ids" not in held and read_csv(path):   # these ideals are linked from their solutions; an empty column here would contradict every one of them
        wanted = [c for c in wanted if c != "solution_ids"]
    header = held + [c for c in wanted if c not in held]
    if apply and held and header != held:   # a file written with only a header gets the columns the rules read
        write_csv(path, header, read_csv(path))
    row = {c: "" for c in header}
    if kind == "metric":   # the metric of a solution: its purpose, the solution it measures, and what the actor fills next; the solution lists it back
        sol = next((r for r in read_csv(found[intent_id].folder / "solutions.csv") if r.get("solution_id") == solution), None)
        if sol is None and solution:   # the intent `esoi spec show` reports for the solution is the one that counts, wherever its file sits
            from esoi.structure.intent_registry import registry as registry_module
            sol = next((r for r in registry_module.load(config).every_solution() if r.get("solution_id") == solution and r.get("intent_id") == intent_id), None)
        if not solution or sol is None:
            mine = [r.get("solution_id", "") for r in read_csv(found[intent_id].folder / "solutions.csv")]
            elsewhere = [(i.intent_id, r.get("solution_id", "")) for i in found.values() if i.intent_id != intent_id and (i.folder / "solutions.csv").is_file()
                         for r in read_csv(i.folder / "solutions.csv") if solution and r.get("solution_id") == solution]
            if not elsewhere and solution:   # the registry knows which intent holds it, the same answer `esoi spec show` gives
                from esoi.structure.intent_registry import registry as registry_module
                elsewhere = [(r.get("intent_id", ""), solution) for r in registry_module.load(config).every_solution() if r.get("solution_id") == solution and r.get("intent_id")]
            if elsewhere:   # the solution exists, in another intent: the metric is added to that intent
                where = elsewhere[0][0]
                return [], f"{solution} is a solution of the intent {where}, not of {intent_id}; a metric is added to the intent of the solution it measures: `esoi specs add {where} metric \"TEXT\" --solution {solution} --apply`"
            listed = ", ".join(mine) or f'none yet; add one first with `esoi specs add {intent_id} solution "TEXT" --apply`'
            return [], f"a metric measures a solution of {intent_id}: pass --solution ID (one of: {listed})"
        row.update({key: new_id, "purpose": text.strip(), "solution_ids": solution})
    else:
        row.update({key: new_id, "name": name or short(text), TEXT_FIELD[kind]: text.strip()})
    if "human_written_fields" in header and by == "person":
        row["human_written_fields"] = ";".join(c for c in ("name", TEXT_FIELD[kind]) if c in header and row.get(c))   # only the columns this table has and this row fills
    if apply:
        from esoi.structure.intent_registry import corrections as corrections_module
        corrections_module.event(config, new_id, kind, "(added)", "", intent_id, by, "specs add")   # kept, so `esoi rollback` can undo the add
    lines = [f"{'Wrote' if apply else 'Would add (add --apply to write)'} {kind} {new_id} to {intent_id}: {short(text, 90)}"]
    if not ident and len(re.sub(r"[^0-9a-z]+", " ", text.lower()).split()) > 8:   # the id keeps the first eight words: say so, so the id is not a surprise
        lines.append(f"  The id {new_id} keeps the first 8 words of the text; the whole text is its {TEXT_FIELD[kind].replace('_', ' ')}")
    if kind == "solution":
        lines += there_already(config, intent_id, text)
    if kind == "metric":
        cases = cases_scaffold(config, solution)
        coded = is_coded(config, solution)
        lines.append((f"The cases file {cases.relative_to(config.root)} already exists (nothing is written over it)" if cases.exists() else
                      f"{'Wrote' if apply else 'Would write'} one example case in {cases.relative_to(config.root)}, for you to replace with real ones, and its scorer" if coded else
                      f"No program measures {solution}, so there is no code to write: note how each try went with `esoi attest {solution} ALTERNATIVE --result RESULT`")
                     + f"; {solution} is linked to {new_id}")
        row["command"] = f"esoi run {solution.replace('-', '_')} --impl {coded}" if coded else f"esoi attest {solution} ALTERNATIVE --result RESULT"
    if apply:
        rowedit.add_row(folder, file, header, row, key=key)
        if measured is not None:      # the problem a solution is there for
            rowedit.write_changes(config, measured, {"problem_ids": ";".join([*(p for p in ids(measured.row.get("problem_ids", "")) if p in taken), new_id])}, by)
            lines.append(f"{solution} is linked to {new_id}")
        if kind == "metric":
            located = rowedit.locate(config, solution)
            if not (located.row.get("measures_of_success") or "").strip():      # how somebody will tell, in their words; the metric is made from it
                said = {"measures_of_success": text.strip()}
            else:
                said = {}
            changes = {**said, "metric_ids": ";".join(list(ids(located.row.get("metric_ids", ""))) + [new_id])}
            if not (located.row.get("authoritative_metric_id") or "").strip():
                own = f"metric-{solution}"
                changes["authoritative_metric_id"] = own if own in ids(located.row.get("metric_ids", "")) else new_id   # the solution's own metric (made with it) decides; a metric added later is a component or a case source
            rowedit.write_changes(config, located, changes, by)
            if coded:
                from esoi.structure.intent_registry.specify_from_code import newsolution
                newsolution.scaffold_cases(config, solution)
    return lines, None


def rowedit_all(config: Config, key: str) -> list:
    return [r for i in intents.discover(config) for name in ("problems.csv", "ideals.csv", "solutions.csv") for r in read_csv(i.folder / name)]


def move(config: Config, ident: str, to: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """``(lines, error)`` for moving the specification ``ident`` (a problem, ideal, solution, implementation or metric) to the intent ``to``."""
    found = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    if to not in found:
        return [], f"{to!r} is not an intent here; known: {', '.join(sorted(found)) or 'none'}"
    here = rowedit.locate(config, ident)
    if here is None or here.kind == "intent":
        return [], f"{ident!r} is not a specification of a problem, ideal, solution, implementation or metric here"
    src = next((i for i in found.values() if i.folder == here.folder), None)
    if src is not None and src.intent_id == to:
        return [f"{ident} is already in {to}; nothing to change"], None
    lines = [f"{'Moved' if apply else 'Would move (add --apply to write)'} {here.kind} {ident}: {src.intent_id if src else here.folder.name} -> {to}"]
    if apply:
        from esoi.structure.intent_registry import corrections as corrections_module
        corrections_module.event(config, ident, here.kind, "(moved)", src.intent_id if src else here.folder.name, to, "person", "specs move")
        target = found[to].folder / here.name
        theirs = read_header(target) if target.is_file() else list(here.header)
        rows = read_csv(target) if target.is_file() else []
        moved = {c: here.row.get(c, "") for c in theirs}
        write_csv(target, theirs + [c for c in here.row if c not in theirs], rows + [{**{c: "" for c in theirs}, **here.row}])
        source = here.folder / here.name
        write_csv(source, read_header(source), [r for r in read_csv(source) if r.get(here.key) != ident])
    if here.kind == "solution" and src is not None:   # a solution carries the problems only it addresses: left behind, they would leave it with none of its own intent (S26 R3)
        mine = {t.strip() for t in (here.row.get("problem_ids") or "").split(";") if t.strip()}
        others = {t.strip() for r in read_csv(here.folder / "solutions.csv") if r.get("solution_id") != ident for t in (r.get("problem_ids") or "").split(";") if t.strip()}
        for pid in sorted(mine - others):
            problem = rowedit.locate(config, pid)
            if problem is not None and problem.kind == "problem" and problem.folder == here.folder:
                more, error = move(config, pid, to, apply)
                lines += [f"  With it, because only {ident} addresses it: {line.strip()}" for line in more] if not error else []
    return lines, None


def group(config: Config, names: List[str], parent: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """Move intents under ``parent`` (folders into its folder): the named ones, or with ``unplaced`` every intent that implements nothing. A dry run unless ``apply``."""
    import shutil
    held = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    if parent not in held:
        return [], f"{parent!r} is not an intent here; known: {', '.join(sorted(held)) or 'none'}"
    chosen = [i for i in held.values() if not i.is_top and not (i.row.get("implements") or "").strip() and i.intent_id != parent] if names == ["unplaced"] else []
    if names != ["unplaced"]:
        missing = [n for n in names if n not in held]
        if missing:
            return [], f"no intent {', '.join(map(repr, missing))}; known: {', '.join(sorted(held))}"
        chosen = [held[n] for n in names]
    lines, plan = [], []
    for i in chosen:
        dest = held[parent].folder / i.folder.name
        if i.folder.parent == held[parent].folder:
            lines.append(f"  {i.intent_id} is already under {parent}")
        elif dest.exists() or held[parent].folder in i.folder.parents or i.folder in held[parent].folder.parents:
            return [], f"cannot move {i.intent_id}: {dest} exists, or it holds {parent}"
        else:
            plan.append((i, dest))
            lines.append(f"  {i.intent_id}: {i.folder.relative_to(config.root)} -> {dest.relative_to(config.root)}")
    if not plan:
        return [f"Nothing to move under {parent}"] + lines, None
    if apply:
        for i, dest in plan:
            shutil.move(str(i.folder), str(dest))
    return [f"{'Moved' if apply else 'Would move (add --apply to write)'} {amount(len(plan), 'intent')} under {parent}"] + lines, None


def run_cli(config: Config, action: str, target: str, kind: str, value: str, to: str, by: str, apply: bool, say=print, solution: str = "") -> int:
    lines, error = add(config, target, kind or "", value or "", by, apply, solution=solution or "") if action == "add" else move(config, target, to or "", apply)
    if error:
        say(failure(f"{error}"))
        return 2
    for line in lines:
        say(line)
    return 0


MODES = ("upsert", "create", "update", "keep")


def write_field(config: Config, ident: str, field: str, value: str, mode: str = "upsert", by: str = "ai", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """Keep an artifact current, for one field (the rule on state): absent means create; present and different means revise; present and the same means write nothing. A field a person wrote is never
    overwritten by an AI (it is kept and said so), ``create`` refuses an existing field, ``update`` an absent one, and ``keep`` never writes. A dry run unless ``apply``."""
    if mode not in MODES:
        return [], f"--mode is one of {', '.join(MODES)}"
    found = rowedit.locate(config, ident)
    if found is None:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    if field not in rowedit.valid_fields(found):
        return [], f"{field!r} is not a field of {ident}; fields: {', '.join(rowedit.valid_fields(found))}"
    now = (found.row.get(field) or "").strip()
    new = (value or "").strip()
    human = field in [f.strip() for f in (found.row.get("human_written_fields") or "").split(";")]
    if mode == "keep":
        return [f"kept {ident}.{field} as it is (mode keep)"], None
    if now and new == now:
        return [f"unchanged: {ident}.{field} already says this; nothing is written"], None
    if not now and mode == "update":
        return [], f"{ident}.{field} is empty and --mode update only revises; use create or upsert"
    if now and mode == "create":
        return [], f"{ident}.{field} already holds text and --mode create only writes an empty field"
    if now and human and by == "ai":
        return [], (f"kept: a person wrote {ident}.{field}, so an AI does not overwrite it; the AI's text is not written. To change it, the owner runs `esoi specs set {ident} {field} \"TEXT\" --by person`")
    action = "create" if not now else "revise"
    lines = [f"{'Wrote' if apply else f'Would {action} (add --apply to write)'} {ident}.{field}: {action}" + (f" (was: {now[:80]})" if now else "")]
    if apply:
        from esoi.understanding.specification_correction.spec_page_commands import set_fields   # the one writer: `esoi specs set` writes through it, and this command is its mode-checked alias
        set_fields(config, ident, {field: new}, by if by in ("person", "ai") else "person", False)
    return lines, None
