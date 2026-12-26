"""The ``esoi`` command line. Each subcommand is a thin call into the module that owns the behaviour, and is described in the text table of the ``commands.py`` that holds it. ``esoi --help`` shows the few
a newcomer needs, ``esoi --help --all`` every one, and ``esoi COMMAND --help`` all of one; none of them needs a project."""
from __future__ import annotations

import argparse
import difflib
import re
import sys
import textwrap
from typing import Any, Collection, List, NoReturn, Optional, Tuple

from esoi.terminal_text import WITHOUT_CODE, failure
from esoi import __version__
from esoi.optimization import commands as optimization_commands
from esoi.runtime import commands as runtime_commands
from esoi.structure import commands as structure_commands
from esoi.understanding import commands as understanding_commands

CONTAINERS = (understanding_commands, structure_commands, optimization_commands, runtime_commands)
GROUPS = ("Write down and look up", "Shape and check a project", "Measure and choose", "Install what is in use")      # what each of them is for

FIRST = f"""usage: esoi COMMAND ...

This program compares ways of doing something in code. {WITHOUT_CODE}

To begin
  compare      Which of two functions gets more of your own examples right, and how sure that is; no project needed
  init         Start a project in this folder
  next         The one next step, as a question and the command that answers it

In a project
  run          Try one way on its cases, and keep the result
  leaderboard  Which way is ahead, and how sure that is
  select       Which way is in use; with --promote, use the one that is ahead
  check        Whether the project's files are in order
  find         What the project has for a job you describe

More
  esoi COMMAND --help   What a command does and takes
  esoi --help --all     Every command

A command ends with 0 when it is done, 1 when something is wrong, and 2 when it could not begin."""


HEADED = ("check", "run", "select", "leaderboard", "cascade")      # what these print begins with a head that says which project it is about


class FrontDoor(argparse.ArgumentParser):
    """The parser of ``esoi`` itself. A word that is no command gets the closest one, not the list of all of them; every command below it reports its own arguments as argparse does."""

    commands: Collection[str] = ()

    def error(self, message: str) -> NoReturn:
        if typed := re.search(r"argument cmd: invalid choice: '([^']*)'", message):
            near = difflib.get_close_matches(typed[1], self.commands, 1)
            message = f"There is no command `{typed[1]}`." + (f" Did you mean this one?\n  esoi {near[0]}" if near else "") + "\n\nTo see every command:\n  esoi --help --all"
        elif "arguments are required: cmd" in message:
            message = "Say what to do. To begin, or to go on:\n  esoi next\n\nTo see every command:\n  esoi --help --all"
        else:
            return super().error(message)
        self.exit(2, f"{message}\n")


def every_command() -> str:
    """Every command with the first words of its help, in the groups of the containers that hold them."""
    parts = ["usage: esoi [--config PATH] COMMAND ...\n\n  --config PATH   The settings file, or the folder that holds it (default: the nearest one from here upward)\n  --version       The version of the package"]
    for title, container in zip(GROUPS, CONTAINERS):
        held = argparse.ArgumentParser().add_subparsers()
        container.register(held)
        shown = [(entry.dest, textwrap.shorten(re.split(r"[.;] | \((?!with)", entry.help or "")[0], 130, placeholder=" ...")) for entry in held._choices_actions]
        parts.append(f"{title}\n" + "\n".join(f"  {name:<19} {text}" for name, text in shown))
    return "\n\n".join([*parts, "esoi COMMAND --help says what a command does and takes."])


def build_parser() -> argparse.ArgumentParser:
    parser = FrontDoor(prog="esoi")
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
    asks = bool({"-h", "--help"} & set(argv))
    if asks and command < 0:
        print(every_command() if "--all" in argv else FIRST)
        raise SystemExit(0)
    if command >= 0 and argv[command] == "run":   # everything after `run` belongs to the harness, flags included; a later word `run` (a solution called run) is only an argument
        position = command
        if asks:
            from esoi.optimization.measurement_harness.run_arguments import run_help
            print(run_help())
            raise SystemExit(0)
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
    """Carry out one command; a file of the project that can't be read as it is ends it with a line that says what to mend."""
    from esoi.structure.intent_registry.config import ConfigError
    try:
        return carried_out(argv)
    except ConfigError as exc:
        print(failure(exc), file=sys.stderr)
        return 2


def carried_out(argv: Optional[List[str]] = None) -> int:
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
