"""What a person reads in the terminal follows ``esoi/standards/terminal-output.md``: every line starts with a capital or a command to copy, and a count goes with its noun."""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

import pytest

import esoi
from esoi.__main__ import build_parser

PACKAGE = Path(esoi.__file__).parent
SAYS = {"print", "say", "write", "SystemExit", "error", "exit", "failure", "Failed"}
ALLOWED = {   # start of the line -> why it may start in lower case
    "usage: ": "argparse writes this word so, and people look for it",
    "esoi ": "a command to copy",
    "git restore": "a command to copy; the file follows",
}


def first_words(node: ast.AST):
    """The literal text a printed value starts with, and after every line break inside it, with its line in the file."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        yield from ((part.strip(), node.lineno) for part in node.value.split("\n"))
    elif isinstance(node, ast.JoinedStr) and node.values:
        first = node.values[0]
        if isinstance(first, ast.Constant):
            yield from ((part.strip(), node.lineno) for part in str(first.value).split("\n"))
        elif isinstance(first, ast.FormattedValue) and isinstance(first.value, ast.IfExp):   # f"{'Wrote' if apply else 'Would write'} ..."
            yield from first_words(first.value)
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        yield from first_words(node.left)
    elif isinstance(node, ast.IfExp):
        yield from first_words(node.body)
        yield from first_words(node.orelse)
    elif isinstance(node, ast.BoolOp):
        for value in node.values:
            yield from first_words(value)
    elif isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "join" and node.args and isinstance(node.args[0], (ast.GeneratorExp, ast.ListComp)):
        yield from first_words(node.args[0].elt)


def in_lower_case(text: str) -> bool:
    return text[:1].islower() and not text.startswith(tuple(ALLOWED))


def printed_in_lower_case(source: str):
    """``(line, text)`` of every literal that is printed, or given as the help of an option, and starts in lower case."""
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        said = [k.value for k in node.keywords if k.arg == "help"]
        if getattr(node.func, "id", getattr(node.func, "attr", "")) in SAYS:
            said += node.args[:1]
        for value in said:
            yield from ((line, text) for text, line in first_words(value) if in_lower_case(text))


def test_no_printed_text_of_the_package_starts_in_lower_case():
    wrong = [f"{path.relative_to(PACKAGE)}:{line}: {text[:100]}" for path in sorted(PACKAGE.rglob("*.py")) if "data" not in path.relative_to(PACKAGE).parts
             for line, text in printed_in_lower_case(path.read_text(encoding="utf-8"))]
    assert not wrong, "start these lines with a capital (esoi/standards/terminal-output.md):\n" + "\n".join(wrong)


def test_no_indented_line_starts_in_lower_case():
    """A text that begins with two spaces is a line beneath another one, wherever it is put together."""
    wrong = []
    for path in sorted(p for p in PACKAGE.rglob("*.py") if "data" not in p.relative_to(PACKAGE).parts):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            first = node.values[0] if isinstance(node, ast.JoinedStr) and node.values else node
            text = first.value if isinstance(first, ast.Constant) and isinstance(first.value, str) else ""
            if re.match(r"\n? {2,}(?!esoi |git |python |cd |and |takes |weight )[a-z][a-z']*[ :,]", text) and text.count("\n") < 2:      # "and" goes on with a list, the last two with the line they stand in
                wrong.append(f"{path.relative_to(PACKAGE)}:{node.lineno}: {text.strip()[:80]}")
    assert not wrong, "start these lines with a capital (esoi/standards/terminal-output.md):\n" + "\n".join(wrong)


def test_no_text_of_the_package_leaves_the_plural_to_the_reader():
    wrong = [f"{path.relative_to(PACKAGE)}:{node.lineno}: {node.value[:100]}" for path in sorted(PACKAGE.rglob("*.py")) if "data" not in path.relative_to(PACKAGE).parts
             for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
             if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.search(r"(^|[a-z])\(s\)|\by\(ies\)", node.value) and "\n" not in node.value]
    assert not wrong, "write the count with `amount` (esoi/terminal_text.py):\n" + "\n".join(wrong)


@pytest.mark.parametrize("source", ['print("wrote it")', 'print(f"esoi: {x}")', 'say("Done\\nnow this")', 'raise SystemExit("no file")',
                                    'print(f"{\'wrote\' if a else \'Would write\'} x")', 'p.add_argument("--x", help="the x")', 'print("\\n".join(f"wrote {x}" for x in y))'])
def test_the_reader_of_the_source_finds_each_way_to_print(source):
    assert list(printed_in_lower_case(source))


def helps(parser: argparse.ArgumentParser, name: str = "esoi"):
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            yield from ((f"{name} {choice.dest}", choice.help) for choice in action._choices_actions)
            for word, below in action.choices.items():
                yield from helps(below, f"{name} {word}")
        elif action.help and action.help != argparse.SUPPRESS and "-h" not in action.option_strings and "--version" not in action.option_strings:
            yield f"{name} {'/'.join(action.option_strings) or action.dest}", action.help


def test_every_help_text_starts_with_a_capital():
    assert not [f"{where}: {text[:80]}" for where, text in helps(build_parser()) if text and in_lower_case(text)]


COMMON = (["init"], ["init"], ["next"], ["next", "--all"], ["check"], ["nxt"], ["answer"], ["run"], ["run", "nothing-here", "--impl", "x"], ["select"], ["leaderboard"],
          ["specs", "set", "nothing", "text", "x"], ["new", "solution", "sol-pay-the-rent"], ["apply", "nothing-here"], ["check", "--findings"],
          ["intent", "add", "Sleep", "--vision", "I wake up rested", "--apply"], ["specs", "add", "sleep", "problem", "I lie awake", "--apply"], ["specs", "add", "sleep", "solution", "Write down what is on my mind before I go to bed", "--apply"],
          ["run", "greet_a_person", "--impl", "plain"], ["run", "greet_a_person", "--impl", "greet"], ["run", "greet_a_person", "--impl", "greet", "--record"], ["select", "greet-a-person"], ["leaderboard"], ["cascade", "greet-a-person"], ["check"])


def reads_well(line: str) -> bool:
    """A line of a person's screen: a capital, a figure or a sign first, a command to copy, or something written exactly so (an id such as ``greet`` of the example, a path, a field with its value)."""
    said = line.strip()
    first = said.split(" ")[0]
    return not in_lower_case(said) or bool(re.search(r"[-_/.=]", first)) or first in ("esoi", "git", "greet", "greet:")


def test_the_common_commands_print_lines_that_read_well(tmp_path):
    wrong = []
    for folder, words in (("small", []), ("example", ["--example"])):
        (tmp_path / folder).mkdir()
        for command in COMMON:
            asked = command + (words if command == ["init"] else [])
            done = subprocess.run([sys.executable, "-m", "esoi", *asked], cwd=tmp_path / folder, capture_output=True, text=True, stdin=subprocess.DEVNULL)
            printed = [line for line in (done.stdout + done.stderr).split("\n") if line.strip()]
            assert printed, f"esoi {' '.join(asked)} said nothing"
            assert "Traceback" not in done.stderr, done.stderr
            wrong += [f"{folder}: esoi {' '.join(asked)}: {line}" for line in printed
                      if not reads_well(line) and not line.startswith("  " + " " * 8)]   # argparse breaks its long usage line over deep indents
    assert not wrong, "\n".join(wrong)
