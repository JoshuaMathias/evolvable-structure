"""A declarative check for case-driven evaluations: a case names a ``kind`` and its ``args``; the solution
returns a dict; the case's ``expect`` is a small set of checks on that dict, so no scorer holds a per-case
branch and a new case is data only.

A solution that returns a plain value (true or false, a number, text, a list) is expected as that value: ``"expect": true``,
``"expect": 4.2``, ``"expect": "Hello"``. Values are compared as themselves: ``true`` is not the text ``"True"``. The checks below read
a plain value under the key ``value`` (and its text under ``text``), so ``{"approx": {"value": [4.2, 0.1]}}`` allows a tolerance.

``expect`` keys (all optional):
  eq            {key: value}   output[key] must equal value exactly (or ``eq: value``, the whole answer)
  has           {key: [item]}  output[key] (a list) must contain every item
  any_of        {key: [[item]]} output[key] (a list) must hold at least one item of every group (several records are
                               equally right for one need, e.g. a problem and its ideal)
  contains      [str]          output["text"] must contain every string
  not_contains  [str]          output["text"] must contain none of them
  max_len       int            len(output["text"]) must not exceed it
  min_len       int            len(output["text"]) must reach it
  approx        {key: [value, tolerance]}   numeric output[key] within tolerance of value
  at_most       {key: number}  numeric output[key] must not exceed the number (a time or size budget)
"""
from __future__ import annotations

import json
from typing import Any, Callable, Dict, List


KEYS = ("eq", "has", "any_of", "contains", "not_contains", "max_len", "min_len", "approx", "at_most")
#: What a value is called to a person, by the name of its type: plain text, so a kept answer can be compared with this table (a type itself can't be).
KINDS = {"bool": "true or false", "int": "a number", "float": "a number", "str": "text", "list": "a list", "dict": "an object", "NoneType": "nothing"}


def plain(value: Any) -> Any:
    """A value as a case file can hold it: a tuple is a list."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return {k: plain(v) for k, v in value.items()} if isinstance(value, dict) else value


def same(got: Any, want: Any) -> bool:
    """Whether an answer equals what the case expects, each as itself: true is neither 1 nor the text "True"."""
    got, want = plain(got), plain(want)
    if isinstance(got, list) and isinstance(want, list):
        return len(got) == len(want) and all(same(a, b) for a, b in zip(got, want))
    if isinstance(got, dict) and isinstance(want, dict):
        return got.keys() == want.keys() and all(same(got[k], want[k]) for k in want)
    return isinstance(got, bool) == isinstance(want, bool) and got == want


def value_problems(got: Any, want: Any) -> List[str]:
    """The problem with a whole answer, saying what kind each is and how the case is written."""
    if same(got, want):
        return []
    said = f"expected {want!r}, got {got!r}"
    returned, wanted = KINDS.get(type(plain(got)).__name__, type(got).__name__), KINDS.get(type(want).__name__, "another kind")
    if returned != wanted:
        said += f" ({wanted} expected, {returned} returned)"
        try:
            said += f'; if the answer is right, write "expect": {json.dumps({"eq": plain(got)} if isinstance(got, dict) else plain(got))}'
        except (TypeError, ValueError):
            said += "; return a value a case file can hold: true or false, a number, text, a list or an object"
    return [said]


def collection_problems(out: Dict[str, Any], expect: Dict[str, Any]) -> List[str]:
    """Problems with the output's values and lists: ``eq``, ``has`` and ``any_of``."""
    problems = [f"{key}: expected {want!r}, got {out.get(key)!r}" for key, want in (expect.get("eq") or {}).items() if out.get(key) != want]
    return problems + list_problems(out, expect)


def list_problems(out: Dict[str, Any], expect: Dict[str, Any]) -> List[str]:
    """Problems with the output's lists: items it must hold (``has``) and groups of which it must hold one item (``any_of``)."""
    problems: List[str] = []
    for key, wanted in (expect.get("has") or {}).items():
        problems.extend(f"{key} lacks {item!r}" for item in wanted if item not in (out.get(key) or []))
    for key, groups in (expect.get("any_of") or {}).items():
        have = out.get(key) or []
        problems.extend(f"{key} holds none of {group!r}" for group in groups if not any(item in have for item in group))
    return problems


def text_problems(text: str, expect: Dict[str, Any]) -> List[str]:
    """Problems with the output's text: ``contains``, ``not_contains``, ``max_len`` and ``min_len``."""
    problems = [f"text lacks {sub!r}" for sub in expect.get("contains") or [] if sub not in text]
    problems += [f"text must not contain {sub!r}" for sub in expect.get("not_contains") or [] if sub in text]
    if "max_len" in expect and len(text) > expect["max_len"]:
        problems.append(f"text is {len(text)} chars, ceiling {expect['max_len']}")
    if "min_len" in expect and len(text) < expect["min_len"]:
        problems.append(f"text is {len(text)} chars, floor {expect['min_len']}")
    return problems


def number_problems(out: Dict[str, Any], expect: Dict[str, Any]) -> List[str]:
    """Problems with the output's numbers: ``approx`` and ``at_most``."""
    problems: List[str] = []
    for key, (want, tol) in (expect.get("approx") or {}).items():
        got = out.get(key)
        if not isinstance(got, (int, float)) or abs(got - want) > tol:
            problems.append(f"{key}: expected {want} within {tol}, got {got!r}")
    for key, ceiling in (expect.get("at_most") or {}).items():
        got = out.get(key)
        if not isinstance(got, (int, float)) or got > ceiling:
            problems.append(f"{key}: {got!r} is over the ceiling {ceiling}")
    return problems


def check(out: Any, expect: Dict[str, Any]) -> List[str]:
    """The list of problems (empty means the case passed)."""
    if not isinstance(expect, dict):   # the answer itself: "expect": true
        return value_problems(out, expect)
    if expect and not any(k in expect for k in KEYS):   # nothing here would be checked, so a wrong answer would pass
        return [f"the case's expect holds no check ({', '.join(map(str, expect))}); write the answer itself, such as \"expect\": true, or one of: {', '.join(KEYS)}"]
    if "eq" in expect and not isinstance(expect["eq"], dict):
        return value_problems(out, expect["eq"]) + check(out, {k: v for k, v in expect.items() if k != "eq"})
    if not isinstance(out, dict):   # a plain value: read under `value`, and as text under `text`
        eq = dict(expect.get("eq") or {})
        whole = [eq.pop(k) for k in ("value", "text") if k in eq and not (k == "text" and same(str(out), eq[k]))]
        eq.pop("text", None)
        unknown = [f'{k}: the function returned {out!r}, which has no part named {k!r}; write "expect": {json.dumps(v, default=str)}' for k, v in eq.items()]
        rest = {k: v for k, v in expect.items() if k != "eq"}
        return [p for want in whole for p in value_problems(out, want)] + unknown + (check({"text": str(out), "value": out}, rest) if rest else [])
    if not expect.get("eq") and "eq" in expect:   # `eq: {}`: the whole answer is an empty object, or no part is named
        expect = {k: v for k, v in expect.items() if k != "eq"}
    return collection_problems(out, expect) + text_problems(str(out.get("text", "")), expect) + number_problems(out, expect)


def score_kind_case(fn: Callable[[str, dict], Any], case: Dict[str, Any]) -> Dict[str, Any]:
    """Run ``fn(kind, args)`` for one case and compare to ``expect``. Used by every case-driven scorer."""
    try:
        out = fn(case.get("kind", "run"), case["args"])
    except Exception as exc:  # a solution that raises where the contract says "degrade" fails the case
        if type(exc).__name__ == "BudgetExceeded":  # the call budget aborts the run; it is not a failed case
            raise
        return dict(ok=False, got=case.get("kind", "run"), note=f"raised {type(exc).__name__}: {exc}")
    problems = check(out, case["expect"]) if "expect" in case else [f'the case has no "expect": write the answer it should give; it returned {out!r}']
    return dict(ok=not problems, got=case.get("kind", "run"), note="ok" if not problems else "; ".join(problems))


def pass_counts(rows: List[Dict[str, Any]], missing: Any = None) -> Dict[Any, tuple]:
    """``(passed, total)`` per ``got`` value of the scored rows (a row with no ``got`` is counted under ``missing``)."""
    kinds: Dict[Any, tuple] = {}
    for r in rows:
        k = r.get("got") or missing
        p, t = kinds.get(k, (0, 0))
        kinds[k] = (p + bool(r.get("ok")), t + 1)
    return kinds


def aggregate_by_kind(rows: List[Dict[str, Any]]) -> str:
    """``kind: passed/total`` per case kind, so a weak area shows in the headline."""
    kinds = pass_counts(rows, "?")
    return ", ".join(f"{k} {p}/{t}" for k, (p, t) in sorted(kinds.items()))
