"""The context of a problem: the line form read and written, the report of a set, the advisory rule that never asks for an item, and the new template column."""
from datetime import date

import pytest

from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.structure.structure_check import check
from esoi.understanding.problem_context.interface import Gathered, Signal, ground_set, parse, read_gathered, render


@pytest.mark.parametrize("line, expected", [
    ("2026-03-14 (support call): Asked twice.", Signal("2026-03-14", "support call", "Asked twice.")),
    ("2026-03 (log): Failed: twice.", Signal("2026-03", "log", "Failed: twice.")),
    ("- 2026-03-14 09:30 (log): Failed.", Signal("2026-03-14 09:30", "log", "Failed.")),
    ("2026-03-01 to 2026-03-04: Failed each day.", Signal("2026-03-01 to 2026-03-04", "", "Failed each day.")),
    ('(background): "Only on Sundays"', Signal("", "background", '"Only on Sundays"')),
    ("People said: it is slow", Signal("", "", "People said: it is slow")),
])
def test_a_line_is_read_and_written_back_with_the_same_meaning(line, expected):
    assert parse(line) == [expected]
    assert parse(render(parse(line))) == [expected]


def test_the_template_holds_the_field_as_optional(cfg):
    row = next(r for r in load_for(cfg)["problem"] if r["field_key"] == "context")
    assert row["required"] == "no" and row["group"] == "specify"


def test_nothing_gathered_gives_no_number_and_an_empty_context_is_not_a_question():
    report = ground_set([{"problem_id": "a", "description": "A.", "context": ""}], today=date(2026, 6, 30))
    assert report["score"] is None and report["problems"][0]["questions"] == []


def test_a_gathered_file_is_read_and_a_wrong_one_is_refused(tmp_path):
    good = tmp_path / "s.csv"
    good.write_text("when,source,text,problem_ids,set_aside\n2026-06-01,log,Failed.,a;b,\n2026-06-02,call,Wrong number.,,outside\n,,,,\n", encoding="utf-8")
    assert read_gathered(good) == [Gathered(Signal("2026-06-01", "log", "Failed."), ("a", "b"), ""), Gathered(Signal("2026-06-02", "call", "Wrong number."), (), "outside")]
    bad = tmp_path / "b.csv"
    bad.write_text("date,what\n1,2\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_gathered(bad)


def test_the_rule_informs_once_for_an_unused_field_and_never_fails(cfg):
    assert not [line for line in check.check_all(cfg)[1] if line.startswith("S74")]   # one problem records its signal and the foreseen one has none yet: nothing to do
    path = cfg.structure / "problems.csv"
    write_csv(path, read_header(path), [dict(row, context="") for row in read_csv(path)])
    problems, advisory = check.check_all(cfg)
    assert not [p for p in problems if p.startswith("S74")]
    lines = [line for line in advisory if line.startswith("S74")]
    assert len(lines) == 1 and lines[0].startswith("S74 set: 0 of")
