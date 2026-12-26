"""AN ANSWER THAT AN AI APPLIED HAS NO ROLLBACK HERE: only a person's change over earlier text is recorded, so for anything else the command prints git instructions and nothing more.

``esoi rollback ID [--field F] [--why TEXT] [--apply]``: put a specification's field back to the text it had before the latest change a person made, from the repository's own record of
corrections (``corrections.csv``: for each field a person changed over earlier text, the text before and after). A dry run unless ``--apply``; ``--apply`` needs ``--why`` and records
it as knowledge on the intent that holds the specification; the write is the one ``esoi specs set`` makes, so the rollback is itself a recorded correction and can be rolled back. Where no
correction is recorded (a change by an AI, a selection written by a promotion, a link) the only history is git: the command prints the git commands to read the earlier text and never runs
them, and never writes through git. Standard library only."""
from __future__ import annotations

from typing import List, Optional, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import corrections, rowedit
from esoi.structure.intent_registry.config import Config


def git_help(config: Config, found, field: str) -> List[str]:
    path = (found.folder / found.name).resolve().relative_to(config.root.resolve())
    return [f"No change to {found.ident}{('.' + field) if field else ''} is recorded by `esoi` (only a person's change over earlier text is); the only history is git. To read it (nothing is run here):",
            f"  git -C {config.root} log -p --follow -- {path}", f"  git -C {config.root} show REVISION:{path}",
            f"then put the earlier text back with `esoi specs set {found.ident} FIELD \"TEXT\" --by person`.",
            "The handler is a person with git access (the owner, or whoever keeps the repository): an AI reads the history with the commands above but does not rewrite it. "
            f"The act that names this is `esoi next {found.ident}` (review-after-change: choices see-why, correct-a-field, roll-back, close-review)."]


def history(config: Config, ident: str, field: str) -> List[str]:
    """The texts a field held, oldest first: the text before the first change a person made, then the text after each change (rollbacks are not changes of the history, so a second rollback
    steps one further back and does not toggle)."""
    rows = [r for r in corrections.read(config) if r["spec_id"] == ident and r["field"] == field and r.get("source") != "rollback"]
    return ([rows[0]["before"]] if rows else []) + [r["after"] for r in rows]


def plan(config: Config, ident: str, field: str = "", why: str = "", apply: bool = False, by: str = "person", force: bool = False) -> Tuple[List[str], Optional[str]]:
    found = rowedit.locate(config, ident)
    if found is None:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    if by.strip().lower() in ("", "ai"):
        return [], "a rollback is a person's: --by NAME. An AI does not roll back because a person answers until an AI rollback exists (what an AI wrote has only git history: a dry run prints the git commands)"
    allrows = [r for r in corrections.read(config) if r["spec_id"] == ident and r.get("source") != "rollback"]
    events = [r for r in allrows if r["field"].startswith("(")]
    if events and not field and (not allrows or allrows[-1] is events[-1] or not [r for r in allrows if not r["field"].startswith("(")]):   # the latest thing esoi wrote to it was an add, a move or a retirement
        last = events[-1]
        from esoi.structure.intent_registry.specs_edit import move as move_spec
        from esoi.structure.intent_registry.lifecycle.lifecycle import retire as retire_spec, take_up
        if last["field"] == "(added)":
            lines = [f"{'Archiving' if apply else 'Would undo the add of'} {ident} (added to {last['after']} by `esoi specs add`): an add is undone by retiring the row, so its history stays"]
            if apply:
                if not why.strip():
                    return [], "a rollback records why: pass --why TEXT"
                more, error = retire_spec(config, ident, why, "", "person", True)
                return lines + more, error
            return lines + ["  Add --apply and --why TEXT to retire it"], None
        if last["field"] == "(moved)":
            lines = [f"{'Moved back' if apply else 'Would move back'} {ident}: {last['after']} -> {last['before']}"]
            more, error = move_spec(config, ident, last["before"], apply)
            return lines + more, error
        if last["field"] == "(retired)":
            if last["after"]:
                return [f"{ident} was merged into {last['after']}, and what linked to it links there now, so one step doesn't take it back"] + git_help(config, found, ""), None
            if apply and not why.strip():
                return [], "a rollback records why: pass --why TEXT"
            if apply:
                take_up(config, ident, why, by)
            return [f"{'Taken up again' if apply else 'Would take up again (add --apply and --why TEXT to write)'}: {ident}. The reason it was retired for stays with it"], None
    changed = [r for r in allrows if (not field or r["field"] == field) and not r["field"].startswith("(")]
    if not changed:
        return git_help(config, found, field), None
    fld = changed[-1]["field"]
    states, now = history(config, ident, fld), (found.row.get(fld) or "")
    at = max((i for i, text in enumerate(states) if text == now), default=-1)
    if at == -1 and not force:
        return [], (f"{ident}.{fld} has changed since the last recorded change (it no longer holds the recorded text), so rolling back would lose that change; "
                    f"`esoi rollback {ident} --field {fld} --force --why TEXT` rolls it back to the earliest-but-one recorded text anyway")
    if at == 0:
        return [f"{ident}.{fld} already holds the earliest recorded text; nothing further back"], None
    target = states[(at if at > 0 else len(states)) - 1]
    lines = [f"{'Rolled back' if apply else 'Would roll back (add --apply and --why TEXT to write)'} {ident}.{fld} one step back (recorded for it: {amount(len(states) - 1, 'change')}):",
             f"  Now:     {now[:200]}", f"  Back to: {target[:200]}"]
    if not apply:
        return lines, None
    if not why.strip():
        return [], "a rollback records why: pass --why TEXT"

    try:
        rowedit.write_changes(config, found, {fld: target}, "person", source="rollback")
    except ValueError as error:
        return [], f"{error}"
    from esoi.structure.intent_registry import intents
    from esoi.understanding.solution_consideration import knowledge
    held = next((i for i in intents.discover(config) if i.folder == found.folder and i.intent_id), None)
    if held is not None:
        knowledge.add(config, {"claim": f"rolled back {ident}.{fld} one step ({by}): {why.strip()} @ {corrections.datetime.datetime.now().isoformat(timespec='seconds')}",
                               "kind": "lesson", "source": f"{by}:{corrections.datetime.date.today().isoformat()}", "solution_ids": [held.intent_id]})
        lines.append(f"  Recorded why on {held.intent_id}, as done by {by}")
    return lines, None


def run_cli(config: Config, ident: str, field: str, why: str, apply: bool, say=print, by: str = "person", force: bool = False) -> int:
    lines, error = plan(config, ident, field, why, apply, by, force)
    if error:
        say(failure(f"{error}"))
        return 2
    for line in lines:
        say(line)
    return 0
