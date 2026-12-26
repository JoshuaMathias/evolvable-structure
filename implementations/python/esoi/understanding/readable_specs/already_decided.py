"""What is decided already: which way or answer, why, and what was ruled out with its reason, read from the specifications as they are now.

``esoi find``, the top of every generated ``esoi/README.md`` and the page of the specifications all say it from here, so a new session or a new colleague meets the decision wherever they
look first. It is read from fields that exist: a person's choice (``esoi override``, or an answer they are sure of), a retired implementation with its reason (``archived``), and what a person
said must not happen. A way that crossed a line is no decision yet: it is stopped, and stands apart, until somebody decides. A way that results
chose is no decision to respect: better results replace it, so it is named only beside something that was ruled out. What a person decided before stays in one line, with its reason and day."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple


NEVER = "Must not happen: "
BEFORE = "Before that: "
RETIRED = re.compile(r"retired implementation ([^:\s]+):(\S+): (.*?)(?: @ \S+)?$", re.S)      # what `esoi retire` keeps
STOPPED = "Stopped until somebody decides: "
SURE = "decided"          # the certainty of an answer that is settled
UNSAID = "no reason was written"


@dataclass
class Decision:
    """What holds for one solution, or for one use of it."""
    ident: str
    name: str
    intent_id: str = ""
    what: str = ""             # the way or the answer a person chose
    why: str = ""
    by: str = ""               # who chose it, with a name, and when
    on: str = ""
    also: List[Tuple[str, str]] = field(default_factory=list)        # (a way that is done beside it, why)
    in_use: str = ""           # the way in use, where no person's choice holds
    how: str = ""              # how it came to be in use, as far as that is known
    undecided: str = ""        # that the results propose another way, which nobody has decided about (``way_in_use``)
    ruled_out: List[Tuple[str, str]] = field(default_factory=list)   # (what, why)
    stopped: List[Tuple[str, str]] = field(default_factory=list)     # (a way that crossed a line, what happened): nobody has decided about it yet
    never: List[str] = field(default_factory=list)
    before: str = ""           # what a person decided before that, with its reason and day, and why the way that is taken up again was ruled out

    def __bool__(self) -> bool:
        return bool(self.is_settled or self.stopped or self.undecided or self.before)

    @property
    def is_settled(self) -> bool:
        return bool(self.what or self.also or self.ruled_out or self.never)

    @property
    def chosen(self) -> str:
        """What a person decided, and why."""
        if not self.what:
            return ""
        return f"Decided: {because(self.what, self.why)}{when(self.on, self.by)}" + (f"; {self.undecided}" if self.undecided else "")

    def lines(self) -> List[str]:
        """What is decided and what is in use, then each thing ruled out or stopped, then what must not happen."""
        settled = self.settled_lines()
        at = len(settled) - len(self.never)
        return settled[:at] + self.stopped_lines() + settled[at:]

    def stopped_lines(self) -> List[str]:
        return [f"{STOPPED}{because(what, why)}" for what, why in self.stopped]

    def settled_lines(self) -> List[str]:
        return ([self.chosen] if self.what else []) + ([f"In use: {self.in_use}{self.how}{f', {self.undecided}' if self.undecided else ''}"] if self.in_use else []) + ([BEFORE + self.before] if self.before else []) + [f"Also in use: {because(what, why)}" for what, why in self.also] + [f"Ruled out: {because(what, why or UNSAID)}" for what, why in self.ruled_out] + [NEVER + said for said in self.never]


def when(on: str, by: str) -> str:
    """The day of a decision and who made it, behind it in brackets; a person who gave no name isn't named."""
    who = " ".join(t for t in (on, f"by {by}" if by and by.lower() != "person" else "") if t)
    return f" ({who})" if who else ""


def because(what: str, why: str) -> str:
    what, why = " ".join(what.split()).rstrip("."), " ".join(why.split()).rstrip(".")
    return what + ("" if not why else f" ({why})" if why == UNSAID else f", {why}" if why.lower().startswith("because") else f", because: {why}")


def of_solution(config: Any, loaded: Any, row: Mapping[str, str], made: Sequence[Mapping[str, str]], retired: Mapping[str, Tuple[str, str]], rules: Mapping[str, List[str]]) -> Decision:
    """``made`` are the choices recorded for it (``choices_made``), and ``retired`` why and when each of its ways was retired, also one that was taken up again."""
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing, way_in_use
    from esoi.optimization.leaderboard.arm_selection import chosen_name
    from esoi.optimization.leaderboard.selected_implementation import same
    sid = row.get("solution_id", "")
    ways = {i["implementation_id"].split(":", 1)[-1]: i for i in loaded.implementations if i.get("solution_id") == sid and i.get("implementation_id")}
    now = way_in_use.way_in_use(config, loaded, sid)
    title = now.title
    out = Decision(sid, (row.get("name") or sid).strip(), row.get("intent_id", ""), never=list(rules.get(sid, ())))
    selected, choice = chosen_name(dict(row), loaded), made[-1] if made and not made[-1]["lifted"] else None
    named = next((title[w] for w in title if same(w, selected)), selected) if selected else ""
    if choice and selected and same(choice["id"], selected):
        out.what, out.why, out.by, out.on = named, choice["why"], choice["by"], choice["on"]
    else:
        out.in_use, by = named, row.get("selected_by") or ""
        out.how = ", still from a choice that was taken back" if noted_standing.TAKEN_BACK in by else ", chosen by its results" if re.match(r"(?:promoted|selected) .*esoi select --promote", by) else ""
    earlier = [one for one in made[:-1] if not (same(one["id"], selected) and one["why"] == out.why)] if out.what else made
    before = [because(next((title[w] for w in title if same(w, one["id"])), one["id"]), one["why"]) + when(one["on"], one["by"]) for one in earlier[-1:]]
    before += [f"{now.named(way)} was ruled out, {because('', why).lstrip(', ')}{when(on, '')}" for way, (why, on) in retired.items() if way in title and way not in now.ended]
    out.before = "; ".join(before)
    out.also = [(now.named(way), why) for way, why in now.beside.items()]
    out.ruled_out = [(now.named(way), why) for way, why in now.ended.items() if not way_in_use.MARK.match(ways[way]["archived"]).group("into")]
    if noted_by_hand.joined(config, sid):
        out.undecided = now.undecided
        out.stopped = [(now.named(way), "; ".join(noted_standing.harm_in_words(t) for t in now.tries[way] if t.crossed and not t.only_there)) for way in now.stopped if not (out.what and same(way, selected))]
    return out


def add_answer(out: Decision, row: Mapping[str, Any]) -> None:
    """The answer a person is sure of or chose among several, where no way was chosen: it is what was decided. One that turned out wrong is ruled out."""
    from esoi.structure.library_adoption.applied import CHOSEN, STATE, only_an_option, ruled_out
    answer = " ".join(str(row.get("application_answer") or "").split()) or (out.name if row.get(STATE) else "")
    if answer and (why := ruled_out(row)):
        out.ruled_out.append((answer, why))
        return
    sure = str(row.get("certainty") or "").strip().lower() == SURE or row.get(STATE) == CHOSEN
    if out.what or not answer or only_an_option(row) or str(row.get("by") or "") == "ai draft" or not sure:
        return
    out.what, out.why = answer, " ".join(str(row.get("answer_reason") or row.get("reason") or "").split())


def used_as(registry: Any, solution_id: str) -> str:
    """The answers of the lines that apply a solution and are what somebody does, or, where all of them are only options, that it wasn't chosen or was ruled out. Blank where no line applies it."""
    from esoi.optimization.leaderboard import ways_side_by_side
    from esoi.structure.library_adoption.applied import only_an_option, parse_origin, ruled_out
    lines = [r for r in ways_side_by_side.without_ways(registry, registry.applied) if (o := parse_origin(str(r.get("origin") or ""))) is not None and o.solution_id == solution_id and o.kind == "intent"]
    mine = [r for r in lines if not only_an_option(r)]
    if lines and not mine:
        return "None. " + "; ".join(dict.fromkeys(f"Ruled out: {why}" if (why := ruled_out(r)) else "Not chosen" for r in lines))
    name = next((s.get("name") or solution_id for s in registry.every_solution() if s.get("solution_id") == solution_id), solution_id)
    return "; ".join(" ".join(str(r.get("application_answer") or name).split()).rstrip(".") for r in mine)


def decisions(config: Any, loaded: Any) -> Dict[str, Decision]:
    """``{solution id, or the id of a use whose solution is elsewhere: Decision}``, in the order of the specifications; only where something is decided or ruled out."""
    from esoi.optimization.leaderboard import ways_side_by_side
    from esoi.optimization.leaderboard.selected_implementation import choices_made
    from esoi.structure.library_adoption.applied import parse_origin
    from esoi.understanding.solution_consideration import knowledge
    items = knowledge.all_items(config, loaded)
    made = choices_made(items)
    rules: Dict[str, List[str]] = {}
    retired: Dict[str, Dict[str, Tuple[str, str]]] = {}
    for item in items:
        if gone_once := RETIRED.match(item["claim"]):
            retired.setdefault(gone_once[1], {})[gone_once[2]] = (gone_once[3], item["recorded"])
        if item["status"] == "active" and item["claim"].startswith(NEVER):
            for sid in item["solution_ids"]:
                rules.setdefault(sid, []).append(item["claim"][len(NEVER):])
    gone = knowledge.archived_ids(config, items)
    out = {row["solution_id"]: of_solution(config, loaded, row, made.get(row["solution_id"], []), retired.get(row["solution_id"], {}), rules) for row in loaded.every_solution() if row.get("solution_id") and row["solution_id"] not in gone}
    for row in ways_side_by_side.without_ways(loaded, loaded.applied):
        if (row.get("kind") or "solution") != "solution":
            continue
        origin = parse_origin(row.get("origin", ""))
        sid = origin.solution_id if origin is not None and origin.kind == "intent" else ""
        if sid in out and out[sid].intent_id == row.get("intent_id"):
            add_answer(out[sid], row)
        elif origin is not None and row.get("applied_id"):
            one = out.setdefault(row["applied_id"], Decision(row["applied_id"], origin.solution_id.replace("-", " ").capitalize(), row.get("intent_id", "")))
            add_answer(one, row)
    return {ident: one for ident, one in out.items() if one}


def names(words: str, text: str, wholly: bool = False) -> bool:
    """Whether ``text`` is about the job said in ``words``: all of a short name is in them, or a longer sentence holds at least half of them, all of them where ``wholly``."""
    from esoi.understanding.find_applicable_solution.lexical_finder import stems
    wanted, said = ({w for w in stems(one) if not w.startswith("syn:")} for one in (words, text))
    return bool(said and wanted) and (said <= wanted or (wanted <= said if wholly else 2 * len(said & wanted) >= len(wanted) and len(wanted) > 1))


@dataclass
class Settled:
    """What the specifications say already about the candidates for a job."""
    by_candidate: Dict[str, List[str]]     # {candidate: the lines of its decision}, each decision once
    ruled_out: List[str]                   # what the job names was ruled out, or must not happen
    noted: List[str]                       # what somebody noted about what the job names
    decided: bool                          # whether the best candidate is decided


def settled_for(words: str, found: List[str], every: Mapping[str, Decision], config: Any, loaded: Any) -> Settled:
    """What is settled about a job said in ``words``, for the candidates ``found`` for it, best first. A use of a solution stands for its solution."""
    from esoi.structure.library_adoption.applied import parse_origin
    from esoi.understanding.solution_consideration import knowledge
    uses = {r.get("applied_id", ""): o.solution_id for r in loaded.applied if (o := parse_origin(r.get("origin", ""))) is not None and o.kind == "intent"}
    of = {ident: uses.get(ident, ident.partition(":")[0] if ident.partition(":")[0] in every else ident) if ident not in every else ident for ident in found}      # a way stands for its solution too
    first = {sid: ident for ident, sid in reversed(list(of.items())) if sid in every}
    ruled_out = [f"Ruled out: {because(what, why or UNSAID)}" for sid in first for what, why in every[sid].ruled_out if names(words, what)]
    ruled_out += [line for sid in first for (what, _), line in zip(every[sid].stopped, every[sid].stopped_lines()) if names(words, what)]
    ruled_out += [NEVER + said for sid in first for said in every[sid].never if names(words, said, wholly=True)]
    noted = [NEVER + said for sid in first for said in every[sid].never if NEVER + said not in ruled_out and names(words, said)]
    noted += [i["claim"] for i in knowledge.all_items(config, loaded) if i["status"] == "active" and i["kind"] not in knowledge.EVENT_KINDS and not i["claim"].startswith(NEVER)
             and set(i["solution_ids"]) & set(of.values()) and i["source_kind"] == "person" and names(words, i["claim"])]
    return Settled({ident: every[sid].lines() for sid, ident in first.items()}, list(dict.fromkeys(ruled_out)), list(dict.fromkeys(noted)), bool(found and of[found[0]] in every and every[of[found[0]]].what))


def section(found: Iterable[Decision], limit: int, link: Any, more: str = "") -> List[str]:
    """``## Already decided``: one entry for each decision, its name linked by ``link(decision)``, and before it what is stopped and waits for a decision; empty when there is neither."""
    found = list(found)
    waits = [f"- **{link(one)}:** {flat(because(what, why))}" + (f". It is in use{one.how}" if what == one.in_use else "") for one in found for what, why in one.stopped]
    out = ["## Stopped until somebody decides", "", "With these ways something happened that must not. Don't go on with them before whoever answers for it has decided: `esoi next` shows the choices.", "", *waits, ""] if waits else []
    every = sorted((one for one in found if one.is_settled), key=lambda one: not one.what)     # what a person chose stands first
    if not every:
        return out
    out += ["## Already decided", "", "These hold until whoever decided changes them (`esoi override`). Don't start on what was ruled out: ask them first.", ""]
    for one in every[:limit]:
        said = one.settled_lines()
        first = flat(said[0].removeprefix("Decided: "))
        rest = first.removeprefix(flat(one.name)) if one.what == one.name else ""      # what was chosen is the solution itself, so its name stands there once
        out.append(f"- **{link(one)}:** {'Chosen' + rest if one.what == one.name else first}")
        out += [f"  - {flat(line)}" for line in said[1:]]
    if len(every) > limit:
        out.append(f"- And {len(every) - limit} more, each at its solution" + (f" in {more}" if more else ""))
    return out + [""]


def flat(text: str) -> str:
    return " ".join(text.split()).replace("|", "/")


def page_section(view: Any, registry: Any, intent: Any, limit: int = 10) -> List[str]:
    """The section on the page of an intent; the top intent's page also lists what is decided in the intents below it, its own first."""
    from esoi.understanding.readable_specs import readme_links
    if view.config is None:
        return []
    every = list(of_view(view, registry).values())
    mine = [one for one in every if one.intent_id == intent.intent_id]
    below = [one for one in every if one.intent_id != intent.intent_id] if intent.is_top else []
    folder: Path = intent.folder
    return section(mine + below, limit, lambda one: readme_links.linked(view, folder, one.ident, flat(one.name), "solution"), "[SPECS.md](SPECS.md)")


def of_view(view: Any, registry: Any) -> Dict[str, Decision]:
    """The decisions of the repository a page shows, read once for all its pages."""
    if view.config is None:
        return {}
    if view.decided is None:
        view.decided = decisions(view.config, registry)
    return view.decided
