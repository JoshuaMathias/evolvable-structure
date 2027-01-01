"""The sub-commands of the structure container: rules, specifications, template, intent layout, admission, new solutions, versions and hygiene."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from esoi.terminal_text import Failed, amount, failure, quoted
from esoi import command_table


def run_check(config, args: argparse.Namespace) -> int:
    from esoi.structure.structure_check.interface import check_run_cli, check_run_cli_without_code
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry.specify_from_code.package_of_code import not_read_yet
    with intents.session():
        if args.no_code:
            return check_run_cli_without_code(config, args.strict, args.write_docs, findings=args.findings, for_decision=args.for_decision, as_json=args.json, rules=args.rules)
        if not args.json and (note := not_read_yet(config)):
            print(note + "\n")
        return check_run_cli(config, args.strict, args.write_docs, findings=args.findings, for_decision=args.for_decision, full=args.full, as_json=args.json, rules=args.rules)


def run_rules(config, args: argparse.Namespace) -> int:
    from esoi.structure.structure_check import rules
    for rid, text in rules.summaries(config).items():
        print(f"- **{rid}** {text}" if args.markdown else f"{rid:<5}{text}")
    return 0


def run_structure_quality(config, args: argparse.Namespace) -> int:
    """Print the Structure Quality report of a path, or with ``--compare`` the comparison of two structures (advisory: the exit code is always 0)."""
    from esoi.structure.structure_check.interface import assess_path, compare_refs
    from esoi.structure.structure_quality.interface import compare_lines, report_lines
    if args.compare:
        try:
            result = compare_refs(args.compare[0], args.compare[1], args.path, args.stage, not args.fast)
        except ValueError as exc:
            print(failure(f"{exc}"), file=sys.stderr)
            return 2
        for line in compare_lines(result):
            print(line)
        return 0
    for line in report_lines(assess_path(Path(args.path), args.stage, not args.fast)):
        print(line)
    return 0


def run_template(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.template_sync.interface import sync
    return sync(config, args.source, check=args.action == "check")


def run_milestones(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import milestone_migration
    milestone_migration.migrate_tree(config, args.apply)
    return 0


def run_fields(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import fields, intents
    if args.action == "rename":
        from esoi.structure.intent_registry.specs import load_template
        # the shipped template matches the shipped rename map, so a repository whose own template copy is older still gets the new order
        done = fields.rename_tree([folder for _, folder in intents.folders(config)], load_template(), args.apply)
        for line in done:
            print(line)
        print(f"{amount(len(done), 'file')} " + ("renamed" if args.apply else "would change (dry run; pass --apply)") if done
              else "Specifications already use the current column names")
        return 0
    if args.action == "sub-intents":
        from esoi.structure.intent_registry import sub_intents
        done = sub_intents.fold_tree(config, args.apply)
        for line in done:
            print(line)
        print((f"{amount(len(done), 'change')} " + ("made" if args.apply else "planned (dry run; pass --apply)") if done
              else "Every sub-intent already implements its parent's solution directly"))
        return 0
    done = fields.migrate_tree([folder for _, folder in intents.folders(config)], args.apply)
    for line in done:
        print(line)
    print(f"{amount(len(done), 'file')} " + ("migrated" if args.apply else "would change (dry run; pass --apply)") if done
          else "Specifications already use the current fields")
    return 0


def run_migrate(config, args: argparse.Namespace) -> int:
    if args.action == "approaches":
        from esoi.structure.library_adoption import move_approaches
        return move_approaches.run_cli(config, not args.dry_run, keep=args.keep or ())
    from esoi.structure.intent_registry import measuring
    plan = measuring.migrate(config, apply=not args.dry_run)
    for line in plan.lines:
        print(line)
    for sid in plan.needs_author:
        print(f"NEEDS AUTHOR {sid}: its approach and milestones are empty, because they cannot be derived from the metric; write them (esoi specs set --by ai {sid} approach ...) "
              "or name a way of measuring that has them in the metric's measuring_solution_ids")
    print(f"{amount(plan.migrated, 'metric')} " + ("would move" if args.dry_run else "moved") + f" their name, purpose and limitations to a measuring solution "
          f"({amount(plan.created, 'solution')} " + ("would be created" if args.dry_run else "created") + f", {plan.reused} reused)" if plan.migrated
          else "No metric holds name, purpose or limitations itself")
    return 0


def print_lines(lines, error) -> int:
    """Print what a command has to say, or its error, and return the exit code (2 for an error)."""
    if error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return 0


def run_components(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import components_edit
    return print_lines(*components_edit.set_field(config, args.id, args.field, args.value, args.apply))


def run_why(config, args: argparse.Namespace) -> int:
    import json
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    found, error = trace.why(config, args.id)
    if error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2
    print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else "\n".join(trace.render_why(found)))
    return 0


def run_affects(config, args: argparse.Namespace) -> int:
    if args.tests:
        from esoi.structure.intent_registry.review_the_impact_of_a_change import tests_reached
        return tests_reached.run_cli(config, args.id, args.since)
    if not args.id:
        print(failure("Name the specification that changed, `esoi affects ID`, or ask for the test files that changed code can reach, `esoi affects --tests`"), file=sys.stderr)
        return 2
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    from esoi.structure.intent_registry import intents
    with intents.session():   # the specification folders are found once: every review written below would otherwise search the tree again
        return print_lines(*trace.affects(config, args.id, args.why, args.apply, "person" if args.by != "ai" else "ai"))


def run_reviewed(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    return print_lines(*trace.reviewed(config, args.id, args.of, args.why, args.apply, "person" if args.by != "ai" else "ai"))


def run_interpret(config, args: argparse.Namespace) -> int:
    import json
    from esoi.structure.intent_registry.interpret_a_request import interpret
    found = interpret.interpret(config, args.person, args.text, args.paid_ok)
    print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else "\n".join(interpret.render(found)))
    return 2 if found.get("error") else 0


def run_session(config, args: argparse.Namespace) -> int:
    from esoi.ui.share_a_session import owner_page, session_page
    args.subject = " ".join(args.subject)
    if args.page_kind == "status":
        return print_lines(*session_page.session(config, args.subject, args.page, args.quiet, args.looked))
    return print_lines(*owner_page.session(config, args))


def run_learn(config, args: argparse.Namespace) -> int:
    from esoi.ui.the_steps.learn_esoi import learn
    return print_lines(*learn.learn(config, args.topic, args.person, args.explain, args.known, args.apply, args.paid_ok))


def run_import(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.import_existing_material import import_material
    return print_lines(*import_material.import_document(config, args.intent_id, args.source, args.by, args.apply, args.items, args.marker))


def run_retrofit(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.import_existing_material import import_material
    return print_lines(*import_material.retrofit(args.path, args.intent, args.apply))


def run_labels(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.label_cases import labels
    if args.correct or args.confirm:
        case = args.correct or args.confirm
        field, value = (args.field, args.value) if args.correct else ("", "")
        return print_lines(*labels.correct(config, args.component, case, field, value, args.why, args.by, args.apply))
    return print_lines(*labels.sheet(config, args.component))


def run_feedback(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    return print_lines(*trace.feedback(config, args.id, args.text, args.by, args.apply))


def run_retire(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.lifecycle import lifecycle
    return print_lines(*lifecycle.retire(config, args.id, args.why, args.into, "ai" if args.by == "ai" else "person", args.apply))


def run_override(config, args: argparse.Namespace) -> int:
    from esoi.optimization.leaderboard import ways_side_by_side
    from esoi.structure.intent_registry.lifecycle import lifecycle
    if args.lift:
        return print_lines(*lifecycle.lift_override(config, args.solution, args.why, args.by, args.apply, args.agreed_by))
    return print_lines(*ways_side_by_side.decide(config, args.solution, args.implementation, args.ruled_out, args.why, args.by, args.apply, args.agreed_by, args.look))


def new_flow_function(config, found, args: argparse.Namespace) -> int:
    """Write a starter flow function in the flow.py of an intent's folder."""
    from esoi.runtime.run_a_solution_flow import flow_starters
    target = found.folder / "flow.py"
    if existing := next((p for p in (target, found.folder / "flow.json") if p.exists()), None):
        print(failure(f"{existing.relative_to(config.root)} exists; edit it, then `esoi run-flow {args.intent_id}` shows the steps"), file=sys.stderr)
        return 2
    if args.template not in flow_starters.STARTERS:
        print(failure(f"No template {args.template!r}; the templates are: {', '.join(t for t in flow_starters.STARTERS if t)}"), file=sys.stderr)
        return 2
    target.write_text(flow_starters.starter(args.template, args.intent_id, found.row.get("name") or args.intent_id, args.max), encoding="utf-8")
    print(f"Wrote {target.relative_to(config.root)}: a function to change. `esoi run-flow {args.intent_id}` shows its steps, `--diagram` draws them, `--apply` runs them; `esoi learn flows` says how a flow is written")
    return 0


def run_flow(config, args: argparse.Namespace) -> int:
    """``esoi flow new INTENT [--template converge] [--data]``: write a starter flow in the intent's folder, a function in flow.py or, with ``--data``, flow.json (never over an existing one)."""
    import json
    from pathlib import Path
    from esoi.structure.intent_registry import intents
    from esoi.runtime.run_a_solution_flow import flow_run
    found = next((i for i in intents.discover(config) if i.intent_id == args.intent_id), None)
    if found is None:
        print(failure(f"{intents.unknown(config, args.intent_id)}"), file=sys.stderr)
        return 2
    if not args.data:
        return new_flow_function(config, found, args)
    target = found.folder / "flow.json"
    if target.exists():
        print(failure(f"{target.relative_to(config.root)} exists; edit it, then `esoi run-flow {args.intent_id}` shows the steps"), file=sys.stderr)
        return 2
    if args.template == "converge":
        print(failure("The converge flow is a function: leave out --data"), file=sys.stderr)
        return 2
    if args.template == "loop":
        flow = {"inputs": {"level": 0, "limit": args.limit}, "steps": [
            {"id": "start", "bind": {"level": "level"}},
            {"id": "again", "repeat_until": "level >= limit", "max": args.max, "do": [{"id": "raise", "bind": {"level": "level + 1"}}]},
            {"id": "check", "if": "level > 2", "then": [{"id": "high", "bind": {"result": "'high'"}}], "else": [{"id": "low", "bind": {"result": "'low'"}}]}]}
    else:
        flow = {"inputs": {"items": ["first", "second"]}, "steps": [
            {"id": "start", "bind": {"count": "0"}},
            {"id": "each", "for_each": "items", "as": "item", "do": [{"id": "keep", "pause": "Keep this one?", "show": "item", "choices": [{"id": "yes"}, {"id": "no"}]}]},
            {"id": "judge", "ask_model": "'Say in one sentence what the kept items have in common'", "data": "items"}]}
    assert not flow_run.flow_problems(flow)
    target.write_text(json.dumps(flow, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {target.relative_to(config.root)}: a valid starter ({len(flow['steps'])} steps" + (f"; the loop stops after at most {args.max} iterations and asks the owner, because it needs {args.limit}; `--max` and `--limit` change that, and `esoi run-flow {args.intent_id} --max-iterations N --apply` replaces the max for one run" if args.template == "loop" else "") + f"). `esoi run-flow {args.intent_id}` shows the steps, `--apply` runs them; `esoi learn flows` prints the grammar")
    return 0


def run_disagree(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import owner_fields
    if args.show or not args.field:
        return print_lines(*owner_fields.show(config, args.id))
    return print_lines(*owner_fields.disagree(config, args.id, args.field, args.answer, args.by, args.apply))


def run_metric(config, args: argparse.Namespace) -> int:
    """``esoi metric compose SOLUTION_ID --use METRIC_A:0.6,METRIC_B:0.4 [--apply]``: the weights of a metric that combines other metrics, written into its ``formula``."""
    from esoi.structure.intent_registry import registry as registry_module, specs_edit
    loaded = registry_module.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == args.solution_id), None)
    if row is None:
        print(failure(f"{args.solution_id!r} is not a solution here"), file=sys.stderr)
        return 2
    from esoi.optimization.keep_metric_record.specify_acts import authoritative_id
    mid, linked = authoritative_id(row, loaded.metrics)
    if getattr(args, "metric", ""):
        if args.metric not in linked:
            print(failure(f"{args.metric!r} is not a metric of {args.solution_id}; its metrics are: {', '.join(linked) or 'none'}"), file=sys.stderr)
            return 2
        mid = args.metric
    if not linked:
        print(failure(f'{args.solution_id} has no metric yet: `esoi new metric {args.solution_id} "WHAT IT MEASURES" --apply` writes it, then `esoi metric compose {args.solution_id} --use A:0.6,B:0.4 --apply`'), file=sys.stderr)
        return 2
    if not mid:
        print(failure(f"{args.solution_id} has several metrics and none is authoritative: name the one to write with --metric ID ({', '.join(linked)})"), file=sys.stderr)
        return 2
    known = {m.get("metric_id") for m in loaded.metrics}
    parts = []
    for item in [x for x in (args.use or "").split(",") if x.strip()]:
        name, _, weight = item.strip().partition(":")
        try:
            value = float(weight) if weight else 1.0
        except ValueError:
            print(failure(f"The weight of {name!r} is a number, not {weight!r}: --use METRIC_A:0.6,METRIC_B:0.4"), file=sys.stderr)
            return 2
        if name not in known:
            print(failure(f"No metric {name!r}; the metrics are: {', '.join(sorted(k for k in known if k))[:300]}"), file=sys.stderr)
            return 2
        if name in [n for n, _ in parts]:
            print(failure(f"{name!r} is listed twice; give each metric once with its whole weight"), file=sys.stderr)
            return 2
        if name == mid:
            print(failure(f"{mid} cannot be a part of itself"), file=sys.stderr)
            return 2
        if value <= 0:
            print(failure(f"The weight of {name!r} must be above 0"), file=sys.stderr)
            return 2
        parts.append((name, value))
    if len(parts) < 2:
        print(failure(f"A combination names at least two metrics: `esoi metric compose {args.solution_id} --use METRIC_A:0.6,METRIC_B:0.4`"), file=sys.stderr)
        return 2
    total = sum(w for _, w in parts)
    normalised = abs(total - 1.0) > 1e-9
    parts = [(n, round(w / total, 4)) for n, w in parts]
    formula = "[" + ", ".join(f"({n}, {w:g})" for n, w in parts) + "]"
    if normalised:
        print(f"The weights summed to {total:g}, so they are normalised to 1: " + ", ".join(f"{n} {w:g}" for n, w in parts))
    lines, error = specs_edit.write_field(config, mid, "formula", formula, "upsert", "person", args.apply)
    if error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    print(f"Formula of {mid}: {formula}" + ("" if args.apply else "  (a dry run: add --apply to write it; `esoi check` and `esoi cascade` read it from the metric)"))
    return 0


def run_accept(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.lifecycle import lifecycle
    return print_lines(*lifecycle.accept(config, args.intent_id, args.why, args.by, args.apply))


def run_override_finding(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.lifecycle import lifecycle
    return print_lines(*lifecycle.override_finding(config, args.code, args.key, args.why, args.by, args.apply))


def run_away(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.lifecycle import lifecycle
    return print_lines(*lifecycle.away(config, args.owner, args.intent, args.until, args.why, args.apply, args.stand_in, args.may_choose))


def run_reply(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    return interactions.reply(config, args.person, args.act, args.choice, args.answer, args.revision, args.apply, args.as_ai)


def run_pending(config, args: argparse.Namespace) -> int:
    import json
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    if not interactions.resolved(args.person):
        print(failure("`esoi pending` needs the person key the caller supplies (--person KEY)"), file=sys.stderr)
        return 2
    held = interactions.pending(config, args.person)
    if args.json:
        print(json.dumps(held, indent=1, ensure_ascii=False))
    for a in ([] if args.json else held):
        print(f"{a['id']}  {a['status']}  {a['scope']}: {a['act'].get('question') or a['act'].get('text', '')[:100]}  (choices: {', '.join(interactions.choice_ids(a['act']))})")
        if a["act"].get("shown") is not None:
            print(f"  Shown: {json.dumps(a['act']['shown'], ensure_ascii=False)}")
    if not held and not args.json:
        print("Nothing is open for this person")
    return 0


def run_defer(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    line, error = interactions.defer(config, args.person, args.act, args.until, args.why)
    print(failure(f"{error}" if error else line), file=sys.stderr if error else sys.stdout)
    return 2 if error else 0


def run_focus(config, args: argparse.Namespace) -> int:
    import json
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    found = interactions.focus_candidates(config)
    if args.json:
        print(json.dumps(found, indent=1, ensure_ascii=False))
    else:
        for c in found:
            print(f"{c['kind']:9} {c['id']}: {c['name']}" + (f" ({c['purpose'][:80]})" if c["purpose"] else ""))
    return 0


def run_rollback(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import authorship
    from esoi.structure.intent_registry.roll_back_a_change import rollback
    with authorship.words_of(args.by if args.by not in ("person", "ai") else ""):
        return rollback.run_cli(config, args.id, args.field, args.why, args.apply, by=args.by, force=args.force)


def run_run_flow(config, args: argparse.Namespace) -> int:
    from esoi.runtime.run_a_solution_flow import flow_run
    budget = {}
    for part in [p for p in (args.budget or "").split(",") if p.strip()]:
        key, _, value = part.partition("=")
        if key.strip() not in flow_run.CAPS or not value.strip().replace(".", "", 1).isdigit():
            print(failure(f"--budget is calls=N, tokens=N, cost=N or seconds=N, joined by commas, not {part!r}"), file=sys.stderr)
            return 2
        budget[key.strip()] = float(value)
    answers = {}
    for part in args.answer or []:
        step, _, value = part.partition("=")
        if not step.strip() or not _:
            print(failure(f"--answer is STEP=ANSWER (the step id the pause shows), not {part!r}"), file=sys.stderr)
            return 2
        answers[step.strip()] = value
    inputs = {}
    for part in args.input or []:
        name, _, value = part.partition("=")
        if not name.strip() or not _:
            print(failure(f"--input is NAME=VALUE (JSON, or plain text), not {part!r}"), file=sys.stderr)
            return 2
        try:
            inputs[name.strip()] = json.loads(value)
        except ValueError:
            inputs[name.strip()] = value
    return flow_run.run_flow(config, args.intent_id, args.apply or args.simulate_calls, budget, paid_ok=args.paid_ok, answers=answers, simulate=args.simulate_calls, max_iterations=args.max_iterations,
                             inputs=inputs, draw=args.diagram)


def run_place(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import place_intent
    if args.show:
        return print_lines(*place_intent.show(config, args.intent_id))
    if not args.solution:
        print(failure("`esoi place` needs --solution ID (the solution of its parent intent that it implements), or --show to list the owners' answers"), file=sys.stderr)
        return 2
    return place_intent.run_cli(config, args.intent_id, args.solution, args.apply, args.replace, by=args.by, agreed_by=args.agreed_by)


def run_intent(config, args: argparse.Namespace) -> int:
    if getattr(args, "by", "") == "owner":
        print("Note: --by owner is the old word for --by person; it still works", file=sys.stderr)
        args.by = "person"
    if args.action == "design":
        from esoi.structure.intent_registry import integrated_self
        if not args.name or not args.vision:
            print(failure("`esoi intent design` needs NAME and --vision TEXT (the integrated self and what it is)"), file=sys.stderr)
            return 2
        return integrated_self.design(config, args.name, args.vision, args.areas, args.by, args.apply, seed=args.seed)
    from esoi.structure.intent_registry import add_intent
    name, vision = args.name, args.vision
    if args.unplaced:   # the holding intent for loose specifications: they are moved to the intent they belong to as understanding grows
        name = name or "Unplaced"
        vision = vision or "Specifications that have no intent yet are held here until they are moved to the intent they belong to."
    return add_intent.run_cli(config, name, vision, args.owner, args.under, args.apply, given_id=args.id or ("unplaced" if args.unplaced and name == "Unplaced" else ""),
                              if_missing=args.if_missing, by=args.by, unplaced=args.unplaced, implements=args.implements, peer=args.peer)


def specs_sync(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.specify_from_code import declarations
    from esoi.structure.intent_registry.specify_from_code.package_of_code import not_read_yet
    from esoi.structure.intent_registry import registry
    note = not_read_yet(config, everywhere=True)
    if note and not config.has_code:
        print(note)
        return 0
    try:
        done = declarations.sync(config, registry.load(config), declarations.scan(config), args.intent, not args.dry_run, args.start_over)
    except ValueError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        return 2
    for line in done:
        print(line)
    for line in declarations.selected_but_gone(registry.load(config), declarations.scan(config)):
        print(line)
    print((f"{amount(len(done), 'change')}" + (" (dry run)" if args.dry_run else ", now fill the text only a person can write; `esoi check` names it") if done
          else f"Specifications already match the declarations in {amount(len(read), 'file')} of code" if (read := declarations.code_files(config))
          else "No code was read, so there is nothing to compare. If this project has code, name it in esoi.toml: `package = \"NAME\"`, or `code_paths = [\"FOLDER\"]`"))
    if note:
        print(note)
    return 0


def intent_tree_problems(config) -> list:
    """The problems of the specifications of every intent folder, checked together against the whole intent tree."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.structure.intent_registry.template_sync import template
    from esoi.structure.intent_registry.specs import check_specs, check_headers, tables_of
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    loaded, tpl = registry.load(config), template.load_for(config)
    tree = tables_of(loaded)
    every = {e: {r.get(k, "") for r in tree[e]} - {""} for e, k in
             {"problem": "problem_id", "ideal": "ideal_id", "solution": "solution_id",
              "implementation": "implementation_id", "metric": "metric_id"}.items()}
    problems = [line for _, folder in intents.folders(config) for line in check_headers(folder, tpl, approved=config.approved_fields, metric_command=config.metric_command)]
    problems += check_specs(config.structure, tpl, set(archived_ids(config)), overall=every, tables=tree, retired={"overall_solution_ids"}, scope="the intent tree",
                             operator_types=config.operator_types, approved=config.approved_fields, metric_command=config.metric_command,
                             applied=loaded.applied)
    return problems


def flat_specs_problems(config) -> list:
    """The problems of a repository's single specification folder, checked against its overall ids."""
    from esoi.structure.intent_registry.template_sync import template
    from esoi.structure.intent_registry.specs import check_specs, overall_ids
    overall = overall_ids(config.root / config.overall) if config.overall and (config.root / config.overall).is_dir() else None
    return check_specs(config.structure, template.load_for(config), overall=overall, operator_types=config.operator_types, approved=config.approved_fields, metric_command=config.metric_command)


def specs_check(config, args: argparse.Namespace) -> int:
    from esoi.structure.structure_check import to_write
    problems = intent_tree_problems(config) if config.intent_mode else flat_specs_problems(config)
    wrong, waiting, _ = to_write.divided([f"S26 {line}" for line in problems], to_write.is_complete(config))
    for line in wrong:
        print(line.removeprefix("S26 "))
    if waiting:
        print(f"To write: {len(waiting)} (not wrong, only not written yet; `esoi check --findings` lists them)")
    return 1 if wrong else 0


def run_specs(config, args: argparse.Namespace) -> int:
    if args.action in ("where", "show", "set", "edit", "pages", "apply", "add", "move", "write", "group"):
        return run_spec_pages(config, args)
    if args.action == "corrections":
        return run_corrections(config, args)
    if args.action in ("place", "gather"):
        from esoi.structure.intent_registry import registry
        from esoi.structure.intent_registry.interface import besidecode_run_cli
        from esoi.understanding.readable_specs.interface import readme_write
        return besidecode_run_cli(config, "beside" if args.action == "place" else "gather", args.apply,
                                  after_apply=lambda moved: readme_write(moved, registry.load(moved), say=lambda text: None))
    if args.action == "sync":
        return specs_sync(config, args)
    return specs_check(config, args)


def run_corrections(config, args: argparse.Namespace) -> int:
    """``esoi specs corrections [ID] [--since REV [--until REV]] [--calibrate]``: record the owner's corrections of a specification from git, list them, or check them offline."""
    from esoi.structure.intent_registry import corrections
    if args.calibrate:
        from esoi.understanding.specification_writing import learning
        lines, ok = learning.calibrate(config)
        print("\n".join(lines))
        return 0 if ok else 1
    if args.since:
        if not args.target:
            print(failure("`esoi specs corrections --since REV` needs the id of a specification"), file=sys.stderr)
            return 2
        pairs, note = corrections.from_git(config, args.target, args.since, args.until, by=args.by)
        if note:
            print(failure(f"{note}"), file=sys.stderr)
            return 2
        added = corrections.record(config, pairs)
        print(f"{args.target}: {amount(len(pairs), 'corrected field')} between {args.since} and {args.until or 'the working copy'}; {added} newly recorded in {corrections.path_of(config).relative_to(config.root)}")
        return 0
    rows = [r for r in corrections.read(config) if not args.target or r["spec_id"] == args.target]
    for r in rows:
        print(f"{r['spec_id']} {r['field']} ({r['date']}, {r['by']}): {r['before'][:80]!r} -> {r['after'][:80]!r}")
    print(f"{amount(len(rows), 'correction')}")
    return 0


def run_spec_pages(config, args: argparse.Namespace) -> int:
    """``esoi specs where|show|set|edit|pages|apply``: one specification by id, and the pages that show the specifications as documents. A name after ``--by`` writes as a person, and is whose words they are."""
    from esoi.structure.intent_registry import authorship
    named = args.by if args.by not in ("person", "ai") else ""
    args.by = "person" if named else args.by
    with authorship.words_of(named):
        return spec_page_action(config, args, named)


def spec_page_action(config, args: argparse.Namespace, named: str) -> int:
    from esoi.understanding.specification_correction.interface import spec_commands as commands
    if args.action in ("where", "show", "set", "edit") and not args.target:
        print(failure(f"`esoi specs {args.action}` needs the id of a specification"), file=sys.stderr)
        return 2
    if args.action == "write":
        from esoi.structure.intent_registry import specs_edit
        if not (args.target and args.field and args.value):
            print(failure("`esoi specs write` needs ID FIELD VALUE [--mode upsert|create|update|keep] [--by ai|person]"), file=sys.stderr)
            return 2
        return print_lines(*specs_edit.write_field(config, args.target, args.field, args.value, args.mode, args.by, args.apply))
    if args.action == "group":
        from esoi.structure.intent_registry import specs_edit
        named = [x for x in (args.target, args.field, args.value) if x]
        if not named or not args.under:
            print(failure("`esoi specs group INTENT_A INTENT_B ... --under PARENT [--apply]` moves those intents (up to three named here; `unplaced` means every intent that implements nothing) into PARENT's folder; a dry run without --apply"), file=sys.stderr)
            return 2
        return print_lines(*specs_edit.group(config, named, args.under, args.apply))
    if args.action in ("add", "move"):
        from esoi.structure.intent_registry import specs_edit
        if not args.target or (args.action == "add" and not (args.field and args.value)) or (args.action == "move" and not args.to):
            print(failure("`esoi specs add` needs INTENT_ID TYPE \"TEXT\" (type: problem, ideal or solution); `esoi specs move` needs ID --to INTENT_ID"), file=sys.stderr)
            return 2
        return specs_edit.run_cli(config, args.action, args.target, args.field, args.value, args.to, args.by, args.apply, solution=args.solution)
    problems = lambda: intent_tree_problems(config) if config.intent_mode else flat_specs_problems(config)
    if args.action == "where":
        return commands.where(config, args.target)
    if args.action == "show":
        code = commands.show(config, args.target, args.out)
        held = next((i for i in __import__("esoi.structure.intent_registry.intents", fromlist=["discover"]).discover(config) if i.intent_id == args.target), None)
        if held is not None and code == 0 and not args.out:   # an intent also lists the specifications it holds, so a move can be seen
            from esoi.structure.intent_registry.tables import read_csv
            for name, key in (("problems.csv", "problem_id"), ("ideals.csv", "ideal_id"), ("solutions.csv", "solution_id"), ("metrics.csv", "metric_id")):
                rows = read_csv(held.folder / name) if (held.folder / name).is_file() else []
                if rows:
                    print(f"\nHolds {name[:-4]}: " + ", ".join(r.get(key, "") for r in rows))
        return code
    if args.action == "set":
        if not args.field or (args.value is None and not args.from_file):
            print(failure("`esoi specs set` needs ID FIELD VALUE (or --from-file FILE)"), file=sys.stderr)
            return 2
        from esoi.structure.intent_registry import owner_fields
        text = args.value if args.value is not None else open(args.from_file, encoding="utf-8").read()
        if args.agreed_by and not (named and args.confirm):
            print(failure("--agreed-by goes with --confirm and --by NAME"), file=sys.stderr)
            return 2
        if named:
            write, message = owner_fields.before_set(config, args.target, args.field, text, named, args.confirm, args.agreed_by)
            if message:
                print(message)
            if not write:
                return 0 if "is held as a proposal" in message else 2
        code = commands.set_field(config, args.target, args.field, args.value, args.from_file, args.by, problems, replace_human=args.replace_human)
        if code == 0:
            from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
            found, _ = trace.dependents(config, args.target)
            if found:
                print(f"To review, because of {args.target}: {amount(len(found), 'specification')}. Command: `esoi affects {args.target} --why TEXT --apply`")
        if named and code == 0:
            owner_fields.after_set(config, args.target, args.field, text, named, args.confirm, args.agreed_by)
        return code
    if args.action == "edit":
        return commands.edit(config, args.target, args.file, args.prefer, args.by, problems, replace_human=args.replace_human)
    if args.action == "pages":
        return commands.pages(config, args.check)
    return commands.apply(config, args.prefer, args.by, args.dry_run, replace_human=args.replace_human)


def run_admit(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.interface import admit_run_cli
    return admit_run_cli(config, registry.load(config), args.solution, args.name, args.why, args.uses, args.artifact, args.changed,
                         say=lambda text: print(text, file=sys.stderr if isinstance(text, Failed) else sys.stdout))


def run_apply(config, args: argparse.Namespace) -> int:
    from esoi.structure.library_adoption import apply_in_project
    return apply_in_project.run_cli(config, args)


def run_answer(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import registry
    from esoi.structure.library_adoption import answers_in_project
    options = {k: v for k, v in vars(args).items() if v and k in ("given", "said", "keep", "cut", "answer", "certainty", "option", "choose", "options", "does_it", "went", "learned", "new", "json")}
    if args.words or args.meaning or args.look or not options and any(r.get("solution_id") == args.intent for r in registry.load(config).every_solution()):      # one question about a solution, answered in their words
        from esoi.optimization.keep_metric_record import understood
        return understood.run_cli(config, args.intent, args.words, args.apply, fail=lambda text: print(text, file=sys.stderr), means=args.meaning, look=args.look, by=args.person or args.by)
    return answers_in_project.run_cli(config, args)


def turn_metric(config, solution_id: str, row, direction: str, by: str, apply: bool) -> int:
    """``esoi new metric SOLUTION --lower-is-better`` for a metric that is written: its words stay, with which way is better behind them."""
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import closed_answers
    from esoi.structure.intent_registry import measuring, rowedit
    ident = next((sid for sid in measuring.measuring_ids(row) if (held := rowedit.locate(config, sid)) and (held.row.get("purpose") or "").strip()), row["metric_id"])      # where its words are kept
    before = " ".join((row.get("purpose") or row.get("name") or "").split())
    words = f"{closed_answers.without_better(before)} ({direction} is better)"
    if closed_answers.better(before) == direction:
        print(f"{ident} says so already: {before}")
        return 0
    if apply:
        try:
            rowedit.set_fields(config, ident, {"purpose": words, **({"name": words} if (row.get("name") or "") == (row.get("purpose") or "") else {})}, by)
        except (rowedit.UnknownField, KeyError, ValueError) as exc:
            print(failure(f"{exc}"), file=sys.stderr)
            return 2
    print(f"{'Wrote' if apply else 'Would write'} {ident}: {words}")
    return print_lines(understood.metric_said_back(solution_id, words, metric_id=ident) + ([] if apply else ["Nothing is written yet: add --apply"]), None)


def run_new(config, args: argparse.Namespace) -> int:
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import closed_answers, left_open, noted_by_hand, noted_standing
    from esoi.structure.library_adoption import written_for_a_person
    if args.what == "implementation" and args.id and closed_answers.unknown(args.name or ""):      # no other way comes to mind: the one there is can be tried
        if args.apply:
            print("\n".join(left_open.leave(config, args.id, "another way")))
        else:
            print("Would keep that no other way is known yet (add --apply)")
        return 0
    if args.what != "metric" and (args.lower_is_better or args.higher_is_better):
        print(failure("--lower-is-better and --higher-is-better go with `esoi new metric`"), file=sys.stderr)
        return 2
    if args.what == "metric":   # the metric of a solution in one command: the row `metric-SOLUTION`, linked to it, with its cases file; the formula and cases are the owner's to fill
        from esoi.structure.intent_registry import registry as registry_module, specs_edit
        every = [r for r in registry_module.load(config).every_solution() if r.get("solution_id")]
        if not (args.name or "").strip() and " " in args.id:   # `esoi new metric "WHAT IT MEASURES"`: the one solution of the project is the one meant
            args.name, args.id = args.id, (every[0]["solution_id"] if len(every) == 1 else "")
            if not args.id:
                listed = ", ".join(r["solution_id"] for r in every[:12]) or 'none yet (esoi specs add INTENT solution "TEXT" --apply)'
                print(failure(f'Say which solution: `esoi new metric SOLUTION_ID "WHAT IT MEASURES" --apply`; the solutions are: {listed}'), file=sys.stderr)
                return 2
        if not args.name and (args.lower_is_better or args.higher_is_better) and (held := noted_standing.metrics_of(registry_module.load(config), args.id)):
            return turn_metric(config, args.id, held[0], "lower" if args.lower_is_better else "higher", args.by, args.apply)
        if args.name and (args.lower_is_better or args.higher_is_better):      # kept in the metric's own words, where every result noted later reads it
            from esoi.optimization.leaderboard.closed_answers import better
            wanted = "lower" if args.lower_is_better else "higher"
            said = better(args.name)
            if said not in ("", wanted):
                print(failure(f"“{args.name}” says that {said} is better, and --{wanted}-is-better says the opposite: leave one of them out"), file=sys.stderr)
                return 2
            args.name += "" if said else f" ({wanted} is better)"
        row = next((r for r in every if r.get("solution_id") == args.id), None)
        if row is not None and any(m.get("metric_id") == f"metric-{args.id}" for m in registry_module.load(config).metrics):   # `esoi new solution` made it already
            from esoi.structure.intent_registry.specify_from_code import newsolution
            if args.apply and (wrote := newsolution.scaffold_cases(config, args.id)):   # its cases or scorer were never written: completed here
                coded, where = specs_edit.is_coded(config, args.id), specs_edit.rowedit.locate(config, f"metric-{args.id}")
                if not (where.row.get("command") or "").startswith("esoi run "):
                    specs_edit.rowedit.write_changes(config, where, {"command": f"esoi run {args.id.replace('-', '_')} --impl {coded}"}, "ai")
                print("\n".join(f"Wrote {rel}" for rel in wrote) + f"\nNext: put a real input and the answer you expect in the example case, then `esoi run {args.id.replace('-', '_')} --impl {coded}`")
                return 0
            print(f"Metric metric-{args.id} exists (created by `esoi new solution`): set its text with `esoi specs set metric-{args.id} purpose {quoted(args.name or 'WHAT IT MEASURES')} --by person`, then `esoi next {args.id}` names the formula and the cases; to combine other metrics: `esoi metric compose {args.id} --use METRIC_A:0.6,METRIC_B:0.4 --apply`; when someone else wants something else, give it a metric of its own: `esoi specs add {row.get('intent_id') or 'INTENT'} metric \"WHAT THEY WANT\" --solution {args.id} --apply`")
            return 0
        if row is None:
            print(failure(f"{args.id!r} is not a solution here; `esoi new metric SOLUTION_ID \"WHAT IT MEASURES\" [--apply]`"), file=sys.stderr)
            return 2
        if not (args.name or "").strip():
            print(failure(f'Say what it measures: `esoi new metric {args.id} "WHAT IT MEASURES, as a share or a count" --apply`'), file=sys.stderr)
            return 2
        from esoi.structure.intent_registry import rowedit as rowedit_module, intents as intents_module
        located = rowedit_module.locate(config, args.id)
        holder = next((i.intent_id for i in intents_module.discover(config) if located is not None and i.folder == located.folder and i.intent_id), "") if not row.get("intent_id") else row["intent_id"]
        if not (holder or row.get("intent_id")):
            print(failure(f'{args.id} belongs to no intent yet (this project has none): `esoi intent add NAME --vision "WHAT THE PROJECT IS FOR" --apply` writes the first, then `esoi new metric {args.id} "WHAT IT MEASURES" --apply`'), file=sys.stderr)
            return 2
        lines, error = specs_edit.add(config, holder or row.get("intent_id", ""), "metric", args.name, args.by, args.apply, ident=f"metric-{args.id}", solution=args.id)
        if error:
            print(failure(f"{error}"), file=sys.stderr)
            return 2
        if args.apply and written_for_a_person.reads(config):
            lines = written_for_a_person.wrote(config, "how you will tell", args.name, args.id)
            print(lines.pop(0))
        said_back = understood.metric_said_back(args.id, args.name, (row or {}).get("intent_id") or "INTENT")
        for line in [*said_back, *lines]:
            print(line)
        if args.apply and written_for_a_person.reads(config):
            return 0
        ways = [i["implementation_id"].partition(":")[2] for i in registry_module.load(config).implementations if i.get("solution_id") == args.id and not (i.get("archived") or "").strip()]
        if not specs_edit.is_coded(config, args.id) and len(ways) > 1:
            print(f"Next: try the {len(ways)} ways ({', '.join(ways)}) and note how each goes, `esoi attest {args.id} NAME --result RESULT`" + ("" if args.apply else "; add --apply to write"))
            return 0
        if not specs_edit.is_coded(config, args.id):
            print(f"Next: add the alternatives in words, `esoi new implementation {args.id} \"WORDS\" --apply`, and note how each try goes" + ("" if args.apply else "; add --apply to write"))
            print(noted_by_hand.NOT_AGAINST)
            return 0
        if args.apply:
            print(f"Next: put a real input and the answer you expect in the example case, then `esoi run {args.id.replace('-', '_')} --impl {specs_edit.is_coded(config, args.id)}`")
        print(f"When you improve it on purpose: `esoi specs set metric-{args.id} formula \"[(MEASURING_SOLUTION_ID, 1.0)]\" --by person` ({__import__('esoi.optimization.keep_metric_record.specify_acts', fromlist=['x']).FORMULA_WORDS}), and the cases in the cases file; `esoi next {args.id}` names each empty field" + ("" if args.apply else "; add --apply to write"))
        return 0
    if args.what == "implementation":
        from esoi.structure.intent_registry.specify_from_code import newsolution
        try:
            lines = newsolution.create_implementation(config, args.id, args.name, args.apply)
            return print_lines(written_for_a_person.wrote(config, "a way to do it", args.name, args.id) if args.apply and written_for_a_person.reads(config) else lines, None)
        except ValueError as exc:
            print(failure(f"{exc}"), file=sys.stderr)
            return 2
    from esoi.structure.intent_registry.specify_from_code.interface import create
    try:
        written = create(config, args.id, args.intent, apply=args.apply, purpose=args.name or "", by=args.by)
    except ValueError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        if "configured package" in str(exc):
            top = next((i.intent_id for i in __import__("esoi.structure.intent_registry.intents", fromlist=["x"]).discover(config) if i.is_top and i.intent_id), "") or "mine"
            from esoi.structure.intent_registry.specify_from_code.package_of_code import packages
            name = next((found for found, _ in packages(config.root)), top.replace("-", "_"))
            print(failure(f"Not code? Say in words what it is for, and nothing else is needed: `esoi new solution {args.id} \"WHAT IT IS FOR\" --apply`"), file=sys.stderr)
            print(failure(f"A solution's code lives in a package: add one with `echo 'package = \"{name}\"' >> esoi.toml` and `mkdir {name}`, then run `esoi new solution {args.id}` again"), file=sys.stderr)
        return 2
    if args.apply and args.name and written_for_a_person.reads(config):
        return print_lines([*written_for_a_person.wrote(config, "what to get done", args.name, args.id)[:1], f"In commands it is called {args.id}", *written_for_a_person.what_next(config, args.id)], None)
    for rel in written:
        print(f"{'Wrote' if args.apply else 'Would write'} {rel}")
    if not args.apply:
        said = f" {quoted(args.name)}" if args.name else ""
        print(f"A dry run: nothing was written. `esoi new solution {args.id}{said} --apply` writes these files" + (f" into intent {args.intent}" if args.intent else "")
              + ("" if said else f". For a small part, say what it is for and it starts as one line: `esoi new solution {args.id} \"WHAT IT IS FOR\" --apply`"))
        return 0
    if args.name and not config.package_dir:
        print(f"Next: add at least two ways to do it, in words: `esoi new implementation {args.id} \"WORDS\" --apply`; what to look at, now or later: `esoi new metric {args.id} \"WHAT TELLS YOU IT WORKS\" --apply`\n{noted_by_hand.NOT_AGAINST}")
        from esoi.structure.intent_registry.specify_from_code.package_of_code import how_to_name_it
        if note := how_to_name_it(config):
            print("\n" + note)
        return 0
    if args.name:
        print(f"Next: write its code, then `esoi check --write-docs`. One line is enough for a small part. When you want to improve it on purpose: "
              f"`esoi new metric {args.id} \"WHAT IT MEASURES\" --apply` starts its cases, and `esoi next {args.id}` names the rest")
        return 0
    comp = args.id.replace("-", "_")
    print(f"Next: what only you can fill in: the problem it answers (`esoi next` names each empty field with its command), the metric's formula and cascading conditionals "
          f"(`esoi specs set metric-{args.id} formula \"TEXT\" --by person`), and the cases in evaluation/components/{comp}/cases.json. `esoi run {comp} --impl simple` already runs "
          f"the one stub case; then `esoi check --write-docs` and `esoi run {comp} --impl simple --record`")
    return 0


def run_version(config, args: argparse.Namespace) -> int:
    """``esoi version``: works without a configuration; ``--record`` needs one."""
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry.template_sync.interface import VersionError, record, versioning_report
    try:
        config = config_module.load(args.config)
    except config_module.ConfigMissing:
        config = None
    except config_module.ConfigError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        return 2
    if args.record:
        if config is None:
            print(failure("No esoi.toml found to record the template version in"), file=sys.stderr)
            return 2
        from esoi.structure.library_adoption.evolvability import becoming_approaches
        warned = becoming_approaches(config)
        try:
            print(f"Wrote {record(config)} under [records] in {config.source.name}")
        except VersionError as exc:
            print(failure(f"{exc}"), file=sys.stderr)
            return 2
        if warned:
            print(warned)
        return 0
    for line in versioning_report(config, args.package_version):
        print(line)
    return 0


def run_parts(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.registry import load as load_registry
    from esoi.structure.intent_registry.specify_from_code import parts
    return parts.run_cli(config, load_registry(config), args.about, args.json)


def run_evolvability(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.registry import load as load_registry
    from esoi.structure.library_adoption import evolvability
    return evolvability.run_cli(config, load_registry(config), args.solution, args.json)


def run_hygiene(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.structure_check.interface import HygieneError, allowances_from, hygiene_run_cli, hygiene_say_shapes
    table = {}
    try:
        table = config_module.load(args.config, Path(args.root)).hygiene
    except config_module.ConfigMissing:
        pass   # a folder with no configuration is scanned with the built-in allowances
    except config_module.ConfigError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        return 2
    try:
        allow = allowances_from(table)
    except HygieneError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        return 2
    if args.shapes:
        return hygiene_say_shapes(allow)
    return hygiene_run_cli(Path(args.root), args.staged, args.history, allow)


TABLE = """
check | | Run every rule
    --strict | action=store_true | For CI: also fail on what is only not written yet, and on results recorded on uncommitted code (`complete = true` under [records] in esoi.toml says the first always)
    --for-decision | action=store_true | A decision or release depends on the recorded results now: a result that describes older code is then a to-do
    --findings | action=store_true | List every finding of the opt-in rules S36 to S39 with a count per rule (exit 0; they never fail the check)
    --rules | action=store_true | In a project without code: also the rule numbers and the notes about how the specifications fit together (a project with code always shows them)
    --write-docs | action=store_true | Regenerate the generated files first
    --json | action=store_true | Print the problems, the advisory findings and each fix with its exact command as JSON (for an AI)
    --no-code | action=store_true | For a project you do not trust: run nothing of its code (rule plugins, selection table, case_sources.py, verifier, entry examples) and say what was left out
    --full | action=store_true | Run every rule group again (the check otherwise replays a group whose inputs have not changed since the last check) and refresh what is remembered
rules | | List the rules
    --markdown | action=store_true |
structure-quality | needs_config=False | Score how well a project's code and specifications divide the work (advisory, never fails)
    path | nargs=? default=. | The project (with --compare: the repository that git references are read from)
    --stage | type=int choices=1,2 default=1 | 1: static code and specifications; 2: also co-change mined from git history
    --compare | nargs=2 metavar=BEFORE,AFTER | Compare two structures, each a folder or a git reference (a restructuring is kept only when the number holds or rises)
    --fast | action=store_true | Leave the flow dimension unmeasured (it reads the specifications and costs most of the time on a large project)
template | | The intent template
    action | choices=sync,check |
    --source | default=None | The SKILL.md-style file holding the template
specs | aliases=records | Check, sync, move, find, show, change or edit specifications, and keep the SPECS.md pages and the CSV files in step
    action | nargs=? default=check choices=check,sync,place,gather,where,show,set,edit,pages,apply,corrections,add,move,write,group | Check (default), sync, place, gather; corrections ID: the owner's before and after text of a specification's fields, read from git (--since REV) and recorded, or listed (no --since), and --calibrate: the offline calibration check; where ID: the file and page holding a specification; show ID: it as a document; set ID FIELD VALUE: change one field; edit ID: change it in your editor or from --file; pages: write the SPECS.md pages; apply: write a person's page edits into the CSV files
    target | nargs=? default= | For where, show, set, edit: the id of the specification (an intent id too)
    field | nargs=? default= | For set: the field to change (its column name, or its name on the page)
    value | nargs=? default=None | For set: the new text, `""` to empty the field (a list takes `;` between entries)
    --from-file | default= | For set: take the new text from this file
    --out | default= | For show: write the document to this file
    --file | default= | For edit: read the changed document from this file instead of opening an editor
    --prefer | choices=page,records default= | For edit, apply: when a field changed on the page and in the specifications, keep the page's or the specifications' text (default: leave it and list it)
    --by | default=person-or-ai | For set, edit, apply: person, ai, or the name of an owner of the intent (it is recorded, and a different owner's value is held as a proposal); written to the file's reviewed_by column when it has one (left out: ai when an AI agent runs the command, else person)
    --confirm | action=store_true | For set: the owner of the parent intent decides (with no parent owner, the co-owners agree and one of them decides): write this value over the one a different owner wrote. Another owner's different text stays visible until they agree
    --agreed-by | default= | For set: with --confirm, when the parent intent has no owner: the co-owners who agree with this text, NAME,NAME (all of the intent's owners)
    --replace-human | action=store_true | Set, edit, apply with --by ai: replace a field a person wrote (listed in human_written_fields); without it such a write is refused
    --check | action=store_true | For pages: list the pages that are out of date or hold unapplied edits, writing nothing
    --solution | default= | Add metric: the solution of the intent that the metric measures
    --mode | choices=upsert,create,update,keep default=upsert | For write: create an absent field, revise a present one, only create, only revise, or keep (a person's field is never overwritten by an AI)
    --to | default= | For move: the intent to move the specification to
    --under | default= | For group: the intent whose folder the intents are moved into (a dry run without --apply)
    --apply | action=store_true | For place, gather, add, move: write the change (a dry run without it)
    --intent | default=None | For sync: the intent whose folder receives new rows (default: the top intent)
    --dry-run | action=store_true | For sync: list the rows without writing them
    --start-over | action=store_true | For sync: a specification file is gone and cannot be restored, so write again only what the code knows
    --since | default= | For corrections: the revision that holds the text before the person's change
    --until | default= | For corrections: the revision that holds the text after (default: the working copy)
    --calibrate | action=store_true | For corrections: check the recorded pairs offline against the brief and the stored ratings (no model call)
admit | | Take a newly found technology into the structure, or record a justified change to it
    solution | |
    name | nargs=? default= | The technology (an implementation of the solution)
    --why | default=None | Why it is worth measuring (left out: the name says it), or why the specification changes
    --uses | action=append default=[] metavar=SOLUTION | A solution a composite arm is built over (repeatable)
    --artifact,--filepath | default= | Where the implementation exists (a code file or `file::Symbol`, a document, a URL; `--filepath` is the old name), when it does
    --changed | default= | Record a change to the specification (interface, merge, split, hierarchy) in the solution's knowledge
apply | | Apply solutions that exist to an intent: name one to see its application question and parameters, or give drafted one-liners to find what already does each (a dry run without --apply)
    what | nargs=* | A solution (an id here, @library/id or @esoi/id) or one already applied, or the lines of a list, each in quotes
    --to | required=True | The intent
    --answer | default=None | The answer to the solution's application question, in the owner's words
    --set | action=append default=[] metavar=NAME=VALUE | The value of a parameter (repeatable); {"from": "NAME"} passes down a parameter of the solution the intent carries out
    --certainty | default= | How sure the person is: Open, Guessing, "Between a few", Leaning or Decided; alone, it confirms what is drafted
    --drafts | default= | A file with the whole list, each line with the solution chosen for it (the lines with --json print it to fill in; - reads standard input)
    --keep | default= | The drafted lines the owner wants: their ids joined by commas, or all
    --cut | default= | The lines the owner doesn't want
    --by | choices=person,ai default=person-or-ai | Whose words these are (left out: an AI agent's when one runs the command, and then a draft until a person confirms it)
    --json | action=store_true | As data
    --apply | action=store_true | Write it (a dry run without it)
answer | | Everything open for an intent, and many answers taken back at once from what somebody said: stated ones are used, implied and suggested ones are shown to the owner as drafts (a dry run without --apply)
    intent | nargs=? default= | The intent (left out: the only one, or a new one when something was said and nothing exists yet), or the solution whose open question WORDS answer
    words | nargs=? default= | With a solution: the answer to what `esoi next` asks about it, or to an earlier question the words begin with, such as "how often: every week"; it is said back as it was understood
    --meaning | default= metavar=ANSWER | With a solution and WORDS that name a question ("how often"): what the answer that is kept means, such as "every week". The words that were given stay beside it
    --look | default= metavar=YYYY-MM-DD | With a solution: the day to look at it again, from which `esoi next` begins with it whenever it is typed; it takes the place of the earlier day
    --from | dest=given default= metavar=FILE | The reply taken apart: said, keep, cut and answers, as `esoi answer` shows the form (- reads standard input)
    --said | default= | The words as they were said
    --keep | default= | What the owner wants of the drafts: all, or ids joined by commas
    --cut | default= | What the owner doesn't want: ids joined by commas
    --answer | action=append default=[] metavar=NUMBER=ANSWER | The owner's own answer to something that is shown with a number (repeatable)
    --certainty | action=append default=[] metavar=LETTER=LEVEL | How sure the owner is of a line or a value now: Open, Guessing, "Between a few", Leaning or Decided (repeatable)
    --choose | action=append default=[] metavar=OPTION | What they will do, of several options: its number, its id or its own words (repeatable); something new is given with --option too
    --option | action=append default=[] metavar=TEXT | Something that could be done, as they say it (repeatable): shown beside the others, to choose from
    --because | default= metavar=WHY | Why they chose it, with --choose: kept as they said it, as the reason of that solution in this intent
    --options | nargs=* default=None metavar=LINE | Show every option of the intent with what is known of it, or every way to do one line
    --does-it | default= metavar=SOLUTION | Which solution does what was chosen: one that is here already (its id or @library/id), or what a new one is for, in words that fit others too
    --wrong | default= metavar=WHY | What was chosen was the wrong choice, and why: the other options are open again
    --reached | default= metavar=WHAT | What was chosen is reached, so what comes next is open
    --again | default= metavar=WHY | Choose again
    --went | default= metavar=ID=RESULT | How carrying out a line went: pass, fail or a number; --said holds what happened
    --lower-is-better | group=direction action=store_true | With --went: a smaller number is better (said once is enough)
    --higher-is-better | group=direction action=store_true | With --went: a bigger number is better (said once is enough)
    --learned | default= metavar=ID=TEXT | Something to know the next time a line is carried out
    --new | action=store_true | This begins a new intent, beside those there are
    --person | default= | The opaque key of the person who said it
    --by | choices=person,ai default= | Who runs the command (left out: ai when an AI agent runs it, else a person); what an intent keeps or cuts needs the owner's words in `said`, unless --by person or a person types it at a terminal
    --may-decide | action=store_true | The caller states that this person may decide what is kept, as in an application with its own access rule; the intent's owner says whose perspective it is
    --json | action=store_true | As data
    --apply | action=store_true | Write it (a dry run without it)
new | | Create something new from one command
    what | choices=solution,implementation,metric |
    id | | The solution id (for `implementation` and `metric`: the solution it belongs to)
    name | nargs=? default= | For solution: what it is for; implementation: its name, or in words what people do (such as "ask ten customers"); metric: what it measures, as a share or a count
    --intent | default=None | The intent whose folder receives the specifications (default: the top intent)
    --lower-is-better | group=direction action=store_true | For metric: a smaller number is better
    --higher-is-better | group=direction action=store_true | For metric: a bigger number is better
    --by | choices=person,ai default=person-or-ai | Whose words these are (left out: an AI agent's when one runs the command, else a person's); an AI adds --by person only for words a person gave
    --apply | action=store_true | Write the files (a dry run without it)
components | | Change one field of a component's row in components.csv (a dry run without --apply): for example the role the owner says a folder has
    action | choices=set |
    id | |
    field | |
    value | |
    --apply | action=store_true | Write it
why | | Why a specification is as it is: the trace up through its problems, ideals, parents, metric, the solution it specializes and the selected implementation, with the knowledge recorded at each step, to where it rests on nothing above
    id | |
    --json | action=store_true | As data
affects | | What must be looked at when a specification changes: the dependents, nearest first, each with the command that reviews it (a dry run; --apply --why records a review on each); with --tests, the test files that changed code can reach
    id | nargs=? default= | The specification that changed (with --tests: one changed file, instead of all that git finds changed)
    --tests | action=store_true | Print the test files that the changed files can reach, one per line, for `esoi affects --tests | xargs -r python -m pytest`
    --since | default=HEAD | With --tests: changed since this commit (default: what is not committed yet)
    --why | default= | Why it changed (recorded on each dependent)
    --by | choices=person,ai default=person-or-ai | Who records it (left out: ai when an AI agent runs the command, else person)
    --apply | action=store_true | Record it
reviewed | | Close the review of a dependent after a change, with what was decided
    id | |
    --of | required=True | The specification that changed
    --why | default= | What was decided (recorded)
    --by | choices=person,ai default=person-or-ai | Who reviewed (left out: ai when an AI agent runs the command, else person)
    --apply | action=store_true | Write it
interpret | | Hand a request in the person's own words, with the open acts and the candidates, to the classifier the caller names (ESOI_CLASSIFIER); with none, ask one question with every candidate as an exact command. ESOI reads none of the words; the arm that answered is recorded
    text | |
    --person | default= | The opaque key of the person
    --paid-ok | action=store_true | A classifier declared PAID = True is refused without this
    --json | action=store_true | As data
session | | The two pages of a session with an AI, in any editor: docs/how-to/see-where-a-session-stands.md. status: the AI's page about the solution the work is on, renewed from the specifications, with what the session wrote kept. answers: the owner's page; what they typed behind "Answer:" is carried out as if given to `esoi next`, and what `esoi next --person KEY` asked since is added
    page_kind | choices=status,answers,wait,set,decide,done,reply | The page or what to do. wait: end once the owner changed their page and stopped saving, and print what changed. set: write the first line of their page, "Status: Working" or "Status: Complete according to AI". decide: add a decision that you drafted. done: note that one is carried out. reply: write the owner's own words behind "Your answer:", from an application where they answered; never over another answer. Each of these puts the owner's page in order: what waits for them first
    subject | nargs=* | For status: the solution id the session is about, or the owner's page, to put only that in order; for set: the status; for decide: the title; for done: the numbers; for reply: the number
    --person | default= | For answers: the opaque key of the person
    --quiet | type=float default=60 metavar=SECONDS | For wait: how long the owner has not saved; for status: how long before their page is put in order
    --now | default= | For decide: what is the case today
    --change | default= | For decide: what you propose
    --answer | default= | For decide: the answer you drafted, which holds until the owner writes another; for reply: the owner's exact words
    --why | default= | For decide: the reason, in a line; for done: what came of it
    --needs-you | default= | For decide: what only the owner can give, by when, and what happens without it
    --blocks | default= | For decide: what stands still until the owner answers
    --looked | type=int default=0 metavar=NUMBER | For status of the owner's page: the highest number of a decision they have seen there, where another program knows it; what is above it is marked as new
    --sure | type=float metavar=0-1 | For decide: how sure you are of the answer you drafted
    --page | default= metavar=FILE | The page to renew in place (left out: print it)
learn | | Explain one topic of ESOI from its own text, only when the person lacks it: with no topic it names the topics (the six specification types intent, problem, ideal, solution, implementation and metric, then the principles); an id that is not one is refused with the list; the judge (ESOI_JUDGE) or the person's own answer decides
    topic | nargs=? default= |
    --person | default= | The opaque key of the person
    --explain | action=store_true | Show the explanation
    --known | action=store_true | Record that the person knows the topic
    --paid-ok | action=store_true | A judge declared PAID = True is refused without this
    --apply | action=store_true | Write the record
import | | Bring a document's paragraphs, list items and table rows, whole, into an intent as knowledge with their source; text, Markdown, .csv and .docx are read, a PDF or other format is refused with how to convert it (a dry run without --apply; nothing is read for meaning, no specification is written, nothing is overwritten)
    intent_id | |
    --from | dest=source required=True | The document
    --items | action=store_true | Only the list items (lines that start with a mark or a number), not the rest of the document
    --marker | default= | With --items, only the items that hold this text (for example the checkbox of an open suggestion)
    --by | default=person-or-ai | Who imports it (left out: ai when an AI agent runs the command, else person)
    --apply | action=store_true | Write it
retrofit | needs_config=False | For a project already built: a clean esoi.toml, an empty intent file and one component row per top-level folder, nothing overwritten (a dry run without --apply)
    path | nargs=? default=. |
    --intent | default= | An existing intent to record the source on
    --apply | action=store_true | Write it
labels | | Review the labels of a metric's cases, or record a person's correction or confirmation of one (a dry run without --apply)
    component | |
    --correct | default= | The case whose label the person corrects
    --confirm | default= | The case the person looked at and keeps as it is
    --field | default= | The field to correct, dotted (for example expect.eq.text)
    --value | default= | The new value
    --why | default= | Where the person's words are (evidence)
    --by | default= | Who says it
    --apply | action=store_true | Write it
feedback | | An owner says ESOI was applied wrongly and how: kept as a review on the specification, so `esoi next` returns it with the commands that look, put back and write better
    id | |
    --text | default= | What was wrong and what is right
    --by | default= | Who says it
    --apply | action=store_true | Record it
retire | | Retire a specification (archived, with a reason), or merge it into another of the same kind with --into (every link to it is pointed at the target); a dry run without --apply
    id | |
    --into | default= | For merge: the specification that takes its place
    --why | default= | Why (needed with --apply, and recorded)
    --by | choices=person,ai default=person-or-ai | Who retires it (left out: ai when an AI agent runs the command, else person)
    --apply | action=store_true | Write it
override | | The owner chooses an implementation the metric did not select, with why recorded; it holds until a person lifts it, and later results only propose a switch (a dry run without --apply)
    solution | |
    --implementation | action=append default=[] metavar=NAME | The implementation the owner chooses. Repeat it for ways that people do side by side: each is then in use, and a later decision about one leaves the others
    --ruled-out | action=append default=[] metavar=WHAT:WHY | What was ruled out and why, such as "SQLite: it needs a server" (repeatable; with or without --implementation). Every page and `esoi find` then say so
    --lift | action=store_true | End the override that holds. A program's results then choose again; results noted by hand only propose
    --why | default= | Why (needed with --apply, and recorded)
    --look | default= metavar=YYYY-MM-DD | The day to look at the decision again, from which `esoi next` begins with it whenever it is typed. Deciding closes the day that was set before
    --by | default=person-or-ai | The name of the person who decides: an owner of the intent, or a stand-in the owner let choose (`esoi away --may-choose`); an AI agent that runs the command has to name them, and is never recorded as a person
    --agreed-by | default= | The co-owner whose choice holds now and who agreed to this change; without it a different choice is recorded beside theirs and nothing changes
    --apply | action=store_true | Write it
override-finding | | The owner overrides a check finding (a waiver recorded as an override: who, when, why; a person only); `esoi check` counts the overridden findings
    code | | The rule, such as S26
    key | | The key the finding names
    --why | default= | Why (needed with --apply, and recorded)
    --by | default= | The person's name who overrides (required; never ai)
    --apply | action=store_true | Write it
flow | | Write a starter flow for an intent, a function in flow.py: `esoi flow new INTENT [--template loop|converge]` (never over an existing one); how a flow is written is in `esoi learn flows`
    --data | action=store_true | Write the flow as data (flow.json) instead, for one that a program writes or that is edited without code
    action | choices=new |
    intent_id | |
    --max | type=int default=2 | Loop template: the most iterations the repeat_until step may take before it stops and asks the owner
    --limit | type=int default=3 | Loop template: the level the loop is trying to reach (a limit above --max reaches the stop)
    --template | default= | For converge: the converge flow of the understanding intent; loop: a bind, a repeat_until with a max, and an if; none: a small starter (a bind, a for_each with a pause, an ask_model)
disagree | | A different answer on a field of a specification (not a placement: that is `esoi place`), held beside the written one, never written over it. From an owner it asks for a decision: the owner of the parent intent decides with `esoi specs set ID FIELD TEXT --by NAME --confirm`. From anyone else it is a dissent: shown on the page, marked as not an owner's, and not binding. `esoi disagree ID` lists each field's answers (a dry run without --apply)
    id | | The specification
    field | nargs=? default= | The field the owner answers differently
    --answer | default= | The different answer
    --by | default= | Who gives it (required): an owner, or anyone affected; names are not verified
    --show | action=store_true | List the answers recorded for the specification, nothing is written
    --apply | action=store_true | Write it
metric | | Compose the weights of a solution's metric from other metrics: `esoi metric compose SOLUTION_ID --use METRIC_A:0.6,METRIC_B:0.4 [--apply]` writes them into the metric's `formula` as [(METRIC_A, 0.6), (METRIC_B, 0.4)] (ids must exist; weights that do not sum to 1 are normalised and printed; a dry run without --apply)
    action | choices=compose |
    solution_id | |
    --use | default= required=True | The metrics and weights, METRIC_ID:WEIGHT joined by commas
    --metric | default= | The metric to write when the solution has several and none is authoritative (default: the authoritative one)
    --apply | action=store_true | Write it
accept | | The owner accepts where a stopped flow stands (a loop limit reached or a budget used): recorded with who and why, and the run is no longer offered (a dry run without --apply)
    intent_id | |
    --why | default= | Why (needed with --apply, and recorded)
    --by | default= | The person's name who accepts (required; never ai)
    --apply | action=store_true | Write it
away | | An owner of an intent is unavailable until a date. The acts for that owner go to the stand-in named with --stand-in (who need not be an owner) until the date; with no stand-in they go to the owner of the parent intent, or wait until the owner is back. If every owner is away the intent's decisions wait, said once in `esoi next`
    owner | |
    --stand-in | default= | Who covers while the owner is away: `esoi next` then sends the act to this person
    --may-choose | action=store_true | With --stand-in: this person may also choose which way is used (`esoi override`), which otherwise waits for the owner
    --intent | required=True | The intent
    --until | required=True | The date, YYYY-MM-DD
    --why | default= | Why (needed with --apply, and recorded)
    --apply | action=store_true | Write it
reply | | Answer an act that `esoi next --person KEY` offered, with one of its choice ids (a dry run without --apply; --apply needs the person key; the first authorized answer closes the act for everyone)
    --person | default= | The opaque key of the person, supplied by the caller
    --act | required=True | The act id `esoi next --person` printed
    --choice | required=True | One of the act's choice ids (a solution id, `later`, `write`, `done`); no free text is read
    --answer | default= | The text, for an act that is answered with text; kept as knowledge when it teaches
    --revision | type=int default=None | The record revision read last (refused when it moved)
    --as | dest=as_ai default= | An AI rep's name, when an AI rep answers for the person
    --apply | action=store_true | Write the answer
pending | | The acts open for a person, and the deferred ones whose time has come
    --person | default= | The opaque key of the person, supplied by the caller
    --json | action=store_true | As data
defer | | Put an open act off until a date, with why
    act | |
    --person | default= | The opaque key of the person
    --until | required=True | The date, YYYY-MM-DD
    --why | required=True | Why
focus | | The intents and solutions as data (id, kind, name, purpose) for a caller to offer as a picker or to classify among; nothing is chosen here
    --json | action=store_true | As data
rollback | | Put a specification's field one step back, to the text before the latest change a person made, from the corrections the repository keeps (a dry run without --apply; --apply needs --why). Only a person's changes are recorded: an answer an AI applied has no rollback, only git instructions are printed (and never run)
    id | | The specification (an intent id too)
    --field | default= | The field (default: the latest changed)
    --why | default= | Why (needed with --apply, and recorded on the intent)
    --by | default=person | The person who rolls it back, by name; an AI does not, and one that runs the command for a person names them
    --force | action=store_true | Roll back although the field changed since the last recorded change (needs --why)
    --apply | action=store_true | Write it
run-flow | | Run an intent's flow, a dry run without --apply. A flow is a function marked @flow in flow.py of the intent's folder (`esoi flow new INTENT` writes a starter), or data in flow.json. In flow.json, steps (each has an id and one of): bind {"bind": {"n": "n + 1"}}; if {"if": "n > 2", "then": [..], "else": [..]}; for_each {"for_each": "items", "as": "item", "do": [..]}; repeat_until {"repeat_until": "n > 5", "max": 3, "do": [..]}; pause {"pause": "Keep it?", "show": "item", "choices": [{"id": "yes"}], "role": "owner"} (role: who is asked, the intent's owner by default, or a person key); ask_model {"ask_model": "'Group'", "data": "items"}; call {"call": "solution-id", "input": "{'name': who}", "as": "out"}. `esoi learn flows` prints the grammar. Model for ask_model steps: ESOI_ASK_MODEL=esoi.ask_model_claude:ask (Claude Code CLI, no API key; one call each, 120 s limit); for free words ESOI_CLASSIFIER=esoi.ask_model_claude:classify
    intent_id | |
    --budget | default= | For this run: calls=N, tokens=N, cost=N or seconds=N, joined by commas; it overrides the flow's own cap, higher or lower
    --input | action=append metavar=NAME=VALUE | An input of the flow for this run (JSON, or plain text); a run that is continued keeps its inputs
    --diagram | action=store_true | Print the flow as a Mermaid diagram, with the calls that only a recorded run shows marked as observed
    --max-iterations | type=int default=0 | For this run, replace the `max` of every repeat_until step (a loop that reaches it stops and asks the owner)
    --simulate-calls | action=store_true | Run the flow with a free placeholder in place of the model, writing nothing, to see where --budget stops it (prints `simulated`)
    --explain-budget | action=store_true | List the calls of each step against the calls cap and where a run would stop; nothing is run or written (what a dry run prints too)
    --answer | action=append default=[] metavar=STEP=ANSWER | A person's answer to a paused step (the step id and the choice or text the pause shows); the run resumes from it
    --paid-ok | action=store_true | A call to a solution whose selected implementation declares PAID = True is refused without this (the spend is approved)
    --apply | action=store_true | Run it and record the outcome
place | | Connect an intent in a folder below another to the solution of its parent that it helps carry out (a dry run without --apply)
    intent_id | | The intent to place
    --solution | default= | The solution of its parent intent that it implements, or none for an equal with no parent, for which no other intent's owner decides (required unless --show)
    --agreed-by | default= | With --replace, when the parent intent has no owner: the co-owners who agree, NAME,NAME (all of the intent's owners)
    --show | action=store_true | List each owner's answer about the placement and who decides a disagreement; nothing is written
    --apply | action=store_true | Write the change (without it, only show before and after)
    --replace | action=store_true | Change an intent that is already placed
    --by | default= | The owner who confirms this answer (any one owner the intent lists may); it is recorded, and a different answer from another owner is kept as a disagreement
intent | | The intent layout, and a further intent for a project
    action | choices=add,design |
    name | nargs=? default= | For add: the name of the new intent (its id is derived from it)
    --vision | default= | For add: its vision statement, one line in the present tense
    --owner | default= | For add: who has the intent
    --under | default=None | For add: the folder to put it in, relative to the config root (the folder of esoi.toml; default: the structure folder)
    --by | choices=person,ai,owner default=person-or-ai | For add, design: who chose the words (`owner` is the old word for `person` and still works, with a note): ai when the name and vision came from an AI proposal (they count as the AI's until the owner edits them), owner when the owner wrote or confirmed them (left out: ai when an AI agent runs the command, else person)
    --areas | default= | For design: the areas of life proposed from what the person gathered, `Name` or `Name=vision` joined by `;` (with none, `--seed` uses a labelled seed)
    --implements | default= | For add: the solution (of an intent of the project) this intent implements; it is written into the intent's folder below that intent and is placed at once
    --peer | action=store_true | For add: an equal of the intents there are, with no parent: no other intent's owner decides for it (left out: it is placed below the first intent)
    --unplaced | action=store_true | For add: the holding intent for loose specifications (named Unplaced, with a vision, when you give neither); they are moved out with `esoi specs move ID --to INTENT`; it needs an intent to sit under
    --id | default= | For add: the id, when the one derived from the name is not wanted (lower case ASCII words joined by hyphens); a name with no ASCII words gets a hash id otherwise
    --if-missing | action=store_true | For add: an intent that already exists is reported as kept (exit 0) and nothing is written, so a repeated batch resumes
    --seed | action=store_true | For design: with no --areas, use the labelled seed areas (nothing was gathered to propose them from)
    --apply | action=store_true | For add, design: write the files (without it, only report the plan)
fields | | Change the columns of the specifications: the 2026-10-26 split, and the renames kept in data/column_renames.csv
    action | choices=migrate,rename,sub-intents |
    --apply | action=store_true | For migrate, rename, sub-intents: write the files (without it, only report the plan)
migrate | | Move specifications to the template as it is now: `metrics` moves each metric's name, purpose and limitations to the measuring solution that carries it out, `approaches` moves an approach to staying changeable from a solution's `specializes` to the dependencies of the implementation that applies it (a dry run with --dry-run)
    action | choices=metrics,approaches |
    --dry-run | action=store_true | Print the plan and write nothing
    --keep | nargs=* metavar=ID | For approaches: solutions of this project that are themselves approaches; they go on specializing the approach they name
milestones | | Structured milestones: `migrate` converts each prose milestones cell to keyed milestones without changing a word (see docs/reference/milestones-and-tasks.md)
    action | choices=migrate |
    --apply | action=store_true | For migrate: write the files (without it, only report the plan and what could not be parsed)
version | needs_config=False | The package, skill and template versions
    --record | action=store_true | Record the library's template version under [records] in esoi.toml
evolvability | | Which solutions name the approach that keeps them changeable (among their implementation's dependencies), and which name none (tracked, never required)
    solution | nargs=? default= | One solution: its chain
    --json | action=store_true |
parts | | What every function and class is for, read from its docstring and code, and the few where more work is worth most
    about | nargs=? default= | A file, a solution or a name: its parts
    --json | action=store_true |
hygiene | needs_config=False | Scan for secrets and private data of known shapes; a clean scan is no proof (a dedicated scanner such as gitleaks knows many more)
    --shapes | action=store_true | List the shapes that are looked for, and scan nothing
    --root | default=. |
    --staged | action=store_true |
    --history | action=store_true | Also scan everything ever added in git history, file by file in each commit
"""


def register(sub) -> None:
    """Add this container's sub-commands to the ``esoi`` parser."""
    command_table.register(sub, TABLE, globals(), {"session": {"needs_config": lambda args: args.page_kind != "reply" and not (args.page_kind == "status" and Path(" ".join(args.subject)).is_file())}})


def guarded(fn):
    """A command that meets bad input (an empty or unknown value, the wrong kind of thing) says so in one plain line and exits 2, never with a traceback."""
    import functools

    @functools.wraps(fn)
    def run(config, args):
        try:
            return fn(config, args)
        except BrokenPipeError:
            raise
        except (ValueError, KeyError, TypeError, AttributeError, IndexError, OSError, ImportError, StopIteration) as error:
            detail = error.args[0] if isinstance(error, KeyError) and error.args else error
            print(failure(f"{fn.__name__[4:].replace('_', '-')} could not do that: {detail} ({type(error).__name__}); check the id and the values it names"), file=sys.stderr)
            return 2
    return run


for _name in ("run_interpret", "run_learn", "run_import", "run_retrofit", "run_labels", "run_feedback", "run_why", "run_components", "run_affects", "run_reviewed", "run_retire", "run_override",
              "run_override_finding", "run_away", "run_reply", "run_pending", "run_defer", "run_focus", "run_rollback", "run_run_flow", "run_place", "run_intent", "run_specs"):
    globals()[_name] = guarded(globals()[_name])
