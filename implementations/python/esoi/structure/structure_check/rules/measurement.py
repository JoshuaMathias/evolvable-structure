"""Rules about measurement: S10, S12, S16, S20, S21, S22, S24, S25 and S31.

S10 selection follows the measurements, S12 measured code is live, S16 provenance, S20 a complete solution with a
current recorded run, S21 every evaluation folder is a metric, S22 numbers live only in the results log, S24
recorded claims are true, S25 an invariant solution's cases are proved to discriminate, S31 a metric measures the real
thing rather than a scripted or simulated stand-in for it.
"""
from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Dict, List, Tuple

from esoi.structure.structure_check.correcting_steps import SAYS_ITS_STEP
from esoi.optimization.leaderboard.selected_implementation import standing_override
from esoi.optimization.leaderboard import gate_cases, arm_selection, case_identity, decided, declared_choice, noted_by_hand, ranking, results_log, rival_decisions, switching_policy
from esoi.optimization.leaderboard import stage_standings
from esoi.optimization.leaderboard.scorer_history import with_scorers
from esoi.optimization.leaderboard.interface import incomparable_rivals, stale_rivals
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import defect_reason, stale_reason, stale_reasons
from esoi.optimization.when_metrics_are_run.interface import declares_simulated
from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.specs import FILES
from esoi.structure.intent_registry.registry import adopts
from esoi.structure.intent_registry.tables import ids
from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
from esoi.structure.structure_check.rules.base import Context, RuleGroup

ALTERNATIVE_MARKERS = ("ALTERNATIVE", "ABLATION", "VALIDITY", "GUESS")
# Counts of cases are numbers too: "56 offline cases" drifts the day a case is added.
NUMBER_IN_PROSE = re.compile(
    r"(?<![\w-])\d+\s*/\s*\d+(?![\w-])|\$\s?\d|\d+(?:\.\d+)?\s*%|\b\d+\s+of\s+\d+\b"
    r"|\b\d[\d,]*\s+(?:[a-z-]+\s+){0,2}?(?:cases?|scenarios?|queries|questions|tasks|fixtures?|logs|calls|"
    r"documents|sequences|names)\b")

SUMMARIES = {
    "S10": "A measured solution's selected implementation has a recorded row and no rival beats it on the metric, or a "
           "waiver names the pending decision, or a person decided to keep it (`esoi override`, with a name and a reason) on the results there are now. A lead that may be chance, or that rests on code not committed or changed since, is advice, never an error.",
    "S12": "Every evaluation implementation drives live package code or declares itself an alternative "
           "(ALTERNATIVE = True, or a docstring opening ALTERNATIVE, ABLATION or VALIDITY); a "
           "selected or measured implementation must be live, or waived.",
    "S16": "The latest results row of every implementation carries a cases_sha, or a waiver says why not.",
    "S20": "Every solution has a problem, an ideal, a metric, implementations, a selected implementation and a "
           "recorded run on the current cases with a git_sha (a solution whose metrics record no run is a specification and is not checked here). A run on code or cases that "
           "changed since is information, never a failure: one count line (`--findings` and `--strict` list each, and so for a rival it was "
           "compared with; waive one rival as `<solution>:<implementation>`); it is a to-do only when its metric's expiration has passed or "
           "`esoi check --for-decision` says a decision or release depends on it.",
    "S21": "Every evaluation folder is named by some solution's metric command, or is listed as shared.",
    "S22": "No score, percentage, dollar amount or case count in a waiver reason or a specification field (a solution's milestones may state target values); "
           "numbers live in the results log.",
    "S24": "Every arm a metric command names has a results row.",
    "S25": "A solution whose evaluation folder has a single implementation, so nothing to compare it with, has a broken/ "
           "naive module besides __init__.py: the naive implementation a first draft would write, which the cases must fail.",
    "S31": "A metric is meaningfully real: no implementation in a metric's evaluation folder declares SIMULATED = True, and "
           "no metric specification describes its judge or model as scripted, simulated, mocked or a stand-in (or a waiver "
           "names why that metric cannot be real).",
}
# A metric record that admits its judge or model is not the real one (S31).
UNREAL_METRIC = re.compile(r"\b(?:scripted|simulated|mocked|stubbed|fake|canned)\s+(?:judge|model|grader|stand-in|replies|reply|answers?)\b"
                           r"|\bstand-in\b", re.I)


def declares_alternative(tree: ast.Module) -> bool:
    """True when the module sets ``ALTERNATIVE = True`` or its docstring opens with an alternative marker."""
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "ALTERNATIVE" for t in node.targets):
            if isinstance(node.value, ast.Constant) and node.value.value is True:
                return True
    doc = (ast.get_docstring(tree) or "").lstrip().upper()
    return any(doc.startswith(m) for m in ALTERNATIVE_MARKERS)


def arm_facts(ctx: Context, path: Path) -> Dict[str, object]:
    """What one evaluation implementation says of itself, worked out once per content: whether it parses, declares itself an alternative, drives live code, and
    the ``impls`` modules it imports."""
    live = [sorted(set(ctx.config.live_imports)), sorted(set(ctx.config.live_calls))]

    def work_out() -> Dict[str, object]:
        tree = tree_of(path)
        if tree is None:
            return {"parses": False}
        return {"parses": True, "alternative": declares_alternative(tree), "live": any(node_is_live(node, set(live[0]), set(live[1])) for node in nodes_of(tree)),
                "arms": [node.module for node in nodes_of(tree) if isinstance(node, ast.ImportFrom) and ".impls." in (node.module or "")]}
    return kept_facts.of_file("evaluation implementation", path, work_out, [__file__], live)


def node_is_live(node: ast.AST, live_imports: set, live_calls: set) -> bool:
    """Whether one syntax node imports a live package or names a live call."""
    if isinstance(node, ast.ImportFrom):
        return (node.module or "").split(".")[0] in live_imports
    if isinstance(node, ast.Import):
        return any(a.name.split(".")[0] in live_imports for a in node.names)
    return isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and f"{node.value.id}.{node.attr}" in live_calls


def impl_kind(ctx: Context, path: Path, seen: tuple = ()) -> str:
    """Classify an evaluation implementation file: ``alternative`` (declares itself an alternative),
    ``live`` (imports or drives package code, itself or through another implementation it runs under another setting) or ``unclear`` (neither)."""
    facts = arm_facts(ctx, path)
    if not facts["parses"]:
        return "unclear"
    if facts["alternative"]:
        return "alternative"
    others = [found for found in (ctx.config.evaluation / (module.replace(".", "/") + ".py") for module in facts["arms"]) if found.is_file()]
    return "live" if facts["live"] or any(impl_kind(ctx, other, (*seen, path)) == "live" for other in others if other not in (*seen, path)) else "unclear"


# A milestone is a value of a metric, so its target value is the one number a specification field may carry.
NUMBERS_ALLOWED = {("solutions.csv", "milestones")}


def spec_prose(ctx: Context) -> List[tuple]:
    """(file, id, column, text) for every free-text field of the intent specifications, per the template, except the
    fields that state target values (``NUMBERS_ALLOWED``)."""
    from esoi.structure.intent_registry.measuring import measuring_set
    carried = measuring_set(ctx.registry.metrics)   # a measuring solution's words are the metric's, so they are read for numbers like the metric's own were
    sources = {"problems.csv": ctx.registry.problems, "ideals.csv": ctx.registry.ideals,
               "solutions.csv": ctx.registry.solutions + [r for r in ctx.registry.specifications if r.get("solution_id", "") in carried], "implementations.csv": ctx.registry.implementations,
               "metrics.csv": ctx.registry.metrics}
    out = []
    for entity, (name, key) in FILES.items():
        columns = [t["field_key"] for t in ctx.template.get(entity, []) if t["group"] in ("specify", "interface")]
        if entity == "metric":   # a metric that still holds name, purpose and limitations itself (S68): its own text is read, the measuring solution's is read as the solution's
            from esoi.structure.intent_registry.measuring import TEXT
            held = set(ctx.registry.legacy_metric_text)
            out += [(name, row.get(key, ""), col, row[col]) for row in sources[name] if row.get(key, "") in held for col in TEXT if row.get(col)]
        out += [(name, row.get(key, ""), col, row[col]) for row in sources[name] for col in columns
                if col in row and (name, col) not in NUMBERS_ALLOWED]
    return out


def check_live_code(ctx: Context) -> List[str]:
    """S12: every evaluation implementation is live or declares itself an alternative, and a selected or measured one is live."""
    bad: List[str] = []
    config = ctx.config
    kinds: Dict[str, str] = {}
    for impl_path in sorted(config.evaluation.glob("*/impls/*.py")):
        if impl_path.name == "__init__.py":
            continue
        rel = str(impl_path.relative_to(config.root))
        kinds[rel] = impl_kind(ctx, impl_path)
        if kinds[rel] == "unclear" and not ctx.waived("S12", rel):
            bad.append(f"S12 {rel}: neither wraps live {config.package or 'package'} code nor declares itself an "
                       "alternative (set ALTERNATIVE = True, or open the docstring with ALTERNATIVE/ABLATION/"
                       "VALIDITY): the number would not measure the live code")
    for r in ctx.solutions:
        bad += alternative_problems(ctx, r, kinds)
    return bad


def alternative_problems(ctx: Context, r: Dict[str, str], kinds: Dict[str, str]) -> List[str]:
    """S12 for one solution whose selected or measured implementation is an alternative, not live code. A baseline
    (``records.is_baseline``) is a workaround, not the solution's approach, so it is exempt: it is expected not to be live."""
    from esoi.structure.intent_registry.specs import is_baseline
    bad: List[str] = []
    sel = r["selected"].split("::")[0]
    if kinds.get(sel) == "alternative" and not ctx.waived("S12", f"{r['solution_id']}:{Path(sel).stem}"):
        bad.append(f"S12 {r['solution_id']}: selected {sel} is an alternative, not live code; select the live "
                   "implementation or add a waiver naming the decision")
    arms = ctx.harness_arms(r.get("metric_command", ""))
    if arms:
        measured = f"{ctx.config.evaluation_dir}/{arms[0][0]}/impls/{arms[0][1]}.py"
        baseline = any(row.get("solution_id") == r["solution_id"]
                       and (row.get("implementation_id") or "").rsplit(":", 1)[-1].strip() == arms[0][1] and is_baseline(row)
                       for row in ctx.registry.implementations)
        if kinds.get(measured) == "alternative" and not baseline and not ctx.waived("S12", f"{r['solution_id']}:{arms[0][1]}"):
            bad.append(f"S12 {r['solution_id']}: the measured implementation {measured} is an alternative, not "
                       "live code, so the recorded number would not be the selected one's")
    return bad


def check_provenance(ctx: Context) -> List[str]:
    """S16: the latest results row of every implementation carries a cases_sha."""
    return [f"S16 {comp}/{impl}: latest results row has no cases_sha (re-run with --record, "
            "or add a waiver saying why it cannot be re-run)"
            for comp, rows in sorted(ctx.results.items()) for impl, row in sorted(rows.items())
            if case_identity.unverified(row) and not ctx.waived("S16", f"{comp}/{impl}")]


def check_selection(ctx: Context) -> List[str]:
    """S10: a selected implementation has a recorded row and no rival beats it on the metric."""
    bad: List[str] = []
    config = ctx.config
    per_case = results_log.per_case_rows(config)
    chosen = switching_policy.policies(config, ctx.registry, per_case)
    for r in ctx.solutions:
        if ctx.harness_arms(r.get("metric_command", "")):
            found = rival_problems(ctx, r, per_case, chosen)
            if found:   # numbers of different scorers are never compared; git's history is asked only where a rival seems to win
                comp = arm_selection.selected_arm(config, r, "", ctx.registry)[0]
                with_scorers(config, {comp: ctx.history.get(comp, {})})
                found = rival_problems(ctx, r, per_case, chosen)
            bad += found
    return bad


SETTLE = "More cases would settle it; `esoi select --promote` adopts it as it is"


def rival_problems(ctx: Context, r: Dict[str, str], per_case, chosen) -> List[str]:
    """S10 for one measured solution: its selected implementation has a row, and no rival beats it on the metric."""
    config = ctx.config
    comp, sel = arm_selection.selected_arm(config, r, "", ctx.registry)   # the specifications' `selected`, not the command's order
    if sel not in ctx.results.get(comp, {}):
        if not ctx.waived("S10", f"{r['solution_id']}:unmeasured"):   # advice: a measurement is made when it is worth its cost
            ctx.advisory.append(f"S10 {r['solution_id']}: selected {sel} has no row in the results log (run with --record when a decision needs it)")
        return []
    from esoi.optimization.leaderboard.archived import component_baseline, without_archived
    baseline = component_baseline(config, comp)   # a baseline is a workaround kept to measure against, never a rival to adopt (S10, like S33)
    history = {impl: rs for impl, rs in without_archived(config, ctx.history.get(comp, {}), sel, comp).items() if impl not in baseline or impl == sel}
    pooled = stage_standings.counted_history(config, comp, history, stale_reason)   # repeats of one arm are one result; where none of an arm's results counts today, S10 reads the old ones
    declared = declared_choice.declared_decision(config, ctx.registry, comp, pooled, sel, lambda row: stale_reason(config, comp, row, False))
    if declared is not None:   # the metric's stage declares what lead a challenger needs (lead=, tie-break=): that decision, not the plain comparison, says who is to replace the selected arm
        beaten = [declared.winner] if declared.winner != sel else []
        if beaten and declared_choice.cannot_tell(config, comp, declared.compared.get(sel), declared.compared.get(declared.winner)):
            return []   # nobody can tell here whether these numbers are of this code; S20 says so
        if not beaten:
            return fails_what_must_pass(ctx, r, comp, sel, pooled[sel][-1])
        words = f"{declared_choice.replacement_words(declared, sel, chosen.get(comp))} ({declared.why})"
        return beaten_or_answered(ctx, r, comp, sel, beaten, words, declared_choice.unsure(declared, sel, chosen.get(comp)), [declared.compared.get(sel), declared.compared.get(declared.winner)])
    ahead = [d for d in rival_decisions.replacing(rival_decisions.decisions({i: rs[-1] for i, rs in pooled.items() if rs}, sel, config.evaluation, pooled, per_case, chosen.get(comp)))
             if not declared_choice.cannot_tell(config, comp, pooled[sel][-1], d.other)]
    if not ahead:
        return fails_what_must_pass(ctx, r, comp, sel, pooled[sel][-1])
    said = [d for d in ahead if not d.unsure] or ahead
    return beaten_or_answered(ctx, r, comp, sel, [d.rival for d in ahead], "; ".join(rival_decisions.standing_words(d, sel) for d in said), said[0].unsure, [pooled[sel][-1], *(d.other for d in said)])


def fails_what_must_pass(ctx: Context, r: Dict[str, str], comp: str, sel: str, row: Dict[str, str]) -> List[str]:
    """The finding that the one in use fails a case that must pass while no other is there to replace it: nothing measured here is good enough. Advice where a person chose it knowing that, or where the result is old."""
    sid, failed = r["solution_id"], gate_cases.why_failed(row)
    if not failed or ctx.waived("S10", f"{sid}:{sel}"):
        return []
    line = f"S10 {sid}: {sel} is in use and {failed}, and {SAYS_ITS_STEP}"
    if stale_reason(ctx.config, comp, row, True):
        ctx.advisory.append(f"{line}. Something changed since, so measure it again: `esoi run {comp} --impl {sel} --record`")
        return []
    if (held := standing_override(ctx.config, sid, sel)) and decided.ALTHOUGH + failed in (r.get("selected_by") or ""):
        ctx.advisory.append(f"{line}. {held['by']} chose it knowing that: {held['why']}")
        return []
    return [f"{line}. Mend it and measure it again, or say why it stays: {decided.keep_command(sid, sel)}"]


def beaten_or_answered(ctx: Context, r: Dict[str, str], comp: str, sel: str, better: List[str], words: str, unsure: bool, rows: List[Dict[str, str]]) -> List[str]:
    """The finding that ``better`` are ahead of the one in use: nothing where a waiver excuses it, advice where somebody decided, the lead may be chance or a result does not count yet, else a problem."""
    said = decided.answer(ctx.config, ctx.registry, r, comp, sel, better, ("S10",))
    if said is not None and said.waiver[0]:
        ctx.mark_used([said.waiver])
        return []
    line = f"S10 {r['solution_id']}: {words}"
    if advice := said.beside(r["solution_id"], sel) if said is not None and not said.changed else SETTLE if unsure else declared_choice.not_counting_yet(ctx.config, comp, *rows):
        ctx.advisory.append(f"{line}. {advice}")
        return []
    return [f"{line}. " + (said.beside(r["solution_id"], sel) if said is not None else f"Adopt the winner, or say why {sel} stays: {decided.keep_command(r['solution_id'], sel)}")]


def check_arms_have_rows(ctx: Context) -> List[str]:
    """S24: every arm a metric command names (after the first, which S10 reports) has a results row."""
    return [f"S24 {r['solution_id']}: the metric_command names {comp}/{impl}, which has no row in the results log "
            "(record it, or waive it naming why)"
            for r in ctx.solutions for comp, impl in ctx.harness_arms(r.get("metric_command", ""))[1:]
            if impl not in ctx.results.get(comp, {}) and not ctx.waived("S24", f"{r['solution_id']}:{impl}")]


def check_naive_baselines(ctx: Context) -> List[str]:
    """S25: a metric with a single implementation has a naive module in broken/ for the cases to fail."""
    bad: List[str] = []
    evaluation = ctx.config.evaluation
    for r in ctx.solutions:
        sid = r["solution_id"]
        arms = ctx.harness_arms(r.get("metric_command", ""))
        if not arms:
            continue
        own = [f for f in (evaluation / arms[0][0] / "impls").glob("*.py") if f.name != "__init__.py"]
        in_code = [i for i in ids(r.get("implementations", "")) if not i.startswith(f"{ctx.config.evaluation_dir}/")]   # an arm only calls one of these, so it is no second alternative
        if len(own) != 1 or len(in_code) > 1:   # another alternative lives in the code: there is something to compare it with
            continue
        broken = evaluation / arms[0][0] / "broken"
        baselines = [f for f in broken.glob("*.py") if f.name != "__init__.py"] if broken.is_dir() else []
        if not baselines and not ctx.waived("S25", sid):
            bad.append(f"S25 {sid}: {ctx.config.evaluation_dir}/{arms[0][0]}/broken/ has no naive module (add the naive "
                       "implementation a first draft would write; a test proves the cases fail it)")
    return bad


def simulated_problems(ctx: Context, r: Dict[str, str]) -> List[str]:
    """S31 for the implementations a solution's harness command measures that declare SIMULATED = True."""
    bad: List[str] = []
    config, sid = ctx.config, r["solution_id"]
    for comp in sorted({c for c, _ in ctx.harness_arms(r.get("metric_command", ""))}):
        for impl_path in sorted((config.evaluation / comp / "impls").glob("*.py")):
            if impl_path.name != "__init__.py" and declares_simulated(impl_path) and not ctx.waived("S31", f"{sid}:{impl_path.stem}"):
                bad.append(f"S31 {sid}: {config.evaluation_dir}/{comp}/impls/{impl_path.name} declares SIMULATED = True, "
                           "so the metric measures a scripted stand-in, not the real thing; measure real behaviour on "
                           "real inputs (a real model call, real data), keep the scripted version as a unit test, or "
                           "waive naming why this metric cannot be real")
    return bad


def check_real_metrics(ctx: Context) -> List[str]:
    """S31: no implementation declares SIMULATED = True and no metric specification admits a scripted stand-in."""
    bad: List[str] = []
    for r in ctx.solutions:
        bad += simulated_problems(ctx, r)
    for m in ctx.registry.metrics:
        for col in ("purpose", "record"):
            hit = UNREAL_METRIC.search(m.get(col, ""))
            if hit and not ctx.waived("S31", m.get("metric_id", "")):
                bad.append(f"S31 metrics.csv {m.get('metric_id', '')}: `{col}` says {hit.group(0)!r}; a metric must measure "
                           "the real thing (real model, real inputs and outputs), so change the metric or waive naming why")
    return bad


def check_evaluation_folders(ctx: Context) -> List[str]:
    """S21: every evaluation folder is named by some solution's metric command, or is listed as shared."""
    config, evaluation = ctx.config, ctx.config.evaluation
    if not evaluation.is_dir():
        return []
    metric_text = " ".join(r.get("metric_command", "") + " " + r.get("metric", "") for r in ctx.every_solution())   # a retired solution's cases stay until somebody deletes them
    named = {comp for r in ctx.every_solution() for comp, _ in ctx.harness_arms(r.get("metric_command", ""))}
    return [f"S21 {config.evaluation_dir}/{folder.name}: no solutions.csv metric_command or declared arm names this "
            "folder; make it a solution's metric or delete it"
            for folder in sorted(p for p in evaluation.iterdir() if p.is_dir())
            if folder.name not in config.shared_eval_dirs and folder.name not in named and not ctx.waived("S21", f"{config.evaluation_dir}/{folder.name}")
            and not re.search(re.escape(config.evaluation_dir) + rf"/{re.escape(folder.name)}\b", metric_text)]


def check_numbers_in_prose(ctx: Context) -> List[str]:
    """S22: no score, percentage, dollar amount or case count in a waiver reason or a specification field. In a project with neither a package nor evaluation cases nothing is scored: a number there is
    a fact of the project itself, a price or the success its owner named."""
    if not ctx.config.package and not ctx.config.evaluation.is_dir():
        return []
    bad: List[str] = []
    prose = [("waivers.csv", f"{w['rule']} {w['path']}", "reason", w["reason"]) for w in ctx.registry.waivers]
    prose += spec_prose(ctx)
    seen = set()
    for where, ident, col, text in prose:
        hit = NUMBER_IN_PROSE.search(text)
        if hit and (where, ident, col) not in seen:
            seen.add((where, ident, col))
            bad.append(f"S22 {where} {ident}: `{col}` states a number ({hit.group(0)!r}); numbers live in the results "
                       "log and the leaderboard, so name what was measured instead")
    return bad


def empty_solution_fields(ctx: Context, r: Dict[str, str]) -> List[str]:
    """S20 lines for each field a solution needs and leaves empty, and for a solution that lists no implementation (a baseline, kept only to
    measure against, does not count: ``records.is_baseline``)."""
    from esoi.structure.intent_registry.specs import is_baseline, is_one_line
    sid = r["solution_id"]
    needed = ("selected",) if ctx.waived("S26", sid) or is_one_line(r) else ("metric_ids", "selected") if adopts(r) \
        else ("problem_ids", "ideal_ids", "metric_ids", "selected")   # an adopted solution's problems and ideals are the library's
    bad: List[str] = []
    for col in needed:
        parent = {"problem_ids": "parent_problem_ids", "ideal_ids": "parent_ideal_ids"}.get(col)
        if parent and r.get(parent, "").strip():
            continue   # the problem or ideal is named in the overall network
        if col in r and not r[col].strip():
            bad.append(f"S20 {sid}: `{col}` is empty (a solution needs a problem, an ideal, a metric and a selected implementation)")
    mine = [row for row in ctx.registry.implementations if row.get("solution_id") == sid]
    if not ids(r["implementations"]) or (mine and all(is_baseline(row) for row in mine)):
        bad.append(f"S20 {sid}: lists no implementation")
    return bad


def rival_advice(ctx: Context, sid: str, comp: str, sel: str) -> None:
    """Advice (listed by --strict and --findings) on rivals the verdict compares with that are stale or not comparable."""
    if not ctx.strict and not any(w["rule"] == "S20" and w["path"].startswith(f"{sid}:") for w in ctx.registry.waivers):
        return   # nothing would be said, and no waiver is there to be found in use
    results = ctx.results.get(comp, {})
    history = stage_standings.counted_history(ctx.config, comp, ctx.history.get(comp, {}), stale_reason)
    for impl, rival_why in stale_rivals(ctx.config, comp, results, sel, stale_reason, history):
        waived = ctx.waived("S20", f"{sid}:{impl}")   # in use now, though only --strict reports the finding
        if ctx.strict and not waived:   # information: a changed file never fails the check or blocks a commit
            ctx.stale_info.append(f"S20 {sid}: the verdict compares {sel} with rival {impl}, but {rival_why}; "
                                f"re-run `esoi run {comp} --impl {impl} --record` when a decision depends on the comparison")
    for impl, rival_why in incomparable_rivals(results, sel, ctx.config.evaluation, history):
        waived = ctx.waived("S20", f"{sid}:{impl}")
        if ctx.strict and not waived:
            ctx.stale_info.append(f"S20 {sid}: rival {impl} is not comparable with {sel} ({rival_why}); "
                                f"record both on the same sample when a decision depends on the comparison")


def recorded_run_problems(ctx: Context, r: Dict[str, str]) -> List[str]:
    """S20 for a solution's selected implementation: a malformed row is a problem, a stale one is advice."""
    sid = r["solution_id"]
    arms = ctx.harness_arms(r.get("metric_command", ""))
    if not arms:
        return []   # no command that records a run: a specification, not a finding
    comp, sel = arms[0]
    row = ctx.results.get(comp, {}).get(sel)
    if row is None:
        return []   # S10 reports the missing row
    rival_advice(ctx, sid, comp, sel)
    defect = defect_reason(ctx.config, comp, row)   # a malformed row (no commit, unreadable circumstances) is a problem
    if defect:
        return [] if ctx.waived("S20", sid) else [f"S20 {sid}: {defect}; re-run `esoi run {comp} --impl {sel} --record` on committed code"]
    return stale_findings(ctx, sid, (comp, sel), row)


def stale_findings(ctx: Context, sid: str, arm: Tuple[str, str], row: Dict[str, str]) -> List[str]:
    """S20 for a well-formed row of a solution's selected arm: a to do when its expiration passed or a decision depends on it
    (``esoi check --for-decision``), else information (``ctx.stale_info``). Never a problem."""
    comp, sel = arm
    rerun = f"`esoi run {comp} --impl {sel} --record`"
    expired = stale_reasons.expired_reason(ctx.config, comp, row)   # an expiration the metric or project declares and that has passed
    changed = stale_reason(ctx.config, comp, row, True)   # other cases, other circumstances, changed or dirty code
    if not (expired or changed) or ctx.waived("S20", sid):   # a waiver counts as used only where it hides a finding
        return []
    if expired:
        ctx.advisory.append(f"S20 {sid}: {expired}; re-run {rerun}")   # to do: the metric itself says the result goes out of date
    elif ctx.for_decision:
        ctx.advisory.append(f"S20 {sid}: {changed}; a decision or release depends on it, so re-run {rerun}")   # to do: it matters now
    else:
        ctx.stale_info.append(f"S20 {sid}: {changed}; re-run {rerun} when a decision or release depends on it")   # information only
    return []


def check_complete_solutions(ctx: Context) -> List[str]:
    """S20: every solution has its fields, implementations and a current recorded run."""
    bad: List[str] = []
    for sid in [r["solution_id"] for r in ctx.every_solution()]:
        by_hand = noted_by_hand.component_of(sid)
        ctx.advisory += [f"S20 {sid}: {impl}: {why}; note how it does now: `esoi attest {sid} {impl} --result RESULT`" for impl, row in ctx.results.get(by_hand, {}).items()
                         if (why := stale_reason(ctx.config, by_hand, row)) and not ctx.waived("S20", f"{sid}:{impl}")]
    for r in ctx.solutions:
        bad += empty_solution_fields(ctx, r)
        bad += recorded_run_problems(ctx, r)
    return bad


def run(ctx: Context) -> List[str]:
    bad: List[str] = []
    for check in (check_live_code, check_provenance, check_selection, check_arms_have_rows, check_naive_baselines,
                  check_real_metrics, check_evaluation_folders, check_numbers_in_prose, check_complete_solutions):
        bad += check(ctx)
    return bad


READS = frozenset({"tree", "records", "code", "docs", "results", "config", "git", "env"})   # measurement: results, staleness through git and the day
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
