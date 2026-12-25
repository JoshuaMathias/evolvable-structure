"""The ``esoi`` command line. Each subcommand is a thin call into the module that owns the behaviour.

    esoi init [DIR] [--package NAME]       Start a project: esoi.toml and the folder esoi/, and nothing else
    esoi init [DIR] --example              A small working example to run and change, with its code, cases and specifications
    esoi next [ID] [--all | --json]        The one next step, as a question and the command that answers it; --all prints everything known about it
    esoi check [--strict] [--findings] [--for-decision] [--write-docs] [--full]   Run every rule (esoi rules lists them)
    esoi rules [--markdown]                List the rules and what each one means
    esoi template sync|check               Keep the parsed intent template in step with its source
    esoi skill sync|check|install          The public copy of the author's skill: generate, verify, install
    esoi skill refresh-examples --source DIR   Write DIR's principles/field_examples.md from docs/reference/field-examples.md
    esoi specs [check|sync]              Check only the intent specifications, or write the rows the code declares and they lack
    esoi specs place|gather [--apply]    Move specifications beside the code they describe (or into the structure folder); a dry run without --apply
    esoi specs where|show ID [--out FILE]   The file, row and SPECS.md section that hold a specification (an intent id too); the specification as a document
    esoi specs set ID FIELD VALUE        Change one field of one specification wherever its row lives (--from-file FILE for long text)
    esoi specs edit ID [--file FILE]     Change a specification's fields in your editor (or from the document `show --out` wrote)
    esoi specs pages [--check]|apply     The SPECS.md page of each specification folder: write it, or write a person's edits on it into the CSV files
    esoi admit SOLUTION NAME --why TEXT    Register a newly found technology as an implementation of a solution (a rival with no arm until its code is declared);
                                           with --changed WHAT instead of NAME: record a justified change to the specification
    esoi new solution ID [--intent ID] [--apply]   A solution in one command: specifications, code with declarations, evaluation folder (a dry run without --apply)
    esoi run COMPONENT --impl NAME [--record]   Run and record one implementation over a component's cases
    esoi stale --explain COMPONENT | --count   Which changed files a recorded result measures, and how many rows each staleness rule calls stale
    esoi leaderboard [--strict]            Rank the implementations of every evaluated solution
    esoi select SOLUTION [--name NAME]     Show which implementation runs now, and which layer of the cascade chose it
    esoi cascade [SOLUTION] [--strict]     A metric's cascading conditionals: each stage's results, the chosen implementation, what to run next
    esoi next [SOLUTION|INTENT|MILESTONE_ID] [--json] [--all] [--target ID DATE] [--met ID DATE]   The next milestone to work on and the next act toward it (computed, never stored)
    esoi milestones migrate [--apply]      Convert prose `milestones` cells to keyed milestones, no word changed (dry run without --apply)
    esoi evidence-table [--file F]         Markdown table of arms, Wilson intervals, paired verdicts; written between markers in F
    esoi evidence [list|grade|rank|table]  Public evidence others measured, graded A to D; complementary, never a result row
    esoi select --promote [SOLUTION]       Switch `selected` to the rival shown better on the solution's own metric
    esoi select --snapshot FILE            Write the defaults and modules for a package shipped without the specifications
    esoi tracker build|check               Build or verify the review tracker tabs
    esoi consumer check --registry CSV     Check a consuming repository's integration registry
    esoi fields migrate [--apply]          Split scoped_purpose into the new solution and metric fields in every specification folder (dry run without --apply)
    esoi fields rename [--apply]           Rename or add specification columns as the template renamed or added them (the map is data/column_renames.csv; dry run without --apply)
    esoi migrate metrics [--dry-run]       Move each metric's name, purpose and limitations to the solution that carries the metric out (writes unless --dry-run)
    esoi intent migrate [--apply]          Move a legacy overall layout to the intent layout (dry run without --apply)
    esoi place INTENT --solution ID [--apply] [--replace] [--by NAME]   Connect an intent below another to the solution of its parent it implements (dry run without --apply)
    esoi specs add INTENT problem|ideal|solution "TEXT" [--apply] | move ID --to INTENT [--apply]   Add or move one specification (dry run without --apply)
    esoi run-flow INTENT [--apply] [--budget calls=N]   Run an intent's flow (a function in flow.py, or steps in flow.json); a dry run shows the steps; every stop is recorded as data
    esoi rollback ID [--field F] [--why TEXT] [--apply]   Put a field back to the text before a person's latest change (dry run without --apply)
    esoi next --person KEY [--focus ID]    The act, recorded as offered to the person (an opaque key the caller supplies)
    esoi reply --person KEY --act ID --choice CHOICE [--apply] | pending --person KEY | defer ACT --until DATE --why TEXT | focus   Answer, list, put off, or list candidates as data (no free text is read)
    esoi retire ID --why TEXT [--into TARGET] [--apply]   Retire a specification, or merge it into another (links repointed); dry run without --apply
    esoi override SOLUTION --implementation NAME --why TEXT [--apply] | override-finding CODE KEY --why TEXT [--apply]   The owner's override of the metric's choice (it holds until `--lift`), or of a check finding, recorded
    esoi away OWNER --intent ID --until DATE --why TEXT [--apply]   An owner is unavailable: the stand-in rule sends the act to the parent's owner, or it waits
    esoi specs write ID FIELD TEXT [--mode upsert|create|update|keep] [--by ai|person] [--apply]   Keep one field current: create, revise, or write nothing; a person's text is never overwritten by an AI
    esoi why ID [--json] | affects ID [--why TEXT] [--apply] | affects --tests [FILE] [--since COMMIT] | reviewed ID --of CHANGED --why TEXT [--apply]   The trace up to what a specification rests on; what depends on it when it changes; close a review
    esoi interpret --person KEY TEXT [--paid-ok]   A request in the person's words: the caller's classifier (ESOI_CLASSIFIER) chooses among the candidates, else one question with exact commands; ESOI reads none of the words
    esoi learn [TOPIC] [--person KEY] [--explain|--known --apply]   Explain one topic from ESOI's own text only when the person lacks it (the judge ESOI_JUDGE, or the person's own answer)
    esoi session status SOLUTION|answers --person KEY [--page FILE]   The two pages of a session with an AI: where the work stands, and what the owner was asked and answered
    esoi import INTENT --from FILE [--apply] | retrofit PATH [--apply] | labels COMPONENT [--correct CASE ...] | feedback ID --text TEXT --by KEY   Bring material in, review labels, record an owner's feedback
    esoi find TEXT [-k N] [--json]          Candidate solutions of this project for a job in its own words (a default lexical finder; none: the act that creates one)
    esoi specs add INTENT metric "TEXT" --solution ID [--apply]   A solution's metric and its cases file scaffold (dry run without --apply)
    esoi intent design NAME --vision TEXT [--areas "A;B"] [--apply]   The integrated self: one top intent, a solution per area, a placed intent per area
    esoi next --prompt TEXT                The prompt as the answer to the entry question, and the route it takes
    esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH] [--apply]   A further top-level intent: its own folder, no example (dry run without --apply)
    esoi spec index [--out FILE]|find TEXT [-k N] [--expand N]|show ID [--tier 0|1|2]|related ID [--depth N]|intent [ID] [--cache FILE]   The specification index: find the few specifications a new use case needs
    esoi spec prompt SOLUTION [--task T] [--budget N] [--with CSV] [--json]   The prompt for one solution's own consideration, formed from its network of specifications
    esoi consider TEXT [--solution ID] [--max N] [--list]   One generated prompt per solution a change or candidate concerns, and per parent level (JSON)
    esoi projects init|add|list|check|index|where   The local ESOI index (a folder named by ESOI_HOME, else ~/.esoi)
    esoi version [--record]                The package version, the skill it follows, the template version; --record writes the template version into esoi.toml
    esoi parts [FILE|SOLUTION|NAME] [--json]  What every function and class is for, read from its docstring, and the few where more work is worth most
    esoi evolvability [SOLUTION] [--json]  Which solutions name the approach that keeps them changeable, and which name none (tracked, never required)
    esoi hygiene [--staged] [--history]    Scan for secrets, machine paths and real addresses
    esoi requirements [--package P | --scope S] [--solution ID] [--check] [--json] [--env-template FILE] [--install-script FILE]   What the implementations need from their environment
    esoi install [--package P | --scope S] [--solution ID ...] [--assembly] [--yes]   Install only what the solutions in use need (dry run without --yes)
    esoi lock [--package P | --scope S] [--file esoi.lock.json] [--update [--safe|--latest]] [--diff] [--status] [--solution ID ...] [--json]   Pin the selected implementations; see and take newer ones on your schedule
    esoi attest COMPONENT IMPL --reason TEXT [--through SHA] [--author NAME]   Record that an arm's own code changed but not what its result measures
    esoi attest SOLUTION ALTERNATIVE --result RESULT [--reason TEXT] [--crossed WHAT] [--each-separate] [--where CONDITION]   Note by hand how one try of an alternative went
    esoi attest SOLUTION --undo           Take back the last result noted by hand
    esoi docs check|wiki [--out DIR] [--repo-url URL] [--push WIKI_GIT_URL]   The four-category docs standard; generate the wiki from docs/
    esoi sheet-sync sync|push|pull|check   Two-way sync of the tracker with a Google Sheet (esoi[sheets])
    esoi remote status|pull|push|sync [--intent ID]   Keep one intent's specifications in step with a remote copy people edit elsewhere (adapter named in [remote])

``--config PATH`` (before the subcommand) names the configuration file or folder; by default the nearest
``esoi.toml`` or ``[tool.esoi]`` table from the current folder upward is used.
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from typing import Any, Collection, List, NoReturn, Optional, Tuple

from esoi.terminal_text import failure
from esoi import __version__
from esoi.optimization import commands as optimization_commands
from esoi.runtime import commands as runtime_commands
from esoi.structure import commands as structure_commands
from esoi.understanding import commands as understanding_commands

CONTAINERS = (understanding_commands, structure_commands, optimization_commands, runtime_commands)


HEADED = ("check", "run", "select", "leaderboard", "cascade")      # what these print begins with a head that says which project it is about


class FrontDoor(argparse.ArgumentParser):
    """The parser of ``esoi`` itself. A word that is no command gets the closest one, not the list of all of them; every command below it reports its own arguments as argparse does."""

    commands: Collection[str] = ()

    def error(self, message: str) -> NoReturn:
        if typed := re.search(r"argument cmd: invalid choice: '([^']*)'", message):
            near = difflib.get_close_matches(typed[1], self.commands, 1)
            message = f"There is no command `{typed[1]}`." + (f" Did you mean this one?\n  esoi {near[0]}" if near else "") + "\n\nTo see every command:\n  esoi --help"
        elif "arguments are required: cmd" in message:
            message = "Say what to do. To begin, or to go on:\n  esoi next\n\nTo see every command:\n  esoi --help"
        else:
            return super().error(message)
        self.exit(2, f"{message}\n")


def build_parser() -> argparse.ArgumentParser:
    parser = FrontDoor(prog="esoi", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default=None, help="The config file, or the folder that holds it")
    parser.add_argument("--version", action="version", version=f"esoi {__version__}")
    parser.set_defaults(needs_config=True, package_version=__version__, run_line=main)   # the front door names the version; a command reads it from args
    sub = parser.add_subparsers(dest="cmd", required=True, parser_class=argparse.ArgumentParser)
    for container in CONTAINERS:
        container.register(sub)
    parser.commands = tuple(sub.choices)
    return parser


def understood(argv: List[str]) -> Tuple[argparse.Namespace, Any, bool]:
    """``(the arguments, the configuration, whether the command can go on)``; what stands in the way is said here."""
    command = next((i for i, a in enumerate(argv) if not a.startswith("-") and not (i and argv[i - 1] == "--config")), -1)   # the subcommand: the first word that is not an option or its value
    if command >= 0 and argv[command] == "run":   # everything after `run` belongs to the harness, flags included; a later word `run` (a solution called run) is only an argument
        position = command
        args = build_parser().parse_args(argv[:position + 1])
        args.rest = argv[position + 1:]
    else:
        args, unknown = build_parser().parse_known_args(argv)
        if unknown:   # said with the usage of the command that was typed, not of every command
            args.command_parser.error(f"Unrecognized arguments: {' '.join(unknown)}")
    config = None
    needs = args.needs_config(args) if callable(args.needs_config) else args.needs_config
    if needs:
        from esoi.structure.intent_registry import config as config_module
        try:
            config = config_module.load(args.config)
        except config_module.ConfigError as exc:
            from esoi.optimization.keep_metric_record import in_danger
            if danger := in_danger.told_in(args):
                print("\n".join([*in_danger.shown(danger), "", in_danger.NOT_SAVED]))      # how to start a project can wait
                return args, None, False
            print(failure(exc), file=sys.stderr)
            if getattr(args, "prompt", None):
                print(failure("Your words are not saved, because there is no project here yet. `esoi init` makes one; then give them again."), file=sys.stderr)
            return args, None, False
    return args, config, True


def main(argv: Optional[List[str]] = None) -> int:
    from esoi.structure.library_adoption import screen
    with screen.dressed():
        args, config, goes_on = understood(sys.argv[1:] if argv is None else list(argv))
    if not goes_on:
        return 2
    from esoi.optimization.keep_metric_record import in_danger
    from esoi.understanding.readable_specs import keep_current
    if danger := in_danger.told_in(args):      # a life comes first, whatever was asked
        with screen.dressed(), keep_current.following(config):
            return in_danger.answered(danger, lambda: args.handler(config, args), getattr(args, "json", False), getattr(args, "apply", True))
    if getattr(args, "json", False):      # data is printed as it is
        with keep_current.following(config):
            return args.handler(config, args)
    with screen.dressed(), keep_current.following(config):
        if args.cmd in HEADED and (name := screen.name_here(config) if config else ""):
            print("\n".join(screen.lines([screen.Piece("header", name)])) + "\n")
        return args.handler(config, args)


if __name__ == "__main__":
    sys.exit(main())
