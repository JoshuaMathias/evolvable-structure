"""How a metric reads on a specifications page: headed by the solution it measures, with a "Measured by" list and its parameters as one sub-list per method.

A metric's own name is its measuring solution's, so headed by that name every metric would read as the method ("Real measurement"). The section is headed
``Metric for <name of the solution it measures>`` instead, with the distinguishing part of the metric id appended in parentheses when that solution has several
metrics (the id after the solution's own, never a label made up), then a line with the metric id and a link to the measured solution, then the Record, then a
generated "Measured by" list (each measuring solution, linked, with this metric's one-line answer for it). The id line is what a reader of the page takes the
metric's id from, so editing the heading never renames the specification.

``parameters`` is never shown as a JSON line: a labelled sub-list per measuring solution, its name in bold and its id as a link, then ``Question:`` (the
measuring solution's application question, generated) and ``Answer:`` (the metric's answer, the part that is read back). A plain-text cell is the answer of its
one method. Standard library only.
"""
from __future__ import annotations

import json
import re
from typing import Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import measuring
from esoi.structure.intent_registry.tables import ids

HEADING_PREFIX = "Metric for "
ID_LABEL = "Metric id"
PARAMETERS = "parameters"
ONE_LINE_CHARS = 200
NO_FORMULA = "No formula is written yet"
FORMULA_COLUMNS = ("formula", "record")
ID_LINE = re.compile(r"^\s*\*\*Metric id\s*:?\*\*\s*:?\s*(\S+)")   # ``**Metric id:** x`` (written) or ``**Metric id**: x``
METHOD_ITEM = re.compile(r"^\s{0,1}[-*+]\s+\*\*(.+?)\*\*\s*(?:\(\s*(?:\[([^\]]+)\]\([^)]*\)|([^()\s]+))\s*\))?\s*$")
ANSWER_ITEM = re.compile(r"^\s+[-*+]\s+(?:\*\*Answer\s*:\*\*|Answer\s*:)\s*(.*)$", re.I)
QUESTION_ITEM = re.compile(r"^\s+[-*+]\s+(?:\*\*Question\s*:\*\*|Question\s*:)", re.I)


def measured_by(metric: Dict[str, str]) -> str:
    """The one solution a metric measures (``solution_ids``, or ``solution_id``): its id, or empty."""
    found = ids(metric.get(measuring.MEASURED) or metric.get("solution_id") or "")
    return found[0] if found else ""


def distinguishing_part(metric_id: str, solution_id: str) -> str:
    """What the id of a metric adds to its solution's: the id without ``metric-`` and without the solution id (``metric-route-a-request-cost`` of
    ``route-a-request`` is ``cost``); empty when the id adds nothing."""
    rest = metric_id[len("metric-"):] if metric_id.startswith("metric-") else metric_id
    if rest == solution_id:
        return ""
    if rest.startswith(solution_id + "-"):
        return rest[len(solution_id) + 1:]
    if rest.endswith("-" + solution_id):
        return rest[: -len(solution_id) - 1]
    return rest


def titles(metrics: List[Dict[str, str]], names: Dict[str, str]) -> Dict[str, str]:
    """``{metric id: section heading}`` for every metric that names a measured solution with a name; a metric without one keeps its id as its heading."""
    count: Dict[str, int] = {}
    for m in metrics:
        count[measured_by(m)] = count.get(measured_by(m), 0) + 1
    out: Dict[str, str] = {}
    for m in metrics:
        mid, sid = m.get("metric_id", "").strip(), measured_by(m)
        if not (mid and sid and names.get(sid)):
            continue
        part = distinguishing_part(mid, sid) if count[sid] > 1 else ""
        out[mid] = f"{HEADING_PREFIX}{names[sid]}" + (f" ({part})" if part else "")
    return out


def one_line(text: str) -> str:
    """The first sentence of an answer on one line, clipped."""
    flat = " ".join((text or "").split())
    first = re.split(r"(?<=[.!?])\s", flat, maxsplit=1)[0]
    return first if len(first) <= ONE_LINE_CHARS else first[: ONE_LINE_CHARS - 3].rstrip() + "..."


def id_line(metric: Dict[str, str], link: Callable[[str], str]) -> str:
    """The line after the heading: the metric id and a link to the solution it measures."""
    sid = measured_by(metric)
    return f"**{ID_LABEL}:** {metric.get('metric_id', '')}" + (f" · **Measures:** {link(sid)}" if sid else "")


def method_label(sid: str, names: Dict[str, str], link: Callable[[str], str]) -> str:
    return f"**{names.get(sid) or sid}** ({link(sid)})"


def formula_lines(metric: Dict[str, str]) -> List[str]:
    """The generated Formula line of a metric whose ``formula`` is empty (lines start ``>``: never read back): the legacy ``purpose`` or ``record`` text,
    else a plain statement that no formula is written yet."""
    text = one_line(metric.get("purpose", "")) or one_line(metric.get("record", "")) or NO_FORMULA
    return [f"> **Formula:** {text}", ""]


def measured_by_lines(metric: Dict[str, str], names: Dict[str, str], link: Callable[[str], str], purposes: Optional[Dict[str, str]] = None) -> List[str]:
    """The generated "Measured by" list: each measuring solution as a bold name, its link to the specification and its purpose (lines start ``>``: never
    read back). The metric's parameters for each method follow in the Parameters field."""
    rows = [f"> - **{names.get(sid) or sid}** ({link(sid)})" + (f": {(purposes or {})[sid]}" if (purposes or {}).get(sid) else "") for sid in measuring.measuring_ids(metric)]
    return ["> **Measured by:**", ">"] + rows + [""] if rows else []


def parameters_lines(metric: Dict[str, str], names: Dict[str, str], questions: Dict[str, str], link: Callable[[str], str]) -> List[str]:
    """The lines after ``**Parameters:**``: a sub-list per measuring solution, its Question (generated) and its Answer (the cell)."""
    answers = measuring.parameters_of(metric)
    out = [""]
    for sid in list(dict.fromkeys(measuring.measuring_ids(metric) + list(answers))):
        out += [f"- {method_label(sid, names, link)}", f"  - **Question:** {' '.join(questions.get(sid, measuring.APPLICATION_QUESTION).split())}",
                f"  - **Answer:** {' '.join(answers.get(sid, '').split())}"]
    return out


def page_form(metric: Dict[str, str]) -> str:
    """A metric's ``parameters`` as the page and the sync compare it: a JSON object ``{method id: answer}`` (a plain-text cell is the answer of its one
    method), empty when there is none, so the same answers compare equal however the cell was written."""
    answers = measuring.parameters_of(metric)
    return json.dumps(answers, ensure_ascii=False) if answers else ""


def parse_parameters(first: str, rest: List[str]) -> Tuple[str, List[str]]:
    """``(cell, problems)`` of a Parameters field read back: the Answer under each method, as the JSON object of ``page_form``."""
    out: Dict[str, str] = {}
    problems: List[str] = []
    current: Optional[str] = None
    last = ""
    for raw in rest:
        if not raw.strip():
            continue
        method = METHOD_ITEM.match(raw)
        answer = ANSWER_ITEM.match(raw)
        if method:
            current, last = (method.group(2) or method.group(3) or "").strip(), ""
            if not current:
                problems.append(f"the method `{method.group(1)}` of Parameters names no solution id in parentheses")
            else:
                out.setdefault(current, "")
        elif answer and current:
            last = current
            out[current] = answer.group(1).strip()
        elif QUESTION_ITEM.match(raw):
            last = ""
        elif last and not raw.lstrip().startswith(("-", "*", "+")):
            out[last] = f"{out[last]} {raw.strip()}".strip()
    if first.strip() and not out:
        problems.append("Parameters is a list of methods, each with its Answer (a plain-text answer belongs under its method)")
    cell = json.dumps({k: v for k, v in out.items() if v}, ensure_ascii=False) if any(out.values()) else ""
    return cell, problems


def id_in(line: str) -> str:
    """The metric id a ``**Metric id**: ...`` line gives, or empty."""
    found = ID_LINE.match(line)
    return found.group(1).strip() if found else ""


def heading_of(text: str, ident: str) -> Optional["re.Match[str]"]:
    """The ``###`` heading of the metric ``ident`` in a page's text, found by the ``**Metric id**`` line right after it; None when there is none."""
    for found in re.finditer(r"^### " + re.escape(HEADING_PREFIX) + r".*$", text, re.M):
        if any(id_in(line) == ident for line in text[found.end():].split("\n")[:6]):
            return found
    return None
