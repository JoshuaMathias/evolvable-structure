"""``esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH]``: a further intent for a project that already has one, as its own folder with its own
``intent.csv`` (one row: an id derived from the name, the name, the vision statement and the owner) and the five specification files holding only their header
lines. Nothing else is written: no example solution, no code, no ``esoi.toml``. An existing folder is never overwritten. Without ``apply`` it only reports what it
would write. A further intent is placed below the first one, whose owner then decides what its owners can't agree on, and the output says so; with ``peer`` it is an equal with no parent
(``intents.NO_PARENT``). The link to a solution it serves is recorded later by the Specify loop."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import List, Optional, Tuple

from esoi.terminal_text import failure
from esoi.optimization.leaderboard import closed_answers, left_open
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry.specs import TEMPLATE_DATA, load_template
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv

FILES = (("problems.csv", "problem_id", "problem"), ("ideals.csv", "ideal_id", "ideal"), ("solutions.csv", "solution_id", "solution"),
         ("implementations.csv", "implementation_id", "implementation"), ("metrics.csv", "metric_id", "metric"))


def intent_id(name: str) -> str:
    """The id derived from a name: lower case ASCII words joined by hyphens (empty when the name has none, as a name in another script)."""
    return re.sub(r"[^0-9a-z]+", "-", name.lower()).strip("-")


def fallback_id(name: str) -> str:
    """An id for a name that has no ASCII words: ``intent-`` and eight hex digits of the name's hash."""
    return "intent-" + hashlib.sha1(name.strip().encode("utf-8")).hexdigest()[:8]


def chosen_id(name: str, given: str = "") -> Tuple[str, str]:
    """``(id, how)``: the id given with ``--id``, else the one derived from the name, else the hash fallback; ``how`` says which when it is not the derived one."""
    if given:
        found = intent_id(given)
        if not found or found != given:
            raise ValueError(f"--id {given!r} must be lower case ASCII words joined by hyphens, for example {found or 'my-intent'}")
        return given, "from --id"
    found = intent_id(name)
    return (found, "") if found else (fallback_id(name), "the name has no ASCII words, so the id is a hash of it (name it yourself with --id)")


def inside(path: Path, folder: Path) -> bool:
    return path == folder or folder in path.parents


def plan(config: Config, name: str, vision: str, owner: str = "", under: Optional[str] = None, apply: bool = False, given_id: str = "",
         if_missing: bool = False, by: str = "owner", unplaced: bool = False, implements: str = "", peer: bool = False) -> Tuple[Path, List[str], str, str]:
    """``(the new folder, the files written or to write, the id, a note)``; raises ``ValueError`` when the name, vision or place is not usable or the folder exists
    (with ``if_missing`` an intent already held is kept: nothing is written and the note says so)."""
    if not (name or "").strip():
        raise ValueError("an intent needs a name")
    iid, how = chosen_id(name, given_id)
    if closed_answers.unknown(vision):      # nobody can say it yet, which is no vision
        vision = ""
    elif not (vision or "").strip():
        raise ValueError("an intent needs a vision statement (--vision TEXT)")
    structure = Path(config.structure).resolve()
    held = [found for found in intents.discover(config) if found.intent_id] if structure.is_dir() else []
    if under and not held:
        raise ValueError("--under is not for the first intent of a project: it becomes the top intent, in the structure folder; leave --under out")
    if unplaced and not held:
        raise ValueError("the holding intent for loose specifications sits under an intent: add the project's first intent before --unplaced")
    first = not held
    if peer and (implements or unplaced or under):
        raise ValueError("--peer is an equal of the other intents, with no parent: it goes without --under, --implements and --unplaced")
    parent_note = ""
    if implements:   # an area of a life: the intent is an implementation of a solution of its parent, so it sits in the parent's folder and is placed at once
        from esoi.structure.intent_registry import registry
        row = next((r for r in registry.load(config).every_solution() if r.get("solution_id") == implements), None)
        owner_intent = next((i for i in held if row is not None and i.intent_id == row.get("intent_id", "")), None)
        if owner_intent is None:
            import difflib

            from esoi.terminal_text import quoted
            every = [r.get("solution_id", "") for r in registry.load(config).every_solution() if r.get("intent_id")]
            near = difflib.get_close_matches(implements, every, n=3, cutoff=0.4) or every[:3]
            first_near = near[0] if near else "SOLUTION_ID"
            corrected = f"esoi intent add {quoted(name)} --vision {quoted(vision)}" + (f" --owner {quoted(owner)}" if owner else "") + f" --implements {first_near} --apply"
            raise ValueError(f"--implements {implements!r} is not a solution of an intent here. Solutions that exist ({len(every)}): {', '.join(every[:12]) or 'none'}{' ...' if len(every) > 12 else ''}. "
                             f"Add the solution first (`esoi specs add INTENT solution \"TEXT\" --apply`) or use one that exists, for example: {corrected}")
        if under and (config.root / under).resolve() != owner_intent.folder.resolve():
            raise ValueError(f"--under {under!r} is not the folder of {owner_intent.intent_id}, which holds the solution {implements}; leave --under out")
        under, parent_note = str(owner_intent.folder.resolve().relative_to(config.root.resolve())), f"implements {implements} of {owner_intent.intent_id}"
    parent = (config.root / under).resolve() if under else structure
    if not first:
        if not parent.is_dir():
            raise ValueError(f"{parent} is not a folder; --under names a folder of the project, by default its structure folder {config.structure_dir}")
        if not (inside(parent, structure) or any(inside(parent, f.resolve()) for f in intents.allowed_beside_folders(config))):
            raise ValueError(f"{parent} is neither inside the structure folder {config.structure_dir} nor a beside_code folder of esoi.toml; --under is relative to the config root")
    folder = parent if first else parent / iid
    if any(found.intent_id == iid for found in held) or (not first and folder.exists()):
        if if_missing:
            return folder, [], iid, f"kept: an intent {iid!r} already exists, nothing was written"
        raise ValueError(f"an intent {iid!r} already exists" if any(f.intent_id == iid for f in held) else f"{folder} already exists; nothing is overwritten")
    if first and (folder / "intent.csv").is_file() and len(read_csv(folder / "intent.csv")):
        raise ValueError(f"{folder} already holds an intent; add another under it with `esoi intent add NAME --vision TEXT --apply` (it becomes a child of the top intent), and nothing is overwritten")
    holds_rows = [file for file, _, _ in FILES if (folder / file).is_file() and len(read_csv(folder / file))]   # specifications written before any intent: kept, and the first intent is written beside them
    top = next((found for found in held if found.is_top), None)
    columns = read_header(top.folder / "intent.csv") if top is not None and (top.folder / "intent.csv").is_file() else \
        ["intent_id", "name", "vision_statement", "opportunities", "owner", "background", "solution_coherence", "solution_diagram", "implements"]
    if first and "human_written_fields" not in columns:   # the first intent records who chose its words (a column the template's own files already carry)
        columns = columns + ["human_written_fields"]
    template = load_template(TEMPLATE_DATA)
    written = [str((folder / "intent.csv").relative_to(config.root))] + [str((folder / file).relative_to(config.root)) for file, _, _ in FILES]
    if apply:
        folder.mkdir(parents=True, exist_ok=first)
        written_by_person = "" if by == "ai" else ";".join(["name", "vision_statement"] + (["owner"] if (owner or "").strip() else []))
        write_csv(folder / "intent.csv", columns, [declarations.blank(columns, intent_id=iid, name=name.strip(), vision_statement=vision.strip(), owner=(owner or "").strip(), implements=intents.NO_PARENT if peer and not first else implements,
                                                                      human_written_fields=written_by_person)])
        for file, key, entity in FILES:
            from esoi.structure.intent_registry import specs_edit
            if file in holds_rows:   # a file that already holds specifications is not touched
                continue
            header = specs_edit.header_for(entity) if entity in specs_edit.TYPES else declarations.table_rows(folder, file, key, template, entity)[0]
            write_csv(folder / file, header, [])
    placed = ("a holding intent for loose specifications: move them out with `esoi specs move ID --to INTENT`; it implements nothing and is tracked, not a failure" if unplaced and not first else parent_note if parent_note else f"the project's first intent, so its top intent" if first else "an equal of the others, with no parent" if peer else f"placed in the folder of {top.intent_id if top else 'the structure folder'}, implements nothing yet")
    who = (("the words count as the AI's until the owner edits them" if by == "ai" else "the words are recorded as the owner's")
           if "human_written_fields" in columns else "this project's intent.csv has no human_written_fields column, so who chose the words is not recorded")
    return folder, written, iid, "; ".join(part for part in (how, placed, who) if part)


def register_implementation(config: Config, solution_id: str, child_id: str) -> None:
    """The solution lists the intent that implements it among its implementations (and selects it when none is selected), as a sub-intent implementation is written."""
    from esoi.structure.intent_registry import rowedit
    from esoi.structure.intent_registry.tables import ids
    located = rowedit.locate(config, solution_id)
    if located is None:
        return
    listed = ids(located.row.get("implementations", ""))
    if child_id in listed:
        return
    changes = {"implementations": ";".join(listed + [child_id])}
    if not (located.row.get("selected") or "").strip():
        changes["selected"] = child_id
    rowedit.write_changes(config, located, changes, "person")


def below_whom(config: Config, iid: str, folder: Path, apply: bool) -> str:
    """Whom an intent placed below another answers to, and how to make it an equal instead."""
    from esoi.structure.intent_registry.place_intent import owners_of
    above = max((i for i in intents.discover(config) if i.intent_id and i.intent_id != iid and i.folder.resolve() in folder.resolve().parents), key=lambda i: len(i.folder.parts), default=None)
    if above is None:
        return "it has no parent"
    owners = ", ".join(owners_of(above))
    equal = f"`esoi place {iid} --solution {intents.NO_PARENT} --apply`" if apply else "add --peer"
    return (f"It is placed below {above.intent_id}: when its own owners can't agree, " + (f"the owner of {above.intent_id} decides ({owners})" if owners else f"an owner of {above.intent_id} would decide")
            + f". If it is an equal of {above.intent_id} and nobody there should decide for it: {equal}")


def run_cli(config: Config, name: str, vision: str, owner: str, under: Optional[str], apply: bool, say=print, given_id: str = "", if_missing: bool = False, by: str = "owner", unplaced: bool = False, implements: str = "", peer: bool = False) -> int:
    try:
        folder, written, iid, note = plan(config, name or "", vision or "", owner or "", under, apply, given_id or "", if_missing, by, unplaced, implements or "", peer)
    except ValueError as exc:
        say(failure(f"{exc}"))
        return 2
    if not written:
        say(failure(f"{note}"))
        return 0
    if apply and closed_answers.unknown(vision):
        left_open.leave(config, iid, "vision")
        vision = ""
    if apply and implements:
        register_implementation(config, implements, iid)
    first = str(folder.resolve()) == str(Path(config.structure).resolve())
    from esoi.structure.library_adoption import written_for_a_person
    if apply and first and written_for_a_person.reads(config):
        from esoi.structure.structure_check.interface import write_docs
        write_docs(config, say=lambda text: None)
        say(f"Wrote what it is for: {vision.strip() or name}")
        say("Next, one question at a time, beginning with what gets in the way:")
        say("  esoi next")
        return 0
    say(f"{'Wrote' if apply else 'Would write (add --apply to write)'} the intent {iid} in {folder} ({note}):")
    for line in written:
        say(f"  {line}")
    if apply and first:   # the project's first intent: its pages are written with it, so a new project starts in step
        from esoi.structure.structure_check.interface import write_docs
        write_docs(config, say=lambda text: None)
        say("  And the pages that show them (README.md, SPECS.md)")
        say("Next: `esoi next` asks what gets in the way")
    elif not implements and not unplaced and not peer:
        say("Its link to a solution it serves is recorded later by the Specify loop")
        say(below_whom(config, iid, folder, apply))
    return 0
