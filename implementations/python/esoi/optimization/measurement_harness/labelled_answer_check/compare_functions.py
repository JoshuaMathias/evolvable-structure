"""``esoi compare``: which of two functions gets more of a person's own examples right, where they differ, and how sure that is.

It needs no project and writes nothing. ``--keep NAME`` writes the few lines that make the same comparison a part of an ESOI project, where ``esoi run --stale`` repeats it."""
from __future__ import annotations

import csv
import dataclasses
import importlib
import inspect
import json
import math
import os
import re
import sys
import time
from decimal import Decimal
from importlib.machinery import PathFinder
from pathlib import Path
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import rival_decisions, stats
from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import ALREADY, EMPTY, FAILED, LISTS, NUMBER, RIGHT, WHICH_IS_IT, WRONG, Labels, almost, as_text, asked_as, judge, kind_of, repeated
from esoi.optimization.measurement_harness.run_errors import SetupError
from esoi.runtime.implementation_selection.code_apart import function_at
from esoi.terminal_text import amount, quoted

SCORE = '''"""{title}: how each way does on the labelled cases."""
from esoi import labelled, register

CASES = {cases}
load_cases, score_case, adapt, aggregate = labelled(__file__, CASES, {expected}{options})
{ways}
'''


MANY = 12      # so many different mistakes have a line each in a table
FEW = 3      # so many different right answers, such as yes and no, have a place each in a table


class Way(NamedTuple):
    """One function to compare, with its answer and how it was judged for each case. ``kinds`` says what each answer is: a number, a truth value, a text or a type of Python."""
    name: str
    target: str
    answers: List[str]
    outcomes: List[str]
    kinds: List[str]
    varies: str = ""
    told: Dict[str, Tuple[bool, Any, Any, float]] = {}      # each answer as it was given (``labelled_cases.ALREADY``)
    spends: str = ""      # what it did that may cost money
    worths: Tuple[float, ...] = ()      # what each answer counts
    parts: Tuple[int, ...] = ()      # of an answer of several parts, how often each was right
    takes: Tuple[str, ...] = ()      # the columns it is given


def function_named(spec: str) -> Callable:
    """The function of ``FILE.py:NAME`` or ``module:NAME``, each file loaded by its path and apart from the others."""
    where, colon, name = spec.rpartition(":")
    if not colon or not where or not name:
        raise SetupError(f"{spec!r} is neither FILE.py:FUNCTION, such as wards.py:by_rules, nor a column of the file with the examples")
    file = file_of(where)
    if where.endswith(".py") and not file.is_file():
        raise SetupError(f"There is no file {where} here")
    try:
        found = function_at(file, name) if file.is_file() else getattr(importlib.import_module(where), name, None)
    except (Exception, SystemExit) as error:   # the person's own file: any error in it stops the comparison and is said as it is
        raise SetupError(f"{where} can't be loaded: {type(error).__name__}: {error}") from error
    if not callable(found):
        raise SetupError(f"{where} has no function {name}")
    return found


def file_of(where: str) -> Path:
    """The file of ``old/wards.py``, or of the module ``old.wards`` when it lies in this folder."""
    return Path(where if where.endswith(".py") else where.replace(".", "/") + ".py")


def columns_among(specs: Sequence[str], labels: Labels) -> Tuple[str, ...]:
    """Those that name a column of the file, with answers that were given before, and not a function."""
    if all(":" in spec for spec in specs) or not labels.path.is_file():
        return ()
    with labels.path.open(newline="", encoding="utf-8-sig") as file:
        there = [cell.strip() for cell in next(csv.reader(file, delimiter=labels.separator()), [])]
    return tuple(spec for spec in specs if ":" not in spec and spec in there and spec != labels.expected)


def column(name: str) -> Callable:
    """The answers of a column as a function's: a cell with a number counts by its value, like a number that a function gives back."""
    return lambda case: Decimal(said) if plain_number(said := case["answers"][name].strip()) else said


def same_function(one: Callable, other: Callable) -> bool:
    """Whether two names lead to one function, also through an import from a file that both of them use."""
    one, other = (getattr(fn, "__wrapped__", fn) for fn in (one, other))
    if one is other or not (inspect.isfunction(one) and inspect.isfunction(other)):
        return one is other
    held = [(fn.__code__, fn.__code__.co_filename, repr(fn.__defaults__), repr(fn.__kwdefaults__)) for fn in (one, other)]
    return held[0] == held[1] and not one.__closure__ and not other.__closure__      # what a function closes over may differ although its code is the same


def chosen(specs: Sequence[str], columns: Sequence[str] = ()) -> List[Tuple[str, str, Callable]]:
    """``(name, target, function)`` of each way: the function's name, with its file where two functions have one name. ``SetupError`` when two are the same function."""
    if twice := next((spec for spec in columns if list(specs).count(spec) > 1), ""):
        raise SetupError(f"The column {twice} is named twice, so there is nothing to compare")
    found = [(spec, column(spec) if spec in columns else function_named(spec)) for spec in specs]
    for at, (spec, fn) in enumerate(found):
        if same := next((other for other, one in found[:at] if same_function(one, fn)), ""):
            raise SetupError(f"{same} and {spec} are the same function, so there is nothing to compare")
    names = [spec.rpartition(":")[2] for spec in specs]
    return [(name if names.count(name) == 1 else spec, spec, fn) for name, (spec, fn) in zip(names, found)]


def tried(name: str, target: str, fn: Callable, labels: Labels, cases: List[Dict[str, Any]]) -> Way:
    """The function's answer to every case. An error is an outcome of its own, with its text as the answer; ``SetupError`` when no case gets an answer."""
    from esoi.runtime.implementation_selection.settings import varying
    from esoi.optimization.measurement_harness.kept_answers import spends_money
    from esoi.optimization.measurement_harness.seen_inputs import watching
    way, told, spends, in_table = Way(name, target, [], [], []), {}, "", target in labels.answers
    takes: Tuple[str, ...] = ()
    if not in_table:
        takes = labels.given or tuple(labels.arguments(fn, cases[0]["args"])[1]) or tuple(labels.shown(list(cases[0]["args"])))   # a parameter that no column fits is said once, not as an error of every case
    parts: List[List[bool]] = []
    for case in cases:
        began, failed, answer = time.perf_counter(), False, None
        with watching() as seen:
            try:
                answer = fn(case) if in_table else labels.call(fn, case["args"])
                said = (as_text(labels.read(answer)), labels.judge(answer, case["expect"]), kind_of(labels.read(answer)))
                if labels.parts:
                    parts.append(labels.right_parts(answer, case["expect"]))
            except Exception as error:   # whatever the person's function raises is its result for this case
                failed, answer, said = True, error, (f"{type(error).__name__}: {error}", FAILED, "")
        told[asked_as(case["args"])] = (failed, answer, seen, time.perf_counter() - began)
        spends = spends or seen.spends
        for kept, one in zip((way.answers, way.outcomes, way.kinds), said):
            kept.append(one)
    if way.outcomes.count(FAILED) == len(cases):
        raise SetupError(f"{name}{'' if ':' in name else '()'} raises an error at every example, so there is nothing to compare. The first, at {cases[0]['id']}: {way.answers[0]}")
    try:
        why = "" if in_table else varying(inspect.unwrap(fn))
    except Exception:   # code that can't be read says nothing here
        why = ""
    return Way(name, target, way.answers, way.outcomes, way.kinds, why if why.startswith(("random numbers", "the clock")) else "", told, spends or (why if spends_money(why, False) else ""), tuple(labels.worth(outcome, case["expect"], answer) for outcome, case, answer in zip(way.outcomes, cases, way.answers)), tuple(sum(right) for right in zip(*parts)), takes=takes)


def brief(text: str, most: int = 60) -> str:
    """An answer or a cell on one line of a table."""
    text = " ".join(text.split())
    return text if len(text) <= most else text[:most - 3] + "..."


def table(rows: Sequence[Sequence[str]], right: Sequence[int] = ()) -> List[str]:
    """Rows as aligned columns, those in ``right`` set to the right."""
    widths = [max(len(row[at]) for row in rows) for at in range(len(rows[0]))]
    return ["  " + "  ".join(cell.rjust(widths[at]) if at in right else cell.ljust(widths[at]) for at, cell in enumerate(row)).rstrip() for row in rows]


def matched(way: Way, cases: List[Dict[str, Any]]) -> bool:
    """Whether the way gave the right answer anywhere that one is expected: an empty answer to an empty cell doesn't show that its answers can be compared."""
    return any(outcome == RIGHT and case["expect"] for outcome, case in zip(way.outcomes, cases))


def example_of(way: Way, cases: List[Dict[str, Any]], labels: Labels) -> str:
    """One answer of a way that never gives the expected one, beside the cell, with what each is when that differs."""
    asked = [at for at, case in enumerate(cases) if case["expect"]]
    at = next((at for at in asked if way.outcomes[at] == WRONG), asked[0])
    expect, kind = cases[at]["expect"], kind_of(cases[at]["expect"])
    unlike = way.kinds[at] and way.kinds[at] != kind
    said = f"{way.name} answers {brief(way.answers[at]) or 'nothing'}" if way.outcomes[at] != FAILED else f"{way.name} raises {brief(way.answers[at])}"
    return f"at {brief(cases[at]['id'])}, {labels.expected} is {brief(expect)}{f' ({kind})' if unlike else ''} and {said}{f' ({way.kinds[at]})' if unlike else ''}"


def never_alike(way: Way, cases: List[Dict[str, Any]]) -> bool:
    """Whether a way that is never right only writes its answers otherwise: each is of another kind than its cell, such as a number beside a word, or each has other capitals or signs than the right one."""
    pairs = [(kind, answer, case["expect"]) for kind, answer, case in zip(way.kinds, way.answers, cases) if kind and case["expect"]]
    return bool(pairs) and not matched(way, cases) and (all(kind != kind_of(cell) for kind, _, cell in pairs) or all(almost(answer, cell) for _, answer, cell in pairs))


def doubts(ways: List[Way], labels: Labels, cases: List[Dict[str, Any]]) -> List[str]:
    """What keeps the counts from meaning what they seem to: errors, answers that differ only in how they are written, a way that never gives an expected answer, answers that vary."""
    lines = []
    whole = {case["expect"] for case in cases if case["expect"]} <= {"0", "1"}      # right or not, written as a number
    for way in ways:
        if failed := way.outcomes.count(FAILED):
            at = way.outcomes.index(FAILED)
            lines.append(f"{way.name} raises an error at {failed} of {len(cases)}, which are not counted as wrong but as errors. The first, at {brief(cases[at]['id'])}: {way.answers[at]}")
        if stopped := [case["id"] for case, outcome in zip(cases, way.outcomes) if case["gate"] and outcome != RIGHT]:
            lines.append(f"{way.name} may not be adopted, whatever its result: it is not right at {brief(stopped[0])}{f' and {len(stopped) - 1} more' if stopped[1:] else ''}, which has to be right ({f'--never-miss {quoted(labels.never_miss)}' if labels.never_miss else f'marked gate in {labels.path.name}'}).")
        near = [at for at, outcome in enumerate(way.outcomes) if outcome == WRONG and almost(way.answers[at], cases[at]["expect"])]
        if near:
            lines.append(f"{way.name} gives {amount(len(near), 'answer')} that {'is' if len(near) == 1 else 'are'} counted as wrong and only written otherwise, such as {brief(way.answers[near[0]])} for {brief(cases[near[0]]['expect'])}.")
        part = sorted({way.answers[at] for at, outcome in enumerate(way.outcomes) if outcome == WRONG and whole and plain_number(way.answers[at]) and 0 < float(way.answers[at]) < 1})
        if part:
            count = sum(way.answers[at] in part and outcome == WRONG for at, outcome in enumerate(way.outcomes))
            lines.append(f"{way.name} gives {amount(count, 'answer')} between 0 and 1, such as {part[0]}, counted here as wrong like any other. " + (
                f"If {part[0]} means a draw or half right, leave those cells empty and add --empty {part[0]}." if len(part) == 1 and way.target in labels.answers and EMPTY not in way.outcomes else
                "If such an answer is partly right, give each case a score: \"When a case is more than right or wrong\" in docs/how-to/apply-with-tools.md."))
        if way.varies:
            lines.append(f"{way.name} uses {way.varies}, so it may answer differently the next time.")
    return lines


def leads(ways: List[Way], labels: Labels, cases: List[Dict[str, Any]]) -> List[Tuple[str, bool, float]]:
    """For the first way beside each other one: which is ahead ('' for neither), whether that is sure by the test every comparison of ESOI uses, and the test's p. Sure is what holds after Holm's correction
    for all of them, by what the leaderboard asks of a first look, so that a comparison that is kept says the same there."""
    kept = [[round(one * rival_decisions.SCORE_UNITS) for one in way.worths] for way in ways]
    groups = {str(at): case["together"] for at, case in enumerate(cases) if case.get("together")}
    chances = [stats.sign_flip(tuple(stats.by_group({str(at): a - b for at, (a, b) in enumerate(zip(kept[0], other))}, groups)))[0] for other in kept[1:]]
    ahead = [average(ways[0], labels) - average(other, labels) for other in ways[1:]]
    agree = [not groups or by_groups(ways[0], other, cases)[0] * lead > 0 for other, lead in zip(ways[1:], ahead)]      # else the lead comes from counting alike lines more than once
    return [((ways[0].name if lead > 0 else other.name) if lead else "", bool(lead) and agreed and corrected < stats.spending_alpha(stats.ALPHA, 1), chance)
            for other, lead, chance, corrected, agreed in zip(ways[1:], ahead, chances, stats.holm(chances), agree)]


def by_groups(first: Way, second: Way, cases: List[Dict[str, Any]]) -> Tuple[int, int, int]:
    """``stats.each_group_once`` for two ways: who leads when the lines that belong together count once, and in how many groups each does better."""
    groups = {str(at): case["together"] for at, case in enumerate(cases) if case.get("together")}
    return stats.each_group_once({str(at): a - b for at, (a, b) in enumerate(zip(first.worths, second.worths))}, groups)


def off_by(ways: Sequence[Way], labels: Labels, cases: List[Dict[str, Any]]) -> Dict[str, float]:
    """How far each way's numbers are from the expected ones on average, on the lines where each gives a number. Empty where the column holds no numbers or only a few different ones, such as a yes and a no
    written as 1 and 0, where most lines lack a number, or where every number is the expected one."""
    asked = [at for at, case in enumerate(cases) if case["expect"]]
    if len({cases[at]["expect"] for at in asked}) <= FEW or not all(plain_number(cases[at]["expect"]) for at in asked):
        return {}
    told = [at for at in asked if all(way.outcomes[at] != FAILED and plain_number(way.answers[at]) for way in ways)]
    found = {way.name: math.fsum(abs(float(way.answers[at]) - float(cases[at]["expect"])) for at in told) / len(told) for way in ways} if 2 * len(told) >= len(asked) else {}
    return found if any(way.outcomes[at] == WRONG for way in ways for at in told) else {}


def no_number(ways: Sequence[Way], cases: List[Dict[str, Any]]) -> str:
    """On how many of the lines with an expected number each way gives none, which an average of how far off it is can't show; '' where each always gives one."""
    asked = [at for at, case in enumerate(cases) if case["expect"]]
    missing = {way.name: sum(way.outcomes[at] == FAILED or not plain_number(way.answers[at]) for at in asked) for way in ways}
    return " and ".join(f"{name} gives no number on {count} of {len(asked)}" for name, count in missing.items() if count)


def plain_number(said: str) -> bool:
    """Whether a text is a number, and not a code such as 007 or nothing."""
    return bool(NUMBER.fullmatch(said)) and any(sign.isdigit() for sign in said)


def number(value: float) -> str:
    return f"{value:,.0f}" if value >= 100 else f"{value:.3g}"


def once(way: Way, cases: List[Dict[str, Any]]) -> Way:
    """The way on each line that repeats no earlier one."""
    return Way(way.name, way.target, *([one for one, case in zip(part, cases) if not case["repeats"]] for part in (way.answers, way.outcomes, way.kinds)), way.varies, worths=tuple(one for one, case in zip(way.worths, cases) if not case["repeats"]))


def how_sure(first: Way, second: Way, labels: Labels, cases: List[Dict[str, Any]], lead: Tuple[str, bool, float], single: Tuple[str, bool, float], functions: int, off: Optional[Dict[str, float]] = None) -> str:
    """How sure the lead of one of the two is, in plain words. ``single`` is the lead with each repeated line counted once: where the two don't say the same, neither is taken for the answer."""
    if unlike := next((way for way in (first, second) if never_alike(way, cases)), None):
        return f"{first.name} and {second.name} can't be compared: {unlike.name} never writes an answer as {labels.expected} does. For example, {example_of(unlike, cases, labels)}."
    if first.answers == second.answers:
        return f"{first.name} and {second.name} give the same answer to every one of these examples, so the examples don't tell them apart."
    ahead, behind = better(first, second, labels)
    if not ahead + behind:
        return f"{first.name} and {second.name} answer differently, and neither does better on any of these examples, so the examples don't say which is better."
    counts = f"{first.name} does better on {ahead}, {second.name} on {behind}."
    best, sure, chance = lead
    if lead[:2] != single[:2]:
        said = [f"{one[0]} is ahead, {'and surely' if one[1] else rival_decisions.NOT_ENOUGH}" if one[0] else "they are level" for one in (lead, single)]
        fewer = better(once(first, cases), once(second, cases), labels)
        return (f"{counts} Who is ahead depends on the lines that repeat an earlier one, so nothing is said about it yet. With every line, {said[0]}. With each of them once ({fewer[0]} to {fewer[1]}), {said[1]}. "
                f"{WHICH_IS_IT}.")
    if labels.together and any(case.get("together") for case in cases):
        once_each, more, fewer = by_groups(first, second, cases)
        if best and once_each != (1 if best == first.name else -1):
            said = "they are level" if not once_each else f"{first.name if once_each > 0 else second.name} is ahead"
            return (f"{counts} But lines with the same {labels.together} belong together, and when each {labels.together} counts once, {said}: {first.name} does better on {more}, {second.name} on {fewer}. "
                    f"So these examples don't say which is better.")
        counts += f" By {labels.together}, that is {more} and {fewer}." if (more, fewer) != (ahead, behind) else ""
    if not best:
        return f"{counts} They come out level, so these examples don't say which is better. {can_show(first, second, labels)}"
    if (ahead - behind) * (1 if best == first.name else -1) <= 0:
        counts += f" Where {best} does better it is by more: it has {average(first if best == first.name else second, labels):.3f} on average, and the other {average(second if best == first.name else first, labels):.3f}."
    often = f"Were the two equally good on all examples of this kind, {'fewer than 1' if chance < 0.01 else f'about {round(100 * chance)}'} of 100 such files would show at least this difference."
    other = second.name if best == first.name else first.name
    none = no_number((first, second), cases) if off else ""
    nearer = f" Where both give a number, {other} comes nearer on average ({number(off[other])} off against {number(off[best])}), but {none}, so that average alone doesn't make it better." if none and off[other] < off[best] else f" {other} comes nearer on average ({number(off[other])} off against {number(off[best])}), so which of them is better depends on whether near counts." if off and off[other] < off[best] else ""
    if sure and nearer:
        return f"{counts} {often} So {best} gives the exact number more often on examples like these.{nearer}"
    if sure:
        return f"{counts} {often} So {best} is better on examples like these."
    among = f" With {functions} functions compared, one leads this much more often than that." if chance < stats.spending_alpha(stats.ALPHA, 1) else ""
    return f"{counts} {best} is ahead, {rival_decisions.NOT_ENOUGH}. {often}{among}{nearer} {can_show(first, second, labels)}"


def can_show(first: Way, second: Way, labels: Labels) -> str:
    """What this many examples can show at all, so that nobody takes "not shown" for "equally good": the lead they would show 8 times in 10, and how many it takes for a lead of 10 in 100, with the two differing
    as often as here, or as often as such a lead needs, because nobody leads by more than the share on which they differ."""
    gaps = [abs(a - b) for a, b in zip(first.worths, second.worths)]
    apart = [gap for gap in gaps if gap]
    if labels.together:      # how alike the cases of a group are isn't known, and it decides how many more it takes
        return "That doesn't make them equally good."
    size, often, alpha = math.fsum(apart) / len(apart), len(apart) / len(gaps), stats.spending_alpha(stats.ALPHA, 1)      # what one difference counts, and on how many lines there is one
    def shows(cases: int, lead: float) -> bool:
        return stats.power_of_signs(cases, max(often, lead / size), min(1.0, lead / size / max(often, lead / size)), alpha) >= 0.8
    least = next((step for step in range(1, math.floor(100 * size) + 1) if shows(len(gaps), step / 100)), 0)
    few = f"{len(gaps)} examples reliably show only a lead of {least} in 100 or more" if least else "so few examples reliably show no lead at all"
    if 0 < least <= 10:
        return f"That doesn't make them equally good: {few}."
    below, needed = len(gaps), 2 * len(gaps)
    while not shows(needed, 0.1):
        below, needed = needed, 2 * needed
    while needed - below > 1:
        middle = (below + needed) // 2
        below, needed = (below, middle) if shows(middle, 0.1) else (middle, needed)
    unit = 10 ** max(0, len(str(needed)) - 2)
    so_often = "if they go on differing as often as here" if often >= 0.1 / size else "and then they have to differ more often than here, with every difference going the same way"
    return f"That doesn't make them equally good: {few}. To show one of 10 in 100, it takes about {math.ceil(needed / unit) * unit:,}, {so_often}."


def average(way: Way, labels: Labels) -> float:
    """What its answers are worth on average. A score has the four decimals with which it is kept, so that two ways are level here when they are on the leaderboard."""
    return round(math.fsum(way.worths) / len(way.worths), 4) if labels.scored else way.outcomes.count(RIGHT) / len(way.outcomes)


def better(first: Way, second: Way, labels: Labels) -> Tuple[int, int]:
    """On how many cases the first does better, and on how many the second."""
    pairs = list(zip(first.worths, second.worths))
    return sum(a > b for a, b in pairs), sum(b > a for a, b in pairs)


def report(ways: List[Way], labels: Labels, cases: List[Dict[str, Any]]) -> List[str]:
    """What a person reads: the counts, where the ways differ, and how sure it is."""
    without = sum(not case["expect"] for case in cases)
    lines = [f"{amount(len(cases), 'example')} in {labels.path.name}" + (f". In {without} the {labels.expected} is empty: there, an empty answer is the right one. If empty means that nobody knows it, add --skip-empty" if without else "") + (". Those whose right answer is empty are left out" if labels.skip_empty else "")]
    if said := repeated(cases):
        lines.append(f"{said}. Every line is counted.")
    if groups := {case["together"] for case in cases if case.get("together")}:
        alone = sum(not case.get("together") for case in cases)
        lines.append(f"Lines with the same {labels.together} belong together and count as one for how sure it is: {amount(len(groups), 'group')}" + (f", and {amount(alone, 'line')} without one" if alone else "") + ".")
    elif len(ways) > 1 and (column := labels.shared_column({column for way in ways for column in way.takes})):
        lines.append(f"Several lines have the same {column}. If they are alike, such as two messages of one customer, they say less than separate ones: with --together {quoted(column)} they count as one for how sure it is.")
    if left := labels.left_out:
        lines.append(f"{amount(len(left), 'line')} there {'has' if len(left) == 1 else 'have'} only empty cells and {'is' if len(left) == 1 else 'are'} left out: line {brief(', '.join(map(str, left)))}.")
    asked: Dict[Any, str] = {}
    for case in cases:
        given = tuple(case["args"][c] for c in labels.shown(list(case["args"])))
        if asked.setdefault(given, case["expect"]) != case["expect"]:
            lines.append(f"{brief(' | '.join(given))} is there with two right answers, {asked[given] or '(empty)'} and {case['expect'] or '(empty)'}, so no function can be right on both.")
            break
    comparable, off = any(matched(way, cases) for way in ways), off_by(ways, labels, cases)
    if off:
        lines += ["", f"{labels.expected} holds numbers, and right here means exactly that number: one that is near counts as wrong. If it is an amount, where nearer is better, look at how far off they are on average: "
                  f"{', '.join(f'{name} {number(far)}' for name, far in off.items())}.{f" That is only over the lines where {'it gives a number' if len(ways) == 1 else 'all of them give a number'}: {none}." if (none := no_number(ways, cases)) else ''} To decide by that, give each case a score: \"When a case is more than right or wrong\" in docs/how-to/apply-with-tools.md."]
    if not comparable and not off:
        whose = f"No answer of {ways[0].name}" if len(ways) == 1 else "No answer of any of these functions"
        lines += ["", f"{whose} is the expected one, so this doesn't show how good {'it is' if len(ways) == 1 else 'they are'}. See first whether they are written as {labels.expected} is:"]
        lines += [f"  {example_of(way, cases, labels)}" for way in ways]
    scored = labels.scored
    outcomes = [RIGHT, WRONG, EMPTY] + [FAILED] * any(FAILED in w.outcomes for w in ways)
    counts = [["", *outcomes] + (["score"] if scored else [])]
    counts += [[w.name, *(str(w.outcomes.count(o)) for o in outcomes)] + ([f"{math.fsum(w.worths) / len(cases):.3f}"] if scored else []) for w in ways]
    if not labels.among_first and (lists := [way.name for way in ways if set(LISTS) & set(way.kinds)]):
        lines += ["", f"{' and '.join(lists)} {'gives' if len(lists) == 1 else 'give'} back a list. If right means that the right answer is among the first ones of it, as in a search, say how many: --among-first 3"]
    means = f"Right means that the answer in the column {labels.expected} of {labels.path.name} is {'the first' if labels.among_first == 1 else f'among the first {labels.among_first}'} of a list" if labels.among_first else f"Right means the same answer as in the column {labels.expected} of {labels.path.name}"
    lines += ["", f"{means}.", *table(counts, range(1, 6))]
    if scored:
        counted = "".join(f", {right} taken for {given or 'nothing'} {labels.worth(WRONG if given else EMPTY, right, given):.3g}" for right, given in labels.weights)
        usual = labels.worth(WRONG, "", "any other")
        lines.append(f"  The score is the average: a right answer is worth 1, an empty one {labels.worth(EMPTY):.3g}{counted}, {f'any other mistake {usual:.3g} and' if labels.worse else 'a wrong one or'} an error 0.")
        if labels.worse:
            most = max([1.0, *labels.weights.values()])
            lines.append("  Counted in usual mistakes: " + ", ".join(f"{way.name} {math.fsum(1 - one for one in way.worths) * most:.4g}" for way in ways) + ".")
    if labels.parts:
        lines += ["", *table([["right in", *labels.parts], *([way.name, *map(str, way.parts)] for way in ways if way.parts)], range(1, len(labels.parts) + 1))]
    wrong = [(way, [case["expect"] for case, outcome in zip(cases, way.outcomes) if outcome == WRONG]) for way in ways]
    expected = sorted({case["expect"] for case in cases if case["expect"]})
    if 1 < len(expected) <= FEW and any(said for _, said in wrong):      # a wrong yes and a wrong no can cost very different things
        lines += ["", *table([[f"wrong where {labels.expected} is", *map(brief, expected)], *([way.name, *(str(said.count(one)) for one in expected)] for way, said in wrong)], range(1, FEW + 1))]
        if len(ways) > 1 and len(expected) == 2 and not labels.never_miss and not labels.worse and not any(case["gate"] for case in cases) and len({tuple(said.count(one) for one in expected) for _, said in wrong}) > 1:
            lines.append(f"  Both kinds count the same here. If one is worse, say how many times: --worse {quoted(f'{expected[-1]}={expected[0]}:4')}. If one may never happen at all, say which right answer may not be missed: --never-miss {quoted(expected[-1])}")
    mixed = sorted({(case["expect"], answer) for way in ways for case, outcome, answer in zip(cases, way.outcomes, way.answers) if outcome in (WRONG, EMPTY) and case["expect"]})
    if 2 < len(expected) and 0 < len(mixed) <= MANY and len(cases) > len(mixed) and any(answer in expected for _, answer in mixed):      # with three kinds or more, what it was taken for matters as much as what it is
        lines += ["", *table([["taken for another", *(way.name for way in ways)], *([f"{brief(right)} taken for {brief(given) or 'nothing'}", *(
            str(sum(case["expect"] == right and answer == given and outcome in (WRONG, EMPTY) for case, outcome, answer in zip(cases, way.outcomes, way.answers))) for way in ways)] for right, given in mixed)], range(1, len(ways) + 1))]
        if not labels.worse and len(ways) > 1:
            right, given = next(pair for pair in mixed if pair[1] in expected)
            lines.append(f"  Each of these counts the same here. If one is far worse, say how many times: --worse {quoted(f'{right}={given}:10')}")
    if len(ways) > 1 and labels.empty is None and not labels.worse and len({way.outcomes.count(EMPTY) for way in ways}) > 1 and any(WRONG in way.outcomes for way in ways):
        lines += ["", "An empty answer counts as a wrong one here. If a wrong one costs more, say what an empty one is worth: --empty 0.5 where a wrong one costs twice as much, --empty 0.667 where it costs three times as much (1 - 1/3)."]
    if len(ways) > 1 and (alike := sum(all(way.outcomes[at] == WRONG for way in ways) for at in range(len(cases)))):
        lines += ["", f"{'Both' if len(ways) == 2 else 'All'} are wrong on {'the same line' if alike == 1 else f'the same {alike} lines'}."]
    if said := doubts(ways, labels, cases):
        lines += ["", *said]
    differ = [at for at in range(len(cases)) if len({(w.answers[at], w.outcomes[at]) for w in ways}) > 1]
    if differ:
        lines += ["", f"They answer {len(differ)} of {len(cases)} differently:"]
        lines += table([["", labels.expected, *(w.name for w in ways)]] + [[brief(cases[at]["id"]), brief(cases[at]["expect"]) or "(empty)", *(
            f"{brief(w.answers[at]) or '(empty)'}{', right' if w.outcomes[at] == RIGHT else ''}" for w in ways)] for at in differ])
    if comparable:
        for other, lead, single in zip(ways[1:], leads(ways, labels, cases), leads([once(way, cases) for way in ways], labels, [case for case in cases if not case["repeats"]])):
            lines += ["", how_sure(ways[0], other, labels, cases, lead, single, len(ways), off_by((ways[0], other), labels, cases))]
        held = [way for way in ways if all(outcome == RIGHT for case, outcome in zip(cases, way.outcomes) if case["gate"])]
        if len(ways) > 1 and len(held) < len(ways):
            lines += ["", f"{'Only ' if len(held) == 1 else ''}{' and '.join(way.name for way in held)} {'gets' if len(held) == 1 else 'get'} every example right that has to be, and that comes before the count." if held else
                      "None of them gets every example right that has to be, so none may be adopted as it is."]
        if len(ways) > 1 and any(outcome != RIGHT for way in ways for outcome in way.outcomes) and not labels.answers:
            lines += ["", "If you wrote or changed one of them after looking at these examples, it may do better here than elsewhere: compare them on some that you hadn't looked at."]
        for way in ways:
            if not off and not matched(way, cases) and not never_alike(way, cases):
                lines += ["", f"{way.name} never gives an expected answer. See whether it writes them as {labels.expected} does: {example_of(way, cases, labels)}."]
    return lines


def with_the_best_first(ways: List[Way], labels: Labels, cases: List[Dict[str, Any]]) -> List[Way]:
    """The ways in their order, with the one in front that is shown to be better than the first, which is then the one in use. It never fails a case that has to be right, and costs money only where the first does too."""
    shown = [other for other, (best, sure, _) in zip(ways[1:], leads(ways, labels, cases)) if sure and best == other.name and (ways[0].spends or not other.spends)
             and all(outcome == RIGHT for case, outcome in zip(cases, other.outcomes) if case["gate"])]
    best = max(shown, key=lambda way: average(way, labels), default=ways[0])
    return [best, *(way for way in ways if way is not best)]


def keep(name: str, ways: List[Way], labels: Labels, cases: List[Dict[str, Any]], say: Callable[[str], None]) -> int:
    """Write the comparison into the ESOI project of this folder (started when there is none), measure each way, and say how to run it again. The one in use is the first, unless another is shown to be better."""
    from esoi.optimization.measurement_harness.run_command import run_cli
    from esoi.standards.the_standard.scaffold import init_bare
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry.config import ConfigError
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.structure.intent_registry.specify_from_code import newsolution
    from esoi.understanding.readable_specs import readme
    sid = newsolution.slug(name)
    component = sid.replace("-", "_")
    if component in sys.modules or PathFinder.find_spec(component, [str(Path.cwd()), *sys.path]):      # its folder is imported by this name, and Python would find the other one
        raise SetupError(f"Python has a module named {component} here, so the comparison needs another name, such as --keep {quoted(name + ' compared')}")
    try:
        config = config_module.load(None)
        before = own_files(config)
    except ConfigError:
        before = own_files(config_module.from_mapping({}, Path.cwd()))
        init_bare(Path.cwd())
        config = config_module.load(None)
    folder = config.evaluation / component
    if folder.exists():
        raise SetupError(f"{folder.relative_to(config.root)} is there already. To run it again: esoi run --stale")
    outside = [w.target for w in ways if not place_of(w, config)]
    if outside:
        raise SetupError(f"{', '.join(outside)} is outside this project ({config.root}), so it can't be kept here")
    first, ways = ways[0], with_the_best_first(ways, labels, cases)
    names = [newsolution.slug(w.name.replace(".py:", " ")) for w in ways]
    if len(set(names)) < len(ways):
        raise SetupError("Two of the functions would get one name here, so they can't be kept as two ways: rename one")
    options = ", skip_empty=True" * labels.skip_empty + (f", worse={json.dumps(labels.worse, ensure_ascii=False)}" if labels.worse else "") + (f", empty={labels.empty:g}" if labels.empty is not None else "") + (f", given={labels.given!r}" if labels.given else "") + (f", never_miss={json.dumps(labels.never_miss, ensure_ascii=False)}" if labels.never_miss else "") + (f", among_first={labels.among_first}" if labels.among_first else "") + (f", together={json.dumps(labels.together, ensure_ascii=False)}" if labels.together else "")
    folder.mkdir(parents=True)
    score = folder / "score.py"
    score.write_text(SCORE.format(title=newsolution.declarations.title(sid), cases=json.dumps(Path(os.path.relpath(labels.path.resolve(), folder.resolve())).as_posix(), ensure_ascii=False), expected=json.dumps(labels.expected, ensure_ascii=False), options=options,
                                  ways="\n".join(f'register("{sid}", "{name}", {json.dumps(place_of(w, config), ensure_ascii=False)})' for name, w in zip(names, ways))), encoding="utf-8")
    newsolution.create_kept(config, sid, score.relative_to(config.root).as_posix(), names)
    settings = config.root / "esoi.toml"
    text = settings.read_text(encoding="utf-8").rstrip("\n")
    if not config.code_paths:   # what the results measure: a change of it makes them stale
        files = sorted({place_of(w, config).rpartition(":")[0] for w in ways if ".py:" in place_of(w, config)})
        text = text.replace("records.template_version", f"code_paths = [{', '.join(json.dumps(f) for f in files)}]\nrecords.template_version", 1)
    if labels.scored:
        text += f"\n\n[balance.{component}]\nweights = {{ accuracy = 1 }}      # the score decides, so {'some mistakes count more than others' if labels.worse else f'an empty answer counts for {labels.empty:g}'}"
    if text != settings.read_text(encoding="utf-8").rstrip("\n"):
        settings.write_text(text + "\n", encoding="utf-8")
    paid = [f"{component}/{called}" for way, called in zip(ways, names) if way.spends]
    if paid:
        listed = ", ".join(map(json.dumps, paid))
        text = settings.read_text(encoding="utf-8")
        before_it, found, after = text.partition(next(iter(re.findall(r"(?m)^paid_arms\s*=\s*\[", text)), "\0"))
        settings.write_text(f"{before_it}{found}{listed}, {after}" if found else f"paid_arms = [{listed}]      # may cost money, so `esoi run --stale` runs them only with --include-paid\n{text}", encoding="utf-8")
    config = config_module.load(None)
    measuring = dataclasses.replace(config, paid_arms=[arm for arm in config.paid_arms if arm not in paid])      # every answer is there already, so this spends nothing
    for way, called in zip(ways, names):
        said: List[str] = []
        ALREADY.append(dict(way.told))      # answered a moment ago: asking again would cost the time, and maybe the money, a second time
        try:
            done = run_cli([component, "--impl", called, "--record", "--keep-going"], measuring, said.append)
        finally:
            ALREADY.pop()
        if done > 1:
            raise SetupError(f"{sid} is written, and {way.name} could not be measured: {said[-1] if said else 'no reason given'}")
    readme.write(config, registry_module.load(config), lambda line: None)      # the project's page shows the comparison at once
    why = f", because it is better. Your own code goes on calling what it calls: if that is {first.name}, change it there" if ways[0] is not first else ", because it was named first" if len(ways) > 1 else ""
    say(f"\nKept as {sid}, with {ways[0].name} as the one in use{why}. Written: {', '.join(sorted(rel for rel, stamp in own_files(config).items() if before.get(rel) != stamp))}"
        "; and .esoi_cache/, which only this machine needs and git ignores")
    say(f"Add examples to {labels.path.name} whenever you like, then {'measure what is new' if paid else 'measure all of it again'} and see which is ahead:\n  esoi run --stale{''.join(f' --include {arm}' for arm in paid)}\n  esoi leaderboard\nThe same command as now, without --keep, says it in plainer words and writes nothing.")
    say(f"To call the one in use from your code, whichever it is then:\n  from esoi import resolve\n  {component} = resolve({json.dumps(sid)})      # a function, called as yours are\nThat works in this folder and those below it. "
        "Elsewhere, set ESOI_ROOT to this folder.")
    if paid:
        say(f"{' and '.join(way.name for way in ways if way.spends)} used {' and '.join(dict.fromkeys(way.spends for way in ways if way.spends))}, which may cost money: paid_arms in esoi.toml lists {'it' if len(paid) == 1 else 'them'}, so "
            f"`esoi run --stale` alone leaves {'it' if len(paid) == 1 else 'them'} out. What was right is not asked again until the code changes. Free? Take {'it' if len(paid) == 1 else 'them'} out of that list.")
    return 0


def own_files(config) -> Dict[str, tuple]:
    """The files of the project that ESOI writes, each with its time and size."""
    found = [config.root / "esoi.toml", *config.structure.rglob("*"), *config.evaluation.rglob("*")]
    return {p.relative_to(config.root).as_posix(): (p.stat().st_mtime_ns, p.stat().st_size) for p in found if p.is_file() and "__pycache__" not in p.parts}


def place_of(way: Way, config) -> str:
    """The file and function of a way from the root of the project, or the installed module and function; empty when the file lies outside."""
    where, _, function = way.target.rpartition(":")
    file = file_of(where).resolve()
    if not file.is_file():
        return way.target
    return f"{file.relative_to(config.root.resolve()).as_posix()}:{function}" if file.is_relative_to(config.root.resolve()) else ""


def run_cli(functions: List[str], cases: str, expected: str, given: str = "", empty: Optional[float] = None, name: str = "", say: Callable[[str], None] = print, never_miss: str = "", among_first: int = 0, together: str = "", worse: str = "", skip_empty: bool = False) -> int:
    """``esoi compare FILE.py:FUNCTION ... --cases FILE.csv --expected COLUMN``. 0 when the comparison was made, whatever it says; 2 when it could not be."""
    sys.dont_write_bytecode = True      # not even a __pycache__ is left in the person's folder
    if empty is not None and not 0 <= empty < 1:
        raise SetupError(f"--empty is what an empty answer is worth between a wrong one (0) and a right one (1), not {empty:g}")
    if among_first < 0:
        raise SetupError(f"--among-first takes how many of the first answers count, such as 3, not {among_first}")
    labels = Labels(Path(cases), expected, tuple(c.strip() for c in given.split(",") if c.strip()), empty, never_miss, among_first, worse, together, skip_empty)
    labels = dataclasses.replace(labels, answers=columns_among(functions, labels))
    if labels.answers and labels.path.is_file() and labels.parts:
        raise SetupError(f"{' and '.join(labels.answers)} can't be compared with {expected}: a column holds one part of an answer. Compare the functions themselves, or one part at a time")
    if name and labels.answers:
        raise SetupError("Answers that stand in the table need no keeping, because comparing them calls nothing: add a line, and run the same command without --keep again")
    held = labels.cases()
    ways = [tried(*one, labels, held) for one in chosen(functions, labels.answers)]
    say("\n".join(report(ways, labels, held)))
    if name:
        if again := repeated(held):
            raise SetupError(f"Not kept yet: {again}, and a comparison that is kept counts each case as one of its own. {WHICH_IS_IT}")
        return keep(name, ways, labels, held, say)
    if costly := [way for way in ways if way.spends]:
        say(f"\n{' and '.join(way.name for way in costly)} used {' and '.join(dict.fromkeys(way.spends for way in costly))}, once for each example. If an answer costs money, write each function's answers into a column of their own in "
            f"{labels.path.name}: `esoi compare COLUMN COLUMN --cases {labels.path.name} --expected {quoted(expected)}` compares them as often as you like and calls nothing.")
    if labels.answers:
        say("\nNothing was written, and " + ("nothing was called" if len(labels.answers) == len(ways) else "the columns needed no call") + ". After you add an example, run the same command again")
        return 0
    say(f"\nNothing was written. To keep this and run it again when an example is added: the same command, which calls {'the function' if len(ways) == 1 else 'each function'} once more for each example, with --keep NAME")
    return 0
