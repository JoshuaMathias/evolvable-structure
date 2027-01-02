"""The "Top implementations" table of a solution's README: the best-scoring alternatives with their recorded results, and what the metric measures.

A person reading a solution's folder wants to know which alternatives compete, which one wins and by how much, and what the score means. The table
is generated from the metric specifications and the results log the leader line uses, so it cannot disagree with them: alternatives are ranked best first
by ``ranking.rank`` (pass rate or balanced score, then cost), the top ``TOP`` are shown with the selected one always included, and a short note says
what the metric measures (its ``purpose``). Results that people noted by hand are shown with what was said about each, marked as such (``noted_table``). A solution whose
metric has no recorded result says so instead of showing an empty table.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import NOT_RIGHT
from esoi.terminal_text import amount, figure
from esoi.optimization.leaderboard import noted_standing, ranking, results_log, rival_decisions, stage_standings, switching_policy, way_in_use, ways_side_by_side
from esoi.optimization.leaderboard.arm_kinds import guesses
from esoi.optimization.promote_the_winner.interface import solution_stages
from esoi.structure.intent_registry.registry import Registry, harness_arms
from esoi.structure.intent_registry.specs import retired_ways
from esoi.structure.library_adoption import inheritance
from esoi.understanding.readable_specs.readme_view import View, by_people, first_sentence, impl_row, one_line

TOP = 3


def metrics_of(registry: Registry, solution: Dict[str, str]) -> List[Dict[str, str]]:
    """The metric specifications a solution names (by name or id), else those whose ``solution_ids`` hold it, in specification order."""
    sid = solution.get("solution_id", "")
    named = {one_line(part).lower() for part in (solution.get("metric", "") or "").split(";") if one_line(part)}
    found = [m for m in registry.metrics if one_line(m.get("name", "")).lower() in named or m.get("metric_id", "").lower() in named]
    return found or [m for m in registry.metrics if sid in [s.strip() for s in (m.get("solution_ids", "") or "").split(";")]]


def impl_name(registry: Registry, solution_id: str, impl: str) -> str:
    """An alternative as a person reads it: its specification name with its handle in code font, or the handle alone."""
    base = impl.split("@")[0]
    gone = ", retired" if base.partition(":")[2] in retired_ways(registry.implementations, solution_id) or base in retired_ways(registry.implementations, solution_id) else ""
    for row in registry.implementations:
        ident = row.get("implementation_id", "")
        if row.get("solution_id") == solution_id and ident in (base, f"{solution_id}:{base}"):
            name = one_line(row.get("name", ""))
            if name and name.lower() != impl.lower():
                return f"{name} (`{impl}`{gone})"
    return f"`{impl}`" + (f" ({gone[2:]})" if gone else "")


def result_cell(row: Dict[str, str]) -> str:
    """``94% (31 of 33 cases)``, or the balanced score when the run has one."""
    try:
        cases, told = int(float(row.get("cases") or 0)), ranking.passed_words(row)
    except ValueError:
        return "recorded, unreadable"
    if row.get("not_known") or str(row.get("balanced") or "").strip():
        return f"score {'not known' if row.get('not_known') else format(ranking.pass_rate(row), '.2f')} ({told})"
    return f"{100 * ranking.pass_rate(row):.0f}% ({told})" if cases else "no cases"


def cost_cell(row: Dict[str, str]) -> str:
    per = ranking.cost_per_passing(row)
    if per is None:
        return "n/a"
    unit, amount = per
    if unit != "usd":
        return f"{amount:.1f} calls"
    return "free" if amount == 0 else f"${figure(amount) if amount < 0.0001 else format(amount, '.4f')}" if amount < 0.1 else f"${amount:.2f}"


def shown(ranked: List[Dict[str, str]], picked: str) -> List[Dict[str, str]]:
    """The top ``TOP`` rows, plus the selected arm when it ranks lower, so the reader always sees what is in use."""
    return ranked[:TOP] + [r for r in ranked[TOP:] if r.get("impl", "").split("@")[0] == picked]


def in_use_from_parent(registry: Registry, solution: Dict[str, str]) -> List[str]:
    """That what is in use is the parent's, when the solution selects none: the table above then marks none of its own as selected."""
    parent, _, best = solution.get(inheritance.BEST, "").partition(":")
    return ["", f"In use: {impl_name(registry, parent, best)}, inherited from {parent} until this solution selects its own. This metric has not measured it for this solution."] if best else []


def how_sure(config, sid: str, component: str, rows: Dict[str, Dict[str, str]]) -> str:
    """How sure the first place is, for a reader who sees only the page: blank when there is nothing to compare it with."""
    first = next((r["impl"] for r in ranking.rank(rows)), "")
    history = {impl: found for impl, found in stage_standings.counted_results(config).get(component, {}).items() if impl in rows}
    found = rival_decisions.decisions(rows, first, config.evaluation, history, results_log.per_case_rows(config), switching_policy.policy_for(config, sid)) if first else []
    if not found:
        return ""
    if untold := [d.text for d in found if d.basis == rival_decisions.NO_VERDICT]:
        return f"How sure: {untold[0]}."
    if alike := [d.rival for d in found if rival_decisions.ONCE_EACH in d.text]:
        return f"How sure: not at all yet. `{first}` is ahead of {', '.join(f'`{n}`' for n in alike)} when every case counts, and isn't {rival_decisions.ONCE_EACH}."
    level, open_ = [d.rival for d in found if d.outcome == "tie"], [d.rival for d in found if d.outcome != "tie" and not d.significant]
    if level:
        return f"How sure: `{first}` and {', '.join(f'`{n}`' for n in level)} are level."
    if open_:
        return f"How sure: not yet. The lead of `{first}` over {', '.join(f'`{n}`' for n in open_)} isn't enough to expect the same on other cases, and more would settle it."
    return f"How sure: the lead of `{first}` is large enough to expect it on other cases like these."


def section(registry: Registry, view: View, solution: Dict[str, str], unmeasured: Optional[List[str]] = None, level: str = "###",
            folder: Optional[Path] = None) -> List[str]:
    """The heading, table and metric note of one solution ([] when it has no metric specification at all, and no way that people do). A solution with no recorded result is
    named in ``unmeasured`` and given no section when the caller passes that list, so a page states it once for all of them."""
    sid = solution.get("solution_id", "")
    picked = one_line(solution.get("selected", "")).split(":")[-1].split("@")[0]
    lines: List[str] = []
    listed = by_people(view) and any(r.get("solution_id") == sid for r in registry.implementations)      # what people do is listed with how it went, whether or not somebody said what to look at
    for metric in metrics_of(registry, solution)[:1] or ([{}] if listed else []):
        arms = harness_arms(view.config, metric.get("command", "")) if view.config is not None else []
        rows = view.results.get(arms[0][0], {}) if arms else {}
        out = stage_standings.not_adoptable(solution_stages(view.config, registry, solution), rows) if rows else {}
        ranked = ranking.rank(rows) if rows else []
        if not rows and by_people(view) and not listed:      # one thing to do has no ways to list
            continue
        lines += [f"{level} {'Ways to do' if by_people(view) else 'Top implementations of'} {one_line(solution.get('name', '')) or sid}", ""]
        noted = noted_standing.comparison(view.config, sid, registry) if view.config is not None and not arms else None
        if noted is not None:
            lines += noted_table(registry, way_in_use.way_in_use(view.config, registry, sid, noted), noted, by_people(view)) + in_use_from_parent(registry, solution) + [""]
            continue
        if not ranked and by_people(view):
            lines += unmeasured_table(registry, sid, picked, True) + in_use_from_parent(registry, solution) + [""]
            continue
        if not ranked:
            lines += unmeasured_table(registry, sid, picked)
        if ranked:
            lines += ["| # | Implementation | Result | Cost per pass | In use |", "|---|---|---|---|---|"]
            typed = guesses(view.config, arms[0][0])
            for row in shown(ranked, picked):
                lines.append(f"| {ranked.index(row) + 1} | {impl_name(registry, sid, row['impl'])} | {result_cell(row)}{', may not be adopted' if row['impl'] in out else ''}{', a guess typed in' if row['impl'].split('@')[0] in typed else ''} | {cost_cell(row)} | "
                             f"{'selected' if row['impl'].split('@')[0] == picked else ''} |")
            lines += [line for impl, why in out.items() for line in ("", f"`{impl}` may not be adopted, whatever its result: {why}.{' It is in use all the same.' if impl.split('@')[0] == picked else ''}")]
            lines += [line for row in shown(ranked, picked) if (kinds := [part for part in str(row.get("details") or "").split("; ") if part.startswith(NOT_RIGHT)]) for line in ("", f"`{row['impl']}`: {'; '.join(kinds).replace('=', ': ')}.")]
            eligible = {impl: row for impl, row in rows.items() if impl not in out}
            if sure := how_sure(view.config, sid, arms[0][0], eligible):
                lines += ["", sure]
            if picked and eligible and picked in eligible and ranking.rank(eligible)[0]["impl"].split("@")[0] != picked:
                lines += ["", "The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here."]
            if (how := one_line(solution.get("selected_by", ""))).startswith("promoted "):
                lines += ["", f"`{picked}` was {how.partition(': ')[0]}."]
            more = len(ranked) - len(shown(ranked, picked))
            if more > 0:
                lines += ["", f"{more} more compared; the full list is in the results log."]
        else:
            lines += ["", "*No implementation has a recorded result yet, so the choice is not backed by a measurement.*"]
        lines += in_use_from_parent(registry, solution)
        name = one_line(metric.get("name", "")) or metric.get("metric_id", "")
        if folder is not None:
            from esoi.understanding.readable_specs import readme_links
            name = f"**{readme_links.linked(view, folder, metric.get('metric_id', ''), name)}**"
        what = first_sentence(metric.get("purpose", "")) or first_sentence(metric.get("record", ""))
        lines += ["", f"**How it is scored:** {name}." + (f" {what}" if what and what.rstrip('.') != name.rstrip('.') else ""),
                  "Result is the share of the metric's cases an implementation passes (its balanced score when it has one); "
                  "cost per pass is dollars per passing case.", ""]
    return lines


def noted_table(registry: Registry, stands: way_in_use.WayInUse, found: noted_standing.Comparison, people: bool = False) -> List[str]:
    """The alternatives with the results people noted by hand and what was said about each, a crossed line named first, and how sure the comparison is."""
    sid, using = stands.solution_id, stands.using
    lines = [f"**{impl_name(registry, sid, impl)} crossed a line and is stopped until somebody decides:** {one_line('; '.join(t.crossed for t in held))}.  " for impl, held in sorted(found.crossed.items()) if impl not in stands.ended]
    lines += [""] if lines else []
    names = [(r.get("implementation_id") or "").partition(":")[2] for r in registry.implementations if r.get("solution_id") == sid]
    for one in found.standings:
        better = f"{one.direction} counts as better" if one.direction else "which way is better isn't known yet"
        lines += [f"*Noted by hand* for \"{one_line(one.words) or 'how it went'}\" ({better}):", "", f"| {'Way' if people else 'Implementation'} | Result, noted by hand | What was said | In use |", "|---|---|---|---|"]
        for impl in sorted(names, key=lambda n: (n not in using[:1], n not in using, n not in one.held, n)):
            held = one.held.get(impl, [])
            told = [(t.date, noted_standing.told(t)) for t in held] + [(w.day, f"“{w.words}” on {w.day}") for w in (stands.said.get(impl, ()) if one is found.main else ())]
            said = "<br>".join(one_line(text) for _, text in sorted(told, key=lambda t: t[0])[-noted_standing.SHOWN:])
            lines.append(f"| {impl_name(registry, sid, impl)} | {one_line(one.shown(impl)) if held else 'no result yet'} | {said} | {('in use' if people else 'selected') if impl in using else ''} |")
        lines += ["", *([f"Set aside, because noted under other words: {amount(len(one.aside), 'older result')}.", ""] if one.aside else [])]
    return lines + [f"{one_line('H' + '; '.join(line.strip() for line in found.how_sure())[1:]).rstrip('.')}. Note: {noted_standing.CAUTION}."]


def unmeasured_table(registry: Registry, sid: str, picked: str, people: bool = False) -> List[str]:
    """The implementations of a solution with no recorded result: each with 'not measured' ('no result yet' where people do them), the selected one marked, so what is in use shows without a measurement."""
    rows = [r for r in registry.implementations if r.get("solution_id") == sid]
    if not rows:
        return []
    chosen, more = impl_row(registry, sid, picked), ways_side_by_side.beside(registry, sid)
    lines = [f"| {'Way' if people else 'Implementation'} | Result | In use |", "|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r is not chosen, r.get("implementation_id", "").partition(":")[2] not in more)):
        short = r.get("implementation_id", "").partition(":")[2] or r.get("implementation_id", "")
        lines.append(f"| {impl_name(registry, sid, short)} | {'no result yet' if people else 'not measured'} | {('in use' if people else 'selected') if r is chosen or short in more else ''} |")
    return lines


def unmeasured_note(names: List[str], level: str = "###") -> List[str]:
    """The one line that names every solution of a page with no recorded result, in place of the same sentence under each."""
    if not names:
        return []
    return [f"{level} Not yet measured", "", f"*No implementation of {', '.join(names)} has a recorded result yet, so those choices are not backed by a measurement.*", ""]
