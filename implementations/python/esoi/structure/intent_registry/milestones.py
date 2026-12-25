"""Structured milestones: a solution's priorities in order, each with a key, the owner's own words, the metric and tier or value it stands for, and when it was met.

The skill's definition (Solution, *Milestones*): a solution's priorities in order, from the intent owner's perspective; each is a value or tier of one or more
metrics (not necessarily the authoritative one), with an optional end condition, whether and when it was met, and an optional target completion time. Milestones
are how an intent owner or delegate knows what to do next; tasks stay outside ESOI and refer to a milestone by its id (``<solution id>#<key>``).

The form follows the one cascading conditionals already use (``esoi.optimization.leaderboard.cascade_stages``): the ``milestones`` cell is the ordered list,
each item a key with its short parameters in brackets, joined by `` > ``; the owner's words are one JSON cell per field keyed by milestone key
(``milestones_sentence``, ``milestones_end_condition``; ``esoi.structure.intent_registry.edges``)::

    tier-two [metric=metric-fidelity@tier-2 | met=2026-10-26] > real-system [metric=metric-fidelity@tier-3 | target=2027-02-01] > people

* ``key``: lowercase letters, digits and hyphens, unique in the solution, never changed when the list is reordered.
* ``metric``: one or more ``<metric id>``, ``<metric id>@tier-<N|final>`` or ``<metric id>@value-<text>`` joined by ``,``. Optional until someone (often an AI) translates the
  sentence into metrics and tiers; the text of a value holds no ``,``, ``|``, ``>``, ``[`` or ``]``.
* ``met``: the date (``2026-10-26``) or date and minute (``2026-10-26T14:30``) it was reached; absent while it is not.
* ``target``: the planned completion, a date or a date and minute. Never an end condition: a missed target usually leaves the milestone a priority.
* ``archived``: the date its end condition occurred; the milestone is then no longer a priority.
* ``sentence``: what is true when it is reached, in the owner's words. ``end_condition`` (optional): the circumstance or date at which it stops being a priority.

A cell that is not this form (``1. text [met: DATE] 2. text``) is the older prose form: it still reads (``fields.parse_milestones``) until ``esoi milestones migrate``
converts it. ``of_row`` says which form a row has. Standard library only apart from the shared list splitter.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import Dict, Iterable, List, Mapping, Optional, Tuple

from esoi.structure.intent_registry import edges
from esoi.understanding.readable_specs.spec_fields import STAGE_SEPARATOR, staged_parts

COLUMN = "milestones"
TEXT_FIELDS = ("sentence", "end_condition")
PARAMETERS = ("metric", "met", "target", "archived")
PAIR_SEPARATOR = " | "
KEY = re.compile(r"^[a-z][a-z0-9-]{0,39}$")
ITEM = re.compile(r"^\s*([a-z][a-z0-9-]*)\s*(?:\[(.*)\])?\s*$", re.S)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MOMENT = re.compile(r"^\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?$")
METRIC_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]*$")
TIER = re.compile(r"^(?:[1-9]\d?|final)$")
FORBIDDEN_IN_VALUE = re.compile(r"[,|>\[\]]")
#: What an AI may change in a milestones cell a person wrote without ``--replace-human``: the metric translation and the dates facts give (the keys,
#: their order, the sentences, end conditions and target completion times stay the owner's).
AI_MAY_CHANGE = ("metric", "met", "archived")


@dataclass(frozen=True)
class MetricRef:
    """One metric a milestone stands for, and the tier (``kind == "tier"``) or value (``kind == "value"``) of it; both blank when only the metric is named."""
    metric_id: str
    kind: str = ""
    at: str = ""

    def text(self) -> str:
        return self.metric_id + (f"@{self.kind}-{self.at}" if self.kind else "")


@dataclass(frozen=True)
class Milestone:
    key: str
    sentence: str = ""
    metrics: Tuple[MetricRef, ...] = ()
    met: str = ""
    target: str = ""
    archived: str = ""
    end_condition: str = ""

    @property
    def open(self) -> bool:
        """Still a priority and not reached."""
        return not self.met and not self.archived


def milestone_id(solution_id: str, key: str) -> str:
    """The id a task in another system carries: ``<solution id>#<key>``."""
    return f"{solution_id}#{key}"


def split_id(ident: str) -> Tuple[str, str]:
    """``(solution id, key)`` of a milestone id, ``("", "")`` when it is not one."""
    solution, hash_, key = (ident or "").partition("#")
    return (solution, key) if hash_ and solution and KEY.match(key) else ("", "")


def parse_metric(text: str) -> Tuple[Optional[MetricRef], str]:
    """The reference one ``metric=`` entry stands for, and what is wrong with it."""
    metric_id, at, rest = text.strip().partition("@")
    if not METRIC_ID.match(metric_id):
        return None, f"`{text.strip()[:40]}` does not start with a metric id"
    if not at:
        return MetricRef(metric_id), ""
    kind, _, value = rest.partition("-")
    if kind == "tier":
        return (MetricRef(metric_id, "tier", value), "") if TIER.match(value) else (None, f"`{text.strip()[:40]}`: a tier is a whole number from 1 to 99 or final")
    if kind == "value" and value.strip() and not FORBIDDEN_IN_VALUE.search(value):
        return MetricRef(metric_id, "value", value.strip()), ""
    return None, f"`{text.strip()[:40]}` is not <metric id>@tier-<N|final> or <metric id>@value-<text>"


def parse_item(position: int, part: str) -> Tuple[Optional[Milestone], List[str]]:
    """The milestone one item of the cell stands for (its sentence is added later) and what is wrong with it."""
    found = ITEM.match(part)
    if not found:
        return None, [f"milestone {position} ({part.strip()[:40]!r}) is not `key` or `key [metric=... | met=... | target=... | archived=...]`"]
    key, body = found.group(1), found.group(2) or ""
    problems: List[str] = []
    values: Dict[str, str] = {}
    for chunk in (c for c in body.split(PAIR_SEPARATOR) if c.strip()):
        name, equals, value = (piece.strip() for piece in chunk.partition("="))
        if not equals or name not in PARAMETERS or not value:
            problems.append(f"milestone {key}: `{chunk.strip()[:40]}` is not name=value with a name from {', '.join(PARAMETERS)}")
        elif name in values:
            problems.append(f"milestone {key}: `{name}` is written twice")
        else:
            values[name] = value
    if len(key) > 40:
        problems.append(f"milestone {key}: a key has at most 40 characters")
    refs: List[MetricRef] = []
    for entry in (e for e in values.get("metric", "").split(",") if e.strip()):
        ref, why = parse_metric(entry)
        if ref is None:
            problems.append(f"milestone {key}: metric {why}")
        else:
            refs.append(ref)
    for name in ("met", "target", "archived"):
        if name in values and not (MOMENT if name != "archived" else DATE).match(values[name]):
            problems.append(f"milestone {key}: {name}={values[name][:30]} is not a date (YYYY-MM-DD)" + ("" if name == "archived" else " or a date and minute (YYYY-MM-DDTHH:MM)"))
    return Milestone(key, "", tuple(refs), values.get("met", ""), values.get("target", ""), values.get("archived", "")), problems


def looks_structured(cell: str, texts: Mapping[str, Mapping[str, str]]) -> bool:
    """Whether a cell is the structured form: every item is ``key`` or ``key [..]`` and the cell has a bracket or the owner's sentences are written."""
    text = (cell or "").strip()
    if not text:
        return False
    items = staged_parts(text)
    return all(ITEM.match(i) for i in items) and (bool(texts.get("sentence")) or "[" in text)


def parse(cell: str, texts: Optional[Mapping[str, Mapping[str, str]]] = None) -> Tuple[List[Milestone], List[str]]:
    """The milestones of a structured cell (``texts`` maps each of ``TEXT_FIELDS`` to its ``{key: text}``) and what is wrong with the list."""
    texts = texts or {}
    out: List[Milestone] = []
    problems: List[str] = []
    for position, part in enumerate(staged_parts((cell or "").strip()) if (cell or "").strip() else [], 1):
        item, bad = parse_item(position, part)
        problems += bad
        if item is not None:
            out.append(replace(item, sentence=(texts.get("sentence") or {}).get(item.key, "").strip(), end_condition=(texts.get("end_condition") or {}).get(item.key, "").strip()))
    keys = [m.key for m in out]
    problems += [f"milestone key {k!r} is used twice (a key is unique in its solution)" for k in sorted({k for k in keys if keys.count(k) > 1})]
    problems += [f"milestone {m.key} has no sentence (`{edges.column(COLUMN, 'sentence')}` holds the owner's words for each key)" for m in out if not m.sentence]
    for name in TEXT_FIELDS:
        problems += [f"{edges.column(COLUMN, name)} has text for {k!r}, which `milestones` does not list" for k in (texts.get(name) or {}) if k not in keys]
    return out, problems


def texts_of(row: Mapping[str, str]) -> Tuple[Dict[str, Dict[str, str]], List[str]]:
    """``({field: {key: text}}, problems)`` from the JSON cells of a row."""
    out: Dict[str, Dict[str, str]] = {}
    problems: List[str] = []
    for name in TEXT_FIELDS:
        try:
            out[name] = edges.read(row.get(edges.column(COLUMN, name), ""))
        except ValueError as exc:
            out[name] = {}
            problems.append(f"{edges.column(COLUMN, name)}: {exc}")
    return out, problems


def is_structured(row: Mapping[str, str]) -> bool:
    """Whether a solution row holds its milestones in the structured form (an empty cell is neither form)."""
    return looks_structured(row.get(COLUMN, ""), texts_of(row)[0])


def of_row(row: Mapping[str, str]) -> Tuple[List[Milestone], List[str], bool]:
    """``(milestones, problems, structured)`` of a solution row. A prose cell is not read here (``legacy``)."""
    texts, problems = texts_of(row)
    if not looks_structured(row.get(COLUMN, ""), texts):
        return [], problems, False
    found, more = parse(row.get(COLUMN, ""), texts)
    return found, problems + more, True


def legacy(row: Mapping[str, str]) -> List[Dict[str, object]]:
    """The milestones of a prose cell (``fields.parse_milestones``: text, met, met_on)."""
    from esoi.structure.intent_registry import fields
    return fields.parse_milestones(" ".join((row.get(COLUMN) or "").split()), in_order=True)


def cell_of(milestones: Iterable[Milestone]) -> str:
    """The ``milestones`` cell for these milestones, in order (``parse`` reads it back): parameters in the fixed order metric, met, target, archived."""
    items = []
    for m in milestones:
        params = [f"metric={','.join(r.text() for r in m.metrics)}" if m.metrics else "", f"met={m.met}" if m.met else "",
                  f"target={m.target}" if m.target else "", f"archived={m.archived}" if m.archived else ""]
        params = [p for p in params if p]
        items.append(m.key + (f" [{PAIR_SEPARATOR.join(params)}]" if params else ""))
    return STAGE_SEPARATOR.join(items)


def columns_of(milestones: Iterable[Milestone]) -> Dict[str, str]:
    """``{column: cell}`` for the cell and both JSON text columns of these milestones: what is written to a solution row."""
    listed = list(milestones)
    keys = [m.key for m in listed]
    return {COLUMN: cell_of(listed),
            edges.column(COLUMN, "sentence"): edges.write({m.key: m.sentence for m in listed}, keys),
            edges.column(COLUMN, "end_condition"): edges.write({m.key: m.end_condition for m in listed}, keys)}


def as_data(solution_id: str, milestones: Iterable[Milestone]) -> List[Dict[str, object]]:
    """Plain data for a program or an adapter: one dict per milestone in priority order, the id first."""
    return [{"id": milestone_id(solution_id, m.key), "key": m.key, "sentence": m.sentence,
             "metrics": [{"metric_id": r.metric_id, "tier": r.at if r.kind == "tier" else "", "value": r.at if r.kind == "value" else ""} for r in m.metrics],
             "met": m.met, "end_condition": m.end_condition, "target": m.target, "archived": m.archived} for m in milestones]


def from_data(entries: Iterable[Mapping[str, object]]) -> List[Milestone]:
    """The inverse of ``as_data`` (the ``id`` is ignored; a tier wins over a value when an entry has both)."""
    out = []
    for e in entries:
        refs = tuple(MetricRef(str(r.get("metric_id", "")), "tier" if r.get("tier") else "value" if r.get("value") else "", str(r.get("tier") or r.get("value") or ""))
                     for r in (e.get("metrics") or []) if r.get("metric_id"))
        out.append(Milestone(str(e.get("key", "")), str(e.get("sentence", "")), refs, str(e.get("met", "")), str(e.get("target", "")),
                             str(e.get("archived", "")), str(e.get("end_condition", ""))))
    return out


def plain_text(row: Mapping[str, str]) -> str:
    """The milestones of a row as the numbered prose a reader or a search index takes: ``1. sentence 2. sentence``; a prose cell as it is."""
    found, _, structured = of_row(row)
    if not structured:
        return (row.get(COLUMN) or "").strip()
    return " ".join(f"{i}. {m.sentence}" for i, m in enumerate(found, 1))


def ai_may_change(old: str, new: str) -> bool:
    """Whether an AI may write ``new`` over a person's ``old`` cell without replacing it: same keys in the same order, and only ``AI_MAY_CHANGE`` parameters differ."""
    before, _ = parse(old, {"sentence": {}})
    after, _ = parse(new, {"sentence": {}})
    if not before or [m.key for m in before] != [m.key for m in after]:
        return False
    return all(replace(a, **{n: getattr(b, n) for n in AI_MAY_CHANGE if n != "metric"}, metrics=b.metrics) == b for a, b in zip(before, after))


def group_column(column: str) -> str:
    """The field a column belongs to for authorship: the sentence and end condition columns are part of ``milestones``."""
    split = edges.split_column(column)
    return COLUMN if split and split[0] == COLUMN else column


# ---- checks that need the specifications -------------------------------------------------------------------------------------------------------------------

def reachable_metrics(solution: Mapping[str, str], metrics: List[Mapping[str, str]]) -> set:
    """The ids of the metrics linked to a solution (its ``metric_ids``, or a metric listing it in ``solution_ids``) and every metric reachable from its
    authoritative metric through ``measures_metric_ids`` or ``parent_metric_ids`` in either direction."""
    from esoi.structure.intent_registry.tables import ids
    sid = solution.get("solution_id", "")
    found = set(ids(solution.get("metric_ids", ""))) | {m.get("metric_id", "") for m in metrics if sid and sid in ids(m.get("solution_ids", ""))}
    edge_columns = ("measures_metric_ids", "parent_metric_ids")
    beside: Dict[str, set] = {}   # {metric: the metrics it links to in either direction}
    for ident, m in {m.get("metric_id", ""): m for m in metrics}.items():
        beside.setdefault(ident, set()).update(other for column in edge_columns for other in ids(m.get(column, "")))
    for m in metrics:
        for column in edge_columns:
            for other in ids(m.get(column, "")):
                beside.setdefault(other, set()).add(m.get("metric_id", ""))
    frontier = [i for i in [(solution.get("authoritative_metric_id") or "").strip()] if i]
    seen = set(frontier)
    while frontier:
        here = frontier.pop()
        for other in beside.get(here, set()) - seen:
            seen.add(other)
            frontier.append(other)
    return {i for i in found | seen if i}


def semantic_problems(solution: Mapping[str, str], found: List[Milestone], metrics: List[Mapping[str, str]], tier_numbers) -> List[str]:
    """What is wrong with a solution's milestones against the specifications: a metric that does not exist or is not the solution's or reachable from its authoritative
    metric, and a tier its metric has no stage for. ``tier_numbers(metric_row)`` gives the tier numbers the metric's cascade has (``"final"`` for the last)."""
    sid = solution.get("solution_id", "")
    by_id = {m.get("metric_id", ""): m for m in metrics}
    reach = reachable_metrics(solution, metrics)
    out = []
    for m in found:
        for ref in m.metrics:
            if ref.metric_id not in by_id:
                out.append(f"{milestone_id(sid, m.key)}: metric {ref.metric_id} is not a metric specification")
            elif ref.metric_id not in reach:
                out.append(f"{milestone_id(sid, m.key)}: metric {ref.metric_id} is not linked to {sid} or reachable from its authoritative metric")
            elif ref.kind == "tier":
                have = tier_numbers(by_id[ref.metric_id])
                if have is not None and ref.at not in have:
                    out.append(f"{milestone_id(sid, m.key)}: metric {ref.metric_id} has no tier {ref.at} (its tiers: {', '.join(have) or 'none'})")
    return out
