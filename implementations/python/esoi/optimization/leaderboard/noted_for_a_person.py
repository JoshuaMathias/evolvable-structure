"""What people noted by hand, as a person at a terminal reads it: the names they gave, what each way showed, how sure that is and what to do next, with no ids, files or columns but in a command to copy.

Everything is worked out by ``noted_standing``; an AI agent and a pipe get its full lines (``Comparison.lines``). Beside a way that crossed a line stands what can be done (``stopped``): decide, or change
the way so that it can't happen again. Where the words tell that somebody was hurt, changing it is not offered before whoever answers for it has looked."""
from __future__ import annotations

import re
from typing import Any, Dict, List

from esoi.optimization.leaderboard import noted_standing
from esoi.optimization.leaderboard.noted_by_hand import NUMBER, ONLY_THERE, Try, changed_way, says_how_it_went
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.library_adoption.screen import Piece, lines, table

def titles(loaded: Any, solution_id: str) -> Dict[str, str]:
    """``{the name in a command: the words a person gave}`` of each way that isn't retired."""
    return {i["implementation_id"].split(":", 1)[-1]: (i.get("name") or i["implementation_id"].split(":", 1)[-1]).strip() for i in loaded.implementations
            if i.get("solution_id") == solution_id and i.get("implementation_id") and not is_archived(i)}


def with_names(text: str, title: Dict[str, str]) -> str:
    """A text with each way called what the person called it."""
    for way in sorted(title, key=len, reverse=True):
        text = re.sub(rf"(?<![\w-]){re.escape(way)}(?![\w-])", lambda _: title[way], text)
    return text[:1].upper() + text[1:]


def result(found: List[Try], unit: str, direction: str) -> str:
    """One way's results, as short as they can be said."""
    if len(found) == 1:
        one = found[0]
        return {1.0: "it went well", 0.5: "in between", 0.0: "it didn't go well"}[one.result.value] if says_how_it_went(one.said) else one.said.replace("/", " of ")
    return re.sub(r"; \d+ results?: ", ": ", noted_standing.in_words(found, unit, direction))


def rows(found: noted_standing.Comparison, title: Dict[str, str], reasons: bool) -> List[Piece]:
    """What each way showed on each metric, a stopped one with the reason."""
    out: List[Piece] = []
    for one in found.standings:
        better = f" ({'less' if one.direction == 'lower' else 'more'} is better)" if one.direction and one.kind == NUMBER else ""
        out.append(Piece("title", f"So far, by “{one.words}”{better}" if one.words else "So far"))
        shown = []
        for way, name in title.items():
            held = one.held.get(way, [])
            stopped = "; ".join(t.crossed.removesuffix(ONLY_THERE) for t in [*found.crossed.get(way, []), *found.there.get(way, [])])
            shown.append(Piece("row", (result(held, one.unit, one.direction) if held else "nothing noted yet") + (f". Stopped until somebody decides: {stopped}" if stopped else ""), label=name))
            if reasons:
                shown += [Piece("row", noted_standing.told(t)) for t in held[-noted_standing.SHOWN:] if t.reason or t.crossed or t.happened]
        out += table(shown)
        out += [Piece("row", f"{one.ranked_by}.", indent=2)] if one.direction and len(one.held) > 1 else []
        if one.aside:
            out.append(Piece("row", f"{len(one.aside)} older, noted when something else was meant, not counted", indent=2))
    return out


def next_question(found: noted_standing.Comparison, title: Dict[str, str]) -> List[Piece]:
    """How sure it is, in a sentence, and what is asked where something has to be known first."""
    verdict = found.verdict
    if found.using:
        worth = [with_names(line.strip().removeprefix(f"{found.solution_id}: "), title) if n == 0 else line.strip() for n, line in enumerate(found.worth)]
        return [Piece("title", f"{said}.") if n == 0 else Piece("command", said, indent=2) for n, said in enumerate(worth)] + [Piece("row", with_names(line.strip(), title)) for line in found.unchecked] + (
            [Piece("row", with_names(verdict.text, title).rstrip(".") + ".")] if len(found.main.held) > 1 else [])
    if verdict.asks:
        return [Piece("title", with_names(f"{verdict.ahead} is ahead so far. How sure that is depends on something only you know. To be asked:", title)), Piece("command", "esoi next", indent=2)]
    if len(found.main.held) < 2 and not verdict.once and not found.crossed:
        return [Piece("title", "Next: try the other way too, and note how it went." if len(title) == 2 else "Next: try the others too, and note how each went.")]
    return [Piece("title", with_names(verdict.short or verdict.text, title).rstrip(".") + ".")] + [Piece("row", with_names(line.strip(), title)) for line in found.unchecked]


def has_been_changed(way: str, title: Dict[str, str]) -> bool:
    """Whether the same way stands there again under a longer name, so that the changed one was added already."""
    return any(other != way and name.lower().startswith(title.get(way, way).lower()) for other, name in title.items())


def stopped(found: noted_standing.Comparison, title: Dict[str, str]) -> List[Piece]:
    out: List[Piece] = []
    for way in sorted(found.crossed):
        if has_been_changed(way, title):
            continue
        said = changed_way(found.solution_id, title.get(way, way))
        out += [Piece("look", said[0])] + [Piece("command", line, indent=2) for line in said[1:]]
    return out


def after_a_note(found: noted_standing.Comparison, title: Dict[str, str]) -> List[str]:
    """What stands on the screen once a result was noted."""
    more = [Piece("title", "To see them side by side, and decide:"), Piece("command", f"esoi select --promote {found.solution_id}", indent=2)] if len(found.main.held) > 1 and not found.verdict.asks else []
    return ["", *lines([*rows(found, title, False), *stopped(found, title), *next_question(found, title), *more])]


def to_decide(found: noted_standing.Comparison, title: Dict[str, str], command: str, holds: str = "") -> List[str]:
    """Both ways side by side with what was said about each, and the command that decides. ``holds``: a choice that stands already."""
    never = [Piece("row", f"Must not happen: {found.never}")] if found.never else []
    caution = [Piece("row", with_names(noted_standing.CAUTION, title) + ".")] if found.ahead and len(found.main.held) > 1 and not found.verdict.once else []
    command = command.replace("--implementation NAME", '--implementation "THE WAY"').replace("--by NAME", '--by "YOUR NAME"')      # a way is known by its words too
    decide = [Piece("title", holds or "You decide. Put in the way and your reason:"), Piece("command", command, indent=2)]
    return lines([*rows(found, title, True), *never, *stopped(found, title), *next_question(found, title), *caution, *decide])
