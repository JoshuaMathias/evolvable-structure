"""``esoi milestones migrate``: turn each prose ``milestones`` cell (``1. text [met: DATE] 2. text Met: Not yet.``) into the structured form
(``esoi.structure.intent_registry.milestones``) without changing a word of any statement.

What is read from a milestone's text, and what is left alone:

* the numbering splits the cell (a list that starts at ``1.`` and runs 1, 2, 3; any other cell is one milestone);
* ``[met: DATE]``, ``[met]`` is not a date, ``Met: DATE`` and ``Met: Not yet`` at the end of a milestone move into ``met`` (or into nothing, for not yet), and ``Target completion time: DATE`` there into ``target``;
* ``Tier N of <Metric name> passes``, ``Tier N passes``, ``The final tier`` and ``The <stage> tier of <Metric name> passes`` name the metric and the tier; the
  statement keeps those words. A metric name is matched to the solution's metrics (its ``metric_ids``, or a metric that lists it), and a tier or stage that the
  metric's cascade does not have is reported instead of written, so the converted specifications still pass the check;
* a key is made from the first words of the statement and made unique in the solution.

A cell with anything it cannot read (a ``[met]`` with no date, a ``Met:`` followed by something else, numbering that does not start at 1) is left as it is and
reported. A cell that converts but whose metric or tier could not be found is converted and reported as translated in part (the metric and tier are optional
until someone translates them). Standard library only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import days, fields, milestones
from esoi.structure.intent_registry.milestones import MetricRef, Milestone
from esoi.structure.intent_registry.tables import ids, read_csv, read_header, write_csv

MET_AT_END = re.compile(r"\s*\bMet:\s*(Not yet|\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?)\s*\.?\s*$", re.I)
TARGET_AT_END = re.compile(r"\s*\bTarget(?: completion time)?:\s*(\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?)\s*\.?\s*$", re.I)
TARGET_ANYWHERE = re.compile(r"\bTarget completion time:\s*\S", re.I)
MET_ANYWHERE = re.compile(r"\bMet:\s*\S", re.I)
TIER_OF = re.compile(r"^Tier\s+(\d+)\s+of\s+(.+?)\s+passes\b")
TIER_PASSES = re.compile(r"^Tier\s+(\d+)\b")
FINAL_OF = re.compile(r"^The final tier(?:\s+of\s+(.+?)\s+passes)?\b[:,]?")
STAGE_TIER = re.compile(r"^The\s+([A-Za-z][\w-]*)\s+tier\s+of\s+(.+?)\s+passes\b")
STOP = frozenset("a an and the of to for in on all every each one with by is are be as at or if not that this".split())
Lookup = Callable[[str], Optional[List[str]]]   # metric id -> its tier numbers ("final" last), or None when its cascade cannot be read
Stages = Callable[[str, str], Optional[str]]    # (metric id, stage name) -> its tier number, or None


@dataclass
class Converted:
    """One cell's conversion: the milestones, what could not be read (the cell is then not converted), and what stayed untranslated."""
    milestones: List[Milestone] = field(default_factory=list)
    unparsed: List[str] = field(default_factory=list)
    untranslated: List[str] = field(default_factory=list)

    @property
    def convertible(self) -> bool:
        return bool(self.milestones) and not self.unparsed


def normalized(text: str) -> str:
    return " ".join((text or "").lower().replace("-", " ").split()).strip(" .:")


def key_of(text: str, taken: Sequence[str]) -> str:
    """A short key from the first words of a statement (not stop words, letters only), unique among ``taken``."""
    words = [w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP][:3] or ["milestone"]
    base = "-".join(words)[:30].strip("-") or "milestone"
    key, n = base, 2
    while key in taken:
        key, n = f"{base}-{n}", n + 1
    return key


def split(cell: str) -> Tuple[List[Dict[str, object]], List[str]]:
    """``(items, problems)``: the numbered milestones of a prose cell with ``[met: ...]`` read (``fields.parse_milestones``, in order)."""
    text = " ".join((cell or "").split())
    problems: List[str] = []
    items = fields.parse_milestones(text, in_order=True)
    if len(items) == 1 and fields.milestone_marks(text, False) and not fields.milestone_marks(text, True):
        problems.append("it holds numbers that start a list but the list does not run 1, 2, 3 from the start")
    for i, m in enumerate(items, 1):
        if m["met"] and not m["met_on"]:
            problems.append(f"milestone {i} says [met] with no date")
        elif m["met_on"] and not days.is_moment(str(m["met_on"])):
            problems.append(f"milestone {i} says [met: {m['met_on']}], which is not a date in the calendar")
    return items, problems


def metric_of(name: str, linked: Sequence[Dict[str, str]], everyone: Sequence[Dict[str, str]]) -> Optional[Dict[str, str]]:
    """The metric a name in a statement means: the solution's own metrics first, then any, matched by the name as written (case, hyphens and spacing aside)."""
    wanted = normalized(name)
    for pool in (linked, everyone):
        hit = [m for m in pool if normalized(m.get("name", "")) == wanted]
        if len(hit) == 1:
            return hit[0]
    return None


def translate(text: str, sentence_metric: Optional[Dict[str, str]], linked: Sequence[Dict[str, str]], everyone: Sequence[Dict[str, str]],
              tiers_of: Optional[Lookup], stage_tier: Optional[Stages]) -> Tuple[Tuple[MetricRef, ...], str, Optional[Dict[str, str]]]:
    """``(refs, note, metric named)``: the metric and tier a statement's first words name, or why they could not be read; the statement is never changed."""
    tier, name, stage = "", "", ""
    found = TIER_OF.match(text)
    if found:
        tier, name = found.group(1), found.group(2)
    elif (found := FINAL_OF.match(text)):
        tier, name = "final", found.group(1) or ""
    elif (found := STAGE_TIER.match(text)):
        stage, name = found.group(1), found.group(2)
    elif (found := TIER_PASSES.match(text)):
        tier = found.group(1)
    else:
        return (), "", sentence_metric
    metric = metric_of(name, linked, everyone) if name else sentence_metric
    if metric is None:
        return (), (f"names metric {name!r}, which is not a metric specification of this solution" if name else "names a tier but no metric, and the solution has no single metric to take it from"), None
    mid = metric.get("metric_id", "")
    if stage:
        tier = (stage_tier(mid, stage) if stage_tier else None) or ""
        if not tier:
            return (MetricRef(mid),), f"names the {stage} tier of {mid}, which is no stage of its cascade; set the tier by hand", metric
    have = tiers_of(mid) if tiers_of else None
    if have is not None and tier not in have:
        return (MetricRef(mid),), f"names tier {tier} of {mid}, which has tiers {', '.join(have) or 'none'}; set the tier by hand", metric
    return (MetricRef(mid, "tier", tier),), "", metric


def convert(cell: str, solution: Dict[str, str], metrics: Sequence[Dict[str, str]], tiers_of: Optional[Lookup] = None, stage_tier: Optional[Stages] = None) -> Converted:
    """The structured milestones of one prose cell (see the module docstring)."""
    out = Converted()
    items, out.unparsed = split(cell)
    if out.unparsed or not items:
        return out
    sid = solution.get("solution_id", "")
    linked = [m for m in metrics if m.get("metric_id") in ids(solution.get("metric_ids", "")) or sid in ids(m.get("solution_ids", ""))]
    authoritative = (solution.get("authoritative_metric_id") or "").strip()
    default = next((m for m in linked if m.get("metric_id") == authoritative), None) or (linked[0] if len(linked) == 1 else None)
    last = default
    keys: List[str] = []
    for position, item in enumerate(items, 1):
        text, met, target = str(item["text"]), str(item["met_on"]), ""
        while end := MET_AT_END.search(text) or TARGET_AT_END.search(text):      # the two stand at the end, in either order
            said = "" if end.group(1).lower() == "not yet" else end.group(1)
            met, target = (met, said) if end.re is TARGET_AT_END else (said, target)
            text = text[:end.start()].strip()
        if wrong := [day for day in (met, target) if day and not days.is_moment(day)]:
            out.unparsed.append(f"milestone {position} names {wrong[0]}, which is not a date in the calendar")
            continue
        if MET_ANYWHERE.search(text):
            out.unparsed.append(f"milestone {position} holds `Met:` that is not at its end as `Met: DATE` or `Met: Not yet`")
            continue
        refs, note, metric = translate(text, last, linked, metrics, tiers_of, stage_tier)
        last = metric or last
        if note:
            out.untranslated.append(f"milestone {position} {note}")
        if TARGET_ANYWHERE.search(text):
            out.untranslated.append(f"milestone {position} names a target completion time that is no day written YYYY-MM-DD, so it stays in its words; set it with `esoi next --target {sid}#{key_of(text, keys)} YYYY-MM-DD`")
        key = key_of(text, keys)
        keys.append(key)
        out.milestones.append(Milestone(key, text, refs, met, target))
    return out


@dataclass
class Report:
    """What a migration found and did."""
    cells: int = 0
    converted: int = 0
    translated_fully: int = 0
    statements: int = 0
    with_metric: int = 0
    with_tier: int = 0
    met: int = 0
    already: int = 0
    lines: List[str] = field(default_factory=list)
    unparsed: List[str] = field(default_factory=list)

    def summary(self) -> str:
        return (f"{amount(self.cells, 'prose milestones cell')}: {self.converted} convertible, {len(self.unparsed)} it could not parse, {self.already} already structured; "
                f"{self.statements} milestones in the convertible cells, {self.met} met, {self.with_metric} with a metric found ({self.with_tier} with a tier), "
                f"{amount(self.translated_fully, 'cell')} with nothing left untranslated")


def migrate_file(path: Path, metrics: Sequence[Dict[str, str]], apply: bool, report: Report, tiers_of: Optional[Lookup] = None, stage_tier: Optional[Stages] = None) -> bool:
    """Convert the prose cells of one ``solutions.csv`` (written only with ``apply``). Returns whether the file changes."""
    header, rows = read_header(path), read_csv(path)
    if "milestones" not in header:
        return False
    changed = False
    added = [c for c in (milestones.COLUMN, *(f"milestones_{n}" for n in milestones.TEXT_FIELDS)) if c not in header]
    for row in rows:
        cell = (row.get("milestones") or "").strip()
        if not cell:
            continue
        sid = row.get("solution_id", "")
        if milestones.is_structured(row):
            report.already += 1
            continue
        report.cells += 1
        found = convert(cell, row, metrics, tiers_of, stage_tier)
        if not found.convertible:
            report.unparsed += [f"{path.parent.name}/{sid}: {why}" for why in found.unparsed] or [f"{path.parent.name}/{sid}: no milestone could be read"]
            continue
        report.converted += 1
        report.statements += len(found.milestones)
        report.with_metric += sum(1 for m in found.milestones if m.metrics)
        report.with_tier += sum(1 for m in found.milestones if any(r.kind == "tier" for r in m.metrics))
        report.met += sum(1 for m in found.milestones if m.met)
        if found.untranslated:
            report.lines += [f"{path.parent.name}/{sid}: {why}" for why in found.untranslated]
        else:
            report.translated_fully += 1
        if apply:
            row.update(milestones.columns_of(found.milestones))
        changed = True
    if changed and apply:
        write_csv(path, header + added, rows)
    return changed


def migrate_tree(config, apply: bool = False, say: Callable[[str], None] = print) -> Report:
    """Dry run (the default) or apply for every ``solutions.csv`` of the repository's intent folders; prints what was not read."""
    from esoi.structure.intent_registry import intents, registry as registry_module
    loaded = registry_module.load(config)
    tiers_of, stage_tier = tier_readers(config, loaded.metrics)
    report = Report()
    for _, folder in dict.fromkeys(intents.folders(config)):
        path = Path(folder) / "solutions.csv"
        if path.is_file():
            migrate_file(path, loaded.metrics, apply, report, tiers_of, stage_tier)
    for line in report.lines:
        say(f"Partly translated: {line}")
    for line in report.unparsed:
        say(f"Not parsed: {line}")
    say(f"{report.summary()}" + ("" if apply else " (dry run; pass --apply to write)"))
    return report


def tier_readers(config, metrics: Sequence[Dict[str, str]]) -> Tuple[Lookup, Stages]:
    """The two lookups the translation needs from the metrics' cascades (``esoi.optimization.leaderboard``)."""
    from esoi.optimization.leaderboard import cascade_stages, tiers
    by_id = {m.get("metric_id", ""): m for m in metrics}

    def stages_of(mid: str):
        stages, errors = cascade_stages.load_stages(config, by_id.get(mid, {}))
        return [] if errors else stages

    def tier_numbers(mid: str) -> Optional[List[str]]:
        stages = stages_of(mid)
        found = sorted({tiers.label(t).lower() for t in tiers.stage_tiers(stages) if t is not None}, key=lambda t: 99 if t == "final" else int(t)) if stages else None
        return found or None

    def stage_tier(mid: str, name: str) -> Optional[str]:
        stages = stages_of(mid)
        for stage, tier in zip(stages, tiers.stage_tiers(stages)):
            if stage.name == name and tier is not None:
                return tiers.label(tier).lower()
        return None
    return tier_numbers, stage_tier
