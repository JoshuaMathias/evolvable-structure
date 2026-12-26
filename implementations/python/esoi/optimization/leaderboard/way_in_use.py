"""The one answer to which way a solution is done now, and whether a person still has to decide between it and another one that the results propose.

``esoi next``, the pages, ``esoi leaderboard`` and ``esoi select`` all take it from here, so none of them hands out a way that another one has already found to be the worse one. Results noted by hand never
choose by themselves: when they propose another way than the one in use, that is asked first. Whoever decides knowing it is not asked again, until the results propose something else."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence

from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing, ways_side_by_side
from esoi.optimization.leaderboard.asked_before_a_number import in_a_line
from esoi.terminal_text import word
from esoi.structure.intent_registry.specs import is_archived

KNOWING = "knowing that the results propose "      # what a choice made since says, which answers the question
ASKS = "Which way"
REASON = "YOUR REASON"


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
    beside: Sequence[str] = ()                             # the ways that are done at the same time as ``use`` (``ways_side_by_side``)

    def named(self, way: str) -> str:
        return self.title.get(way, way)

    @property
    def undecided(self) -> str:
        """That a decision is open, for a page; blank when none is."""
        return f"still to be decided, because the results propose {self.named(self.proposed)}" if self.open else ""

    def nothing_left(self) -> Optional[Dict[str, Any]]:
        """What is asked when every way crossed a line and nobody decided to go on with one; None otherwise."""
        if self.left or not self.stopped or self.use:
            return None
        change = "".join(line if n == 0 else f" `{line}`." for n, line in enumerate(noted_by_hand.changed_way(self.solution_id, self.named(self.stopped[0]))))
        question = f"Every way crossed a line ({', '.join(map(self.named, self.stopped))}). Don't go on with any of them before whoever decides has looked at it. {change} What else could you do?"
        command = f'esoi new implementation {self.solution_id} "YOUR ANSWER" --apply'
        return {"kind": "add-alternative", "solution": self.solution_id, "question": question, "command": command, "after": "", "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}

    def act(self) -> Dict[str, Any]:
        """What is asked before anything is done with the way in use."""
        others = [self.use] if self.use else [way for way in self.left if way != self.proposed]
        question = f"The results propose “{self.named(self.proposed)}”" + (f", and “{self.named(self.use)}” is in use" if self.use else ", and none is chosen yet") + f". {self.numbers} Which one from now on?"
        choices = [{"label": self.named(way) if way != self.use else f"Go on with {self.named(way)}", "command": choose_command(self.solution_id, way, self.owner)} for way in (self.proposed, *others)]
        return {"kind": "add-alternative", "solution": self.solution_id, "asks": ASKS, "question": question, "command": choices[0]["command"], "after": "going on with it", "choices": choices,
                "holder": {"type": "person", "name": self.owner}, "text": in_a_line(question, choices[0]["command"], choices)}


def choose_command(solution_id: str, way: str, by: str = "") -> str:
    """The command by which a named person chooses a way."""
    return f'esoi override {solution_id} --implementation {word(way)} --why "{REASON}" --by {word(by or "NAME")} --apply'


def way_in_use(config: Any, loaded: Any, solution_id: str, found: Optional[noted_standing.Comparison] = None) -> WayInUse:
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    from esoi.structure.intent_registry.record_the_latest_interaction.interactions import owners_for
    use, found = noted_standing.selected_name(loaded, solution_id), found or noted_standing.comparison(config, solution_id, loaded)
    ways = {i["implementation_id"].split(":", 1)[-1]: (i.get("name") or i["implementation_id"].split(":", 1)[-1]).strip() for i in loaded.implementations if i.get("solution_id") == solution_id and i.get("implementation_id") and not is_archived(i)}
    use = use if use in ways else ""      # a retired one is no way to use
    crossed = [way for way in ways if found and way in found.crossed]
    left = [way for way in ways if way not in crossed]
    proposed = found.proposed if found and found.proposed != use and found.proposed in left else ""
    both = tuple(ways_side_by_side.beside(loaded, solution_id))
    if not found or not proposed or both:      # where several are done, none has to come first
        return WayInUse(solution_id, use, left, crossed, title=ways, beside=both)
    said = next((r.get("selected_by") or "" for r in loaded.every_solution() if r.get("solution_id") == solution_id), "")
    held = standing_override(config, solution_id, use)
    owners = owners_for(config, solution_id)[1]
    one = found.main
    better = f" ({'less' if one.direction == 'lower' else 'more'} is better)" if one.direction and one.kind == noted_by_hand.NUMBER else ""
    shown = "; ".join(f"{ways[way]}: {noted_standing.in_words(one.held[way], one.unit, one.direction)}" for way in dict.fromkeys((proposed, *([use] if use else left))) if way in ways and one.held.get(way))
    numbers = f"By “{one.words}”{better}: {shown}. {one.ranked_by}." if one.words else f"{shown}."
    return WayInUse(solution_id, use, left, crossed, proposed, not (held and f"{KNOWING}{proposed}" in said), ways, owners[0] if len(owners) == 1 else "", numbers)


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
                "choices": [{"id": "keep", "label": "Keep it, saying why", "command": one.keep}, {"id": "another", "label": "Stop it and go on with the rest" if one.using else "Stop it and use another way", "command": one.stop},
                            {"id": "changed", "label": "If nobody was harmed, add it again without what crossed the line", "command": one.changed}]}
    return next((one.act() for one in open_decisions(config, loaded, solutions)), None)


def known_to(config: Any, loaded: Any, solution_id: str, implementation: str) -> str:
    """What a choice of ``implementation`` made now has to say so that it answers what the results propose; blank when they propose nothing else."""
    found = noted_standing.comparison(config, solution_id, loaded)
    return f"{KNOWING}{found.proposed}" if found and found.proposed and found.proposed != implementation else ""


