"""The days somebody set to look at something again, once they have come, whichever way they were entered: an experiment's ``reevaluate_time``, a milestone's target, the day given
with ``--look`` for a solution or its decision, and the date something known has to be confirmed by. A day in the words of a reason is only words. `esoi next` and `esoi check` both say
them from here, first, with how to answer. A day speaks from that day on until it is answered: another day is set, the milestone is met, the choice is made again, or the item no longer holds.
Nothing here is written on a page, because a page doesn't change by the clock."""
from __future__ import annotations

import datetime
from dataclasses import dataclass
from typing import Any, Dict, Iterator, List, Mapping, Optional, Tuple

from esoi.terminal_text import amount
from esoi.understanding.solution_consideration import experiments, knowledge

SHOWN = 3


@dataclass(frozen=True)
class Passed:
    """One day that has come: what it was set for, and how to answer it."""
    ident: str
    intent_id: str
    day: str
    what: str
    answer: Tuple[str, ...] = ()     # commands, one a line
    solution_id: str = ""

    @property
    def text(self) -> str:
        return f"{self.day}, the day set to look again, has come: {self.what}"


def of_milestones(loaded: Any, today: str) -> Iterator[Tuple[str, Passed]]:
    from esoi.structure.intent_registry import milestones
    for row in loaded.every_solution():
        found, _, structured = milestones.of_row(row) if (row.get("milestones") or "").strip() else ([], [], False)
        for one in found if structured else ():
            if one.open and one.target:
                ident, name = milestones.milestone_id(row["solution_id"], one.key), (row.get("name") or row["solution_id"]).strip()
                words = " ".join(one.sentence.split()) or one.key.replace("-", " ").capitalize()
                yield one.target[:10], Passed(ident, row.get("intent_id", ""), one.target[:10], f"{name}: {words}", (f"esoi next --met {ident} {today}", f"esoi next --target {ident} ANOTHER-DAY"), row["solution_id"])


def stay_or_change(loaded: Any, solution_id: str, chosen: str) -> Tuple[str, ...]:
    """The commands that answer a decision whose day has come: one to keep it, and one for each other way there is. Staying is never the only answer offered."""
    from esoi.structure.intent_registry.specs import is_archived
    others = [i["implementation_id"].split(":", 1)[-1] for i in loaded.implementations if i.get("solution_id") == solution_id and i.get("implementation_id") and not is_archived(i)]
    others = [way for way in others if way != chosen]
    named = others if len(others) <= SHOWN else ["ANOTHER-WAY"]
    return tuple(f'esoi override {solution_id} --implementation {way} --why "{why}" --by NAME --look YYYY-MM-DD --apply'
                 for way, why in [(chosen, "WHY IT STAYS"), *((way, "WHY IT CHANGES") for way in named)])


def of_knowledge(config: Any, loaded: Any, items: List[Mapping[str, Any]]) -> Iterator[Tuple[str, Passed]]:
    """What is known until a day, and the day to look that was set for a solution: how it went is asked first where nothing was noted since, then whether the choice stays."""
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    where = {r["solution_id"]: r for r in loaded.every_solution() if r.get("solution_id")}
    for item in items:
        if item["status"] in ("active", "expired") and item["id"] and item["expiration"]:
            about = next((s for s in item["solution_ids"]), "")
            yield item["expiration"][:10], Passed(item["id"], (where.get(about) or {}).get("intent_id", about), item["expiration"][:10],
                                                  f"{item['claim']} Does it still hold? Write a new date or `superseded` in the row {item['id']} of knowledge.csv.", (), about)
    for sid, row in where.items():
        found = noted_by_hand.day_to_look(config, sid)
        if found is None:
            continue
        day, chosen = found.isoformat(), (row.get("selected") or "").split(":", 1)[-1].strip()
        noted, held = any(one.date >= day for one in noted_by_hand.tries(config, sid)), standing_override(config, sid, chosen) if chosen else None
        if noted and not chosen:
            continue
        note = () if noted or config.has_code else (f'esoi attest {sid} {chosen or "NAME"} --result pass --reason "WHAT HAPPENED"',)
        said = f"{(row.get('name') or sid).strip()}. " + (f"Does it stay with {chosen}?" if noted or config.has_code else f"How did it go with {chosen}? Then decide whether it stays." if chosen else "How did it go?") + ((f" The decision was: {held['why']}" if held and held.get("why") else ""))
        yield day, Passed(sid, row.get("intent_id", ""), day, said.strip(), (*note, *(stay_or_change(loaded, sid, chosen) if chosen else (f"esoi answer {sid} --look YYYY-MM-DD --apply",))), sid)


def passed(config: Any, loaded: Any = None, on: Optional[datetime.date] = None, with_experiments: bool = True) -> List[Passed]:
    """Every day that has come and isn't answered, the oldest first."""
    from esoi.structure.intent_registry import registry
    loaded = loaded if loaded is not None else registry.load(config)
    today = (on or datetime.date.today()).isoformat()
    found = [*of_milestones(loaded, today), *of_knowledge(config, loaded, knowledge.all_items(config, loaded, on))]
    if with_experiments:
        found += [(r["reevaluate_time"].strip()[:10], Passed((r.get("experiment_id") or "").strip(), r.get("intent_id", ""), r["reevaluate_time"].strip()[:10],
                                                           f"the experiment “{(r.get('name') or r.get('experiment_id') or '').strip()}”. {' '.join((r.get('research_question') or '').split())}", (f"esoi next {r.get('intent_id', '')}",))) for r in experiments.due(config, on)]
    due = [one for day, one in sorted(found, key=lambda pair: (pair[0], "#" not in pair[1].ident, pair[1].ident)) if day <= today]
    first: Dict[Any, Passed] = {}
    for one in due:      # a day kept as a target and in the words of the decision too is asked once
        first.setdefault((one.day, one.solution_id or one.ident), one)
    return list(first.values())


def within(found: List[Passed], intent_ids: Optional[List[str]] = None, solution_id: str = "") -> List[Passed]:
    """The days of some intents, or of one solution; all of them when neither is named."""
    return [one for one in found if (not solution_id or one.solution_id == solution_id) and (intent_ids is None or one.intent_id in intent_ids)]


def lines(found: List[Passed]) -> List[str]:
    """What `esoi next` and `esoi check` print before anything else, each command on a line of its own."""
    out = [line for one in found[:SHOWN] for line in (one.text, *("  " + command for command in one.answer))]
    return out + ([f"And {amount(len(found) - SHOWN, 'more day')} to look again: `esoi check --json` lists them all"] if len(found) > SHOWN else [])
