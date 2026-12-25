"""Tags with their risk ids, and the mechanical migration of the scoped_purpose specifications."""
import pytest

from esoi.structure.intent_registry import fields, tables


def test_tags_round_trip_and_read_the_older_form():
    tags = [{"tag": "dedup", "risk_ids": ["R1", "prob-x"]}, {"tag": "python", "risk_ids": []}]
    assert fields.parse_tags(fields.format_tags(tags)) == tags
    assert fields.parse_tags("") == [] and fields.format_tags([]) == ""
    assert fields.parse_tags("a; b") == [{"tag": "a", "risk_ids": []}, {"tag": "b", "risk_ids": []}]
    with pytest.raises(ValueError):
        fields.parse_tags('{"tag": "x"}')


def test_solution_text_splits_by_whole_sentences():
    old = "Use for choosing which implementation serves a solution. Avoids deciding which one is best (the leaderboard does)."
    assert fields.split_solution_text(old) == ("Use for choosing which implementation serves a solution.",
                                               "Avoids deciding which one is best (the leaderboard does).")
    assert fields.split_solution_text("Greet one person. It does not translate.") == ("Greet one person.", "It does not translate.")


def test_metric_text_moves_only_a_blind_spot_sentence():
    assert fields.split_metric_text("Measures the form. It cannot see tone.") == ("Measures the form.", "It cannot see tone.")
    assert fields.split_metric_text("Measures the form.") == ("Measures the form.", "")


def test_old_rows_load_in_the_new_fields():
    sol = fields.upgrade_row("solution", {"solution_id": "s", "scoped_purpose": "Do it. Avoids more.", "risk_addressed": "R1", "tags": "x"})
    assert sol["purpose"] == "Do it." and sol["out_of_scope"] == "Avoids more." and "scoped_purpose" not in sol
    assert fields.parse_tags(sol["tags"]) == [{"tag": "x", "risk_ids": ["R1"]}]
    met = fields.upgrade_row("metric", {"metric_id": "m", "scoped_purpose": "Counts."})
    assert met["purpose"] == "Counts." and met["limitations"] == ""
    current = {"solution_id": "s", "purpose": "Do it."}
    assert fields.upgrade_row("solution", current) is current


def test_migrate_folder_rewrites_in_place(tmp_path):
    tables.write_csv(tmp_path / "solutions.csv", ["solution_id", "name", "scoped_purpose", "milestones", "risk_addressed"],
                     [{"solution_id": "s", "name": "S", "scoped_purpose": "Do it. It avoids more.", "milestones": "1. x"}])
    tables.write_csv(tmp_path / "metrics.csv", ["metric_id", "name", "scoped_purpose", "record"],
                     [{"metric_id": "m", "name": "M", "scoped_purpose": "Counts.", "record": "n"}])
    assert len(fields.migrate_folder(tmp_path, apply=False)) == 2
    assert "scoped_purpose" in tables.read_header(tmp_path / "solutions.csv")
    assert len(fields.migrate_folder(tmp_path)) == 2
    assert tables.read_header(tmp_path / "solutions.csv") == ["solution_id", "name", "description", "purpose", "approach",
                                                              "out_of_scope", "milestones", "tags"]
    assert tables.read_header(tmp_path / "metrics.csv") == ["metric_id", "name", "purpose", "record", "limitations"]
    assert tables.read_csv(tmp_path / "solutions.csv")[0]["out_of_scope"] == "It avoids more."
    assert fields.migrate_folder(tmp_path) == []


def test_milestones_carry_whether_they_are_met():
    cell = "1. Share of greetings in the standard form: 100%. [met: 2026-10-26] 2. Pass rate 12.5% on new cases."
    got = fields.parse_milestones(cell)
    assert got == [{"text": "Share of greetings in the standard form: 100%.", "met": True, "met_on": "2026-10-26"},
                   {"text": "Pass rate 12.5% on new cases.", "met": False, "met_on": ""}]
    assert fields.format_milestones(got) == cell
    assert fields.parse_milestones("") == [] and fields.parse_milestones("Just one")[0]["met"] is False
    assert fields.parse_milestones("1. a [met]")[0] == {"text": "a", "met": True, "met_on": ""}


def test_in_order_reads_a_numbered_list_only_when_it_runs_from_one_in_sequence():
    assert [m["text"] for m in fields.parse_milestones("1. a 2. b 3. c", in_order=True)] == ["a", "b", "c"]
    assert [m["text"] for m in fields.parse_milestones("1. a 3. b", in_order=True)] == ["a 3. b"]
    assert [m["text"] for m in fields.parse_milestones("1. a 3. b")] == ["a", "b"]   # the default reads any number as a mark
    assert [m["text"] for m in fields.parse_milestones("Intro. 1. a 2. b", in_order=True)] == ["Intro. 1. a 2. b"]
    assert [m["text"] for m in fields.parse_milestones("2. a 3. b", in_order=True)] == ["2. a 3. b"]


def test_rename_map_renames_keeps_cells_and_adds_empty_columns_in_template_order(tmp_path):
    template = {"problem": [{"entity": "problem", "field_key": k, "group": "specify", "required": "yes"}
                            for k in ("name", "description", "who_has_it", "significance", "context", "impediment", "constraints", "workarounds")]}
    tables.write_csv(tmp_path / "problems.csv", ["problem_id", "problem", "who_has_it", "why_it_matters", "why_hard", "existing_attempts", "solution_ids"],
                     [{"problem_id": "p", "problem": "P text", "who_has_it": "W", "why_it_matters": "M", "why_hard": "H",
                       "existing_attempts": "E", "solution_ids": "s"}])
    renames = fields.load_renames()
    assert len(fields.rename_folder(tmp_path, renames, template, apply=False)) == 1
    assert "problem" in tables.read_header(tmp_path / "problems.csv")
    assert len(fields.rename_folder(tmp_path, renames, template)) == 1
    assert tables.read_header(tmp_path / "problems.csv") == ["problem_id", "name", "description", "who_has_it", "significance", "context", "impediment",
                                                             "constraints", "workarounds", "solution_ids"]
    row = tables.read_csv(tmp_path / "problems.csv")[0]
    assert (row["description"], row["significance"], row["impediment"], row["workarounds"]) == ("P text", "M", "H", "E")
    assert row["name"] == row["constraints"] == ""
    assert fields.rename_folder(tmp_path, renames, template) == []


def test_rename_onto_an_existing_new_column_merges_the_old_one_into_it_and_keeps_text_already_there(tmp_path):
    tables.write_csv(tmp_path / "problems.csv", ["problem_id", "name", "problem", "description"],
                     [{"problem_id": "p", "name": "N", "problem": "old", "description": "new"}, {"problem_id": "q", "name": "N", "problem": "moves", "description": ""}])
    fields.rename_folder(tmp_path, {"problems.csv": [("problem", "description"), ("", "name")]}, {})
    assert tables.read_header(tmp_path / "problems.csv") == ["problem_id", "name", "description"]
    assert [r["description"] for r in tables.read_csv(tmp_path / "problems.csv")] == ["new", "moves"]


def test_migrating_a_metrics_file_with_the_old_disadvantages_column_leaves_no_emptied_column_behind(tmp_path):
    path = tmp_path / "metrics.csv"
    tables.write_csv(path, ["metric_id", "name", "purpose", "record", "disadvantages", "solution_ids"],
                     [{"metric_id": "m", "name": "M", "purpose": "p", "record": "r", "disadvantages": "Cannot see tone.", "solution_ids": "s"}])
    done = fields.migrate_folder(tmp_path)
    header = tables.read_header(path)
    assert done and "disadvantages" not in header and header.index("limitations") == 4
    assert tables.read_csv(path)[0]["limitations"] == "Cannot see tone."
    assert fields.migrate_folder(tmp_path) == []   # now current: a second run changes nothing
    tables.write_csv(path, ["metric_id", "name", "purpose", "record", "limitations", "disadvantages"],
                     [{"metric_id": "m", "limitations": "Kept.", "disadvantages": "Old."}])
    fields.migrate_folder(tmp_path)
    assert "disadvantages" not in tables.read_header(path) and tables.read_csv(path)[0]["limitations"] == "Kept."


def test_migrate_adds_the_two_reasons_to_applied_solutions(tmp_path):
    path = tmp_path / "applied_solutions.csv"
    path.write_text("applied_id,intent_id,kind,origin,application_answer,certainty,by,human_written_fields\nwalk,day,solution,@esoi/x,\"Walk, at noon\",Decided,person,\n")
    assert len(fields.migrate_folder(tmp_path, apply=False)) == 1 and "reason" not in path.read_text()
    fields.migrate_folder(tmp_path)
    assert path.read_text().splitlines() == ["applied_id,intent_id,kind,origin,reason,application_answer,certainty,answer_reason,by,human_written_fields",
                                             "walk,day,solution,@esoi/x,,\"Walk, at noon\",Decided,,person,"]
    assert fields.migrate_folder(tmp_path) == []
