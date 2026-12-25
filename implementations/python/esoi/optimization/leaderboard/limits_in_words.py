"""A limit somebody wrote in words ("fewer than 1 in 10 gone wrong", "at least 80%"), and what checks it: the same limit as a number at the metric.

The program compares numbers with ``min-pass-rate`` and ``limit`` of the metric's stages, and words with nothing. So wherever a comparison is shown, a limit that stands only in words is
quoted as not checked, with the command that has it checked, the number already worked out. The command shows what it asks for, because a sentence can mean another share than it seems to."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Iterator, List, Optional

from esoi.optimization.leaderboard.noted_by_hand import NUMBER as PLAIN, figure, percent, said_about

COUNTS = {word: n for n, word in enumerate("no one two three four five six seven eight nine ten eleven twelve".split())}
PARTS = {"half": 1 / 2, "a third": 1 / 3, "a quarter": 1 / 4, "a fifth": 1 / 5, "a tenth": 1 / 10}
NUMBER = rf"(?:\d+(?:[.,]\d+)?|{'|'.join(COUNTS)})"
SHARE = rf"(?P<n>{NUMBER}) (?:in|of|out of)(?: every)? (?P<of>{NUMBER})\b|(?P<p>{NUMBER}) ?(?:%|per ?cent\b)|(?P<part>{'|'.join(PARTS)})\b"
MOST = r"no more than|not more than|at (?:the )?most|a? ?maximum (?:of )?|max\.?|fewer than|less than|under|below|up to"
LEAST = r"at least|no (?:less|fewer) than|not (?:less|fewer) than|a? ?minimum (?:of )?|min\.?|more than|over|above"
LIMIT = re.compile(rf"\b(?:(?P<most>{MOST})|(?P<least>{LEAST})) ?(?:(?P<share>{SHARE})|(?P<amount>{NUMBER})\b)(?P<after>[^.;:!?\n]{{0,60}})", re.I)
WENT_WRONG = re.compile(r"\b(?:wrong|lost|lose|fail\w*|miss\w*|late|broken?|complain\w*|cancel\w*|forg\w+|errors?|mistakes?|wasted?|unhappy|hurt|double)\b", re.I)


@dataclass(frozen=True)
class Limit:
    """A limit as it was written: its words, whether it is the most that may be, its value, and whether that is a share."""
    said: str
    most: bool
    value: float
    share: bool

    def went_well(self) -> float:
        """The share that has to go well for it to hold. The most that may go wrong is what is left of it."""
        wrong = bool(WENT_WRONG.search(self.said))
        return 1 - self.value if wrong or (self.most and self.value <= 0.5) else self.value


def number(text: str) -> float:
    return float(COUNTS[text.lower()]) if text.lower() in COUNTS else float(text.replace(",", "."))


def limits(text: str) -> Iterator[Limit]:
    """Every limit in some words."""
    for found in LIMIT.finditer(" ".join((text or "").split())):
        after = re.split(r",| (?:and|or|else|then|otherwise|if|keep) ", found["after"])[0]
        said = (found[0][:len(found[0]) - len(found["after"])] + after).strip()
        if found["share"]:
            of = number(found["of"]) if found["of"] else 0
            if found["of"] and (not of or number(found["n"]) > of):
                continue
            value = number(found["n"]) / of if found["of"] else number(found["p"]) / 100 if found["p"] else PARTS[found["part"].lower()]
            yield Limit(said, bool(found["most"]), value, True)
        else:
            yield Limit(said, bool(found["most"]), number(found["amount"]), False)


def written(config: Any, loaded: Any, solution_id: str, metric: Any) -> Iterator[str]:
    """Where somebody may have written a limit for a solution: its metric, the reason of the choice, its milestones and what they said must not happen."""
    from esoi.structure.intent_registry import milestones
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    yield from (metric.get("formula", ""), metric.get("purpose", ""), row.get("selected_because", ""))
    if (row.get("milestones") or "").strip():
        yield from (" ".join(one.sentence.split()) for one in milestones.of_row(row)[0] if one.open)
    from esoi.understanding.solution_consideration import knowledge
    for item in knowledge.all_items(config, loaded):
        if item["status"] == "active" and (solution_id in item["solution_ids"] or f"owner override on {solution_id}:" in item["claim"]):
            yield item["claim"]
    yield from (said for key in ("never", "often") for _, said, _ in said_about(config, solution_id, key))


def unchecked(config: Any, loaded: Any, solution_id: str, one: Any) -> List[str]:
    """What is said of the first limit that is written in words for a solution while nothing is written as a number at its metric (``one``, a ``Standing``); none when there is no such limit."""
    if one.guarded or not one.metric.get("metric_id") or not one.held or not one.direction:
        return []
    plain_numbers = one.kind == PLAIN
    found: Optional[Limit] = next((limit for text in written(config, loaded, solution_id, one.metric) for limit in limits(text) if limit.share != plain_numbers), None)
    if found is None:
        return []
    value = f"limit={figure(found.value)}" if plain_numbers else f"min-pass-rate={round(found.went_well(), 4):g}"
    asks = f"{'at most' if one.direction == 'lower' else 'at least'} {figure(found.value, one.unit)}" if plain_numbers else f"at least {percent(found.went_well())} have to go well"
    return [f"  Not checked yet: “{found.said}” stands only in words. To have every result held against it, give it as a number ({asks}):",
            f"    esoi specs set {one.metric['metric_id']} cascading_conditionals \"by-hand [{value}]\""]
