"""The ``esoi`` command line. Each subcommand is a thin call into the module that owns the behaviour.

    esoi init [DIR] [--package NAME]       start a project: a working example, and the words only you can write left empty
    esoi next [ID] [--all | --json]        the one next step, as a question and the command that answers it; --all prints everything known about it
    esoi check [--strict] [--findings] [--for-decision] [--write-docs] [--full]   run every rule (esoi rules lists them)
    esoi rules [--markdown]                list the rules and what each one means
    esoi template sync|check               keep the parsed intent template in step with its source
    esoi skill sync|check|install          the public copy of the author's skill: generate, verify, install
    esoi skill refresh-examples --source DIR   write DIR's principles/field_examples.md from docs/reference/field-examples.md
    esoi specs [check|sync]              check only the intent specifications, or write the rows the code declares and they lack
    esoi specs place|gather [--apply]    move specifications beside the code they describe (or into the structure folder); a dry run without --apply
    esoi specs where|show ID [--out FILE]   the file, row and SPECS.md section that hold a specification (an intent id too); the specification as a document
    esoi specs set ID FIELD VALUE        change one field of one specification wherever its row lives (--from-file FILE for long text)
    esoi specs edit ID [--file FILE]     change a specification's fields in your editor (or from the document `show --out` wrote)
    esoi specs pages [--check]|apply     the SPECS.md page of each specification folder: write it, or write a person's edits on it into the CSV files
    esoi admit SOLUTION NAME --why TEXT    register a newly found technology as an implementation of a solution (a rival with no arm until its code is declared);
                                           with --changed WHAT instead of NAME: record a justified change to the specification
    esoi new solution ID [--intent ID] [--apply]   a solution in one command: specifications, code with declarations, evaluation folder (a dry run without --apply)
    esoi run COMPONENT --impl NAME [--record]   run and record one implementation over a component's cases
    esoi stale --explain COMPONENT | --count   which changed files a recorded result measures, and how many rows each staleness rule calls stale
    esoi leaderboard [--strict]            rank the implementations of every evaluated solution
    esoi select SOLUTION [--name NAME]     show which implementation runs now, and which layer of the cascade chose it
    esoi cascade [SOLUTION] [--strict]     a metric's cascading conditionals: each stage's results, the chosen implementation, what to run next
    esoi next [SOLUTION|INTENT|MILESTONE_ID] [--json] [--all] [--target ID DATE] [--met ID DATE]   the next milestone to work on and the next act toward it (computed, never stored)
    esoi milestones migrate [--apply]      convert prose `milestones` cells to keyed milestones, no word changed (dry run without --apply)
    esoi evidence-table [--file F]         Markdown table of arms, Wilson intervals, paired verdicts; written between markers in F
    esoi evidence [list|grade|rank|table]  public evidence others measured, graded A to D; complementary, never a result row
    esoi select --promote [SOLUTION]       switch `selected` to the rival shown better on the solution's own metric
    esoi select --snapshot FILE            write the defaults and modules for a package shipped without the specifications
    esoi tracker build|check               build or verify the review tracker tabs
    esoi consumer check --registry CSV     check a consuming repository's integration registry
    esoi fields migrate [--apply]          split scoped_purpose into the new solution and metric fields in every specification folder (dry run without --apply)
    esoi fields rename [--apply]           rename or add specification columns as the template renamed or added them (the map is data/column_renames.csv; dry run without --apply)
    esoi migrate metrics [--dry-run]       move each metric's name, purpose and limitations to the solution that carries the metric out (writes unless --dry-run)
    esoi intent migrate [--apply]          move a legacy overall layout to the intent layout (dry run without --apply)
    esoi place INTENT --solution ID [--apply] [--replace] [--by NAME]   connect an intent below another to the solution of its parent it implements (dry run without --apply)
    esoi specs add INTENT problem|ideal|solution "TEXT" [--apply] | move ID --to INTENT [--apply]   add or move one specification (dry run without --apply)
    esoi run-flow INTENT [--apply] [--budget calls=N]   run an intent's flow (a function in flow.py, or steps in flow.json); a dry run shows the steps; every stop is recorded as data
    esoi rollback ID [--field F] [--why TEXT] [--apply]   put a field back to the text before a person's latest change (dry run without --apply)
    esoi next --person KEY [--focus ID]    the act, recorded as offered to the person (an opaque key the caller supplies)
    esoi reply --person KEY --act ID --choice CHOICE [--apply] | pending --person KEY | defer ACT --until DATE --why TEXT | focus   answer, list, put off, or list candidates as data (no free text is read)
    esoi retire ID --why TEXT [--into TARGET] [--apply]   retire a specification, or merge it into another (links repointed); dry run without --apply
    esoi override SOLUTION --implementation NAME --why TEXT [--apply] | override-finding CODE KEY --why TEXT [--apply]   the owner's override of the metric's choice (it holds until `--lift`), or of a check finding, recorded
    esoi away OWNER --intent ID --until DATE --why TEXT [--apply]   an owner is unavailable: the stand-in rule sends the act to the parent's owner, or it waits
    esoi specs write ID FIELD TEXT [--mode upsert|create|update|keep] [--by ai|person] [--apply]   keep one field current: create, revise, or write nothing; a person's text is never overwritten by an AI
    esoi why ID [--json] | affects ID [--why TEXT] [--apply] | affects --tests [FILE] [--since COMMIT] | reviewed ID --of CHANGED --why TEXT [--apply]   the trace up to what a specification rests on; what depends on it when it changes; close a review
    esoi interpret --person KEY TEXT [--paid-ok]   a request in the person's words: the caller's classifier (ESOI_CLASSIFIER) chooses among the candidates, else one question with exact commands; ESOI reads none of the words
    esoi learn [TOPIC] [--person KEY] [--explain|--known --apply]   explain one topic from ESOI's own text only when the person lacks it (the judge ESOI_JUDGE, or the person's own answer)
    esoi import INTENT --from FILE [--apply] | retrofit PATH [--apply] | labels COMPONENT [--correct CASE ...] | feedback ID --text TEXT --by KEY   bring material in, review labels, record an owner's feedback
    esoi find TEXT [-k N] [--json]          candidate solutions of this project for a job in its own words (a default lexical finder; none: the act that creates one)
    esoi specs add INTENT metric "TEXT" --solution ID [--apply]   a solution's metric and its cases file scaffold (dry run without --apply)
    esoi intent design NAME --vision TEXT [--areas "A;B"] [--apply]   the integrated self: one top intent, a solution per area, a placed intent per area
    esoi next --prompt TEXT                the prompt as the answer to the entry question, and the route it takes
    esoi init [DIR] --no-example           a clean esoi.toml and an empty esoi/intent.csv for a project that is not software
    esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH] [--apply]   a further top-level intent: its own folder, no example (dry run without --apply)
    esoi spec index [--out FILE]|find TEXT [-k N] [--expand N]|show ID [--tier 0|1|2]|related ID [--depth N]|intent [ID] [--cache FILE]   the specification index: find the few specifications a new use case needs
    esoi spec prompt SOLUTION [--task T] [--budget N] [--with CSV] [--json]   the prompt for one solution's own consideration, formed from its network of specifications
    esoi consider TEXT [--solution ID] [--max N] [--list]   one generated prompt per solution a change or candidate concerns, and per parent level (JSON)
    esoi projects init|add|list|check|index|where   the local ESOI index (a folder named by ESOI_HOME, else ~/.esoi)
    esoi version [--record]                the package version, the skill it follows, the template version; --record writes the template version into esoi.toml
    esoi parts [FILE|SOLUTION|NAME] [--json]  what every function and class is for, read from its docstring, and the few where more work is worth most
    esoi evolvability [SOLUTION] [--json]  which solutions name the approach that keeps them changeable, and which name none (tracked, never required)
    esoi hygiene [--staged] [--history]    scan for secrets, machine paths and real addresses
    esoi requirements [--package P | --scope S] [--solution ID] [--check] [--json] [--env-template FILE] [--install-script FILE]   what the implementations need from their environment
    esoi install [--package P | --scope S] [--solution ID ...] [--assembly] [--yes]   install only what the solutions in use need (dry run without --yes)
    esoi lock [--package P | --scope S] [--file esoi.lock.json] [--update [--safe|--latest]] [--diff] [--status] [--solution ID ...] [--json]   pin the selected implementations; see and take newer ones on your schedule
    esoi attest COMPONENT IMPL --reason TEXT [--through SHA] [--author NAME]   record that an arm's own code changed but not what its result measures
    esoi attest SOLUTION ALTERNATIVE --result RESULT [--reason TEXT] [--crossed WHAT] [--each-separate] [--where CONDITION]   note by hand how one try of an alternative went
    esoi attest SOLUTION --undo           take back the last result noted by hand
    esoi docs check|wiki [--out DIR] [--repo-url URL] [--push WIKI_GIT_URL]   the four-category docs standard; generate the wiki from docs/
    esoi sheet-sync sync|push|pull|check   two-way sync of the tracker with a Google Sheet (esoi[sheets])
    esoi remote status|pull|push|sync [--intent ID]   keep one intent's specifications in step with a remote copy people edit elsewhere (adapter named in [remote])

``--config PATH`` (before the subcommand) names the configuration file or folder; by default the nearest
``esoi.toml`` or ``[tool.esoi]`` table from the current folder upward is used.
"""
from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from esoi import __version__
from esoi.optimization import commands as optimization_commands
from esoi.runtime import commands as runtime_commands
from esoi.structure import commands as structure_commands
from esoi.understanding import commands as understanding_commands

CONTAINERS = (understanding_commands, structure_commands, optimization_commands, runtime_commands)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="esoi", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default=None, help="the config file, or the folder that holds it")
    parser.add_argument("--version", action="version", version=f"esoi {__version__}")
    parser.set_defaults(needs_config=True, package_version=__version__)   # the front door names the version; a command reads it from args
    sub = parser.add_subparsers(dest="cmd", required=True)
    for container in CONTAINERS:
        container.register(sub)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    command = next((i for i, a in enumerate(argv) if not a.startswith("-") and not (i and argv[i - 1] == "--config")), -1)   # the subcommand: the first word that is not an option or its value
    if command >= 0 and argv[command] == "run":   # everything after `run` belongs to the harness, flags included; a later word `run` (a solution called run) is only an argument
        position = command
        args = build_parser().parse_args(argv[:position + 1])
        args.rest = argv[position + 1:]
    else:
        args, unknown = build_parser().parse_known_args(argv)
        if unknown:   # said with the usage of the command that was typed, not of every command
            args.command_parser.error(f"unrecognized arguments: {' '.join(unknown)}")
    config = None
    needs = args.needs_config(args) if callable(args.needs_config) else args.needs_config
    if needs:
        from esoi.structure.intent_registry import config as config_module
        try:
            config = config_module.load(args.config)
        except config_module.ConfigError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            if getattr(args, "prompt", None):
                print("Your words are not saved, because there is no project here yet. `esoi init --no-example` makes one; then give them again.", file=sys.stderr)
            return 2
    return args.handler(config, args)


if __name__ == "__main__":
    sys.exit(main())
