"""Run every rule over a repository and report problems, one per line: ``RULE path: message``.

``esoi check [--strict] [--write-docs]``. Exit 0 means nothing is wrong, 1 is violations. What is only not written yet is a draft: it is counted as
"to write" with the next question, apart from the violations (``esoi.structure.structure_check.to_write``), and fails only with ``--strict`` or where the
project says ``complete = true`` under ``[records]``. A specification file that is gone is named first, and what follows from it is held back. The registry is data, not code:
``components.csv`` (placement), the intent specifications (``problems.csv``, ``ideals.csv``, ``solutions.csv``,
``implementations.csv``, ``metrics.csv``), ``waivers.csv`` (justified exceptions, each of which must still
apply: rule S9) and the results log. The rules themselves are listed by ``esoi rules``; a repository adds its own
through ``plugins`` in its configuration (``esoi.structure.structure_check.rules.base``).

``--strict`` fails on what is not written yet too, and also lists results recorded on uncommitted code. A recorded result that describes older code is information (one
count line outside the to do count; ``--findings`` and ``--strict`` list each) unless its metric's expiration has passed or
``--for-decision`` says a decision or release depends on the results. ``--write-docs`` first regenerates the generated
files (``COMPONENTS.md``, the tracker tabs, and anything a plugin's ``write_docs(ctx)`` produces).
"""
from __future__ import annotations

import textwrap
from concurrent.futures import wait
from dataclasses import replace
from pathlib import Path
from typing import Callable, List, Optional, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import intents, project_code
from esoi.optimization.leaderboard import results_log, stage_standings
from esoi.understanding.readable_specs.interface import readme_write
from esoi.structure.structure_check import plain_findings, rules, to_write
from esoi.structure.structure_check.correcting_steps import FIXES, exact_step, fix_codes, fix_lines, fixes_json
from esoi.structure.intent_registry.template_sync import template
from esoi.structure.intent_registry.template_sync.interface import version_note
from esoi.understanding.review_tracker.interface import tracker_write
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import load as load_registry
from esoi.structure.structure_check.rules import entry_rules, group_cache
from esoi.structure.structure_check.rules.base import Context, RuleGroup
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
                   template=template.load_for(config), results=results_log.latest_by_impl(stage_standings.counted_results(config)),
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
    with intents.one_state(config, read=not full):
        return check_in_session(config, strict, files, for_decision, reuse, full)


def waiver_problems(ctx: Context) -> List[str]:
    """S9 for each waiver that is no longer needed or gives no reason."""
    bad: List[str] = []
    known = {rule for group in rules.BUILTIN for rule in group.summaries} if project_code.active() else None   # a plugin that was not run cannot say its waiver is unused
    for w in ctx.registry.waivers:
        if ctx.config.is_disabled(w["rule"]) or (known is not None and w["rule"] not in known):
            continue
        if (w["rule"], w["path"]) not in ctx.used_waivers:
            bad.append(f"S9 {w['rule']} {w['path']}: waiver no longer needed, delete it")
        if not w["reason"].strip():
            bad.append(f"S9 {w['rule']} {w['path']}: waiver has no reason")
    return bad


def run_order(groups: List[RuleGroup]) -> List[int]:
    """The positions of the groups in the order they run: the group that waits on child processes after the other built-in ones, which so run meanwhile, and a project's own rules after both."""
    own = {id(group) for group in rules.BUILTIN}
    return sorted(range(len(groups)), key=lambda index: (id(groups[index]) not in own, groups[index] is entry_rules.GROUP))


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
    said: List[Tuple[List[str], List[str], List[str]]] = [([], [], [])] * len(plan)   # problems, advisory and information lines of each group, in the order of the groups
    for index in run_order([group for group, *_ in plan]):
        group, name, key, found = plan[index]
        advisory, stale = len(ctx.advisory), len(ctx.stale_info)
        if found is not None:
            lines = group_cache.replay(ctx, found)
        elif key:
            effect = group_cache.effect_of(ctx, group, lambda: group.run(ctx))
            store.put(name, key, effect)
            lines = effect["problems"]
        else:
            lines = group.run(ctx)
        said[index] = ([line for line in lines if not config.is_disabled(rule_id(line))], ctx.advisory[advisory:], ctx.stale_info[stale:])
    bad = [line for lines, _, _ in said for line in lines]
    ctx.advisory[:] = [line for _, lines, _ in said for line in lines]
    ctx.stale_info[:] = [line for _, _, lines in said for line in lines]
    wait([answer for _, answer in ctx.background.values()])   # a started check no rule collected still ends before the check does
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
    return ([LEGACY_NOTE] if config.overall and not config.intent_mode else []) + version_note(config) + cascade_notes(config) + coherence_notes(config) + investigation_notes(config) + setting_notes(config)


def setting_notes(config: Config) -> List[str]:
    """One note per table of ``esoi.toml`` that has no effect (``settings_in_use``)."""
    from esoi.optimization.leaderboard import settings_in_use
    try:
        return [f"note: esoi.toml: {line}" for line in settings_in_use.unused(config, load_registry(config))]
    except Exception:   # noqa: BLE001  a note must never be the reason the check fails
        return []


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


def advisory_lines(advisory: List[str], findings: bool, draft: bool = False) -> List[str]:
    """The to-do summary of the advisory findings: a count per rule, then every line (``findings``) or how to list them. In a ``draft`` they are only advice for later, so one line says so."""
    if not advisory:
        return ["To do: no findings of the advisory rules"] if findings else []
    if draft and not findings:
        return [f"Advice: {amount(len(advisory), 'suggestion')} for later, none needed now; `esoi check --findings` lists them"]
    counts: dict = {}
    for line in advisory:
        counts[rule_id(line)] = counts.get(rule_id(line), 0) + 1
    total = ", ".join(f"{rule} {n}" for rule, n in sorted(counts.items()))
    head = f"To do: {amount(len(advisory), 'finding')} of the advisory rules ({total}); they inform and never fail the check"
    return [head] + (["  " + line for line in advisory] if findings else ["  List them with `esoi check --findings`"])


def information_lines(information: List[str], listed: bool) -> List[str]:
    """One short line with the count of stale results nothing depends on (never part of the to-do count), another with those nobody can compare here, then each one when ``listed``."""
    if not information:
        return []
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import FULL_HISTORY, NOT_COMPARABLE
    unknown = sum(NOT_COMPARABLE in line for line in information)
    older = len(information) - unknown
    head = [f"Info: {amount(older, 'recorded result')} of older code; `esoi run --stale --plan` lists them"] if older else []
    if unknown:
        head.append(f"Info: {amount(unknown, 'recorded result')} can't be compared with the code, because the commit is not in this clone ({FULL_HISTORY}); `esoi run --stale --plan` lists them")
    return head + (["  " + line for line in information] if listed else [])


def fix_acts(config: Config) -> List[dict]:
    """One ``fix-finding`` act per rule code among the problems and findings that has a correcting step: the finding, the exact command, and the override a person may make instead."""
    bad, advisory, _, _ = check_reusing(config)
    out = []
    for code in fix_codes(bad + advisory):
        if code not in FIXES:
            continue
        sample = next(line for line in bad + advisory if line.startswith(code + " "))
        key = sample.split()[1].rstrip(":") if len(sample.split()) > 1 else "KEY"
        exact = exact_step(sample)
        out.append({"id": f"fix-{code}", "text": f"{code} {FIXES[code][0]} ({textwrap.shorten(sample[len(code) + 1:], 160, placeholder=' ...')}). Next: {FIXES[code][1]}.", "command": exact or FIXES[code][2],
                    "override": f'esoi override-finding {code} {key} --why TEXT --by person --apply'})
    return out


def lost_lines(config: Config) -> List[str]:
    """One S26 line for each specification file that is gone while others still name what it held."""
    from esoi.structure.intent_registry import lost_files
    return [f"S26 {found.line}" for found in lost_files.lost(config)]


def report_lost(config: Config, gone: List[str], others: List[str], findings: bool, as_json: bool, say: Callable[[str], None]) -> int:
    """The report while a specification file is gone: the file first, and the rest only counted (most of it follows from the file and goes when it is back)."""
    if as_json:
        import json
        say(json.dumps({"problems": gone, "held_back": others, "to_write": [], "pages_to_write": [], "advisory": [], "fixes": [], "ok": False}, indent=1, ensure_ascii=False))
        return 1
    for line in gone:
        say(line)
    if others:
        say(f"Held back: {amount(len(others), 'other finding')}, which follow from the missing rows or can only be judged once they are back" + (":" if findings else "; `esoi check --findings` lists them"))
        for line in others if findings else ():
            say("  " + line)
    say(f"Structure check: FAIL, {amount(len(gone), 'problem')}")
    return 1


def draft_lines(config: Config, waiting: List[str], pages: List[str], listed: bool) -> List[str]:
    """What is still to be written: the count, the next question with its command, and the pages the tools write again."""
    if not waiting:
        return []
    out = [f"To write: {len(waiting)} (not wrong, only not written yet" + ("):" if listed else "; `esoi check --findings` lists them)")] + ["  " + line for line in waiting if listed]
    out += ["  The next one: " + line if n == 0 else "  " + line for n, line in enumerate(to_write.next_words(config))]
    if pages:
        out += [f"Pages: {amount(len(pages), 'generated page')} older than your last change; `esoi check --write-docs` writes them again"] + ["  " + line for line in pages if listed]
    return out


def run_cli(config: Config, strict: bool, write: bool, say: Callable[[str], None] = print, findings: bool = False,
            for_decision: bool = False, full: bool = False, as_json: bool = False, rules: bool = False) -> int:
    """Print the problems (they decide the exit code), then what is only not written yet, then the to-do findings of the advisory rules: a count per rule, and with
    ``findings`` every line, then one information line for stale results nothing depends on (each listed with ``findings`` or
    ``strict``). Findings and information never change the exit code. A rule group whose inputs have not changed since the last
    check is replayed, and one line says how many (``full`` runs every group and refreshes what is remembered). In a project without code all of it is said in plain
    words (``plain_findings``), unless ``rules`` asks for the rules' own lines."""
    if write:
        write_docs(config, say)
    bad, advisory, information, (reused, total) = check_reusing(config, strict, None, for_decision, reuse=bool(config.cache), full=full)
    if gone := lost_lines(config):
        return report_lost(config, gone, bad, findings, as_json, say)
    bad, waiting, pages = to_write.divided(bad, to_write.is_complete(config, strict))
    from esoi.optimization.leaderboard.noted_standing import harms_in_use
    from esoi.optimization.leaderboard.noted_by_hand import changed_since_commit
    harms, changed = harms_in_use(config), changed_since_commit(config)
    from esoi.understanding.solution_consideration import look_again
    passed = [one for one in look_again.passed(config, with_experiments=not config.has_code) if not any(one.ident in line for line in bad)]   # in a project with code the notes at the end name the experiments
    if as_json:
        import json
        say(json.dumps({"harms_in_use": [h.text for h in harms], "notes_changed": changed, "look_again": [{"id": one.ident, "day": one.day, "text": one.text, "commands": list(one.answer)} for one in passed], "problems": bad, "to_write": waiting, "pages_to_write": pages, "advisory": advisory, "fixes": fixes_json(bad + waiting + pages + advisory), "ok": not bad}, indent=1, ensure_ascii=False))
        return 1 if bad else 0
    for harm in harms:   # what hurt someone comes before anything about the specifications
        say(harm.text)
        say(f"  Stop it: {harm.stop}")
        say(f"  Keep it: {harm.keep}")
        say(f"  Change it, if nobody was harmed: {harm.changed}")
    for line in look_again.lines(passed):
        say(line)
    if changed:   # git is the audit trail of what people note, so a line that changed is named; whether that was right is theirs to say
        say(f"Results noted by hand that changed since they were last committed: {len(changed)}. If that was meant, commit them with the reason; if not, `git diff {config.results}` shows the lines")
        for text in changed:
            say(f"  {text}")
    if not config.has_code and not rules:   # people carry this out, not a program: plain words, and the rest only when asked for
        from esoi.structure.intent_registry.lifecycle import lifecycle
        left = plain_findings.once(waiting) if findings else plain_findings.that_matter(waiting)
        for line in plain_findings.report(bad, waiting, pages, advisory, findings, to_write.next_words(config) if waiting else [], lifecycle.overridden(config)):
            say(line)
        say(f"Structure check: {'FAIL, ' + amount(len(bad), 'problem') if bad else 'ok'}" + (f", {len(left)} still to write" if left else "") + (f", {amount(len(harms), 'harm')} from a way in use to decide on" if harms else ""))
        return 1 if bad else 0
    for line in bad:
        say(line)
    for line in fix_lines(bad):
        say(line)
    for line in draft_lines(config, waiting, pages, findings):
        say(line)
    for line in advisory_lines(advisory, findings, draft=bool(waiting)):
        say(line)
    for line in information_lines(information, findings or strict):
        say(line)
    from esoi.runtime.run_a_solution_flow import run_records as _records
    quiet = bool(waiting) and not findings   # a draft is told what to write next, not the counts of a project that runs
    if _records.fallback_count(config.root) or (config.has_code and not quiet):   # nothing runs in a project without software
        say(f"Info: silent fallbacks: {_records.fallback_count(config.root)} (target 0; each one is a run of the declared implementation in place of the selected one, taken with --fallback and logged in .esoi_cache/fallbacks.json)")
    from esoi.structure.intent_registry.lifecycle import lifecycle
    if lifecycle.overridden(config):
        say(f"Info: {amount(lifecycle.overridden(config), 'finding')} overridden by an owner (waivers recorded as overrides: who, when, why in the intent's knowledge)")
    from esoi.structure.intent_registry.registry import load as load_registry
    from esoi.structure.library_adoption import evolvability
    if not quiet and (line := evolvability.information(config, load_registry(config))):
        say(line)
    from esoi.understanding.risk_tags import report
    for line in report.information(config.root, load_registry(config).every_solution()):
        say(line)
    if reused:
        say(f"Info: {reused} of {total} rule groups unchanged since the last check; `esoi check --full` runs all of them. Tests: `esoi affects --tests` names those your change can reach")
    for line in (reused_notes(config, full)[0] if config.cache else notes(config)):
        say(line)
    say(f"Structure check: {'FAIL, ' + amount(len(bad), 'problem') if bad else 'ok'}" + (f", {len(waiting)} still to write" if waiting else "") + (f", {amount(len(harms), 'harm')} from a way in use to decide on" if harms else ""))
    return 1 if bad else 0


def run_cli_without_code(config: Config, strict: bool, write: bool, say: Callable[[str], None] = print, findings: bool = False,
                         for_decision: bool = False, as_json: bool = False, rules: bool = False) -> int:
    """``run_cli`` for a project whose code must not run (``esoi check --no-code``, ``project_code``): nothing remembered from an earlier check
    is read or written, and the report ends by naming what was not checked for it."""
    if write:
        say(failure("--write-docs runs the project's code, so it can't be used with --no-code"))
        return 2
    lines: List[str] = []
    with project_code.withheld_from(config.root):
        code = run_cli(replace(config, cache=False), strict, False, lines.append, findings=findings, for_decision=for_decision, as_json=as_json, rules=rules)
        skipped = project_code.not_run()
    if as_json:
        import json
        say(json.dumps({**json.loads(lines[-1]), "not_run": skipped}, indent=1, ensure_ascii=False))
        return code
    for line in lines[:-1] + [f"not run (--no-code): {what}" for what in skipped]:
        say(line)
    say(lines[-1] + (f", {amount(len(skipped), 'part')} not checked because they need the project's code" if skipped else ""))
    return code
