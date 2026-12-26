"""The days somebody set to look at something again, once they have come, whichever way they were entered: an experiment's ``reevaluate_time``, a milestone's target, the day given to `esoi next`
for trying two ways, the date something known has to be confirmed by, and a day written into the words of a decision ("Look again Monday 25 January 2027"). `esoi next` and `esoi check` both say
them from here, first, with how to answer. A day speaks from that day on until it is answered: another day is set, the milestone is met, the choice is made again, or the item no longer holds.
Nothing here is written on a page, because a page doesn't change by the clock."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass
from typing import Any, Dict, Iterator, List, Mapping, Optional, Tuple

from esoi.terminal_text import amount
from esoi.understanding.solution_consideration import experiments, knowledge

MONTHS = {name: n for n, name in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
WRITTEN = re.compile(r"(?P<iso>\d{4}-\d\d-\d\d)|(?P<d1>\d{1,2})(?:st|nd|rd|th)?\.? (?:of )?(?P<m1>[a-z]{3,9})\.?,? (?P<y1>\d{4})|(?P<m2>[a-z]{3,9})\.? (?P<d2>\d{1,2})(?:st|nd|rd|th)?,? (?P<y2>\d{4})", re.I)
AGAIN = re.compile(r"\b(?:look(?:ed)?(?: at (?:it|this|them))? again|(?:re)?review(?:ed)?|revisit(?:ed)?|re-?check(?:ed)?|re-?evaluated?|reconsider(?:ed)?|decided? again|come back to (?:it|this)|look)\b[^.;:!?]{0,30}", re.I)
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


def written_day(text: str) -> Optional[datetime.date]:
    """The first date in some words: 2027-01-25, 25 January 2027 or January 25, 2027."""
    for found in WRITTEN.finditer(text or ""):
        try:
            if found["iso"]:
                return datetime.date.fromisoformat(found["iso"])
            month = MONTHS.get((found["m1"] or found["m2"])[:3].lower())
            if month:
                return datetime.date(int(found["y1"] or found["y2"]), month, int(found["d1"] or found["d2"]))
        except ValueError:
            continue
    return None


def day_to_look(text: str) -> Optional[datetime.date]:
    """The day some words set to look again, such as "Look again Monday 25 January 2027"; None when they name none. A date that stands for something else isn't one."""
    for said in AGAIN.finditer(text or ""):
        near = text[said.start():]
        found = WRITTEN.search(near)
        if found and found.start() <= len(said[0]):
            return written_day(near)
    return None


def day_chosen(text: str) -> Optional[datetime.date]:
    """The day to look in an answer to how often something can be tried: the one named for looking ("look again on 5 February 2027"), else the latest one, since looking comes after the trying."""
    days = [day for found in WRITTEN.finditer(text or "") if (day := written_day(found[0]))]
    return day_to_look(text) or (max(days) if days else None)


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
    return tuple(f'esoi override {solution_id} --implementation {way} --why "{why}" --by NAME --apply'
                 for way, why in [(chosen, "WHY IT STAYS, AND THE NEXT DAY"), *((way, "WHY IT CHANGES, AND THE NEXT DAY") for way in named)])


def of_knowledge(config: Any, loaded: Any, items: List[Mapping[str, Any]]) -> Iterator[Tuple[str, Passed]]:
    """What is known until a day, and each day in the words of something that still holds."""
    from esoi.optimization.leaderboard import noted_by_hand
    where = {r["solution_id"]: r.get("intent_id", "") for r in loaded.every_solution() if r.get("solution_id")}
    for item in items:
        if item["status"] not in ("active", "expired") or not item["id"]:
            continue
        kind, body = knowledge.event_of(item)
        about = next((s for s in item["solution_ids"]), "")
        chosen = re.match(r"owner override on (\S+): .*?selected (\S+) over \S+?(?: metric choice)?: (.*)", body) if kind == "override" else None
        if item["expiration"]:
            day, answer = item["expiration"][:10], ()
        elif noted_by_hand.question_of(item["claim"])[0]:
            continue         # the answer of `esoi next` to how often: read from the answers, where the last one counts
        elif kind in knowledge.EVENT_KINDS and not chosen:
            continue
        elif (found := day_to_look(body)) and (not item["recorded"] or found.isoformat() > item["recorded"]):
            day, answer = found.isoformat(), stay_or_change(loaded, chosen[1], chosen[2]) if chosen else ()
        else:
            continue
        said = f"{chosen[1]} stays on {chosen[2]}? The decision was: {chosen[3]}" if chosen else f"{item['claim']} Does it still hold? Write a new date or `superseded` in the row {item['id']} of knowledge.csv."
        yield day, Passed(item["id"], where.get(chosen[1] if chosen else about, about), day, said, answer, chosen[1] if chosen else about)
    for sid, intent_id in where.items():
        day = day_chosen(noted_by_hand.answers(config, sid).get("often", ""))
        if day and not any(one.date >= day.isoformat() for one in noted_by_hand.tries(config, sid)) and not any(
                i["kind"] == "override" and f" on {sid}:" in i["claim"] and i["recorded"] >= day.isoformat() for i in items):
            yield day.isoformat(), Passed(sid, intent_id, day.isoformat(), f"{next((r.get('name') or sid for r in loaded.every_solution() if r.get('solution_id') == sid), sid)}. How did it go?",
                                          (f"esoi select --promote {sid}", f'esoi attest {sid} NAME --result RESULT --reason "WHAT HAPPENED"'), sid)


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
