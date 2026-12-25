"""How a screen looks to a person at a terminal, and that the same words are there without any look."""
from __future__ import annotations

import io

from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption.screen import DIM, LOOKS, Piece


def bare(pieces, width=80):
    return [screen.without_codes(line) for line in screen.rendered(pieces, width)]


def test_only_what_can_be_skipped_is_dim():
    assert [kind for kind, codes in LOOKS.items() if DIM in codes] == ["note"]
    assert set(screen.SIGNS) <= set(LOOKS)
    asked = screen.rendered([Piece("question", "What gets in the way?", "[Problem: Description]"), Piece("command", "esoi next", indent=2)], 80)
    assert "\033[1mWhat gets in the way?\033[0m" in asked[0] and asked[0].endswith("\033[2m[Problem: Description]\033[0m") and "\033[36mesoi next" in asked[-1]


def test_a_head_says_what_it_is_about_and_the_step_and_fits_every_width():
    head = Piece("header", "Sleep well", label="Choose", number="4", column=7)
    blank, line, rule = bare([head])
    assert line.startswith("◆ ESOI  Sleep well") and line.endswith("Step 4 of 7 · Choose  ●●●●○○○") and len(line) == 80 and rule == "─" * 80 and not blank
    for width in (30, 40, 60, 100, 140):
        _, line, rule = bare([Piece("header", "A name that is quite long for a head", label="Look back", number="7", column=7)], width)
        assert screen.columns(line) <= min(width, 100) and len(rule) == min(width, 100) and "◆ ESOI" in line
    assert screen.plain([head, Piece("row", "Text")]) == ["Text"]


def test_a_command_is_never_broken_so_that_it_can_be_copied():
    command = 'esoi specs add sleep-well metric "YOUR ANSWER" --solution write-down-what-is-on-my-mind-before --apply'
    assert f"  {command}" in bare([Piece("command", command, indent=2)], 60)
    assert bare([Piece("command", command, label="All good:")], 60) == ["All good", f"  {command}"]


def test_options_stand_apart_and_what_belongs_to_one_stands_behind_a_line():
    shown = bare([Piece("heading", "NEXT, OUT OF 2 OPTIONS"), Piece("answer", "Walk", number="1", indent=2, mark="Suggested"), Piece("row", "It is quick", label="Why:", column=18, indent=5), Piece("answer", "Run", number="2", indent=2)])
    assert shown == ["Next, out of 2 options", "", "  1  Walk  Suggested", "  │  Why: It is quick", "", "  2  Run"]
    assert "Suggested" not in "\n".join(screen.plain([Piece("answer", "Walk", number="1", mark="Suggested")]))


def test_the_field_stands_at_the_same_side_in_every_row_of_a_table():
    rows = screen.table([Piece("answer", "Take a walk after dinner", "[Application: Answer]", "What to do"), Piece("row", "20 minutes, or longer when it is light outside", "[Application: Arguments, length]", "Length")])
    wide, narrow = bare(rows), bare(rows, 50)
    assert [line.endswith("]") and len(line) for line in wide] == [80, 80, False]
    assert [line.strip() for line in narrow if "[" in line] == ["[Application: Answer]", "[Application: Arguments, length]"]


def test_signs_give_way_where_the_terminal_does_not_have_them():
    class Old(io.StringIO):
        encoding = "ascii"
    assert screen.shown("◆ ✓ ✗ › ●○ · │ ─", Old()) == "* v x > #. - | -"
    assert all(len(simple) == 1 and simple.isascii() for simple in screen.SIMPLE.values())
    Old.encoding = "utf-8"
    assert screen.shown("◆", Old()) == "◆"


def test_what_a_command_prints_gets_the_look_of_what_it_is_and_the_rest_is_left_alone(monkeypatch):
    monkeypatch.setenv("COLUMNS", "80")
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    out.isatty = lambda: True
    dressed = screen.Dressed(out)
    table, data = "| a | " + "b " * 60 + "|", '{"a": "' + "b " * 60 + '"}'
    for line in ("Structure check: ok", "Wrote esoi.toml", "[G-3      ] FAIL greet", "  esoi next", "Note: later", "Component a / b: 2/5 passed", "greet: 1", table, data):
        dressed.write(line + "\n")
    dressed.write("Unfinished")
    dressed.flush()
    shown = screen.without_codes(out.buffer.getvalue().decode())
    for line in ("✓ Structure check: ok", "✓ Wrote esoi.toml", "✗ [G-3      ] FAIL greet", "  esoi next", "Note: later", "✗ Component a / b: 2/5 passed", "greet: 1", table, data):
        assert f"{line}\n" in shown, line
    assert shown.endswith("Unfinished")
