"""The sub-commands of the optimization container: run, stale, attest, leaderboard, cascade, evidence, cassette and select (which promotes winners)."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from esoi.terminal_text import amount, failure
from esoi import command_table


def run_run(config, args: argparse.Namespace) -> int:
    from esoi.optimization.measurement_harness import interface as harness
    return harness.run_cli(args.rest, config)


def run_compare(config, args: argparse.Namespace) -> int:
    from esoi.optimization.measurement_harness.labelled_answer_check.compare_functions import run_cli
    from esoi.optimization.measurement_harness.run_errors import RunError
    try:
        return run_cli(args.functions, args.cases, args.expected, args.input, args.empty, args.keep, never_miss=args.never_miss, among_first=args.among_first, together=args.together, worse=args.worse, skip_empty=args.skip_empty)
    except (RunError, ValueError, OSError) as error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2


def run_attest(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import NoteWords, attest_run_cli
    return attest_run_cli(config, args.component, args.impl, args.reason, args.through, args.author, args.result, note=NoteWords(
        on=args.on, direction="lower" if args.lower_is_better else "higher" if args.higher_is_better else "", each=args.each_separate, crossed=args.crossed, happened=args.happened, where=args.where, metric=args.metric, only_there=args.only_there, agreed_by=args.agreed_by, nothing_crossed=args.nothing_crossed, instead=args.instead), undo=args.undo)


def run_stale(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import RULES, count_stale, explain_cli
    if args.rule and args.rule not in RULES:
        print(f"--rule must be one of {', '.join(RULES)}")
        return 2
    if args.count:
        from esoi.structure.intent_registry import intents
        with intents.session():
            counts = {rule: count_stale(config, rule) for rule in RULES}
        for rule, found in counts.items():
            print(f"{rule}: {amount(len(found), 'row')} stale because measured code changed or can't be compared")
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
    with intents.one_state(config):
        return board_report_board(config, registry.load(config), args.strict, stale=stale_reason, attested=note, no_drop=args.no_drop)


def run_cascade(config, args: argparse.Namespace) -> int:
    from esoi.optimization.leaderboard.interface import cascade_report_run_cli, tier_reached_run_cli
    from esoi.structure.intent_registry import intents
    with intents.one_state(config):
        if args.tier:
            return tier_reached_run_cli(config, args.solution, args.tier, args.impl)
        return cascade_report_run_cli(config, args.solution, args.strict)


def owners_pages(args: argparse.Namespace) -> bool:
    """Whether ``esoi next`` is asked about pages of a session with an AI, and not about a specification."""
    return bool(args.pages) or args.subject.endswith(".md")


def run_next_unguarded(config, args: argparse.Namespace) -> int:
    if owners_pages(args):
        from esoi.ui.share_a_session import needs
        lines, error = needs.next_for_owner([args.subject, *args.pages])
        print("\n".join(lines) or failure(error), file=sys.stderr if error else sys.stdout)
        return 2 if error else 0
    from esoi.optimization.keep_metric_record import next_milestone
    for name, value in (("target", args.target), ("met", args.met)):
        if value:
            return next_milestone.set_field(config, value[0], name, value[1] if name != "met" or len(value) > 1 else "", args.by, args.replace_human)
    if args.work is not None or args.artifacts is not None:
        return next_milestone.write_work(config, args.subject, args.by, args.work, args.artifacts)
    from esoi.structure.intent_registry import intents
    from esoi.optimization.keep_metric_record import answer_in_place
    if not (args.json or args.everything):
        from esoi.ui.share_a_session import needs
        print("".join(f"{line}\n" for line in needs.holding(config, args.subject.partition("#")[0])), end="")
    if not (args.once or args.all or args.json or args.rules or args.everything or args.person or args.focus or args.prompt is not None) and answer_in_place.possible():
        return answer_in_place.Round(config, args.subject, args.run_line, args.config).go()
    if args.everything:
        from esoi.optimization.keep_metric_record import next_focus
        with intents.session():
            return next_focus.run_cli(config, args.subject, args.json)
    with intents.session():   # the specification folders are found once for the whole answer (finding them globs the tree, and `next` asks for them hundreds of times)
        code = next_milestone.run_cli(config, args.subject, args.json, args.all, prompt=args.prompt, person=args.person, focus=args.focus, brief=not (args.all or args.json), rules=args.rules)
    if not args.json:
        from esoi.structure.intent_registry.specify_from_code.package_of_code import not_read_yet
        if note := not_read_yet(config):
            print("\n" + note)
    return code


def run_evidence(config, args: argparse.Namespace) -> int:
    from esoi.optimization.when_metrics_are_run.public_evidence.interface import evidence_report_run_cli
    return evidence_report_run_cli(config, args.action, args.candidate, args.dimension, args.weights, args.file)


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
    if not args.name and not selection_cascade.names(args.solution, environ):   # alternatives in words: nothing to run, only what is chosen
        from esoi.optimization.leaderboard import noted_by_hand, noted_standing
        from esoi.structure.intent_registry import registry
        if not config.package_dir or noted_by_hand.joined(config, args.solution):
            loaded = registry.load(config)
            if any(r.get("solution_id") == args.solution for r in loaded.every_solution()):
                say_selection_line(config, args.solution)
                for line in noted_standing.report(config, args.solution, loaded, reasons=True):
                    print(line)
                return 0
    if not args.name and not selection_cascade.names(args.solution, environ):      # chosen by its results, and no code declares it: that is an answer, and what would make it callable comes after it
        from esoi.optimization.leaderboard.selected_implementation import selected_implementation
        found = selected_implementation(config, args.solution)
        if found and found["id"]:
            say_selection_line(config, args.solution)
            if "declare it" in found["note"]:
                print(f"  To make it run by name: `@implementation(\"{args.solution}\", \"{found['id']}\")` above its function, then `esoi specs sync`")
            return 0
    try:
        picked = selection_cascade.choose(args.solution, args.name, environ)
    except selection_registry.SelectionError as exc:
        if config.selection_table:
            Selector.from_config(config).chosen_name(args.solution, args.name)   # says "no selection table entry ..."
        if not args.name and "unknown implementation" not in str(exc):      # that one is answered where it is caught, with the same line
            say_selection_line(config, args.solution)
        raise
    from esoi.optimization.leaderboard import selection_line
    answer = selection_line.line(config, args.solution) if not args.name else ""
    if answer:   # the one answer, then how the code's layers vote
        print(answer)
        if prefers := selection_line.preferences(config, None, args.solution).get(args.solution):
            print(f"  {prefers}")
        print(f"  Code layer: {picked.name} by the {picked.layer} layer; choices: {', '.join(selection_cascade.names(args.solution, environ))}")
    else:
        print(f"{args.solution}: {picked.name} (chosen by the {picked.layer} layer; choices: {', '.join(selection_cascade.names(args.solution, environ))})")
    from esoi.runtime.implementation_selection.declare import place_of, resolve
    from esoi.runtime.assemble_by_name.needs_by_call import reuse_beneath
    try:    # where to read it: the call goes to the interface, the work is done here
        target = resolve(args.solution, args.name, environ)
        print(f"  Code: {place_of(target)}")
        reuse = reuse_beneath(args.solution, selection_cascade.scope_in(args.solution, None, environ), args.name)
        print(f"  Its answer is {'reused for the same input' if reuse.value == 'always' else 'worked out again each time'} ({reuse.why})")
    except Exception as error:
        print(f"  Code: can't be loaded here ({type(error).__name__}: {error})")
    for layer, value, source in selection_cascade.explain(args.solution, args.name, environ):
        print(f"  {layer.capitalize()}: {value} ({source})")
    return 0


def say_selection_line(config, solution: str) -> None:
    from esoi.optimization.leaderboard import selection_line
    if found := selection_line.line(config, solution):
        print(f"  {found}")
        if prefers := selection_line.preferences(config, None, solution).get(solution):
            print(f"  {prefers}")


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
        print(f"  Note: the specifications of {row['solution_id']} mark `{chosen}` as selected (`esoi leaderboard` shows it); the code runs `{running}`, decided by the layer named above, "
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
        print(f"Wrote {args.snapshot}")
        return 0
    if args.standalone:
        from esoi.runtime.implementation_selection.standalone import write
        return write(config, Path(args.standalone))
    if not args.solution:
        print(failure("Name a solution, or use --promote or --snapshot"), file=sys.stderr)
        return 2
    from esoi.structure.intent_registry import intents
    try:
        with intents.one_state(config):   # it only reads the project, and every recorded result's staleness asks much the same of it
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
        print(failure(f"{exc}"), file=sys.stderr)
        if "unknown implementation" in str(exc) and "choices: none" in str(exc):
            print(failure(f"{args.solution} has no implementation declared in the code, so nothing can be selected for it. Declare one with `@implementation(\"{args.solution}\", \"NAME\")` in the code "
                  f"and record it with `esoi admit {args.solution} NAME --why TEXT`; if a run of it failed at runtime, `esoi next {args.solution}` returns the recovery act."), file=sys.stderr)
        elif "unknown implementation" in str(exc):
            print(failure("The specifications select an implementation the code does not declare. `esoi leaderboard` ranks the evaluation arms, which are not the code's implementations "
                  "(`@implementation` in the code): select one the code declares (`esoi specs set SOLUTION selected NAME --by person`), or declare the selected one in the code."), file=sys.stderr)
        return 2


TABLE = """
compare | needs_config=False | Which of two functions gets more of your own examples right, where they differ, and how sure that is. Each function gets text, as the table has it, and gives back a text, a number, or true or false, which is right or wrong; for other inputs, or an amount such as a length, start a project (`esoi init`). It needs no project itself and writes nothing
    functions | nargs=+ metavar=FILE.py:FUNCTION | The functions to compare, the one you use now first. Each is called once for each example. For answers you have already, such as paid ones, write the name of their column instead: then nothing is called
    --cases | required=True metavar=FILE.csv | Your examples, one per line, with what goes in and the right answer in columns
    --expected | required=True metavar=COLUMN | The column with the right answer; an empty cell means that no answer is right. Several columns, such as street,number,postcode, for an answer of several parts
    --input | default= metavar=COLUMNS | The columns to give the function, in order and with commas between them (needed only when the names don't show it)
    --empty | type=float default=None metavar=WORTH | What an empty answer is worth, from 0 (as bad as a wrong one, which is the default) to 1 (as good as a right one): 0.5 where a wrong one costs twice as much as an empty one, 0.667 where it costs three times as much
    --together | default= metavar=COLUMN | The column that says which lines belong together, such as the day of an hour or the customer of an order: they are alike, so together they count as one for how sure the result is
    --among-first | type=int default=0 metavar=NUMBER | For functions that give back a list, as a search does: right when the right answer is among so many of the first ones
    --skip-empty | action=store_true | Leave out the lines whose right answer is empty, because nobody knows it. Without this, an empty cell means that no answer is right
    --worse | default= metavar=RIGHT=GIVEN:TIMES | Mistakes that count more or less than a usual one, with commas between them: silence=speech:10 makes a silence that is called speech as bad as ten others
    --never-miss | default= metavar=ANSWER | A right answer that no function may miss, such as the True of a fault: one that misses it anywhere may not be adopted, however many others it gets right
    --keep | default= metavar=NAME | Keep the comparison under this name in the ESOI project here (one is started if there is none), so that `esoi run --stale` repeats it
run | add_help=False | Run one implementation over a component's cases
    rest | nargs=REMAINDER |
stale | | Which changed files a recorded result measures (what makes a row stale, and who owns each changed file)
    --explain | metavar=COMPONENT default= | The changed files that count for each arm of the component, and the ones that are ignored
    --rule | default= | Judge by this staleness rule instead of the configured one (repo_wide, component_paths, import_closure)
    --count | action=store_true | Count the rows each rule calls stale now (measured code changed or can't be compared)
attest | | Say what a program can't: with --result, how one try of an alternative went (a person's note, kept with the results); without it, that an arm's own code changed but not what its result measures (the result counts as current for that commit range)
    component | | With --result, the solution's id; else the component
    impl | nargs=? default= | The alternative, by its name or its words
    --undo | action=store_true | Take back the last result noted by hand for the solution (or for the alternative you name)
    --result | default= | How it went: pass, fail, in-between, a share (0.8, 80%%, 8/10) or the number the metric counts (45, 12000, €5200)
    --crossed | default= metavar=WHAT | With --result: this way caused something that must not happen, such as "one patient fell"; it is then stopped until somebody decides, and never proposed, whatever its number.
    --nothing-crossed | action=store_true | With --result: nothing happened that must not
    --instead | action=store_true | With --result: this takes the place of the last note of the same alternative, such as one that was written as pass where the number is meant
    --only-there | action=store_true | With --crossed and --where: it rules the way out at that place, and not everywhere
    --happened | default= metavar=WHAT | With --result: something happened while this way was used, and you don't put it down to the way; it is shown beside the result and strikes nothing out. Repeating a note with it in place of --crossed takes the crossing back, which only whoever raised it can do (--by), or all the owners together (--agreed-by)
    --agreed-by | default= metavar=NAMES | With --happened, --only-there or --undo: the other owners who agree to take back a crossed line that someone else raised, as NAME,NAME
    --each-separate | action=store_true | With --result 26/30: these are 30 separate answers, such as votes (without it, 26/30 is one try)
    --where | default= metavar=CONDITION | With --result: under which condition it was tried, such as "northern territory" or "winter"; results under one name are taken as alike
    --lower-is-better | group=direction action=store_true | With --result: a smaller number is better (said once is enough for the metric)
    --higher-is-better | group=direction action=store_true | With --result: a bigger number is better (said once is enough for the metric)
    --metric | default= metavar=METRIC_ID | With --result: which of the solution's metrics this is a result of (default: the deciding one)
    --on | default= metavar=YYYY-MM-DD | With --result: the day it happened (default today)
    --reason | default= | With --result, a few words on what happened; without it, for results noted by hand, why they still count after the metric's words changed; else required: what changed and why the result still measures the same thing
    --through | default= | The last commit the attestation covers (default HEAD)
    --author,--by | default= | Who says so (default: git user.name and user.email)
leaderboard | | Rank implementations
    --strict | action=store_true | Exit 1 when another implementation is to replace a selected one, a selected one failed a gate case or is below its stage's minimum, a verdict rests on a result of older code or one that can't be compared with the code here, or a selected implementation scores lower than its last result on the same cases by more than chance
    --no-drop | action=store_true | As --strict, and also when a selected implementation scores lower than its last result on the same cases by what chance could explain (for a metric that gives the same score each time)
cascade | | The stages of a costly metric, what each implementation reached, and what to run next
    solution | nargs=? default= | A solution id; with --tier also a metric id
    --tier | default= metavar=N | Only whether this tier (a number or final) is passed: ends with 0 when it is, with every tier before it, else 1 with what is missing and the next command
    --impl | default= | With --tier: this implementation, in place of any of them
    --strict | action=store_true | Exit 1 when another implementation is to replace the selected one, or the selected one failed a gate case or is below its stage's minimum
next | | The one next step for a solution, an intent or a milestone id, as a question and the command that answers it; --all prints everything known about it, --json the same as data (computed, never stored; a task in another system carries the milestone id)
    subject | nargs=? default= | A solution id, an intent id or a milestone id (<solution id>#<key>); none: with no intent yet the entry act, with several parent-less intents the choose-intent act, else the top intent. Or the page of a session with an AI, or several: what waits there for its owner, in one order
    pages | nargs=* | More pages of sessions
    --person | default= | The opaque key of the person asking, supplied by the caller (ESOI never resolves identity): the act is recorded as offered to them, and their last focus is the default focus
    --focus | default= | What to focus on (an intent or a solution id), a parameter from the caller
    --prompt | default=None | Your answer to the first question, in your own words, when you begin something; --all lists every way it could go on
    --json | action=store_true | The same as data, with the milestone id
    --once | action=store_true | Print the one next question with its command and stop, also at a terminal, where it is otherwise answered in place
    --all | action=store_true | The whole answer in place of the one next step: every choice with its command, what else can be done, the findings and their fixes, and for an intent every solution's next milestone, earliest target completion time first
    --rules | action=store_true | With --all, in a project without code: also the rule numbers, ids and notes about how the specifications fit together (a project with code always shows them)
    --everything | action=store_true | Every solution that could be applied now, in order: what the next priority needs, then the steps' own order, then the least certain (of one intent when SUBJECT names it)
    --target | nargs=2 default=None metavar=MILESTONE_ID,DATE | Set a milestone's target completion time (a date or YYYY-MM-DDTHH:MM; an empty text clears it)
    --met | nargs=2 default=None metavar=MILESTONE_ID,DATE | Record a milestone as met on this date
    --work | default=None metavar=TEXT | Rewrite the latest actor's own account of the latest work toward SUBJECT's milestone (a milestone id, or the next milestone SUBJECT would show), stamped with --by and the current time; never protected by human_written_fields
    --artifacts | default=None metavar=ENTRIES | Rewrite what was last edited or monitored toward that milestone, in the artifacts format (entries joined by ;, each `reference` or `reference | note`)
    --by | choices=person,ai default=person-or-ai | With --target, --met, --work or --artifacts: who made the change (a field a person wrote is refused to an AI unless --replace-human) (left out: ai when an AI agent runs the command, else person)
    --replace-human | action=store_true | With --by ai: replace a milestones cell a person wrote
evidence | | Public evidence: list, grade or rank what others measured, never counted as a result
    action | nargs=? default=list choices=list,grade,rank,table |
    --candidate | default= | Only this candidate
    --dimension | default= | Only this dimension
    --weights | default= | For rank: dimension=weight pairs, such as quality=2,cost=1 (default: every dimension present, equal)
    --file | default= | Read this evidence CSV instead of the configured one
structure-fit | | Rate an implementation's structure fit: without an answer it prints the prompt (the brief filled from the specifications and the project's own search), with one it keeps the rating
    implementation | | The implementation's id, <solution id>:<name>
    --change | default= | What the change adds, moves or removes (default: the implementation's description)
    --next | dest=next_priority default= | The next priority (default: the solution's next milestone)
    --places | default= | Where changes can go: a file, or file#heading (default: [consider] places in esoi.toml)
    --answer | default=None | The reply to the prompt as JSON, or - to read it from standard input
    --judge | choices=ai,human default=ai |
    --by | default= | Who judged
    --evidence | default= | For a person's rating: where they said it
select | | Show which implementation runs, or promote a winner
    solution | nargs=? default=None |
    --name | default=None | Per-call choice to explain (the `using=` layer)
    --promote | action=store_true | Switch `selected` to the implementation that is ahead on the solution's metric and may be adopted, and say how sure the lead is
    --apply | action=store_true | For promote: apply the proposals of solutions that opted out with `promotion` = proposal (a person ran this); every other solution is promoted by the metric without it
    --dry-run | action=store_true | For promote: print what would change without writing it (exit 1 when there is something to change)
    --snapshot | default=None metavar=FILE | Write the defaults and modules as JSON for a package without the specifications
    --standalone | default=None metavar=FILE.py | To stop using ESOI: write a small Python file that keeps today's choices, to import `solution` and `implementation` from instead of esoi
"""


def run_structure_fit(config, args: argparse.Namespace) -> int:
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit.rate_implementation import run_cli
    return run_cli(config, args)


def register(sub) -> None:
    """Add this container's sub-commands to the ``esoi`` parser."""
    command_table.register(sub, TABLE, globals(), {"next": {"needs_config": lambda args: not owners_pages(args)}})


def run_next(config, args: argparse.Namespace) -> int:
    """``esoi next``; bad input (an unreadable record, a store named wrongly) is one plain line, never a traceback."""
    try:
        return run_next_unguarded(config, args)
    except (ValueError, KeyError, TypeError, OSError, ImportError) as error:
        print(failure(f"`esoi next` could not do that: {error} ({type(error).__name__})"), file=sys.stderr)
        return 2
