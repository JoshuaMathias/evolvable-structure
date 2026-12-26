"""The part of an intent's README about the solutions it applies (``applied_solutions.csv``): each begins with its one-liner, the answer in the owner's words, and the solution's name stands behind it.
Below that is the rest of a longer answer, the values it chose, and what is still a draft or open. The solution's own words stay on its own page, which the name links to."""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry.intents import Intent
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.library_adoption.apply_to_intent import Application
from esoi.understanding.readable_specs import readme_links
from esoi.understanding.readable_specs.readme_view import View, link, one_line


def named(view: View, intent: Intent, one: Application) -> str:
    """The solution's name, linked to its own page where there is one."""
    origin, name = one.applied.origin, one_line(one.name)
    if origin is not None and origin.kind == "intent":
        return readme_links.linked(view, intent.folder, origin.solution_id, name, "solution")
    if origin is not None and origin.kind == "library" and view.config is not None:
        from esoi.structure.library_adoption.interface import Libraries
        from esoi.understanding.readable_specs.readme_adopted import target
        library = Libraries(view.config).get(origin.owner)
        where = "" if library.error else target(library, origin.solution_id, intent.folder)
        return f"[{name}]({where})" if where else name
    return name


def standing(view: View, registry: Registry, intent: Intent, one: Application) -> List[str]:
    """What became of the line: chosen and why, how it went last, not chosen, or ruled out and why."""
    from esoi.optimization.leaderboard import left_open, noted_by_hand, way_in_use
    from esoi.structure.library_adoption.applied import REASON, only_an_option, ruled_out
    if why := ruled_out(one.row):
        return [f"Ruled out: {one_line(why)}"]
    if only_an_option(one.row):
        return ["Not chosen"]
    ident, origin = str(one.row["applied_id"]), one.applied.origin
    tried = noted_by_hand.tries(view.config, ident)      # another project's solution, whose uses are noted at this line
    said = left_open.in_their_words(view.config, intent.intent_id).get(ident, ())
    went = [one_line(last)] if (last := way_in_use.went_last(tried, said)) else []
    because = one.row.get(REASON) or ""
    if origin is not None and origin.kind == "intent" and origin.owner == intent.intent_id and (now := way_in_use.way_in_use(view.config, registry, origin.solution_id)).title:
        because = "" if now.using else because      # why each way is in use stands with the decision above
        went += [one_line(said) for said in now.went()]
    if any(said == ident for _, said, _ in noted_by_hand.said_about(view.config, intent.intent_id, "done")):
        went.append("It is done, and nothing more of it is left to do")
    return ([f"Chosen, because: {one_line(because)}"] if because else []) + went


def block(view: View, registry: Registry, intent: Intent, one: Application) -> List[str]:
    first = one_line(one_liner.applied(one.row, one.applied.read_through, bool(one.question and one.open), values=one.values))
    shown = named(view, intent, one)
    out = [f"- **{first}** ({shown})" if one.answer or one.values else f"- **{shown}**" + (f": {first}" if first else "")]
    if one.answer and one_line(one.answer) != first:
        out.append(f"  - In full: {one_line(one.answer)}")
    out += [f"  - {line}" for line in standing(view, registry, intent, one)]
    held = [f"{c.name}: {one_line(c.shown())}" + (" (a draft)" if c.draft and one.wanted else "") + (f" (stated in {c.where})" if c.where else "") for c in one.choices if c.held]
    if held:
        out.append(f"  - With: {'; '.join(held)}")
    if one.open:
        out.append(f"  - Still open: {', '.join(c.name for c in one.open)}")
    if one.drafted:
        out.append("  - A draft: its owner hasn't said yet whether to keep it")
    return out


def lines(view: View, registry: Registry, intent: Intent) -> List[str]:
    """The section, empty when the intent applies no solution or none can be read."""
    from esoi.optimization.leaderboard import left_open, noted_by_hand
    if view.config is None or not intent.intent_id:
        return []
    ideas = left_open.standing_open(view.config, intent.intent_id)      # what could be done, or was chosen, and that no solution does yet
    if not any(ideas[k] for k in ("do", "how")) and not any(r.get("intent_id") == intent.intent_id for r in registry.applied):
        return []
    from esoi.structure.library_adoption.apply_in_project import Project
    found = [a for a in Project(view.config, registry).applications(intent.intent_id) if a.applied.read_through]
    found.sort(key=lambda a: str(a.row.get("state") or ""))      # what they do first, then the other options, then what was ruled out

    there = {one_line(a.answer) for a in found}
    more = [f"- **{one_line(text)}**\n  - {said}" for key, said in (("how", "Chosen. How to do it is still open"), ("do", "Not chosen")) for text in ideas[key] if one_line(text) not in there]
    day = noted_by_hand.day_to_look(view.config, intent.intent_id)
    later = [f"Which of these to do is left open{f' until {day}' if day else ''}.", ""] if left_open.said_not_now(view.config, intent.intent_id) else []
    file = link(intent.folder, intent.folder / "applied_solutions.csv")
    begins = [f"Solutions, each with this intent's own answer ([the file]({file})).", ""] if found else []
    return ["## What it applies", "", *begins, *later, *more[:len(ideas["how"])], *(line for one in found for line in block(view, registry, intent, one)), *more[len(ideas["how"]):], ""] if found or more else []
