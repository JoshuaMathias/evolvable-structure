"""Two-way sync of one intent's specifications with a remote copy, through an adapter: per-field merge, id map, link translation, recovery, deletions."""
import json

import pytest

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import intents, rowedit
from esoi.structure.intent_registry.tables import read_csv
from esoi.understanding.remote_copy_sync import remote_adapter, remote_sync
from esoi.understanding.remote_copy_sync.remote_adapter import MemoryAdapter

HELD = {"intent": ["name", "vision_statement"],
        "problem": ["name", "description", "significance", "solution_ids", "ideal_ids"],
        "ideal": ["name", "principle", "problem_ids"],
        "solution": ["name", "purpose", "approach", "problem_ids"],
        "implementation": ["name", "description", "solution_id"],
        "metric": ["name", "purpose", "solution_ids"]}


@pytest.fixture
def remote():
    return MemoryAdapter(held=HELD, derived={"problem": ["significance"]})


def sync(cfg, adapter, mode="sync", **options):
    return remote_sync.run(cfg, adapter, "", mode, **options)


def problem(cfg):
    return next(r for r in read_csv(cfg.structure / "problems.csv") if r["problem_id"] == "greeting-by-hand")


def remote_of(adapter, local_id, cfg):
    state = remote_sync.load_state(cfg)["intents"][remote_sync.top_intent(cfg)]
    return adapter.records[state["map"][local_id]]


def test_status_writes_nothing_and_a_first_sync_pushes_every_spec(cfg, remote):
    before = (cfg.structure / "problems.csv").read_text()
    result = sync(cfg, remote, "status")
    assert any("new here" in line for line in result.lines) and not remote.records
    assert not remote_sync.state_path(cfg).exists() and (cfg.structure / "problems.csv").read_text() == before
    result = sync(cfg, remote)
    assert remote.records and result.counts["remote creates"] == len(remote.records)
    sent = remote_of(remote, "greeting-by-hand", cfg)
    assert sent["local_id"] == "greeting-by-hand" and sent["fields"]["name"] == problem(cfg)["name"]
    assert "significance" not in sent["fields"]   # a derived column is never sent


def test_links_are_translated_both_ways_and_columns_the_remote_lacks_stay_local(cfg, remote):
    sync(cfg, remote)
    sent = remote_of(remote, "greeting-by-hand", cfg)
    solutions = {r["solution_id"] for r in read_csv(cfg.structure / "solutions.csv")}
    assert sent["fields"]["solution_ids"] and all(s.startswith("r-") for s in sent["fields"]["solution_ids"])
    assert not solutions & set(sent["fields"]["solution_ids"])
    assert "who_has_it" not in sent["fields"]
    keep = problem(cfg)["who_has_it"]
    remote.edit(sent["remote_id"], {"description": "Changed there."})
    sync(cfg, remote)
    assert problem(cfg)["description"] == "Changed there." and problem(cfg)["who_has_it"] == keep
    assert set(problem(cfg)["solution_ids"].split(";")) <= solutions   # remote ids went back to local ids


def test_a_field_edited_remotely_and_another_locally_both_survive(cfg, remote):
    sync(cfg, remote)
    rid = remote_of(remote, "greeting-by-hand", cfg)["remote_id"]
    remote.edit(rid, {"description": "Remote description."}, author="a reviewer")
    rowedit.set_fields(cfg, "greeting-by-hand", {"name": "Local name"})
    result = sync(cfg, remote)
    assert problem(cfg)["description"] == "Remote description." and remote.records[rid]["fields"]["name"] == "Local name"
    assert any("by a reviewer" in line for line in result.lines) and not result.conflicts
    assert sync(cfg, remote).lines == ["Nothing differs"]


def test_a_conflict_keeps_the_remote_text_by_default_and_reports_ours(cfg, remote):
    sync(cfg, remote)
    rid = remote_of(remote, "greeting-by-hand", cfg)["remote_id"]
    remote.edit(rid, {"description": "Theirs."})
    rowedit.set_fields(cfg, "greeting-by-hand", {"description": "Ours."})
    result = sync(cfg, remote)
    assert problem(cfg)["description"] == "Theirs." and result.conflicts[0][:2] == ("greeting-by-hand", "description")
    assert "Ours." in (cfg.root / remote_sync.CONFLICTS_FILE).read_text()
    rowedit.set_fields(cfg, "greeting-by-hand", {"description": "Ours again."}, by="person")
    remote.edit(rid, {"description": "Theirs again."})
    sync(cfg, remote, prefer="local")
    assert problem(cfg)["description"] == "Ours again." and remote.records[rid]["fields"]["description"] == "Ours again."


def test_a_derived_column_is_pulled_and_never_pushed(cfg, remote):
    sync(cfg, remote)
    rid = remote_of(remote, "greeting-by-hand", cfg)["remote_id"]
    rowedit.set_fields(cfg, "greeting-by-hand", {"significance": "Local significance."})
    sync(cfg, remote)
    assert remote.records[rid]["fields"].get("significance") != "Local significance."
    remote.edit(rid, {"significance": "Computed there."})
    sync(cfg, remote)
    assert problem(cfg)["significance"] == "Computed there."


def test_pull_writes_only_here_and_push_only_there(cfg, remote):
    sync(cfg, remote)
    rid = remote_of(remote, "greeting-by-hand", cfg)["remote_id"]
    remote.edit(rid, {"description": "Remote."})
    rowedit.set_fields(cfg, "greeting-by-hand", {"name": "Local name"})
    sync(cfg, remote, "pull")
    assert problem(cfg)["description"] == "Remote." and remote.records[rid]["fields"]["name"] != "Local name"
    sync(cfg, remote, "push")
    assert remote.records[rid]["fields"]["name"] == "Local name"


def test_a_record_created_remotely_gets_an_id_in_the_naming_form_and_the_right_file(cfg, remote):
    sync(cfg, remote)
    solution = remote_of(remote, "project-structure", cfg)["remote_id"]
    new = remote.add("problem", {"name": "Hellos are cold", "description": "People feel unwelcome.", "solution_ids": [solution]}, author="a reviewer")
    result = sync(cfg, remote)
    rows = {r["problem_id"]: r for r in read_csv(cfg.structure / "problems.csv")}
    assert "prob-hellos-are-cold" in rows and rows["prob-hellos-are-cold"]["solution_ids"] == "project-structure"
    assert remote_sync.load_state(cfg)["intents"][remote_sync.top_intent(cfg)]["map"]["prob-hellos-are-cold"] == new
    assert result.counts["local creates"] == 1


def test_a_first_sync_without_state_matches_by_local_id_then_by_name_and_reports_before_writing(cfg, remote):
    sync(cfg, remote)
    remote_sync.state_path(cfg).unlink()
    ids = dict(remote.records)
    # forget the local ids the remote kept for one problem so only its name can match it
    victim = next(r for r in ids.values() if r["local_id"] == "greeting-by-hand")
    victim["local_id"] = ""
    status = sync(cfg, remote, "status")
    assert any("by the local id it was created from" in line for line in status.lines)
    assert any("greeting-by-hand with remote" in line and "its type and name" in line for line in status.lines)
    stopped = sync(cfg, remote)
    assert stopped.stopped and not remote_sync.state_path(cfg).exists()
    done = sync(cfg, remote, accept_matches=True)
    assert not done.stopped and remote_sync.state_path(cfg).exists() and len(remote.records) == len(ids)
    assert sync(cfg, remote).lines == ["Nothing differs"]


def test_a_deletion_waits_for_the_flag_and_spares_a_record_changed_on_the_other_side(cfg, remote):
    sync(cfg, remote)
    rid = remote_of(remote, "greeting-by-hand", cfg)["remote_id"]
    remote.remove(rid)
    held = sync(cfg, remote)
    assert any("would be deleted here" in line for line in held.lines) and problem(cfg)
    sync(cfg, remote, delete=True)
    assert "greeting-by-hand" not in {r["problem_id"] for r in read_csv(cfg.structure / "problems.csv")}
    # a local deletion of a specification unchanged remotely
    other = next(r for r in remote.records.values() if r["type"] == "metric")
    local = other["local_id"]
    rowedit.remove_row(cfg.structure, "metrics.csv", "metric_id", local)
    held = sync(cfg, remote)
    assert any("would be deleted there" in line for line in held.lines) and other["remote_id"] in remote.records
    sync(cfg, remote, delete=True)
    assert other["remote_id"] not in remote.records


def test_the_intent_record_is_synced_field_by_field(cfg, remote):
    sync(cfg, remote)
    remote.intent["vision_statement"] = "A new vision."
    result = sync(cfg, remote)
    top = read_csv(cfg.structure / "intent.csv")[0]
    assert top["vision_statement"] == "A new vision." and result.counts["local updates"] == 1
    rowedit.set_fields(cfg, top["intent_id"], {"name": "A local name"})
    sync(cfg, remote)
    assert remote.intent["name"] == "A local name"


def test_the_folder_adapter_keeps_the_remote_copy_in_one_file_and_loads_from_the_configuration(cfg, tmp_path):
    options = {"path": str(tmp_path / "remote_copy"), "columns": HELD}
    adapter = remote_adapter.load_adapter("esoi.understanding.remote_copy_sync.remote_adapter:folder_adapter", options, cfg.root)
    sync(cfg, adapter)
    data = json.loads((tmp_path / "remote_copy" / "remote.json").read_text())
    assert data["records"] and all(r["remote_id"].startswith("r-") for r in data["records"])
    again = remote_adapter.folder_adapter(options, cfg.root)
    assert sync(cfg, again).lines == ["Nothing differs"]
    with pytest.raises(ValueError):
        remote_adapter.load_adapter("no_colon", {}, cfg.root)


def test_an_edge_field_travels_as_a_dict_from_remote_id_to_text_and_comes_back_as_json_of_local_ids(cfg):
    held = dict(HELD, solution=HELD["solution"] + ["metric_ids", "metric_ids_limitations"])
    remote = MemoryAdapter(held=held)
    sync(cfg, remote)
    top = rowedit.locate(cfg, "project-structure")
    metric = top.row["metric_ids"].split(";")[0]
    sent = remote_of(remote, "project-structure", cfg)
    assert sent["fields"]["metric_ids"] and all(m.startswith("r-") for m in sent["fields"]["metric_ids"])
    remote_metric = sent["fields"]["metric_ids"][0]
    remote.edit(sent["remote_id"], {"metric_ids_limitations": {remote_metric: "Cannot see tone."}})
    sync(cfg, remote)
    assert rowedit.locate(cfg, "project-structure").row["metric_ids_limitations"] == '{"%s": "Cannot see tone."}' % metric
    rowedit.set_fields(cfg, "project-structure", {"metric_ids_limitations": '{"%s": "Ours."}' % metric}, by="person")
    sync(cfg, remote)
    assert remote.records[sent["remote_id"]]["fields"]["metric_ids_limitations"] == {remote_metric: "Ours."}
    assert sync(cfg, remote).lines == ["Nothing differs"]


def test_a_cascading_conditional_s_text_fields_travel_as_a_dict_by_stage_name(cfg):
    """A metric's ``cascading_conditionals`` is not an ``_ids`` column, so its own text fields (instruction, rating,
    pass, when) are edge fields keyed by stage name, not a specification id: the remote sees and sends back a plain dict,
    with no id translation (a stage name is not in the local/remote id map)."""
    held = dict(HELD, metric=HELD["metric"] + ["cascading_conditionals", "cascading_conditionals_instruction"])
    remote = MemoryAdapter(held=held)
    rowedit.set_fields(cfg, "purpose-met", {"cascading_conditionals": "offline [sample=full | real=no | gate=all-pass]"})
    sync(cfg, remote)
    sent = remote_of(remote, "purpose-met", cfg)
    assert sent["fields"]["cascading_conditionals"] == "offline [sample=full | real=no | gate=all-pass]"
    remote.edit(sent["remote_id"], {"cascading_conditionals_instruction": {"offline": "Run the free check."}})
    sync(cfg, remote)
    assert rowedit.locate(cfg, "purpose-met").row["cascading_conditionals_instruction"] == '{"offline": "Run the free check."}'
    assert sync(cfg, remote).lines == ["Nothing differs"]


def test_the_per_field_author_reaches_the_adapter_and_comes_back_into_human_written_fields(cfg, remote):
    rowedit.set_fields(cfg, "greeting-by-hand", {"description": "A person here."}, by="person")
    sync(cfg, remote)
    sent = remote_of(remote, "greeting-by-hand", cfg)
    assert sent["authors"]["description"] == "person" and sent["authors"]["name"] == "ai"
    remote.edit(sent["remote_id"], {"name": "Named there"}, author="a reviewer")
    remote.edit(sent["remote_id"], {"description": "AI there."}, author="ai")
    sync(cfg, remote)
    row = problem(cfg)
    assert row["name"] == "Named there" and row["description"] == "AI there."
    assert row["human_written_fields"].split(";") == ["name"]
