"""ALTERNATIVE labelled-cases: each answer of a function is held against the label of its case, and is right, wrong or empty.

The cases are a CSV file, one column of which holds the label. ``esoi compare`` uses this for two functions without any setup, and ``labelled`` gives the ``score.py`` of a component the same check, so
that what was compared once is measured the same way when it is kept."""
from __future__ import annotations

import csv
import inspect
import json
import math
import os
import re
import unicodedata
from dataclasses import dataclass, field
from decimal import Decimal
from functools import cached_property
from pathlib import Path
from typing import Any, Callable, Collection, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import amount, word

RIGHT, WRONG, EMPTY, FAILED = "right", "wrong", "empty", "error"
SEPARATORS = {",": "a comma", ";": "a semicolon", "\t": "a tab"}
TRUTHS = ("true", "false")
NUMBER = re.compile(r"[+-]?(0|[1-9]\d*)?(\.\d*)?([eE][+-]?\d+)?")      # not one with zeros in front: that is a code, such as 007
DASHES = re.compile("[\u2010-\u2015\u2212]")
MEANT = re.compile(r"[^\W_]|(?<=\d)[^\w\s](?=\d)|(?<![^\W\d_])-|-(?!\w)|[+<>=~±≤≥≠$€£¥]")      # what an answer means: letters, digits, what stands between two digits, and signs, but no hyphen that joins words
WHICH_IS_IT = "If they are separate cases, give each line its own value in a column called id. If one example was copied, take the copies out"
OTHERWISE = ", which is only written otherwise"
LISTS = ("Python's list", "Python's tuple")      # as ``kind_of`` says them
NOT_RIGHT = "not right where"
BETWEEN = " | "      # between the parts of an answer of several columns
FEW_GROUPS = 5      # so many values or fewer name kinds of cases, such as a school or a country, and not who or what a few cases come from
MARKS = ("gate", "heldout")      # columns that say what a case is for, and are never an input unless they are named
NOT_INPUT = ("id", "gate", "heldout", "stratum")      # columns that say something about the case, unless a function asks for one by name


ALREADY: List[Dict[str, Tuple[bool, Any, Any, float]]] = []      # what `esoi compare --keep` was answered a moment ago, by the input: (an error, the answer or the error, what was seen, seconds)


def asked_as(inputs: Dict[str, str]) -> str:
    return json.dumps(inputs, sort_keys=True, ensure_ascii=False)


@dataclass(frozen=True)
class Labels:
    """How a file of cases is read and its answers judged: the column with the label, the columns that go to the function (default: found by its parameters), and what an empty answer is worth
    beside a wrong one (0) and a right one (1); without it an empty answer counts as wrong does."""
    path: Path
    expected: str
    given: Tuple[str, ...] = ()
    empty: Optional[float] = None
    never_miss: str = ""      # the right answer that may never be missed: each of its cases must pass
    among_first: int = 0      # of an answer that is a list, how many of the first ones may hold the right one; 0: a list is an answer like any other
    worse: str = ""      # how many times a usual mistake some mistakes count: silence=speech:10,music=speech:3
    together: str = ""      # the column that says which cases belong together, such as the day of an hour
    skip_empty: bool = False      # whether an empty right answer means that nobody knows it, so the line is left out, and not that none is right
    answers: Tuple[str, ...] = ()      # the columns that hold answers given before, which are compared like a function's
    left_out: List[int] = field(default_factory=list, compare=False)      # the lines with only empty cells, once the cases are read

    @cached_property
    def parts(self) -> Tuple[str, ...]:
        """The columns of an answer of several parts, such as ``street,number,postcode``; empty for the usual one column."""
        found = tuple(c.strip() for c in self.expected.split(",") if c.strip())
        return found if len(found) > 1 and self.expected not in self.header() else ()

    def header(self) -> List[str]:
        """The columns as a comma would part them, which is enough to find one whose own name holds a comma."""
        if not self.path.is_file():
            return []
        with open(self.path, newline="", encoding="utf-8-sig", errors="replace") as file:
            first = file.readline()
        return [cell.strip() for sign in SEPARATORS for cell in next(csv.reader([first], delimiter=sign), [])]

    def given_parts(self, answer: Any) -> Optional[List[Any]]:
        """The parts of an answer in the order of the columns: by their names where it has them (a dict, an object), else by their place (a tuple or a list as long); None where it is nothing of that form."""
        if isinstance(answer, Mapping):
            return [answer.get(part) for part in self.parts] if any(part in answer for part in self.parts) else None
        if any(hasattr(answer, part) for part in self.parts):
            return [getattr(answer, part, None) for part in self.parts]
        return list(answer) if isinstance(answer, (list, tuple)) and len(answer) == len(self.parts) else None

    def read(self, answer: Any) -> Any:
        """An answer of several parts as the one text it is shown as; any other as it is."""
        found = self.given_parts(answer) if self.parts and answer is not None else None
        return answer if found is None else joined([as_text(part) for part in found])

    def right_parts(self, answer: Any, expect: str) -> List[bool]:
        """Which parts of an answer are right."""
        found = self.given_parts(answer) or [None] * len(self.parts)
        return [judge(one, cell) == RIGHT for one, cell in zip(found, expect.split(BETWEEN) if expect else [""] * len(self.parts))]

    def cases(self) -> List[Dict[str, Any]]:
        """The cases of the file, a line each; ``SetupError`` names the line or the column that can't be used. ``repeats`` says that an earlier line is the same."""
        from esoi.optimization.leaderboard import gate_cases
        from esoi.optimization.measurement_harness.case_loading import case_rows, marked
        from esoi.optimization.measurement_harness.run_errors import SetupError
        if not self.path.is_file():
            raise SetupError(f"There is no file {self.path}, which holds the examples")
        self.left_out.clear()
        rows = case_rows(self.path, self.path.name, needs_id=False, separator=self.separator(), left_out=self.left_out)
        if not rows:
            raise SetupError(f"{self.path.name} has no examples")
        columns = [c for c in rows[0] if c]
        if self.together and (self.together not in columns or self.together == self.expected):
            raise SetupError(f"{self.path.name} has no column {self.together!r} that could say which lines belong together; it has {', '.join(columns)}")
        wanted = self.parts or (self.expected,)
        if twice := next((c for c in wanted if c in self.given), ""):
            raise SetupError(f"The column {twice} holds the right answers, so it can't be given to the functions too. To judge an answer by a rule of your own, give each case a score: \"When a case is more than right or wrong\" in docs/how-to/apply-with-tools.md. For a list with the right one among the first: --among-first 3")
        out, seen, met = [], {}, set()
        for row in rows:
            if short := next((c for c in (*wanted, *self.given) if row[c] is None), ""):
                raise SetupError(f"{self.path.name} has a line without a cell for {short}: {', '.join(v for v in row.values() if v)}. Leave the cell empty, with its separator, if no answer is right")
            inputs = {c: row[c] or "" for c in columns if c not in wanted and c not in self.answers and (c not in (*MARKS, self.together) or c in self.given)}
            cells = [as_text(row[c]) for c in wanted]
            if self.parts and any(BETWEEN in cell for cell in cells):
                raise SetupError(f"{self.path.name} has a cell with {BETWEEN!r} in it: {next(cell for cell in cells if BETWEEN in cell)}. An answer of several parts is shown with this sign between them, so it can't be in one")
            expect, asked = joined(cells), self.shown(list(inputs))
            if self.skip_empty and not all(cells):
                continue
            name = row.get("id") or " | ".join(inputs[c] for c in asked) or "(nothing)"
            marks = {column: column not in self.given and marked(row, column, f"{self.path.name}, example {name}") for column in MARKS}
            marks["gate"] = marks["gate"] or bool(self.never_miss) and judge(self.never_miss, expect) == RIGHT
            if marks["gate"]:      # a result lists the gate cases that failed with this sign between them
                name = name.replace(gate_cases.SEPARATOR, ",")
            seen[name] = seen.get(name, 0) + 1
            same = (row.get("id"), *(inputs[c] for c in asked), expect)
            out.append({"id": name if seen[name] == 1 else f"{name} ({seen[name]})", "args": inputs, "expect": expect, **marks, "repeats": same in met, **({"together": row[self.together]} if self.together and row[self.together] else {}), **({"answers": {c: row[c] or "" for c in self.answers}} if self.answers else {})})
            met.add(same)
        if self.never_miss and not any(judge(self.never_miss, case["expect"]) == RIGHT for case in out):
            raise SetupError(f"No line of {self.path.name} has {self.never_miss} in the column {self.expected}, so there is nothing that --never-miss could hold to")
        if not out:
            raise SetupError(f"No line of {self.path.name} has a right answer in the column {self.expected}, so with --skip-empty none is left to compare")
        kinds = {alike(case["expect"]) for case in out}
        if unknown := next((one for pair in self.weights for one in pair if one and one not in kinds), ""):
            raise SetupError(f"--worse names {unknown}, and no line of {self.path.name} has it in the column {self.expected}, which holds {', '.join(sorted(kinds - {''})[:6])}. To say that any wrong answer costs more than an empty one, use --empty: 0.667 where it costs three times as much (1 - 1/3)")
        if not any(case["expect"] for case in out):
            raise SetupError(f"The column {self.expected} is empty in every line of {self.path.name}, so there is no right answer to compare with")
        return out

    def shared_column(self, taken: Collection[str]) -> str:
        """A column that seems to say which lines belong together, such as the customer of a message: no function takes it (``taken``), and several lines share a value of it, of which there are many. Else ''."""
        from esoi.optimization.measurement_harness.case_loading import case_rows
        if self.together:
            return ""
        rows = case_rows(self.path, self.path.name, needs_id=False, separator=self.separator(), left_out=[])
        for column in [c for c in rows[0] if c and c not in (*taken, *self.given, *self.answers, *(self.parts or (self.expected,)), *NOT_INPUT)]:
            values = [row[column].strip() for row in rows if (row[column] or "").strip()]
            kinds = len(set(values))
            if len(values) > 0.9 * len(rows) and max(FEW_GROUPS, len(values) / 5) < kinds <= 0.9 * len(values) and not all(NUMBER.fullmatch(one) for one in values):
                return column
        return ""

    def separator(self) -> str:
        """What stands between the cells: the one sign with which the header has the columns that are asked for."""
        from esoi.optimization.measurement_harness.run_errors import SetupError
        try:
            header = next(iter(self.path.read_bytes().decode("utf-8-sig").splitlines()), "")
            read = {sign: [cell.strip() for cell in next(csv.reader([header], delimiter=sign), [])] for sign in SEPARATORS}
        except (UnicodeDecodeError, csv.Error):      # the reader of the whole file says what is wrong
            return ","
        wanted = self.parts or (self.expected,)
        fits = [sign for sign, cells in read.items() if {*wanted, *self.given} <= set(cells)]
        sign = max(fits or read, key=lambda one: len(read[one]))
        cells = read[sign]
        if missing := next((c for c in (*wanted, *self.given) if c not in cells), ""):
            raise SetupError(f"{self.path.name} has no column {missing!r}; it has {', '.join(cells) or 'no line'} (read with {SEPARATORS[sign]} between the cells; a comma, a semicolon and a tab can be read)")
        if twice := next((c for c in cells if c and cells.count(c) > 1), ""):
            raise SetupError(f"{self.path.name} has two columns called {twice}, so nobody can tell which one is meant: rename one")
        return sign

    def shown(self, columns: List[str]) -> List[str]:
        """The columns that are the input of a case, for a person."""
        return list(self.given) or [c for c in columns if c != self.expected and c not in NOT_INPUT]

    def call(self, fn: Callable, inputs: Dict[str, str]) -> Any:
        """What the function answers for one case. A function that ends the program raises an error like any other."""
        positional, named = self.arguments(fn, inputs)
        try:
            answer = fn(*positional, **named)
        except SystemExit as ends:
            raise RuntimeError(f"it ends the program (exit code {ends.code or 0})") from ends
        if inspect.isawaitable(answer) or inspect.isgenerator(answer):
            if hasattr(answer, "close"):
                answer.close()
            raise TypeError(f"it gives back {type(answer).__name__} that has to be run first, and not an answer")
        return answer

    def arguments(self, fn: Callable, inputs: Dict[str, str]) -> Tuple[List[str], Dict[str, str]]:
        """How a case is handed over: the columns named with ``given`` in their order, else the columns called as the parameters are, else the only column there is."""
        from esoi.optimization.measurement_harness.run_errors import SetupError
        name = f"{getattr(fn, '__name__', 'function')}()"
        left = self.shown(list(inputs))
        try:
            taken = inspect.signature(fn).parameters.values()
        except (TypeError, ValueError):      # written in another language, so nobody can say what it takes
            return [inputs[c] for c in left], {}
        needed = [p.name for p in taken if p.default is p.empty and p.kind not in (p.VAR_POSITIONAL, p.VAR_KEYWORD)]
        if self.given:
            try:
                inspect.signature(fn).bind(*self.given)
            except TypeError as error:
                raise SetupError(f"{name} takes {amount(len(needed), 'input')} ({', '.join(needed) or 'none'}), and --input gives {len(self.given)} ({', '.join(self.given)})") from error
            return [inputs[c] for c in self.given], {}
        single = [p for p in taken if p.kind is not p.VAR_KEYWORD]
        if needed and all(one in inputs for one in needed) and not any(p.kind is p.POSITIONAL_ONLY for p in taken):
            return [], {p.name: inputs[p.name] for p in taken if p.name in inputs}
        if len(needed or single[:1]) == 1 and len(left) == 1 and not any(p.kind is p.KEYWORD_ONLY and p.name in needed for p in taken):
            return [inputs[left[0]]], {}
        there = f"{name} takes {', '.join(needed) or 'nothing'}, and {self.path.name} has {', '.join(left) or 'no other column'}"
        most = sum(p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD) for p in taken)
        if len(needed) <= len(left) <= most or any(p.kind is p.VAR_POSITIONAL for p in taken) and left:
            raise SetupError(f"{there}: say which columns to give it, in order, with --input {word(','.join(left))}")
        if not needed or len(needed) > len(left):
            raise SetupError(f"{there}: each thing it takes needs a column of its own")
        which = "the column that holds it" if len(needed) == 1 else f"the {len(needed)} columns that hold them, in this order,"
        raise SetupError(f"{there}: name {which} with --input {','.join(['COLUMN'] * len(needed))}. If no column holds {'it' if len(needed) == 1 else 'them'}, as in a list of games that two versions played, see "
                         "\"When two versions play each other\" in docs/how-to/apply-with-tools.md")

    def judge(self, answer: Any, expect: str) -> str:
        """``judge``, where a list of answers, as of a search, is right when one of its first ones is."""
        if self.parts and (found := self.given_parts(answer)) is not None:
            return RIGHT if all(self.right_parts(answer, expect)) else WRONG if any(map(as_text, found)) else EMPTY
        if not self.among_first or not isinstance(answer, (list, tuple)):
            return judge(answer, expect)
        if not answer:
            return judge(None, expect)
        return RIGHT if any(judge(one, expect) == RIGHT for one in answer[:self.among_first]) else WRONG

    @cached_property
    def weights(self) -> Dict[Tuple[str, str], float]:
        """``{(the right answer, the one given): how many usual mistakes it counts for}``, from ``worse``."""
        from esoi.optimization.measurement_harness.run_errors import SetupError
        found = {}
        for part in filter(None, map(str.strip, self.worse.split(","))):
            pair, _, times = part.rpartition(":")
            right, sign, given = pair.partition("=")
            try:
                weight = float(times)
            except ValueError:
                weight = -1
            if not (sign and right.strip() and math.isfinite(weight) and weight >= 0):
                raise SetupError(f"--worse says how many times a usual mistake one counts, as RIGHT=GIVEN:TIMES, such as silence=speech:10 for a silence that is called speech; {part!r} is not of that form")
            found[(alike(right), alike(given))] = weight
        return found

    @property
    def scored(self) -> bool:
        return self.empty is not None or bool(self.worse)

    def worth(self, outcome: str, expect: str = "", said: str = "") -> float:
        """What an answer counts: 1 when it is right, 0 for the worst mistake there is and for an error, and the others between them."""
        most = max([1.0, *self.weights.values()])
        if outcome in (RIGHT, FAILED):
            return float(outcome == RIGHT)
        usual = 1 - self.weights.get((alike(expect), alike("" if outcome == EMPTY else said)), 1.0) / most
        return usual + (1 - usual) * (self.empty or 0.0) if outcome == EMPTY else usual


def alike(text: str) -> str:
    """An answer as it is looked up among the mistakes that count more."""
    text = as_text(text)
    return text.lower() if text.lower() in TRUTHS else text


def joined(cells: Sequence[str]) -> str:
    """The parts of an answer as one text, and nothing where all of them are empty."""
    return BETWEEN.join(cells) if any(cells) else ""


def repeated(cases: List[Dict[str, Any]]) -> str:
    """How many lines repeat an earlier one, and which, or ''."""
    found = [case["id"] for case in cases if case["repeats"]]
    return f"{amount(len(found), 'line')} there {'repeats' if len(found) == 1 else 'repeat'} an earlier one ({', '.join(found[:3])}{' and others' if found[3:] else ''})" if found else ""


def judge(answer: Any, expect: str) -> str:
    """Whether an answer is right, wrong or empty, beside the cell with the right one. None, a missing number (NaN) and a text of spaces are no answer, which is right where the cell is empty. Text has to
    be the same letter by letter, without the spaces around it; TRUE, True and true are the same; a number counts by its value, so 1 is 1.0."""
    answer = plain(answer)
    said, expect = as_text(answer), as_text(expect)
    if said == expect or said.lower() == expect.lower() and said.lower() in TRUTHS or is_number(answer) and same_number(answer, expect):
        return RIGHT
    return WRONG if said else EMPTY


def plain(answer: Any) -> Any:
    """A number or a truth value of a package such as numpy as Python's own; anything else as it is."""
    return answer.item() if type(answer).__module__ == "numpy" and getattr(answer, "ndim", 1) == 0 else answer


def as_text(answer: Any) -> str:
    """An answer or a cell as it is compared and shown."""
    answer = plain(answer)
    if answer is None or isinstance(answer, float) and math.isnan(answer) or str(type(answer).__name__) in ("NAType", "NaTType"):
        return ""
    return unicodedata.normalize("NFC", str.__str__(answer) if isinstance(answer, str) else str(answer)).strip()      # a letter with its accent, written either way


def is_number(answer: Any) -> bool:
    return isinstance(answer, (int, float, Decimal)) and not isinstance(answer, bool)


def same_number(answer: Any, expect: str) -> bool:
    """Whether a number is the one in the cell. Whole numbers are compared exactly, also when one side is 3.0; others without what a computer's rounding adds, at most a billionth of the number and a millionth in all."""
    if not expect.strip("+-.") or not NUMBER.fullmatch(expect):
        return False
    if Decimal(str(answer)) == Decimal(expect):
        return True
    if isinstance(answer, int) or not math.isfinite(answer) or float(answer).is_integer() and expect.lstrip("+-").isdigit():
        return False
    said, wanted = float(answer), float(expect)
    return abs(said - wanted) <= max(4 * math.ulp(wanted), min(1e-6, 1e-9 * abs(wanted)))


COMMAS = re.compile(r"[-+]?\d+(,\d+)+")      # 2,1 or 1,234,567
THOUSANDS = re.compile(r"[-+]?\d{1,3}(,\d{3})+")


def kind_of(answer: Any) -> str:
    """What an answer or a cell is, for a comparison of the two: a text that reads as a number or a truth value counts as one, because a cell is always text. Empty for no answer."""
    said = as_text(answer)
    if not said:
        return ""
    if not isinstance(plain(answer), (str, bool, int, float, Decimal)):
        return f"Python's {type(answer).__name__}"
    return "a truth value" if said.lower() in TRUTHS else "a number" if NUMBER.fullmatch(said) or amounts(said) and COMMAS.fullmatch(said) or is_number(plain(answer)) else "a text"


def amounts(text: str) -> set:
    """The numbers a text may stand for: 2,1 is 2.1, and 1,234 is 1.234 or 1234, as the country has it."""
    if COMMAS.fullmatch(text):
        return {float(text.replace(",", mark)) for mark, meant in ((".", text.count(",") == 1), ("", THOUSANDS.fullmatch(text))) if meant}
    try:
        return {float(text)}
    except ValueError:
        return set()


def almost(answer: str, expect: str) -> bool:
    """Whether a wrong answer is only written otherwise than the right one: other capitals, spaces or punctuation, or another way to write one number (8 for 8.0, 7 for 007, 2.1 for 2,1). What
    the meaning counts: a minus, a plus or another symbol, and what stands between two digits, so 21 for 2,1 is wrong. A hyphen that joins words doesn't."""
    if (one := amounts(answer)) and (other := amounts(expect)):
        return bool(one & other)
    one, other = (MEANT.findall(DASHES.sub("-", text.casefold())) for text in (answer, expect))
    return bool(one) and one == other


def labelled(score_file: str, cases: str, expected: str, empty: Optional[float] = None, given: Tuple[str, ...] = (), never_miss: str = "", among_first: int = 0, together: str = "", worse: str = "", skip_empty: bool = False) -> Tuple[Callable, Callable, Callable, Callable]:
    """``load_cases, score_case, adapt, aggregate`` for the ``score.py`` of a component, whose ``__file__`` is ``score_file`` and from whose folder ``cases`` is found."""
    labels = Labels(Path(os.path.normpath(Path(score_file).parent / cases)), expected, given, empty, never_miss, among_first, worse, together, skip_empty)

    def load_cases() -> List[Dict[str, Any]]:
        from esoi.optimization.measurement_harness.run_errors import SetupError
        cases = labels.cases()
        if said := repeated(cases):      # results that are kept count each case as one of its own, so a copy would make a lead look surer than it is
            raise SetupError(f"{labels.path.name}: {said}. {WHICH_IS_IT}. Nothing was measured")
        return cases

    def score_case(fn: Callable, case: Dict[str, Any]) -> Dict[str, Any]:
        answer = fn("label", case["args"])
        outcome = labels.judge(answer, case["expect"])
        said = as_text(labels.read(answer))
        otherwise = OTHERWISE if outcome == WRONG and almost(said, case["expect"]) else ""
        wrong = [part for part, right in zip(labels.parts, labels.right_parts(answer, case["expect"])) if not right] if labels.parts and outcome == WRONG else []
        otherwise = f" ({', '.join(wrong)} wrong)" * bool(wrong) + otherwise
        return {"ok": outcome == RIGHT, "got": said, "note": f"{outcome}: expected {case['expect'] or 'nothing'}, got {said or 'nothing'}{otherwise}", **({"score": labels.worth(outcome, case["expect"], said)} if labels.scored else {})}

    def adapt(target: Callable, meter: Any) -> Callable:
        def answer(kind: str, inputs: Dict[str, str]) -> Any:
            held = ALREADY[-1].pop(asked_as(inputs), None) if ALREADY else None
            if held is None:
                return labels.call(target, inputs)
            from esoi.optimization.measurement_harness.seen_inputs import WATCHED
            failed, said, seen, seconds = held
            meter.waited += seconds
            if seen.spends:
                meter.record()
            if WATCHED:
                WATCHED[-1].take(seen)
            if failed:
                raise said
            return said
        return answer
    adapt.counts_calls = False      # it hands the meter on to nobody, so what the function calls inside isn't seen

    def aggregate(rows: List[Dict[str, Any]]) -> Dict[str, int]:
        said = [str(row.get("note") or "").partition(":")[0] for row in rows]
        failed = sum(one.startswith("raised ") for one in said)
        otherwise = sum(str(row.get("note") or "").endswith(OTHERWISE) for row in rows)
        return {**{outcome: said.count(outcome) for outcome in (RIGHT, WRONG, EMPTY)}, **({FAILED: failed} if failed else {}), **({"wrong only as it is written": otherwise} if otherwise else {}), **by_kind(rows)}

    def by_kind(rows: List[Dict[str, Any]]) -> Dict[str, int]:
        """How many were not right of each right answer, where there are only a few: a missed fault and a false alarm are one failed case each, and not the same."""
        asked = {case["id"]: case["expect"] for case in labels.cases()}
        kinds = sorted({said for said in asked.values() if said})
        return {f"{NOT_RIGHT} {labels.expected} is {kind}": sum(asked.get(str(row.get("id"))) == kind and not row["ok"] for row in rows) for kind in kinds} if 1 < len(kinds) <= 3 else {}

    return load_cases, score_case, adapt, aggregate
