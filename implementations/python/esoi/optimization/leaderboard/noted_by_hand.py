"""Results a person notes by hand, for alternatives that aren't code: what happened at the market, which of two talks went better, how a mechanic felt.

``esoi attest SOLUTION ALTERNATIVE --result 0.8 --reason "WORDS"`` adds one row to the results log for each thing that happened. The rows are marked
``by hand`` (their ``sample``), under a component of their own (``<solution>_by_hand``), so they are never mixed with a program's runs. Beside the columns
every result has, a noted row keeps (``COLUMNS``) the metric and the words it had that day, the vision and the purpose it served then, the result as it was written (``26/30``), whether those are
separate answers, the line that was crossed, what else happened while it was used, and where or when it was tried.

Before a way is tried, three things are asked (``ASKED``, by ``esoi next``): who it is for and who decides, what must not happen to anyone, and how often it can be tried. The answers are
knowledge items of the solution, each beginning with its question's words.

This unit reads a result, the direction a metric's own words give, and the rows (``tries``). Which alternative is ahead, how sure that is and whether a
person has to decide is ``esoi.optimization.leaderboard.noted_standing``. Reading the log joins the rows of an alternative into one (``fold``), so every reader
of the log sees one result per alternative."""
from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import closed_answers
from esoi.terminal_text import quoted

MARK = "by hand"                        # the `sample`, `git_sha` and `cases_sha` of a noted row: no commit and no case file stands behind it
LOWER = MARK + ", lower is better"      # the `sample` when a person said that a smaller number is the better one; the newest said holds for the metric
HIGHER = MARK + ", higher is better"
DIRECTIONS = {LOWER: "lower", HIGHER: "higher"}
SUFFIX = "_by_hand"
COLUMNS = ["metric_id", "measures", "said", "each_separate", "crossed", "condition", "happened", "vision", "purpose", "by", "agreed_by", "formula", "kept", "replaced"]
STOOD_FOR = {"measures": "the metric was", "formula": "it was counted as", "vision": "the vision was", "purpose": "the purpose was"}   # what a result was noted under: when one of these is said otherwise later, it is set aside until a person confirms it
NOT_YET = "not written yet"             # kept with a result for the metric and its formula when there was none: writing them later changes what the number is, so it asks too
UNWRITTEN = {"measures": "no metric was written yet", "formula": "how it is counted wasn't written yet"}
WORDS = {"pass": 1.0, "passed": 1.0, "yes": 1.0, "in-between": 0.5, "fail": 0.0, "failed": 0.0, "no": 0.0}
SHARE, NUMBER = "share", "number"       # the kinds of result: how much went well, or an amount the metric counts
CURRENCY = "€$£¥"
AMOUNT = re.compile(rf"(?P<minus>[-−]?)\s*(?P<unit>[{CURRENCY}]?)\s*(?P<inner>[-−]?)(?P<digits>\d[\d.,]*\d|\d|[.,]\d+)\s*(?P<after>[{CURRENCY}]?)")
ONLY_THERE = " (ruled out only there)"   # ends the words of a line crossed at one place, when a person said that it rules the way out at that place and not everywhere
Row = Dict[str, str]


def component_of(solution_id: str) -> str:
    """The name a solution's hand-noted results stand under in the results log."""
    return solution_id.replace("-", "_") + SUFFIX


def is_noted(row: Optional[Row]) -> bool:
    """Whether a results row was noted by a person rather than recorded by a run."""
    return ((row or {}).get("sample") or "").startswith(MARK)


@dataclass(frozen=True)
class Result:
    """One result as it was said: its value, its kind (blank for a bare 0 or 1, which can be either), the two numbers of ``26/30`` and its currency sign."""
    value: float
    kind: str
    count: float = 0
    of: float = 0
    unit: str = ""


def readings(digits: str, mark: str = "") -> List[str]:
    """What written digits can say, as plain numbers: one where the dot and the comma can't be mistaken, or where ``mark`` says which of them stands before the decimals, two for one dot or comma before exactly three digits
    (``1.200``), and none for what is no number."""
    if re.fullmatch(r"\d+", digits):
        return [digits]
    signs = re.findall(r"[.,]", digits)
    last = digits.rfind(signs[-1])
    head, tail, other = digits[:last], digits[last + 1:], {".": ",", ",": "."}[signs[-1]]
    grouped = lambda text, sign: re.fullmatch(rf"[1-9]\d{{0,2}}(?:{re.escape(sign)}\d{{3}})+", text)  # noqa: E731
    if len(signs) == 1:
        thousand = bool(grouped(digits, signs[0]))
        plainly = f"{head}.{tail.rstrip('0') or '0'}" if tail.endswith("0") else f"{head}.{tail}0"      # one digit after the dot, or four, are no thousands
        return ([head + tail] if mark == other else [f"{head}.{tail}"] if mark == signs[0] else [head + tail, plainly]) if thousand else [f"{head or 0}.{tail}"] if tail else []
    if set(signs) == {signs[0]}:
        return [digits.replace(signs[0], "")] if grouped(digits, signs[0]) else []
    return [f"{head.replace(other, '')}.{tail}"] if tail and grouped(head, other) else []


def decimal_mark(said: str) -> str:
    """The sign that a number puts before its decimals, where that can't be mistaken; else blank."""
    found = re.search(r"\d[\d.,]*\d|[.,]\d+", said)
    signs = re.findall(r"[.,]", found[0]) if found else []
    if not signs or len(set(signs)) == 1 and len(signs) == 1 and len(readings(found[0])) != 1:
        return ""
    return {".": ",", ",": "."}[signs[0]] if len(signs) > 1 and len(set(signs)) == 1 else signs[-1]


def amount(text: str, mark: str = "") -> Optional[Tuple[float, str]]:
    """``(number, currency sign)`` of a number as people write it (``12000``, ``€5,200.50``, ``-40``), or None. ``Unclear`` for one that can be two."""
    found = AMOUNT.fullmatch(text.strip())
    if found is None or (found["minus"] and found["inner"]) or (found["unit"] and found["after"]) or not (can := readings(found["digits"], mark)):
        return None
    if len(can) > 1:
        raise Unclear(text.strip(), [text.strip().replace(found["digits"], one) for one in can])
    return (-float(can[0]) if found["minus"] or found["inner"] else float(can[0])), found["unit"] or found["after"]


class Unclear(ValueError):
    """A number that can be read as two, such as 1.200: ``can_be`` holds both, written so that they can't be mistaken."""

    def __init__(self, said: str, can_be: List[str]) -> None:
        super().__init__(f"{said} can be {' or '.join(can_be)}, so write it without a sign for the thousands")
        self.said, self.can_be = said, can_be


UNIT_WORDS = [("min", "mins", "minute", "minutes"), ("h", "hr", "hrs", "hour", "hours"), ("s", "sec", "secs", "second", "seconds"), ("day", "days"), ("night", "nights"), ("week", "weeks"), ("month", "months"), ("km", "kilometer", "kilometers", "kilometre", "kilometres"), ("mile", "miles"),
              ("m", "meter", "meters", "metre", "metres"), ("cm", "centimeter", "centimeters", "centimetre", "centimetres"), ("kg", "kilo", "kilos", "kilogram", "kilograms"), ("g", "gram", "grams"), ("l", "liter", "liters", "litre", "litres"), ("euro", "euros", "eur", "€"), ("dollar", "dollars", "usd", "$"), ("pound", "pounds", "gbp", "£"), ("times",)]


def without_unit(said: str, words: Optional[str]) -> str:
    """A number without the unit behind it ("34 min"), where the metric's words have that unit too, or where it was noted already (``words`` is None)."""
    found = re.fullmatch(r"([-−]?[\d.,]+)\s*([a-z]+)", said)
    unit = next((forms for forms in UNIT_WORDS if found and found[2] in forms), None)
    if unit is None:
        return said
    if words is not None and not any(re.search(rf"(?<!\w){re.escape(form)}(?!\w)", words.lower()) for form in unit):
        raise ValueError(f"“{said}” names a unit that the metric's words{f' (“{words}”)' if words else ''} don't name. If it is {found[1]} of what they count, write {found[1]}")
    return found[1]


def as_said(text: str) -> str:
    """A result as it is kept: ``8 out of 10`` is ``8/10``."""
    return re.sub(r"(?<=\d) (?:out )?of (?=\d)", "/", " ".join((text or "").strip().split()))


def of_value(value: float, unit: str = "") -> Result:
    """The result that a number alone says."""
    return Result(value, NUMBER, unit=unit) if unit or not 0 <= value <= 1 else Result(value, "" if value in (0, 1) else SHARE)


def read_result(text: str, mark: str = "", words: Optional[str] = None) -> Result:
    """How it went: ``pass``, ``fail`` or ``in-between``, a share (``0.8``, ``80%``, ``8/10``) or the number the metric counts. ``ValueError`` says what is accepted, and ``Unclear`` that a number can be two, unless ``mark`` says which sign
    stands before the decimals. ``words`` are the metric's, for a number with its unit behind it."""
    said = as_said(text).lower()
    if said in WORDS:
        return Result(WORDS[said], SHARE)
    refused = ValueError(f"--result says how it went: pass, fail, in-between, a share such as 0.8, 80% or 8/10, or the number the metric counts, such as 45, 12000 or €5200; not {text!r}")
    if "/" in said:
        parts = [amount(p, mark) for p in said.split("/")]
        if len(parts) != 2 or None in parts or any(p[1] for p in parts) or parts[1][0] <= 0 or not 0 <= parts[0][0] <= parts[1][0]:
            raise refused
        return Result(parts[0][0] / parts[1][0], SHARE, parts[0][0], parts[1][0])
    found = amount(without_unit(said.removesuffix("%"), words), mark)
    if found is None or (said.endswith("%") and found[1]):
        raise refused
    return Result(found[0] / 100, SHARE) if said.endswith("%") else of_value(*found)


def figure(value: float, unit: str = "") -> str:
    """A number that can't be mistaken, with no sign for the thousands: ``5360``, ``4.15``, ``-€40``."""
    size = abs(value)
    places = 0 if size == round(size) else 1 if size >= 100 else 2 if size >= 1 else 3 if size >= 0.01 else 6
    shown = f"{size:.{places}f}"
    shown = shown.rstrip("0").rstrip(".") if "." in shown else shown
    return f"{'-' if value < 0 and shown != '0' else ''}{unit}{shown}"


def percent(value: float) -> str:
    return f"{figure(round(value * 100, 1))}%"


# Which way counts as better, in the metric's own words

SHARES = re.compile(r"\b(share|percent\w*|proportion|rate|fraction|whether|how often|how well)\b|%")
COUNTS = re.compile(r"(?:the |total |average )*(?:(?:number|count|amount) of\b|how (?:many|much)\b|(?:days?|nights?|evenings?|weeks?|hours?|minutes?|times|errors?|mistakes?|falls|crashes|accidents?|"
                    r"complaints?|incidents?|injuries|customers?|members?|patients?|people|guests?|sales|orders?|calls?|visits?|pages?|words|lessons?|jobs?|items?|steps|attempts|tries|"
                    r"dollars?|euros?|pounds?)\b)")
DOUBTFUL = re.compile(r"\b(costs?|los[ts]|loss(?:es)?|losing|fewer|less|errors?|mistakes?|complaints?|accidents?|injur\w+|harm\w*|hurt|fell|falls?|died|deaths?|fail\w*|"
                      r"missed|late|delays?|refus\w+|waste\w*|quit|dropped|sick\w*|locked out|excluded|debts?|unpaid)\b")
TURNED = re.compile(r"\b(not|no|nobody|none|without|avoid\w*|sav(?:ed|ing|ings)|prevent\w*|recover\w*|cover\w*|after|cut|reduc\w+|less|fewer|never|per cost|weight)\b")


def direction_in_words(text: str) -> Tuple[str, bool]:
    """``(which way is better, whether the words leave doubt)``: ``lower`` or ``higher`` when the metric's words end by saying it ("fewer is better"), else blank. The doubt is true when they
    speak of better in any other way or name something that is usually bad, so that a person has to say it even for a share."""
    said, found = " ".join((text or "").lower().split()), closed_answers.read("better", text).meaning
    return found, not found and (re.search(r"\bbetter\b", said) is not None or DOUBTFUL.search(said) is not None)


def may_be_turned(text: str) -> bool:
    """Whether the words name something usually bad or hold a word that turns them round ("bookings where nobody comes"), so that a share of it may be how much went wrong."""
    said = " ".join((text or "").lower().replace("’", "'").split())
    return direction_in_words(said)[1] or TURNED.search(said) is not None or "n't" in said


MEASURED = r"(?:milli|micro|nano|centi|deci|kilo|mega)?(?:degrees?|volts?|amperes?|amps?|watts?|met(?:er|re)s?|grams?|lit(?:er|re)s?|newtons?|pascals?|hertz|joules?|ohms?)"
ALSO_IN = (r"(?:(?:milli|micro|nano)?seconds?|minutes?|hours?|days?|inch(?:es)?|feet|miles?|ounces?|tonnes?|tons?|gallons?|decibels?|celsius|fahrenheit|kelvin|euros?|dollars?|pounds?|cents?|"
           r"°?[cfk]|[mckµu]?m|[mkµu]?g|[mc]?l|[mµun]?s|[mkµu]?v|ma|k?w|kwh|k?pa|k?hz|db|ppm|mmhg|min|h|usd|eur|gbp|[€$£¥])")
UNITS = re.compile(rf"\b{MEASURED}\b|\bin (?:{MEASURED}|{ALSO_IN})(?![\w'-])|\((?:in )?(?:{MEASURED}|{ALSO_IN})\)")


def counts_in_words(text: str) -> bool:
    """Whether a metric's words say that it counts something ("Days crashed afterwards", "Number of calls") or name a unit ("Temperature error in C"), so that a bare 0, 0.1 or 1 is a
    plain number and neither a share nor pass or fail."""
    said = " ".join((text or "").lower().split())
    return (COUNTS.match(said) is not None or UNITS.search(said) is not None) and SHARES.search(said) is None


PASS_OR_FAIL = re.compile(r"^(?:the )?(?:average )?(?:share|percent\w*|proportion|fraction)\b|^whether\b|\b(?:pass(?:es|ed)?|pass or fail|yes or no|success rate)\b")


def plainly_pass_or_fail(text: str) -> bool:
    """Whether a metric's words say plainly that it is how much went well: a share, or whether something passed, of nothing that is usually bad and with no word that turns it round ("nobody",
    "without"). Only then is a number read as one without asking: of any other metric nobody but a person knows whether a bigger number is better, or whether a bare 0 is a count or a failure."""
    said = " ".join((text or "").lower().split())
    return PASS_OR_FAIL.search(said) is not None and TURNED.search(said) is None and DOUBTFUL.search(said) is None


def says_how_it_went(said: str) -> bool:
    """Whether a result was written as a word, ``pass`` or ``fail``, which says by itself which way is better."""
    return " ".join((said or "").lower().split()) in WORDS


def bare(said: str) -> bool:
    """Whether a result was written as a number and nothing more: neither a word, nor a percentage, nor so many of so many."""
    try:
        return amount(without_unit(as_said(said).lower(), None)) is not None
    except Unclear:
        return True


# The rows

@dataclass(frozen=True)
class Try:
    """One noted row: how one try of an alternative went."""
    impl: str
    date: str
    result: Result
    said: str
    each: bool = False
    crossed: str = ""
    condition: str = ""
    reason: str = ""
    metric_id: str = ""
    measures: str = ""
    direction: str = ""
    happened: str = ""
    vision: str = ""
    purpose: str = ""
    formula: str = ""
    by: str = ""          # who noted it, which for a crossed line is who raised it
    taken_back: str = ""  # who raised the line as crossed and who took that back, in words
    kept: bool = False    # a person said that nothing happened that must not

    @property
    def only_there(self) -> bool:
        """Whether the crossed line rules the way out only where it happened."""
        return bool(self.condition) and self.crossed.endswith(ONLY_THERE)

    @property
    def values(self) -> List[float]:
        """What this try adds to the comparison: one value, or one for each separate answer."""
        if self.each and self.result.of:
            return [1.0] * int(self.result.count) + [0.0] * int(self.result.of - self.result.count)
        return [self.result.value]


def last_in_words(one: Try) -> str:
    """One result as a sentence for a page: how it went, its day and what happened."""
    said = {"pass": "it went well", "fail": "it didn't go well", "in-between": "in between"}.get(one.said.lower(), one.said)
    return f"{said} on {one.date}" + (f": {one.reason}" if one.reason and one.reason != one.said else "") + (f". It crossed a line: {one.crossed}" if one.crossed else "")


def try_of(row: Row) -> Optional[Try]:
    """The try a noted row holds, or None for a line edited by hand that no longer holds one number (its two copies of the result disagree, or it holds none)."""
    try:
        value = float(row.get("passed") or "")
        said = (row.get("said") or "").strip()
        result = read_result(said) if said else of_value(value)
    except Unclear as unclear:      # it was settled when it was noted, and the number beside it says which it is
        result = next((one for one in map(read_result, unclear.can_be) if math.isclose(one.value, value, rel_tol=1e-6)), None)
        if result is None:
            return None
    except ValueError:
        return None
    if not math.isfinite(value) or not math.isclose(result.value, value, rel_tol=1e-6, abs_tol=1e-9):
        return None
    return Try(row.get("impl", ""), row.get("date", ""), result, said or figure(value), (row.get("each_separate") or "") == "yes", (row.get("crossed") or "").strip(),
               " ".join((row.get("condition") or "").lower().split()), (row.get("details") or "").strip(), (row.get("metric_id") or "").strip(),
               (row.get("measures") or "").strip(), DIRECTIONS.get((row.get("sample") or "").strip(), ""),
               (row.get("happened") or "").strip(), (row.get("vision") or "").strip(), (row.get("purpose") or "").strip(),
               (row.get("formula") or "").strip(), (row.get("by") or "").strip(), (row.get("taken_back") or "").strip(), (row.get("kept") or "") == "yes")


def went_well(one: Try) -> bool:
    """Whether a try worked: at least half of a share. An amount says neither, since what it counts is for the comparison to judge (``way_in_use``)."""
    if one.result.kind != SHARE:
        return False
    if says_how_it_went(one.said):
        return one.result.value > 0.5
    return one.result.value <= 0.5 if one.direction == "lower" else one.result.value >= 0.5


def everywhere(row: Row) -> Row:
    """The row with the words of its crossed line alone, without whether it rules the way out only there."""
    return {**row, "crossed": (row.get("crossed") or "").removesuffix(ONLY_THERE)}


def same_note(one: Row, other: Row) -> bool:
    """Whether a row repeats an earlier one to say more about it (separate answers, a crossed line, where it was): the same try, said again."""
    told = ("impl", "date", "said", "details", "metric_id", "measures")
    more = ("each_separate", "crossed", "condition", "happened", "kept")
    differs = any((one.get(k) or "") != (other.get(k) or "") for k in more)
    one, other = everywhere(one), everywhere(other)
    return bool(one.get("said")) and all((one.get(k) or "") == (other.get(k) or "") for k in told) and differs and all(not (one.get(k) or "") or (one.get(k) or "") == (other.get(k) or "") for k in more)


def corrects(one: Row, other: Row) -> bool:
    """Whether a row takes back what an earlier one said about cause: the same result of the same day, with the crossed line now only something that happened, or the other way round."""
    if not one.get("said") or any((one.get(k) or "") != (other.get(k) or "") for k in ("impl", "date", "said", "metric_id")):
        return False
    one, other = everywhere(one), everywhere(other)
    return any((one.get(a) or "") and not (other.get(a) or "") and plain(one.get(a) or "") == plain(other.get(b) or "") for a, b in (("crossed", "happened"), ("happened", "crossed")))


def lifts(one: Row, other: Row) -> bool:
    """Whether a row takes back a line that an earlier one said was crossed, wholly or by saying that it rules the way out only where it happened."""
    narrower = (one.get("crossed") or "") and not (one.get("crossed") or "").endswith(ONLY_THERE) and (other.get("crossed") or "").endswith(ONLY_THERE) and same_note(one, other)
    return bool((one.get("crossed") or "") and not (other.get("crossed") or "") and corrects(one, other)) or bool(narrower)


def may_lift(raised_by: str, by: str, agreed: List[str], owners: List[str]) -> bool:
    """Whether ``by`` may take back a line that ``raised_by`` said was crossed: whoever raised it, or all the owners together (``agreed`` names the others). With no name on it and no
    owner recorded nobody can be asked, so anyone may."""
    said = {name.strip().casefold() for name in [by, *agreed] if name.strip()}
    if raised_by.strip():
        return raised_by.strip().casefold() == by.strip().casefold() or bool(owners) and {o.casefold() for o in owners} <= said
    return {o.casefold() for o in owners} <= said


def lifted(rows: List[Row], row: Row) -> Optional[Row]:
    """The earlier row whose crossed line a new one takes back: one that the same person raised comes first."""
    found = [r for r in rows if lifts(r, row)]
    return next((r for r in found if (r.get("by") or "").casefold() == (row.get("by") or "").casefold()), found[0] if found else None)


def told_again(rows: List[Row], row: Row) -> List[Row]:
    """The rows with a new one added: it replaces the note it repeats or corrects, and keeps the reason and the condition it doesn't say again. A crossed line stays when neither whoever
    raised it nor the owners together (``agreed_by``) took it back."""
    old = lifted(rows, row)
    if old is not None and (old.get("by") or "") and (old.get("by") or "").casefold() != (row.get("by") or "").casefold() and not (row.get("agreed_by") or ""):
        return rows + [row]
    old = old or next((r for r in rows if corrects(r, row)), None)
    if old is not None:
        row = {**row, **{k: old.get(k) or "" for k in ("details", "condition", "each_separate") if not (row.get(k) or "")}}
        if lifts(old, row):
            row["taken_back"] = f"{old.get('by') or 'someone who gave no name'} had said it was crossed, and {row.get('agreed_by') or row.get('by') or 'someone who gave no name'} took that back"
    elif row.get("crossed") and (first := next((r for r in rows if r.get("crossed") and same_note(r, row)), None)) is not None:
        row = {**row, "by": first.get("by") or row.get("by") or ""}   # said again with more about it: who raised it stays the same
    return [r for r in rows if r is not old and not same_note(r, row)] + [row]


def fold(impls: Dict[str, List[Row]]) -> Dict[str, List[Row]]:
    """The rows of one component with each alternative's hand-noted rows joined into its newest one: ``cases`` counts them, ``tries`` holds each row and
    ``balanced`` is their average (turned round when a person said that lower is better). Other rows stay as they are."""
    if not any(is_noted(r) for rows in impls.values() for r in rows):
        return impls
    spoken = [r for rows in impls.values() for r in rows if (r.get("sample") or "").strip() in DIRECTIONS]
    lower = bool(spoken) and max(spoken, key=lambda r: int(r.get("line") or 0))["sample"].strip() == LOWER
    out: Dict[str, List[Row]] = {}
    for impl, rows in impls.items():
        mine: List[Row] = []
        for row in (r for r in rows if is_noted(r) and try_of(r) is not None):
            mine = told_again(mine, row)
        others = [r for r in rows if not is_noted(r)]
        if mine:
            numbers = [v for r in mine for v in try_of(r).values]
            mean = sum(numbers) / len(numbers)
            others.append({**mine[-1], "cases": str(len(numbers)), "passed": f"{sum(numbers):.12g}", "balanced": f"{-mean if lower else mean:.12g}", "sample": MARK,
                           "tries": json.dumps(mine), "details": "; ".join(r["details"].strip() for r in mine if (r.get("details") or "").strip())})
        if others:
            out[impl] = others
    return out


def joined(config: Any, solution_id: str) -> Dict[str, Row]:
    """Each alternative's joined hand-noted row for a solution, whatever words it was noted under; empty when nobody noted one."""
    from esoi.optimization.leaderboard.results_log import all_results
    found = all_results(config.results_path).get(component_of(solution_id), {})
    return {impl: rows[-1] for impl, rows in found.items() if rows and is_noted(rows[-1])}


def any_noted(config: Any) -> bool:
    """Whether the project's results log holds a note by a person yet."""
    from esoi.optimization.leaderboard.results_log import all_results
    return any(is_noted(r) for impls in all_results(config.results_path).values() for rows in impls.values() for r in rows)


def tries(config: Any, solution_id: str) -> List[Try]:
    """Every noted try of a solution's alternatives, in the order they were written down."""
    rows = [r for row in joined(config, solution_id).values() for r in json.loads(row["tries"])]
    return [try_of(r) for r in sorted(rows, key=lambda r: int(r.get("line") or 0))]


# What is asked before a way is tried

ASKED = {"who": "Who it is for and who decides", "never": "What must not happen to anyone", "often": "How often it can be tried"}
SKIPPED = ("", "skip", "skipped")
#: The words that say which question a claim answers, in what stands before its first ":" or "?". Nobody has to repeat the question word for word.
KNOWN_BY = {"who": r"\bwho\b.*\b(?:for|decides?)\b", "never": r"\b(?:must|may|should|shall) ?(?:not|never|n['’]?t)\b.*\bhappen|\bmustn['’]?t happen|\bnever happen", "often": r"\bhow (?:often|many times)\b",
            "separate": r"\bseparate events?\b", "alike": r"\bsame conditions?\b", "harm": r"\b(?:it|this|that) happen(?:ed)? with\b", "went": r"^how it went with .+ on \d{4}-\d\d-\d\d$", "left": r"^left open$", "done": r"^done$"}
LEAD = re.compile(r"\s*([^:?]{3,160}?)\s*(?:\?+\s*:?|:)\s*(.*)", re.DOTALL)


def question_of(claim: str) -> Tuple[str, str, str]:
    """``(the key of the question that a claim answers, the words before the answer, the answer)``; blanks for a claim that answers none."""
    found = LEAD.match(" ".join((claim or "").split()))
    key = next((k for k, words in KNOWN_BY.items() if re.search(words, found[1].lower())), "") if found else ""
    return (key, found[1], found[2].strip().rstrip(".")) if key else ("", "", "")


def said_about(config: Any, solution_id: str, key: str) -> List[Tuple[str, str, str]]:
    """Each answer to one question about a solution, in the order given: the words before it, the answer (blank when it was skipped) and its day."""
    from esoi.structure.intent_registry.tables import ids
    from esoi.understanding.solution_consideration import knowledge
    out = []
    for item in knowledge.rows(config):
        at, lead, said = question_of(item.get("claim") or "")
        if at == key and solution_id in ids(item.get("solution_ids", "")) and (item.get("status") or "active") == "active":
            out.append((lead, "" if closed_answers.apart(said)[0].strip().lower() in SKIPPED else said, (item.get("recorded") or "")[:10]))
    return out


def answers(config: Any, solution_id: str) -> Dict[str, str]:
    """What was answered to each question of ``ASKED`` for a solution, by its key; blank for one that was skipped, and no key for one nobody has answered. Several things that must not happen
    are all kept; of the others the newest answer holds."""
    found = {key: [said for _, said, _ in said_about(config, solution_id, key)] for key in ASKED}
    return {key: "; ".join(dict.fromkeys(closed_answers.words_of(one) for one in said if one and closed_answers.read(key, one).meaning not in ("none", "unknown"))) if key == "never" else said[-1] for key, said in found.items() if said}


def unread(config: Any, solution_id: str) -> Tuple[str, str]:
    """``(the key, the words)`` of an answer to ``ASKED`` that fits no form ESOI can take, so that its meaning is asked for; blanks when there is none."""
    for key in ("never", "often"):
        said = [one for _, one, _ in said_about(config, solution_id, key)]
        for one in said if key == "never" else said[-1:]:
            if one and not closed_answers.read(key, one).meaning:
                return key, one
    return "", ""


CHANGED = "WHAT YOU CHANGE SO THAT IT CAN'T HAPPEN AGAIN"


def changed_way(solution_id: str, name: str) -> List[str]:
    """What to do beside stopping. Whether somebody was harmed is for people to say, so both cases are named."""
    return ["If somebody was harmed, don't go on with it in any form before whoever answers for it has looked. If nobody was, and it can be done without that, add the changed way beside it:",
            f"esoi new implementation {solution_id} {quoted(f'{name}, {CHANGED}')} --apply"]


# The notes and version control

def key_of_row(row: Row) -> Tuple[Tuple[str, str], ...]:
    return tuple(sorted((k, v) for k, v in row.items() if k and v))


def committed_notes(config: Any) -> List[Row]:
    """The hand-noted rows of the results log as it was last committed; none without version control."""
    import csv
    import subprocess
    try:
        done = subprocess.run(["git", "show", f"HEAD:./{config.results_path.relative_to(config.root).as_posix()}"], cwd=config.root, capture_output=True)
    except (OSError, ValueError):   # no git here, or a log kept outside the project
        return []
    text = done.stdout.decode("utf-8-sig", errors="replace") if done.returncode == 0 else ""
    return [r for r in csv.DictReader(text.splitlines(keepends=True)) if is_noted(r)] if MARK in text else []


def changed_since_commit(config: Any) -> List[str]:
    """Each hand-noted result that was changed or removed since the log was last committed, in words. Git is the audit trail of what people note, so ``esoi check`` names them."""
    from collections import Counter
    from esoi.structure.intent_registry.tables import read_csv
    before = committed_notes(config)
    if not before:
        return []
    now = [r for r in read_csv(config.results_path) if is_noted(r)]
    kept = Counter(key_of_row(r) for r in now)
    old_keys = Counter(key_of_row(r) for r in before)
    fresh = [r for r in now if key_of_row(r) not in old_keys]
    out = []
    for row in before:
        key = key_of_row(row)
        if kept[key] > 0:
            kept[key] -= 1
            continue
        name = f"{(row.get('component') or '').removesuffix(SUFFIX).replace('_', '-')}, {row.get('impl')}: {row.get('said') or row.get('passed')} on {row.get('date')}"
        new = next((r for r in fresh if all((r.get(k) or "") == (row.get(k) or "") for k in ("component", "impl", "date"))), None)
        if new is None:
            out.append(f"{name} was removed")
            continue
        fresh.remove(new)
        parts = [f"{word} from “{row.get(k) or 'nothing'}” to “{new.get(k) or 'nothing'}”" for k, word in (("said", "the result"), ("passed", "the number counted"), ("details", "the reason"), ("crossed", "the crossed line"),
                 ("happened", "what happened"), ("condition", "where"), ("measures", "the metric's words")) if (row.get(k) or "") != (new.get(k) or "")]
        out.append(f"{name} was changed: " + ("; ".join(parts) or "another column of its line"))
    return out


# The words a result was noted under

def plain(text: str) -> str:
    """A metric's words without what changes nothing: case, spacing and the final full stop."""
    return " ".join((text or "").lower().split()).rstrip(".")


def words_of(metric: Row) -> str:
    """What a metric measures, in its own words."""
    return " ".join((metric.get("purpose") or metric.get("name") or "").split()).rstrip(".")


def digest(words: str, what: str = "") -> str:
    """A short name for some words; for words that weren't written yet, one for each of ``STOOD_FOR`` (``what``)."""
    return "words-" + hashlib.sha256((f"{what} {NOT_YET}" if words == NOT_YET else plain(words)).encode("utf-8")).hexdigest()[:8]


def was_said(what: str, words: str) -> str:
    """What one of ``STOOD_FOR`` was, in words: ``the metric was “hours slept”``."""
    return UNWRITTEN[what] if words == NOT_YET else f"{STOOD_FOR[what]} “{words}”"


def stands_for(loaded: Any, solution_id: str, metric: Row, visions: Dict[str, str]) -> Dict[str, str]:
    """What a result of a solution noted today is about: the metric's words and its formula (``NOT_YET`` where there is none), the vision it serves (``visions`` by intent) and the solution's purpose, by the keys of ``STOOD_FOR``."""
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    return {"measures": words_of(metric) or NOT_YET, "formula": " ".join((metric.get("formula") or "").split()) or NOT_YET, "vision": " ".join(visions.get(row.get("intent_id", ""), "").split()), "purpose": " ".join((row.get("purpose") or "").split())}


def visions_of(config: Any) -> Dict[str, str]:
    """The vision each intent serves: its own, else that of the nearest intent above that has one."""
    from esoi.structure.intent_registry import intents
    tree = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    found: Dict[str, str] = {}
    for ident in tree:
        at, seen = tree.get(ident), set()
        while at is not None and not (at.row.get("vision_statement") or "").strip() and at.intent_id not in seen:
            seen.add(at.intent_id)
            at = tree.get(at.parent)
        found[ident] = (at.row.get("vision_statement") or "").strip() if at is not None else ""
    return found


def said_otherwise(one: Try, today: Dict[str, str]) -> Dict[str, str]:
    """``{what: its words when the try was noted}`` for each of ``STOOD_FOR`` that is said otherwise today. Empty also when the words weren't kept, and for a vision or a purpose that is written for the first time."""
    return {what: was for what in STOOD_FOR if (was := getattr(one, what)) and today.get(what) and plain(was) != plain(today[what])}


def changed_since(config: Any, component: str, one: Try, today: Dict[str, str]) -> Dict[str, str]:
    """What is said otherwise since the try was noted (``said_otherwise``) and no person confirmed since (``esoi attest``). Empty when the try counts."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.attest import covered_base
    return {what: was for what, was in said_otherwise(one, today).items() if covered_base(config, component, one.impl, digest(was, what)) != digest(today[what], what)}
