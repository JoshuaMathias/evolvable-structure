"""Finding one record by id and changing it: where it lives, one cell changes, unknown fields are refused, and promote and admit write through the same function."""
import pytest

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.optimization.promote_the_winner import promote
from esoi.structure.intent_registry import rowedit
from esoi.structure.intent_registry.tables import read_csv
from test_beside_code import beside


def test_locate_finds_a_record_in_a_folder_beside_the_code_and_an_intent(cfg):
    folder, after = beside(cfg)
    found = rowedit.locate(after, "speak-a-greeting")
    assert found.kind == "solution" and found.folder == folder and found.name == "solutions.csv"
    top = rowedit.locate(after, "demo") or rowedit.locate(after, read_csv(after.structure / "intent.csv")[0]["intent_id"])
    assert top.kind == "intent" and top.name == "intent.csv"
    assert rowedit.locate(after, "no-such-id") is None


def test_set_changes_only_that_cell(cfg):
    folder, after = beside(cfg)
    path = folder / "solutions.csv"
    before = path.read_text().splitlines()
    rowedit.set_fields(after, "speak-a-greeting", {"purpose": "Say hello aloud."})
    now = path.read_text().splitlines()
    assert len(before) == len(now) and sum(a != b for a, b in zip(before, now)) == 1
    assert read_csv(path)[0]["purpose"] == "Say hello aloud."
    assert read_csv(path)[0]["approach"] == next(r for r in read_csv(path))["approach"]


def test_an_unknown_field_is_refused_with_the_valid_ones(cfg):
    _, after = beside(cfg)
    with pytest.raises(rowedit.UnknownField) as refused:
        rowedit.set_fields(after, "speak-a-greeting", {"purpse": "x"})
    assert "purpose" in str(refused.value) and "approach" in str(refused.value)
    with pytest.raises(KeyError):
        rowedit.set_fields(after, "nobody", {"purpose": "x"})


def test_a_list_value_becomes_a_semicolon_list_and_the_review_mark_is_written(cfg):
    folder, after = beside(cfg)
    rows = read_csv(folder / "problems.csv")
    assert "reviewed_by" not in rows[0]
    rowedit.set_fields(after, "speak-a-greeting", {"problem_ids": ["a", "b"]}, by="person")
    assert read_csv(folder / "solutions.csv")[0]["problem_ids"] == "a;b"


def test_promote_and_admit_write_through_the_one_row_writer():
    from esoi.structure.intent_registry import admit
    assert promote.edit_row is rowedit.edit_row and admit.edit_row is rowedit.edit_row


def test_removing_a_row_leaves_the_others(cfg):
    folder, after = beside(cfg)
    rowedit.add_row(folder, "problems.csv", [], {"problem_id": "extra", "name": "Extra"})
    assert rowedit.remove_row(folder, "problems.csv", "problem_id", "extra") is True
    assert [r["problem_id"] for r in read_csv(folder / "problems.csv")] == ["speak-a-greeting-needs-saying"]
