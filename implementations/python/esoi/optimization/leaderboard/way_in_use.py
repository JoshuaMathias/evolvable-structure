"""The one answer to how a solution stands (``WayInUse``): its ways and what each is (in use, stopped and why, or neither), the results of each way and only of it, the day to look, what must not happen, and the
person's words for what they do. And whether a person still has to decide between the way in use and another one that the results propose.

``esoi next``, the pages, ``esoi leaderboard`` and ``esoi select`` and what was decided all take it from here and work out nothing of it themselves, so none of them hands out a way that another one has already found to be the worse one. Results noted by hand never
choose by themselves: when they propose another way than the one in use, that is asked first. Whoever decides knowing it is not asked again, until the results propose something else."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass, field, replace
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing, ways_side_by_side
from esoi.optimization.leaderboard.asked_before_a_number import in_a_line
from esoi.terminal_text import word
from esoi.structure.intent_registry.specs import is_archived

KNOWING = "knowing that the results propose "      # what a choice made since says, which answers the question
ASKS = "Which way"
REASON = "YOUR REASON"
MARK = re.compile(r"^(?:\d{4}-\d{2}-\d{2}:\s*)?(?:retired;\s*|merged into (?P<into>\S+);\s*)?")   # what `esoi retire` writes before the reason


def reason_of(mark: str) -> str:
    """The reason in an ``archived`` cell, without the day and the word before it."""
    return MARK.sub("", " ".join((mark or "").split()), count=1)


@dataclass(frozen=True)
class WayInUse:
    """How a solution stands: the way in use, the ways that can be used, and the one the results propose instead."""
    solution_id: str
    use: str = ""                                          # the way that is chosen; blank for none
    left: Sequence[str] = ()                               # the ways that are neither retired nor stopped by a crossed line
    stopped: Sequence[str] = ()                            # those that crossed a line
    proposed: str = ""                                     # the way the results propose, where it is another one than the one in use
    open: bool = False                                     # whether nobody has decided that knowing what the results propose
    title: Dict[str, str] = field(default_factory=dict)
    owner: str = ""                                        # the one person who decides, where only one is named
    numbers: str = ""
    beside: Mapping[str, str] = field(default_factory=dict)      # ``{way: why}`` of those done at the same time as ``use`` (``ways_side_by_side``)
    ended: Mapping[str, str] = field(default_factory=dict)       # ``{way: why}`` of those that somebody ruled out or retired
    tries: Mapping[str, Sequence[noted_by_hand.Try]] = field(default_factory=dict)      # the results of each way that has one, the way tried last at the end
    said: Mapping[str, Sequence[left_open.Waiting]] = field(default_factory=dict)      # what was said of a way that is no result, the latest at the end
    day: Optional[datetime.date] = None                    # the day to look at it again
    never: str = ""                                        # what must not happen
    words: str = ""                                        # what they do, as they said it; blank where they only named the solution
    finished: Sequence[str] = ()                           # the ways that are done, and of which nothing more is left to do
    better: str = ""                                       # ``higher`` or ``lower``, once somebody said which way of the metric is better; blank until then, and nothing is ranked

    @property
    def using(self) -> List[str]:
        """Every way in use, the first one first."""
        return [way for way in (self.use, *self.beside) if way]

    @property
    def names(self) -> Dict[str, str]:
        """``{way: what a person calls it}`` of the ways in use."""
        return {way: self.named(way).rstrip(".") for way in self.using}

    @property
    def there(self) -> Dict[str, str]:
        """``{way: what a person calls it}`` of every way that nobody stopped."""
        return {way: name for way, name in self.title.items() if way not in self.ended}

    @property
    def all_finished(self) -> bool:
        """Whether something was done for good, and no way is left to do."""
        return bool(self.finished) and all(way in self.finished for way in self.there)

    @property
    def waits(self) -> bool:
        """Whether the day to look is still to come."""
        return bool(self.day) and self.day > datetime.date.today()

    def went(self) -> List[str]:
        """How it went last, one sentence for each way that is done, or was tried where none is chosen; which way it was is said where there is more than one."""
        ways, several = self.using or list(dict.fromkeys([*self.tries, *self.said])), len(self.using) > 1 or not self.use
        last = {way: went_last(self.tries.get(way, ()), self.said.get(way, ()), not self.better) for way in ways}
        out = [". ".join(filter(None, (self.named(way).rstrip("."), said))) if several else said for way, said in last.items() if several or said]
        return out + [f"{self.named(way).rstrip('.')} is done, and nothing more of it is left to do" for way in self.finished]

    def named(self, way: str) -> str:
        return self.title.get(way, way)

    @property
    def undecided(self) -> str:
        """That a decision is open, for a page; blank when none is."""
        return f"still to be decided, because the results propose {self.named(self.proposed)}" if self.open else ""

    def nothing_left(self) -> Optional[Dict[str, Any]]:
        """What is asked when no way is left: each was stopped, or crossed a line and nobody decided to go on with it; None otherwise."""
        if self.left or not (self.stopped or self.ended) or self.use:
            return None
        from esoi.understanding.readable_specs.already_decided import because
        change = "".join(line if n == 0 else f" `{line}`." for n, line in enumerate(noted_by_hand.changed_way(self.solution_id, self.named(self.stopped[0])))) if self.stopped else ""
        question = f"Every way crossed a line ({', '.join(map(self.named, self.stopped))}). Don't go on with any of them before whoever decides has looked at it. {change} What else could you do?" if self.stopped else f"No way to do it is left. Stopped: {'; '.join(because(self.named(way), why) for way, why in self.ended.items())}. What else could you do?"
        command = f'esoi new implementation {self.solution_id} "YOUR ANSWER" --apply'
        return {"kind": "add-alternative", "solution": self.solution_id, "question": question, "command": command, "after": "", "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}

    def act(self) -> Dict[str, Any]:
        """What is asked before anything is done with the way in use."""
        others = [self.use] if self.use else [way for way in self.left if way != self.proposed]
        question = f"The results propose “{self.named(self.proposed)}”" + (f", and “{self.named(self.use)}” is in use" if self.use else ", and none is chosen yet") + f". {self.numbers} Which one from now on?"
        choices = [{"label": self.named(way) if way != self.use else f"Go on with {self.named(way)}", "command": choose_command(self.solution_id, way, self.owner)} for way in (self.proposed, *others)]
        return {"kind": "add-alternative", "solution": self.solution_id, "asks": ASKS, "question": question, "command": choices[0]["command"], "after": "going on with it", "choices": choices,
                "holder": {"type": "person", "name": self.owner}, "text": in_a_line(question, choices[0]["command"], choices)}


LAST = "How it went last: "
NOT_COUNTED = ", not counted yet, because nobody has said whether more or less of it is better"


def went_last(tries: Sequence[noted_by_hand.Try], said: Sequence[left_open.Waiting], undirected: bool = False) -> str:
    """The latest thing said about how it went, a result or words, good or bad; both where they are of one day. Blank for nothing.

    A number that waited for which way is better is written after a crossed line of its day, so what crossed a line on the last day is said too. Until somebody says it (``undirected``), a number is marked as not counted."""
    day = max([one.date for one in tries] + [one.day for one in said[-1:]], default="")
    of_the_day = [one for one in tries if one.date == day]
    last = [f"“{left_open.apart_from_beside(one.words)[0]}” on {one.day}{NOT_COUNTED if undirected and left_open.is_a_number(left_open.number_and_more(left_open.apart_from_beside(one.words)[0])[0]) else ''}" for one in said[-1:] if one.day == day] + [noted_by_hand.last_in_words(one) for one in of_the_day if one.crossed or one is of_the_day[-1]]
    return f"{LAST}{'. And: '.join(last)}" if last else ""


def choose_command(solution_id: str, way: str, by: str = "") -> str:
    """The command by which a named person chooses a way."""
    return f'esoi override {solution_id} --implementation {word(way)} --why "{REASON}" --by {word(by or "NAME")} --apply'


def way_in_use(config: Any, loaded: Any, solution_id: str, found: Optional[noted_standing.Comparison] = None) -> WayInUse:
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    from esoi.structure.intent_registry.record_the_latest_interaction.interactions import owners_for
    using, titles = ways_side_by_side.in_use(loaded, solution_id), ways_side_by_side.titles(loaded, solution_id)
    marks = {i["implementation_id"].split(":", 1)[-1]: str(i.get("archived") or "") for i in loaded.implementations if i.get("solution_id") == solution_id and i.get("implementation_id") and is_archived(i)}
    ways, found = {way: name for way, name in titles.items() if way not in marks}, found or noted_standing.comparison(config, solution_id, loaded)
    use = using[0] if using and using[0] in ways else ""      # a retired one is no way to use
    crossed = [way for way in ways if found and way in found.crossed]
    left = [way for way in ways if way not in crossed]
    proposed = found.proposed if found and found.proposed != use and found.proposed in left else ""
    tries: Dict[str, List[noted_by_hand.Try]] = {}
    for one in noted_standing.settled(noted_by_hand.words_of((noted_standing.metrics_of(loaded, solution_id) or [{}])[0]), noted_by_hand.tries(config, solution_id), bool(found and found.main.floor is not None)):
        tries[one.impl] = [*tries.pop(one.impl, []), one]      # the way that was tried last comes last
    held = {way: str(line.get("reason") or "") for way, line in ways_side_by_side.beside(loaded, solution_id).items()}
    stands = WayInUse(solution_id, use, left, crossed, title=titles, beside=held, ended={way: reason_of(mark) for way, mark in marks.items()}, tries=tries, said=left_open.in_their_words(config, solution_id), day=noted_by_hand.day_to_look(config, solution_id),
                      never=noted_by_hand.answers(config, solution_id).get("never", ""), words=next((said for line in ways_side_by_side.said_lines(loaded, solution_id) if (said := str(line.get("application_answer") or "").strip())), ""),
                      finished=[way for _, way, _ in noted_by_hand.said_about(config, solution_id, "done") if way in ways], better=found.main.direction if found else "")
    if not found or not proposed or held:      # where several are done, none has to come first
        return stands
    said = next((r.get("selected_by") or "" for r in loaded.every_solution() if r.get("solution_id") == solution_id), "")
    owners, one = owners_for(config, solution_id)[1], found.main
    better = f" ({'less' if one.direction == 'lower' else 'more'} is better)" if one.direction and one.kind == noted_by_hand.NUMBER else ""
    shown = "; ".join(f"{ways[way]}: {noted_standing.in_words(one.held[way], one.unit, one.direction)}" for way in dict.fromkeys((proposed, *([use] if use else left))) if way in ways and one.held.get(way))
    numbers = f"By “{one.words}”{better}: {shown}. {one.ranked_by}." if one.words else f"{shown}."
    return replace(stands, proposed=proposed, open=not (standing_override(config, solution_id, use) and f"{KNOWING}{proposed}" in said), owner=owners[0] if len(owners) == 1 else "", numbers=numbers)


def open_decisions(config: Any, loaded: Any, solutions: Optional[Sequence[str]] = None) -> List[WayInUse]:
    """Every solution (or those of ``solutions``) for which a person still has to decide, except where somebody left the question for today."""
    if not noted_by_hand.any_noted(config):
        return []
    found = [way_in_use(config, loaded, sid) for sid in dict.fromkeys(r.get("solution_id", "") for r in loaded.every_solution()) if solutions is None or sid in solutions]
    return [one for one in found if one.open and not left_open.put_off(config, one.solution_id, ASKS)]


def solutions_of(loaded: Any, kind: str, subject: Any) -> List[str]:
    """The solutions that somebody means who asks about one solution or one intent: its own, and those it uses."""
    if kind == "solution":
        return [subject.get("solution_id", "")]
    if kind != "intent":
        return []
    return [r.get("solution_id", "") for r in loaded.every_solution() if r.get("intent_id") == subject.intent_id] + [str(r.get("origin") or "").rpartition("/")[2] for r in loaded.applied if r.get("intent_id") == subject.intent_id]


def first_act(config: Any, loaded: Any, solutions: Optional[Sequence[str]] = None) -> Optional[Dict[str, Any]]:
    """What comes before every other act: a way in use that hurt somebody, anywhere in the project, then a way that the results speak against."""
    if harms := noted_standing.harms_in_use(config, loaded):
        one = harms[0]
        return {"kind": "harm-in-use", "solution": one.solution_id, "question": one.text, "command": one.keep, "holder": {"type": "person", "name": one.owners}, "text": "\n".join(h.text for h in harms),
                "choices": [{"id": "keep", "label": "Keep it, saying why", "command": one.keep}, {"id": "another", "label": "Stop it and go on with the rest" if one.using else "Stop it", "command": one.stop},
                            {"id": "changed", "label": "If nobody was harmed, add it again without what crossed the line", "command": one.changed}]}
    return next((one.act() for one in open_decisions(config, loaded, solutions)), None)


def known_to(config: Any, loaded: Any, solution_id: str, implementation: str) -> str:
    """What a choice of ``implementation`` made now has to say so that it answers what the results propose; blank when they propose nothing else."""
    found = noted_standing.comparison(config, solution_id, loaded)
    return f"{KNOWING}{found.proposed}" if found and found.proposed and found.proposed != implementation else ""


