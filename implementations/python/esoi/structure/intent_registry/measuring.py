"""Measuring solutions: the solution that carries out a metric holds the metric's name, purpose and limitations.

The skill's Metric template (2026-12-15): "Metrics are carried out by solutions ... a metric is a specification that's tied to a particular solution, and the
metric's solution may be under a different intent hierarchy or the same intent." The metric's own fields are its record, cascading conditionals, switching tier
and expiration; the prompts for its name, purpose and limitations are customized fields of a SOLUTION used as a metric (the template rows of group
``measuring``). A metric therefore connects to:

* the one solution it measures (``solution_ids``, read as one id; ``solution_id`` is accepted as the same column), and
* the measuring solutions it sets parameters on (``measuring_solution_ids``), with its answers to each one's application question in ``parameters``: a JSON
  object ``{measuring solution id: answer}``, or plain text when there is one.

Every reader that wants a metric's name, purpose or limitations gets them from its measuring solution (``resolve``, applied when the registry loads) and falls
back to the metric row's own old columns when no measuring solution is set; ``legacy_text`` lists the metrics that still hold the text themselves (advisory S68),
and ``esoi migrate metrics`` (``migrate``) moves it. Standard library only.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Mapping, Optional, Set, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry.tables import ids, nearest_first, read_csv, read_header, write_csv

Row = Dict[str, str]
TEXT = ("name", "purpose", "limitations")   # the metric's old columns; now the measuring solution's fields
LINK = "measuring_solution_ids"
PARAMETERS = "parameters"
MEASURED = "solution_ids"
APPLICATION_QUESTION = "What do you measure, and what counts as success?"
CHOSEN = "measured (what is measured), success (what counts as success)"   # the parameters that question chooses
OLD_LIMITATIONS = "disadvantages"
# The fixed sentences an earlier migration wrote into every measuring solution it made, instead of words about the metric. They are found wherever they
# remain (advisory S68), so each measuring solution gets a real description, approach, measures of success and milestones, or names a way of measuring
# that already has them in ``measuring_solution_ids``.
PLACEHOLDER_APPROACH = "See the metric's record and cascading conditionals."
PLACEHOLDER_MILESTONE = "carries-out-metric"
PLACEHOLDERS = {
    "approach": re.compile(r"^\s*" + re.escape(PLACEHOLDER_APPROACH) + r"\s*$"),
    "description": re.compile(r"^\s*Carries out \S+( for \S+)?\.\s*$"),
    "measures_of_success": re.compile(r"^\s*\S+ is recorded for every implementation (of \S+|it measures)\.\s*$"),
    "milestones": re.compile(r"^\s*" + re.escape(PLACEHOLDER_MILESTONE) + r"\s*$"),
    "milestones_sentence": re.compile(r"\bis carried out and its result recorded\.|\"" + re.escape(PLACEHOLDER_MILESTONE) + r"\":"),
}


def placeholder_fields(solution: Row) -> List[str]:
    """The fields of a solution row that still hold one of the fixed sentences an earlier migration wrote (``PLACEHOLDERS``), in the order of that table."""
    return [key for key, pattern in PLACEHOLDERS.items() if pattern.search(solution.get(key) or "")]


def measuring_ids(metric: Row) -> List[str]:
    """The ids of the solutions that carry out the metric (its ``measuring_solution_ids``)."""
    return ids(metric.get(LINK, ""))


def measuring_set(metrics: Iterable[Row]) -> Set[str]:
    """Every solution id some metric names as carrying it out."""
    return {sid for m in metrics for sid in measuring_ids(m)}


def with_general_kinds(carried: Iterable[str], solutions: Mapping[str, Mapping[str, str]]) -> Set[str]:
    """``carried`` and every more general solution they specialize: a general way of measuring is of use through its narrower kinds, also when no metric names it directly."""
    return {one for sid in carried for one in nearest_first(sid, lambda at: ids(solutions.get(at, {}).get("specializes", "")))}


def parameters_of(metric: Row) -> Dict[str, str]:
    """``{measuring solution id: the metric's answer to its application question}``. A plain-text cell is the answer for the one measuring solution (or for
    the first, when several); a JSON object names each; an empty cell has none."""
    text = (metric.get(PARAMETERS) or "").strip()
    if not text:
        return {}
    if text.startswith("{"):
        try:
            found = json.loads(text)
        except json.JSONDecodeError:
            found = None
        if isinstance(found, dict):
            return {str(k): str(v) for k, v in found.items()}
    mine = measuring_ids(metric)
    return {mine[0]: text} if mine else {}


def holds_text(metric: Row) -> bool:
    """Whether the metric row still holds name, purpose or limitations itself (the old columns)."""
    return any((metric.get(k) or "").strip() for k in TEXT)


def text_of(owner: Row, key: str, adopted: Optional[Callable[[Row], Optional[Row]]]) -> str:
    """A measuring solution's ``name``, ``purpose`` or ``limitations``: its own, else, for a row that adopts a library's solution and leaves the field to
    the library, the ROOT library row's, the row the adoption chain ends at (``adopted`` reads it)."""
    own = (owner.get(key) or "").strip()
    if own or adopted is None or not (owner.get("adopts") or "").strip():
        return own
    source = adopted(owner)
    return (source.get(key) or "").strip() if source else ""


def resolve(metrics: List[Row], solutions: Iterable[Row], adopted: Optional[Callable[[Row], Optional[Row]]] = None) -> List[str]:
    """Give each metric that names a measuring solution its ``name``, ``purpose`` and ``limitations`` from the first measuring solution that has them, in place, so
    every reader of ``metric.get("purpose")`` sees one source; a measuring solution adopted from a library has the library's words (``adopted`` returns the
    library row of an adopting row), which fill only what the metric leaves empty: they say how anything is measured, not what this metric ensures. A metric with no measuring solution (or whose measuring solution leaves a field empty) keeps its own old text. Returns the
    ids of the metrics that held the text themselves before this (``legacy_text``)."""
    by_id = {s.get("solution_id", ""): s for s in solutions}
    held = [m.get("metric_id", "") for m in metrics if holds_text(m)]
    for metric in metrics:
        owners = [by_id[i] for i in measuring_ids(metric) if i in by_id]
        for key in TEXT:
            found = next((t for t in (text_of(o, key, None) for o in owners) if t), "")
            if not found and not (metric.get(key) or "").strip():      # a library's words for a general way of measuring never replace what this metric says it ensures
                found = next((t for t in (text_of(o, key, adopted) for o in owners) if t), "")
            if found:
                metric[key] = found
    return held


def more_than_one_measured(metrics: Iterable[Row]) -> List[Tuple[str, List[str]]]:
    """``(metric id, its measured solution ids)`` for each metric that lists more than one: the template says "the one Solution that it measures"."""
    return [(m.get("metric_id", ""), ids(m.get(MEASURED, ""))) for m in metrics if len(ids(m.get(MEASURED, ""))) > 1]


# ---- the migration ------------------------------------------------------------------------------------------------

@dataclass
class Plan:
    """What ``migrate`` did or would do, for a report and for tests."""
    migrated: int = 0
    created: int = 0
    reused: int = 0
    needs_author: List[str] = field(default_factory=list)   # ids of the new measuring solutions whose approach and milestones only their author can write
    lines: List[str] = field(default_factory=list)


def measuring_id(metric_id: str, taken: Set[str]) -> str:
    """The id of the measuring solution of a metric: its id with a leading ``metric-`` replaced by ``measure-`` (else ``measure-<metric id>``), made unique."""
    base = "measure-" + (metric_id[len("metric-"):] if metric_id.startswith("metric-") else metric_id)
    candidate, n = base, 2
    while candidate in taken:
        candidate, n = f"{base}-{n}", n + 1
    return candidate


def norm(text: str) -> str:
    return re.sub(r"\W+", " ", (text or "").lower()).strip()


def moved_marks(metric: Row, human: Set[str]) -> Set[str]:
    """The names of the old text columns the metric's ``human_written_fields`` lists, which move with the field."""
    return {n for n in human if n in TEXT}


def lower_first(text: str) -> str:
    return text[:1].lower() + text[1:] if text and not text[:2].isupper() else text


def derived_description(metric: Row) -> str:
    """The description a new measuring solution starts with: the metric's purpose and what it records, in the metric's own words (the template asks for the unique
    value that justifies the solution, which the author refines)."""
    purpose, record = (metric.get("purpose") or "").strip(), (metric.get("record") or "").strip().rstrip(".")
    return " ".join(part for part in (purpose, f"It records {lower_first(record)}." if record else "") if part)


def derived_measures_of_success(metric: Row, measured: str) -> str:
    """What indicates success for a new measuring solution: the metric's record, read for the solution it measures."""
    record = (metric.get("record") or "").strip().rstrip(".")
    if not record:
        return ""
    return f"A good value of: {lower_first(record)}." + (f" Measured on {measured}." if measured else "")


def new_solution(metric: Row, measured: str, taken: Set[str], header: List[str], today: str) -> Row:
    """The measuring solution a metric's text moves to. Its name, purpose and limitations are the metric's; its description and measures of success come from the
    metric's own record (and the solution it measures). Its approach and milestones are left empty for the author, because no wording of the metric's record can say
    how every way of carrying it out measures, or what its priorities are: the migration reports each such solution (``Plan.needs_author``) and the required-field
    checks keep it open until they are written."""
    mid = metric.get("metric_id", "")
    sid = measuring_id(mid, taken)
    row = {c: "" for c in header}
    human = {n.strip() for n in (metric.get("human_written_fields") or "").split(";") if n.strip()}
    row.update({
        "solution_id": sid, "name": metric.get("name", ""), "purpose": metric.get("purpose", ""), "limitations": metric.get("limitations", ""),
        "description": derived_description(metric), "measures_of_success": derived_measures_of_success(metric, measured),
        "application_question": APPLICATION_QUESTION, "parameters": CHOSEN,
        "human_written_fields": ";".join(sorted(moved_marks(metric, human))),
        "reviewed_by": (metric.get("reviewed_by", "") if moved_marks(metric, human) else f"ai {today}"),
    })
    return {c: row.get(c, "") for c in header}


def solution_header(header: List[str]) -> List[str]:
    """The header of ``solutions.csv`` with the columns a measuring solution needs (``limitations`` after ``milestones``, ``milestones_sentence`` last)."""
    out = list(header)
    if "limitations" not in out:
        out.insert(out.index("milestones") + 1 if "milestones" in out else len(out), "limitations")
    for column in ("milestones_sentence", "application_question", "parameters"):
        if column not in out:
            out.append(column)
    return out


def folder_plan(folder: Path, all_solutions: Set[str], measured_in: Dict[str, str], plan: Plan, apply: bool, today: str) -> None:
    """Migrate one folder: its ``metrics.csv`` rows that hold name, purpose or limitations and name no measuring solution yet."""
    path = Path(folder) / "metrics.csv"
    if not path.is_file():
        return
    metrics = read_csv(path)
    for metric in metrics:   # the metric's limitations before the skill renamed the field (fields.OLD_LIMITATIONS) is read as limitations
        if (metric.get(OLD_LIMITATIONS) or "").strip() and not (metric.get("limitations") or "").strip():
            metric["limitations"] = metric[OLD_LIMITATIONS]
    todo = [m for m in metrics if holds_text(m) and not measuring_ids(m)]
    solutions_path = Path(folder) / "solutions.csv"
    solutions = read_csv(solutions_path)
    header = read_header(path)
    s_header = solution_header(read_header(solutions_path)) if solutions_path.is_file() else []
    if not todo or not s_header:
        if todo and not s_header:
            plan.lines.append(f"{path}: {amount(len(todo), 'metric')} with a name, purpose or limitations, but the folder has no solutions.csv; add one or move them by hand")
        return
    for metric in todo:
        mid = metric.get("metric_id", "")
        measured = (ids(metric.get(MEASURED, "")) or [""])[0]
        same = next((s for s in solutions if norm(s.get("purpose", "")) and norm(s.get("purpose", "")) == norm(metric.get("purpose", ""))), None)
        if same is not None:
            sid = same["solution_id"]
            for key in ("name", "limitations"):
                if not (same.get(key) or "").strip():
                    same[key] = metric.get(key, "")
            plan.reused += 1
            plan.lines.append(f"{mid}: reuses {sid} (same purpose) as its measuring solution")
        else:
            row = new_solution(metric, measured, all_solutions, s_header, today)
            sid = row["solution_id"]
            all_solutions.add(sid)
            solutions.append(row)
            plan.created += 1
            plan.needs_author.append(sid)
            plan.lines.append(f"{mid}: name, purpose and limitations move to the new measuring solution {sid}")
        metric[LINK] = sid
        for key in TEXT + (OLD_LIMITATIONS,):
            if key in metric or key in TEXT:
                metric[key] = ""
        human = [n.strip() for n in (metric.get("human_written_fields") or "").split(";") if n.strip()]
        metric["human_written_fields"] = ";".join(n for n in human if n not in TEXT)
        plan.migrated += 1
    if not apply:
        return
    out_header = list(header)
    if LINK not in out_header:
        out_header.insert(out_header.index(MEASURED) + 1 if MEASURED in out_header else len(out_header), LINK)
    if all(not (m.get(k) or "").strip() for m in metrics for k in TEXT):
        out_header = [c for c in out_header if c not in TEXT + (OLD_LIMITATIONS,)]   # no metric holds the text any more: the columns go
    write_csv(path, out_header, metrics)
    write_csv(solutions_path, s_header, solutions)


def migrate(config, apply: bool = True, today: Optional[str] = None) -> Plan:
    """Move every metric's name, purpose and limitations to a measuring solution in the same folder (created, or reused when a solution there already has
    the same purpose), set the metric's ``measuring_solution_ids`` and drop the old columns. Idempotent: a metric that names a measuring solution is left
    alone, and a second run changes nothing. ``apply`` False only plans."""
    from esoi.structure.intent_registry import intents
    today = today or date.today().isoformat()
    plan = Plan()
    places = [folder for _, folder in intents.folders(config)]
    taken = {r.get("solution_id", "") for folder in places for r in read_csv(Path(folder) / "solutions.csv")} - {""}
    for folder in places:
        folder_plan(folder, taken, {}, plan, apply, today)
    return plan
