"""The sub-commands of the optimization container: run, stale, attest, leaderboard, cascade, evidence, cassette and select (which promotes winners)."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from esoi import command_table


def run_run(config, args: argparse.Namespace) -> int:
    from esoi.optimization.measurement_harness import interface as harness
    return harness.run_cli(args.rest, config)


def run_cassette(config, args: argparse.Namespace) -> int:
    from esoi.optimization.measurement_harness.interface import cassette_run_cli
    return cassette_run_cli(args.rest, str(config.harness.get("cassette", "")), config.root)


def run_attest(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import attest_run_cli
    return attest_run_cli(config, args.component, args.impl, args.reason, args.through, args.author)


def run_stale(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import RULES, count_stale, explain_cli
    if args.rule and args.rule not in RULES:
        print(f"esoi stale: --rule must be one of {', '.join(RULES)}")
        return 2
    if args.count:
        from esoi.structure.intent_registry import intents
        with intents.session():
            counts = {rule: count_stale(config, rule) for rule in RULES}
        for rule, found in counts.items():
            print(f"{rule}: {len(found)} row(s) stale because measured code changed")
        return 0
    if args.explain:
        from esoi.structure.intent_registry import intents
        with intents.session():
            return explain_cli(config, args.explain, print, args.rule)
    print("usage: esoi stale --explain COMPONENT [--rule RULE] | esoi stale --count")
    return 2


def run_leaderboard(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import note, stale_reason
    from esoi.optimization.leaderboard.interface import board_report_board
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry import intents
    with intents.session():
        return board_report_board(config, registry.load(config), args.strict, stale=stale_reason, attested=note)


def run_cascade(config, args: argparse.Namespace) -> int:
    from esoi.optimization.leaderboard.interface import cascade_report_run_cli
    return cascade_report_run_cli(config, args.solution, args.strict)


def run_next_unguarded(config, args: argparse.Namespace) -> int:
    from esoi.optimization.keep_metric_record import next_milestone
    for name, value in (("target", args.target), ("met", args.met)):
        if value:
            return next_milestone.set_field(config, value[0], name, value[1] if name != "met" or len(value) > 1 else "", args.by, args.replace_human)
    if args.work is not None or args.artifacts is not None:
        return next_milestone.write_work(config, args.subject, args.by, args.work, args.artifacts)
    from esoi.structure.intent_registry import intents
    if args.everything:
        from esoi.optimization.keep_metric_record import next_focus
        with intents.session():
            return next_focus.run_cli(config, args.subject, args.json)
    with intents.session():   # the specification folders are found once for the whole answer (finding them globs the tree, and `next` asks for them hundreds of times)
        return next_milestone.run_cli(config, args.subject, args.json, args.all, prompt=args.prompt, person=args.person, focus=args.focus)


def run_evidence(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.public_evidence.interface import evidence_report_run_cli
    return evidence_report_run_cli(config, args.action, args.candidate, args.dimension, args.weights, args.file)


def run_evidence_table(config, args: argparse.Namespace) -> int:
    from esoi.optimization.leaderboard.interface import BEGIN, END, evidence_table_run_cli
    return evidence_table_run_cli(config, args.file, args.begin or BEGIN, args.end or END, args.solution)


def explain_selection(config, args: argparse.Namespace) -> int:
    """Print the chosen implementation of ``args.solution`` and, for the cascade, each layer's vote."""
    import os
    from esoi.runtime.implementation_selection import selection_cascade
    from esoi.runtime.implementation_selection import selection_registry
    from esoi.runtime.implementation_selection.select import Selector
    if config.selection_table:
        selector = Selector.from_config(config)
        if args.solution in selector.table:
            name = selector.chosen_name(args.solution, args.name)
            print(f"{args.solution}: {name} (choices: {', '.join(selector.names(args.solution))})")
            say_if_specifications_differ(config, args.solution, name)
            say_selection_line(config, args.solution)
            return 0
    environ = dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})
    try:
        picked = selection_cascade.choose(args.solution, args.name, environ)
    except selection_registry.SelectionError:
        if config.selection_table:
            Selector.from_config(config).chosen_name(args.solution, args.name)   # says "no selection table entry ..."
        raise
    from esoi.optimization.leaderboard import selection_line
    answer = selection_line.line(config, args.solution) if not args.name else ""
    if answer:   # the one answer, then how the code's layers vote
        print(answer)
        print(f"  code layer: {picked.name} by the {picked.layer} layer; choices: {', '.join(selection_cascade.names(args.solution, environ))}")
    else:
        print(f"{args.solution}: {picked.name} (chosen by the {picked.layer} layer; choices: {', '.join(selection_cascade.names(args.solution, environ))})")
    for layer, value, source in selection_cascade.explain(args.solution, args.name, environ):
        print(f"  {layer}: {value} ({source})")
    return 0


def say_selection_line(config, solution: str) -> None:
    from esoi.optimization.leaderboard import selection_line
    if found := selection_line.line(config, solution):
        print(f"  {found}")


def say_if_specifications_differ(config, solution: str, running: str) -> None:
    """``esoi leaderboard`` reports the implementation the specifications select (by its id) and this command the arm the code runs (by its name, from a layer): say when they differ, and which decided."""
    from esoi.structure.intent_registry import intents, registry
    try:
        with intents.session():
            loaded = registry.load(config)
    except Exception:
        return
    row = next((r for r in loaded.solutions if r.get("solution_id") == solution or (r.get("interface_name") or "") == solution), None)
    chosen = (row or {}).get("selected", "").strip()
    if row and chosen and chosen != running and running not in chosen and chosen not in running:
        print(f"  note: the specifications of {row['solution_id']} mark `{chosen}` as selected (`esoi leaderboard` shows it); the code runs `{running}`, decided by the layer named above, "
              "which wins at run time. Make the layer's choice match (or remove it) for the two to agree.")


def run_select(config, args: argparse.Namespace) -> int:
    """``esoi select``: explain the cascade for a solution, promote a winner, or write a snapshot."""
    import json
    from esoi.runtime.assemble_by_name.interface import snapshot
    if args.promote:
        from esoi.optimization.promote_the_winner.interface import run_cli
        from esoi.structure.intent_registry import intents
        with intents.session():   # the specification folders are found once (finding them globs the tree, and every result's staleness asks for them)
            return run_cli(config, args.solution or "", args.dry_run, args.apply)
    if args.snapshot:
        Path(args.snapshot).write_text(json.dumps(snapshot(config), indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"wrote {args.snapshot}")
        return 0
    if not args.solution:
        print("esoi: name a solution, or use --promote or --snapshot", file=sys.stderr)
        return 2
    try:
        return explain_selection(config, args)
    except (ValueError, OSError, ImportError, AttributeError) as exc:   # unknown solution or name, table cannot load
        if "unknown implementation" in str(exc) and "choices: none" not in str(exc) and not getattr(args, "name", None):   # the specifications select one the code does not declare (an owner's override): say what is selected and what runs
            import re
            from esoi.runtime.implementation_selection import selection_cascade, selection_registry
            named = re.search(r"unknown implementation '([^']+)'", str(exc))
            declared = list(selection_cascade.names(args.solution, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
            from esoi.optimization.leaderboard import selection_line
            print(selection_line.line(config, args.solution) or f"{args.solution}: selected {named.group(1) if named else '?'}; no code declared for it")
            return 0
        print(f"esoi: {exc}", file=sys.stderr)
        if "unknown implementation" in str(exc) and "choices: none" in str(exc):
            print(f"esoi: {args.solution} has no implementation declared in the code, so nothing can be selected for it. Declare one with `@implementation(\"{args.solution}\", \"NAME\")` in the code "
                  f"and record it with `esoi admit {args.solution} NAME --why TEXT`; if a run of it failed at runtime, `esoi next {args.solution}` returns the recovery act.", file=sys.stderr)
        elif "unknown implementation" in str(exc):
            print("esoi: the specifications select an implementation the code does not declare. `esoi leaderboard` ranks the evaluation arms, which are not the code's implementations "
                  "(`@implementation` in the code): select one the code declares (`esoi specs set SOLUTION selected NAME --by person`), or declare the selected one in the code.", file=sys.stderr)
        return 2


TABLE = """
run | add_help=False | run one implementation over a component's cases
    rest | nargs=REMAINDER |
stale | | which changed files a recorded result measures (what makes a row stale, and who owns each changed file)
    --explain | metavar=COMPONENT default= | the changed files that count for each arm of the component, and the ones that are ignored
    --rule | default= | judge by this staleness rule instead of the configured one (repo_wide, component_paths, import_closure)
    --count | action=store_true | count the rows each rule calls stale now (measured code changed)
attest | | record that an arm's own code changed but not what its result measures (the result counts as current for that commit range)
    component | |
    impl | |
    --reason | default= | required: what changed and why the result still measures the same thing
    --through | default= | the last commit the attestation covers (default HEAD)
    --author | default= | who attests (default: git user.name and user.email)
leaderboard | | rank implementations
    --strict | action=store_true | exit 1 when a rival beats a selected implementation
cascade | | the stages of a costly metric, what each implementation reached, and what to run next
    solution | nargs=? default= |
    --strict | action=store_true | exit 1 when the cascade chooses another implementation than `selected`
next | | the next milestone to work on for a solution, an intent or a milestone id, and the next measurement toward it (computed, never stored; a task in another system carries the milestone id)
    subject | nargs=? default= | a solution id, an intent id or a milestone id (<solution id>#<key>); none: with no intent yet the entry act, with several parent-less intents the choose-intent act, else the top intent
    --person | default= | the opaque key of the person asking, supplied by the caller (ESOI never resolves identity): the act is recorded as offered to them, and their last focus is the default focus
    --focus | default= | what to focus on (an intent or a solution id), a parameter from the caller
    --prompt | default=None | a free-text prompt sent with nothing else: it is taken as the answer to the entry question (top_of_mind) and the route it takes is printed; empty or I don't know goes to Life Design
    --json | action=store_true | the same as data, with the milestone id
    --all | action=store_true | for an intent: every solution's next milestone, earliest target completion time first
    --everything | action=store_true | every solution that could be applied now, in order: what the next priority needs, then the steps' own order, then the least certain (of one intent when SUBJECT names it)
    --target | nargs=2 default=None metavar=MILESTONE_ID,DATE | set a milestone's target completion time (a date or YYYY-MM-DDTHH:MM; an empty text clears it)
    --met | nargs=2 default=None metavar=MILESTONE_ID,DATE | record a milestone as met on this date
    --work | default=None metavar=TEXT | rewrite the latest actor's own account of the latest work toward SUBJECT's milestone (a milestone id, or the next milestone SUBJECT would show), stamped with --by and the current time; never protected by human_written_fields
    --artifacts | default=None metavar=ENTRIES | rewrite what was last edited or monitored toward that milestone, in the artifacts format (entries joined by ;, each `reference` or `reference | note`)
    --by | choices=person,ai default=person | with --target, --met, --work or --artifacts: who made the change (a field a person wrote is refused to an AI unless --replace-human)
    --replace-human | action=store_true | with --by ai: replace a milestones cell a person wrote
evidence | | public evidence: list, grade or rank what others measured, never counted as a result
    action | nargs=? default=list choices=list,grade,rank,table |
    --candidate | default= | only this candidate
    --dimension | default= | only this dimension
    --weights | default= | rank: dimension=weight pairs, such as quality=2,cost=1 (default: every dimension present, equal)
    --file | default= | read this evidence CSV instead of the configured one
structure-fit | | rate an implementation's structure fit: without an answer it prints the prompt (the brief filled from the specifications and the project's own search), with one it keeps the rating
    implementation | | the implementation's id, <solution id>:<name>
    --change | default= | what the change adds, moves or removes (default: the implementation's description)
    --next | dest=next_priority default= | the next priority (default: the solution's next milestone)
    --places | default= | where changes can go: a file, or file#heading (default: [consider] places in esoi.toml)
    --answer | default=None | the reply to the prompt as JSON, or - to read it from standard input
    --judge | choices=ai,human default=ai |
    --by | default= | who judged
    --evidence | default= | for a person's rating: where they said it
evidence-table | | a Markdown table of every evaluated solution's arms with Wilson intervals and verdicts
    --file | default= | write the table between the marker lines of this file instead of printing it
    --begin | default=None | the line that opens the block (default: <!-- esoi:evidence-table:begin -->)
    --end | default=None | the line that closes the block (default: <!-- esoi:evidence-table:end -->)
    --solution | default= | only this solution
cassette | | the cassette of recorded model calls: stats
    rest | nargs=REMAINDER |
select | | show which implementation runs, or promote a winner
    solution | nargs=? default=None |
    --name | default=None | per-call choice to explain (the `using=` layer)
    --promote | action=store_true | switch `selected` to the rival that wins on the solution's metric
    --apply | action=store_true | promote: apply the proposals of solutions that opted out with `promotion` = proposal (a person ran this); every other solution is promoted by the metric without it
    --dry-run | action=store_true | promote: print what would change without writing it
    --snapshot | default=None metavar=FILE | write the defaults and modules as JSON for a package without the specifications
"""


def run_structure_fit(config, args: argparse.Namespace) -> int:
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit.rate_implementation import run_cli
    return run_cli(config, args)


def register(sub) -> None:
    """Add this container's sub-commands to the ``esoi`` parser."""
    command_table.register(sub, TABLE, globals())


def run_next(config, args: argparse.Namespace) -> int:
    """``esoi next``; bad input (an unreadable record, a store named wrongly) is one plain line, never a traceback."""
    try:
        return run_next_unguarded(config, args)
    except (ValueError, KeyError, TypeError, OSError, ImportError) as error:
        print(f"esoi: next could not do that: {error} ({type(error).__name__})", file=sys.stderr)
        return 2
