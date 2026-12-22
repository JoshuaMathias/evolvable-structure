"""Run every rule over a repository and report problems, one per line: ``RULE path: message``.

``esoi check [--strict] [--write-docs]``. Exit 0 is clean, 1 is violations. The registry is data, not code:
``components.csv`` (placement), the intent specifications (``problems.csv``, ``ideals.csv``, ``solutions.csv``,
``implementations.csv``, ``metrics.csv``), ``waivers.csv`` (justified exceptions, each of which must still
apply: rule S9) and the results log. The rules themselves are listed by ``esoi rules``; a repository adds its own
through ``plugins`` in its configuration (``esoi.structure.structure_check.rules.base``).

``--strict`` also lists results recorded on uncommitted code. A recorded result that describes older code is information (one
count line outside the to do count; ``--findings`` and ``--strict`` list each) unless its metric's expiration has passed or
``--for-decision`` says a decision or release depends on the results. ``--write-docs`` first regenerates the generated
files (``COMPONENTS.md``, the tracker tabs, and anything a plugin's ``write_docs(ctx)`` produces).
"""
from __future__ import annotations

import re
from concurrent.futures import wait
from pathlib import Path
from typing import Callable, List, Optional, Tuple

from esoi.structure.intent_registry import intents, tables
from esoi.optimization.leaderboard import results_log
from esoi.understanding.readable_specs.interface import readme_write
from esoi.structure.structure_check import rules
from esoi.structure.intent_registry.template_sync import template
from esoi.structure.intent_registry.template_sync.interface import version_note
from esoi.understanding.review_tracker.interface import tracker_write
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import load as load_registry
from esoi.structure.structure_check.rules import entry_rules, group_cache
from esoi.structure.structure_check.rules.base import Context
from esoi.structure.structure_check.rules.generated import render_components_doc
from esoi.runtime.implementation_selection.select import load_table
from esoi.structure.intent_registry.tables import repo_files
from esoi.structure.structure_check.rules.modulefacts import Cache


def build_context(config: Config, strict: bool = False, files: Optional[List[str]] = None, for_decision: bool = False) -> Context:
    registry = load_registry(config)
    table, error = None, ""
    if config.selection_table:
        try:
            table = dict(load_table(config.selection_table, config.root))
        except Exception as exc:   # any failure to load is the finding, reported as S14
            error = f"{type(exc).__name__}: {exc}"
    return Context(config=config, registry=registry, files=repo_files(config.root) if files is None else files,
                   template=template.load_for(config), results=results_log.latest_results(config.results_path),
                   history=results_log.all_results(config.results_path),
                   table=table, table_error=error, strict=strict, for_decision=for_decision)


def rule_id(line: str) -> str:
    return line.split(" ", 1)[0]


def check(config: Config, strict: bool = False, files: Optional[List[str]] = None) -> List[str]:
    """All problem lines for the repository, with disabled rules dropped and unused waivers reported (S9). Advisory findings of
    opt-in rules (S36 to S39 unless a rule is strict) are not in this list: ``check_all`` returns them beside it."""
    return check_all(config, strict, files)[0]


def check_all(config: Config, strict: bool = False, files: Optional[List[str]] = None) -> Tuple[List[str], List[str]]:
    """``(problems, advisory)``: the problem lines that fail the check, and the to-do lines of enabled opt-in rules that are not
    strict (each says its next action)."""
    return check_report(config, strict, files)[:2]


def check_report(config: Config, strict: bool = False, files: Optional[List[str]] = None, for_decision: bool = False) -> Tuple[List[str], List[str], List[str]]:
    """``(problems, advisory, information)``: ``check_all`` plus the stale recorded results nothing depends on (S20 lines that are
    not to do: the result describes older code, but its metric declares no passed expiration and no decision needs it now). Every
    rule group runs; ``check_reusing`` is the call that reuses a group's findings while nothing it reads has changed."""
    return check_reusing(config, strict, files, for_decision, reuse=False)[:3]


def check_reusing(config: Config, strict: bool = False, files: Optional[List[str]] = None, for_decision: bool = False,
                  reuse: bool = True, full: bool = False) -> Tuple[List[str], List[str], List[str], Tuple[int, int]]:
    """``check_report`` and ``(groups reused, groups in the check)``. With ``reuse`` a group whose inputs match the last check is
    replayed instead of run; ``full`` runs every group and refreshes what is remembered."""
    with intents.session(), tables.snapshot():   # the specification folders are found once for the whole check (finding them globs the tree), and the tree is judged as one snapshot
        return check_in_session(config, strict, files, for_decision, reuse, full)


def waiver_problems(ctx: Context) -> List[str]:
    """S9 for each waiver that is no longer needed or gives no reason."""
    bad: List[str] = []
    for w in ctx.registry.waivers:
        if ctx.config.is_disabled(w["rule"]):
            continue
        if (w["rule"], w["path"]) not in ctx.used_waivers:
            bad.append(f"S9 {w['rule']} {w['path']}: waiver no longer needed, delete it")
        if not w["reason"].strip():
            bad.append(f"S9 {w['rule']} {w['path']}: waiver has no reason")
    return bad


def check_in_session(config: Config, strict: bool, files: Optional[List[str]], for_decision: bool = False, reuse: bool = False,
                     full: bool = False) -> Tuple[List[str], List[str], List[str], Tuple[int, int]]:
    """``check_reusing`` inside an open ``intents.session``."""
    ctx = build_context(config, strict, files, for_decision)
    groups = [g for g in rules.all_groups(config) if not all(config.is_disabled(rid) for rid in g.summaries)]
    arguments = {"strict": strict, "files": files, "for_decision": for_decision}
    store = group_cache.Store(config) if reuse else None
    inputs = group_cache.Inputs(config, ctx.files, ctx.content_digest, lambda: entry_rules.chain_digest(ctx)) if reuse else None
    plan = []   # (group, name, key, stored effect or None)
    for group in groups:
        name, kinds = group_cache.group_name(group), group_cache.reads_of(group)
        key = inputs.key(name, kinds, arguments) if reuse and kinds is not None else ""
        plan.append((group, name, key, store.hit(name, key) if key and not full else None))
    if any(found is None and group is entry_rules.GROUP for group, _, _, found in plan):
        entry_rules.start_background(ctx)   # the entry checks wait on child processes: they run beside the other rules
    bad: List[str] = []
    for group, name, key, found in plan:
        if found is not None:
            lines = group_cache.replay(ctx, found)
        elif key:
            effect = group_cache.effect_of(ctx, group, lambda: group.run(ctx))
            store.put(name, key, effect)
            lines = effect["problems"]
        else:
            lines = group.run(ctx)
        bad.extend(line for line in lines if not config.is_disabled(rule_id(line)))
    wait(list(ctx.background.values()))   # a started check no rule collected still ends before the check does
    advisory_all = list(ctx.advisory)
    for w in ctx.registry.waivers:   # an owner's override (a waiver that records who made it) suppresses the open finding it names, whatever rule found it
        if not (w.get("by") or "").strip():
            continue
        code, key = w["rule"], w["path"]
        hit = lambda line: line.startswith(code + " ") and key in line
        if any(hit(l) for l in bad + advisory_all):
            ctx.used_waivers.add((code, key))
            bad = [l for l in bad if not hit(l)]
            ctx.advisory[:] = [l for l in ctx.advisory if not hit(l)]
    if not config.is_disabled("S9"):
        bad += waiver_problems(ctx)
    if ctx.modules is not None:
        ctx.modules.save(keep=set(ctx.files))
    if store is not None:
        store.save({name for _, name, key, _ in plan if key})
    return bad, list(ctx.advisory), list(ctx.stale_info), (sum(found is not None for *_, found in plan), len(plan))


LEGACY_NOTE = ("note: this repository uses the legacy two-level layout (`overall` and detailed specifications); the intent layout "
               "makes intents folders and sub-intents subfolders. See docs/how-to/migrate-to-intents.md in the esoi "
               "repository, or run `esoi intent migrate`")


NOTE_KINDS = frozenset({"tree", "records", "code", "docs", "results", "config", "git", "env"})   # the notes read what the rules read, and the history


def notes(config: Config) -> List[str]:
    """Lines that are information, not violations: they never change the exit code."""
    return note_lines(config)


def reused_notes(config: Config, full: bool = False) -> Tuple[List[str], bool]:
    """``(notes, reused)``: the notes, replayed from the last check while nothing they read has changed."""
    cache = Cache(config.root, config.cache, None)
    files = repo_files(config.root)
    return group_cache.cached_lines("notes", config, files, cache.digest, NOTE_KINDS, {}, lambda: note_lines(config), full)


def note_lines(config: Config) -> List[str]:
    return ([LEGACY_NOTE] if config.overall and not config.intent_mode else []) + version_note(config) + cascade_notes(config) + coherence_notes(config) + investigation_notes(config)


def investigation_notes(config: Config) -> List[str]:
    """Advice on investigation and experiment specifications (``esoi.understanding.solution_consideration.investigations``): gaps, revisits due, findings not yet applied."""
    from esoi.understanding.solution_consideration import experiments, investigations
    try:
        return investigations.notes(config) + experiments.notes(config)
    except Exception:   # noqa: BLE001  a note must never be the reason the check fails
        return []


def coherence_notes(config: Config) -> List[str]:
    """Notes for intents whose solution coherence paragraph leaves out solutions (``esoi.structure.intent_registry.intents.coherence_notes``)."""
    try:
        return intents.coherence_notes(config, load_registry(config))
    except Exception:   # noqa: BLE001  a note must never be the reason the check fails
        return []


def cascade_notes(config: Config) -> List[str]:
    """One note per metric whose cascading conditionals depart from the expected order (``cascade.expectation_notes``)."""
    from esoi.optimization.leaderboard import cascade_stages
    try:
        metrics = load_registry(config).metrics
    except Exception:   # noqa: BLE001  a note must never be the reason the check fails
        return []
    return [f"note: metrics.csv {m.get('metric_id', '')}: {line}" for m in metrics
            for line in cascade_stages.expectation_notes(cascade_stages.parse(m.get("cascading_conditionals", ""))[0])]


def write_docs(config: Config, say: Callable[[str], None] = print) -> None:
    """Regenerate the generated files, then the plugins' own."""
    registry = load_registry(config)
    config.structure.mkdir(parents=True, exist_ok=True)
    (config.structure / "COMPONENTS.md").write_text(render_components_doc(registry.components, config.structure_dir), encoding="utf-8")
    if config.intent_mode:
        readme_write(config, registry, say=lambda text: None)
        from esoi.understanding.readable_specs.interface import diagram_write
        diagram_write(config, registry, say=lambda text: None)
        from esoi.understanding.readable_specs.interface import field_examples
        from esoi.understanding.specification_correction.interface import record_sync
        field_examples.write(config, say=say)
        record_sync.sync(config, lambda: load_registry(config), "apply", say=say)
        from esoi.understanding.readable_specs import roots
        roots.write(config, registry, say=lambda text: None)
    if config.tracker_dir.is_dir() or registry.solutions:
        tracker_write(config, registry, say=lambda text: None)
    ctx = build_context(config)
    for module in rules.plugins(config):
        hook = getattr(module, "write_docs", None)
        if hook:
            hook(ctx)


def advisory_lines(advisory: List[str], findings: bool) -> List[str]:
    """The to-do summary of the advisory findings: a count per rule, then every line (``findings``) or how to list them."""
    if not advisory:
        return ["to do: no findings of the advisory rules"] if findings else []
    counts: dict = {}
    for line in advisory:
        counts[rule_id(line)] = counts.get(rule_id(line), 0) + 1
    total = ", ".join(f"{rule} {n}" for rule, n in sorted(counts.items()))
    head = f"to do: {len(advisory)} finding(s) of the advisory rules ({total}); they inform and never fail the check"
    return [head] + (["  " + line for line in advisory] if findings else ["  list them with `esoi check --findings`"])


def information_lines(information: List[str], listed: bool) -> List[str]:
    """One short line with the count of stale results nothing depends on (never part of the to-do count), then each one when ``listed``."""
    if not information:
        return []
    head = f"info: {len(information)} recorded result(s) describe older code; `esoi run --stale --plan` lists them"
    return [head] + (["  " + line for line in information] if listed else [])


#: The correcting step of a rule, for the rules where one is known: why the finding matters, the next step in words (printed once under the problems of that rule), and the exact
#: command for an AI (only in ``esoi check --json``). A rule not listed has no step written yet.
FIXES = {
    "S1": ("a file is not listed under any component, so ESOI cannot say what part of the structure it belongs to",
           "add it to the component that owns its folder, or give it a component of its own: `esoi components set COMPONENT_ID path \"GLOB\" --apply` (creates the component when the id is new; a project with no code components needs none)", "esoi components set COMPONENT_ID path \"GLOB\" --apply"),
    "S24": ("a metric names a result nothing has recorded, so its number cannot be read", "run it and record the result (`esoi run COMPONENT --impl NAME --record`), or override the finding as the owner with a reason",
            "esoi run COMPONENT --impl NAME --record  (or: esoi override-finding S24 KEY --why TEXT --by person --apply)"),
    "S22": ("a usage note states a number, but numbers live in the results log", "name what was measured in the usage note, and leave the number to `esoi leaderboard`", "esoi specs set SOLUTION_ID usage_notes \"TEXT WITHOUT THE NUMBER\" --by person"),
    "S2": ("a component has no role, or a layer the project does not use", "say what the folder is for: `esoi components set COMPONENT role \"TEXT\" --apply` (a role is the owner's to say)",
           "esoi components set COMPONENT_ID role \"TEXT\" --apply  (and layer, to one the project uses)"),
    "S72": ("a metric names no measuring solution and no parent metric, so its way of measuring cannot be traced", "name the measuring solution it comes from, or override the finding as the owner with a recorded reason",
            "esoi specs set METRIC_ID measuring_solution_ids MEASURING_SOLUTION_ID --by person  (or: esoi override-finding S72 METRIC_ID --why TEXT --apply)"),
    "S73": ("a solution in an intent's top list is connected to nothing and no person marked it, so nowhere shows where it fits", "place it beside its code, record who calls it, or mark it as a top solution",
            "esoi specs place --apply  (or: esoi specs set IMPLEMENTATION_ID uses_solution_ids SOLUTION_ID --by person)"),
    "S7": ("a specification file lacks a column the rules read", "add the missing column to the first line of that file (files made by `esoi intent add` and `esoi specs add` already have them)",
           "edit the first line of the named CSV file to add the column"),
    "S8": ("a generated page is older than the specifications it is made from",
           "regenerate the pages", "esoi readmes; esoi check --write-docs"),
    "S17": ("the review tracker is older than the specifications it is built from", "rebuild the tracker", "esoi tracker build"),
    "S26": ("a specification file or field the template asks for is still empty",
            "run `esoi next INTENT_ID`: it names the type to specify next (problems, then ideals, then solutions) and proposes one-liners; a single empty field is written with `esoi specs set ID FIELD VALUE --by person`",
            "esoi next INTENT_ID --json (the act names the solution to apply); esoi specs set ID FIELD VALUE --by person"),
    "S28": ("an intent is not connected to the solution it helps carry out",
            "run `esoi next INTENT_ID` for it: it asks, in plain words, which of its parent's solutions it helps carry out",
            "esoi place INTENT_ID --solution SOLUTION_ID --apply"),
}


def fix_codes(bad: List[str]) -> List[str]:
    return sorted({line.split()[0] for line in bad if re.match(r"^S\d+ ", line)}, key=lambda c: int(c[1:]))


def fix_acts(config: Config) -> List[dict]:
    """One ``fix-finding`` act per rule code among the problems and findings that has a correcting step: the finding, the exact command, and the override a person may make instead."""
    bad, advisory, _, _ = check_reusing(config)
    out = []
    for code in fix_codes(bad + advisory):
        if code not in FIXES:
            continue
        sample = next(line for line in bad + advisory if line.startswith(code + " "))
        key = sample.split()[1].rstrip(":") if len(sample.split()) > 1 else "KEY"
        out.append({"id": f"fix-{code}", "text": f"{code} {FIXES[code][0]} ({sample[len(code) + 1:][:110]}). Next: {FIXES[code][1]}.", "command": FIXES[code][2],
                    "override": f'esoi override-finding {code} {key} --why TEXT --by person --apply'})
    return out


def fix_lines(bad: List[str]) -> List[str]:
    """``fix`` lines for the rules among the problems that have a correcting step (why, then the next step in words), and one line naming those that have none."""
    codes = fix_codes(bad)
    out = [f"fix {code}: {FIXES[code][0]}. Next: {FIXES[code][1]}." for code in codes if code in FIXES]
    none = [c for c in codes if c not in FIXES]
    return out + ([f"no correcting step is written yet for: {', '.join(none)}"] if none else [])


def fixes_json(bad: List[str]) -> List[dict]:
    """The same fixes as data, with the exact command an AI runs."""
    return [{"code": c, "why": FIXES[c][0], "next": FIXES[c][1], "command": FIXES[c][2]} for c in fix_codes(bad) if c in FIXES]


def run_cli(config: Config, strict: bool, write: bool, say: Callable[[str], None] = print, findings: bool = False,
            for_decision: bool = False, full: bool = False, as_json: bool = False) -> int:
    """Print the problems (they decide the exit code), then the to-do findings of the advisory rules: a count per rule, and with
    ``findings`` every line, then one information line for stale results nothing depends on (each listed with ``findings`` or
    ``strict``). Findings and information never change the exit code. A rule group whose inputs have not changed since the last
    check is replayed, and one line says how many (``full`` runs every group and refreshes what is remembered)."""
    if write:
        write_docs(config, say)
    bad, advisory, information, (reused, total) = check_reusing(config, strict, None, for_decision, reuse=bool(config.cache), full=full)
    if as_json:
        import json
        say(json.dumps({"problems": bad, "advisory": advisory, "fixes": fixes_json(bad + advisory), "ok": not bad}, indent=1, ensure_ascii=False))
        return 1 if bad else 0
    for line in bad:
        say(line)
    for line in fix_lines(bad):
        say(line)
    for line in advisory_lines(advisory, findings):
        say(line)
    for line in information_lines(information, findings or strict):
        say(line)
    from esoi.runtime.run_a_solution_flow import run_records as _records
    say(f"info: silent fallbacks: {_records.fallback_count(config.root)} (target 0; each one is a run of the declared implementation in place of the selected one, taken with --fallback and logged in .esoi_cache/fallbacks.json)")
    from esoi.structure.intent_registry.lifecycle import lifecycle
    if lifecycle.overridden(config):
        say(f"info: {lifecycle.overridden(config)} finding(s) overridden by an owner (waivers recorded as overrides: who, when, why in the intent's knowledge)")
    if reused:
        say(f"info: {reused} of {total} rule groups unchanged since the last check; `esoi check --full` runs all of them")
    for line in (reused_notes(config, full)[0] if config.cache else notes(config)):
        say(line)
    say(f"structure check: {'FAIL, ' + str(len(bad)) + ' problem(s)' if bad else 'ok'}")
    return 1 if bad else 0
