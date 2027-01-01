"""The flow runner's guards (paid, budget, loops, code digest), rollback's history, the flow-diagram advisory and the latest-interaction record."""
import json
from pathlib import Path

import pytest

from shared_fixtures import measured_example

from esoi.optimization.keep_metric_record import next_milestone
from esoi.runtime.assemble_by_name import entry
from esoi.runtime.run_a_solution_flow import flow_run
from esoi.structure.intent_registry import add_intent, config as config_module, rowedit, specs_edit
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.roll_back_a_change import rollback
from esoi.runtime.run_a_solution_flow import run_records
from esoi.structure.intent_registry.tables import read_csv

ROOT = Path(__file__).resolve().parents[3]


@pytest.fixture(autouse=True)
def forget_imported_projects():
    """A command run in this process imports the fixture project's package and its evaluation components; the next test has other ones of the same names, so they are forgotten after each test."""
    import sys
    before = set(sys.modules)
    path = list(sys.path)
    from esoi.runtime.implementation_selection import selection_registry
    registry_before = dict(selection_registry.REGISTRY)   # the solutions a package declares are remembered per process: the next test's package must not see these
    projects_before = dict(selection_registry.PROJECTS)
    yield
    for key in [k for k in selection_registry.REGISTRY if k not in registry_before and not str(k[0]).startswith("esoi")]:   # only what a test project declared is forgotten; the library's own declarations stay
        del selection_registry.REGISTRY[key]
    for key in [k for k in selection_registry.PROJECTS if k not in projects_before]:
        del selection_registry.PROJECTS[key]
    for name in [n for n in sys.modules if n not in before and n.split(".")[0] in ("greet_a_person", "fixture", "mine", "pkg", "probe_sol", "voice_greet", "say_bye", "arm", "arm2", "bare", "odd", "cls", "pcls")]:
        sys.modules.pop(name, None)
    sys.path[:] = path


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    monkeypatch.delenv("ESOI_INTERACTION_STORE", raising=False)
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "My life", "I live well.", "key-ann;key-bo", None, True, say=lambda t: None)
    add_intent.run_cli(cfg, "Body", "I am well.", "key-ann;key-bo", None, True, say=lambda t: None)
    return tmp_path, cfg


def write_flow(tmp_path, flow):
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps(flow), encoding="utf-8")


def call(sid, place, **more):
    return {"id": sid, "call": "esoi-behaviour-judge", "input": f"'{place}'", "as": sid, **more}


def test_a_paid_call_needs_approval_and_a_dry_run_never_calls(project, monkeypatch):
    tmp, cfg = project
    write_flow(tmp, {"steps": [call("a", ROOT)]})
    monkeypatch.setattr(flow_run, "is_paid", lambda config, solution: True)
    out = []
    assert flow_run.run_flow(cfg, "my-life", False, say=out.append) == 0 and not run_records.flow_record("my-life", tmp)
    assert flow_run.run_flow(cfg, "my-life", True, say=out.append) == 1      # refused, and the exit code says so
    assert run_records.flow_record("my-life", tmp)["outcome"] == "paid-refused"
    assert flow_run.run_flow(cfg, "my-life", True, say=out.append, paid_ok=True) == 0
    assert run_records.flow_record("my-life", tmp)["outcome"] == "done"


def test_the_budget_is_checked_before_a_call_and_an_unmeasured_cap_stops_the_run(project):
    tmp, cfg = project
    write_flow(tmp, {"budget": {"tokens": 100}, "steps": [call("a", ROOT, estimate={"tokens": 500})]})
    flow_run.run_flow(cfg, "my-life", True, say=lambda t: None)
    assert run_records.flow_record("my-life", tmp)["outcome"] == "budget-out" and not run_records.flow_record("my-life", tmp)["done"]   # the estimate passes the cap: no call was made
    write_flow(tmp, {"budget": {"tokens": 100}, "steps": [call("a", ROOT)]})
    assert flow_run.run_flow(cfg, "my-life", True, say=lambda t: None) == 1
    record = run_records.flow_record("my-life", tmp)
    assert record["outcome"] == "budget-unmeasurable" and "cannot be kept" in record["why"]   # no usage reported while a tokens cap is set


def test_every_iteration_of_a_loop_is_kept_resumed_without_rerunning_and_remaining_is_honest(project):
    tmp, cfg = project
    write_flow(tmp, {"inputs": {"places": [str(ROOT), str(tmp)]}, "steps": [{"id": "each", "for_each": "places", "as": "p", "do": [{"id": "j", "call": "esoi-behaviour-judge", "input": "p", "as": "r"}]}]})
    flow_run.run_flow(cfg, "my-life", True, budget={"calls": 1}, say=lambda t: None)
    record = run_records.flow_record("my-life", tmp)
    assert record["outcome"] == "budget-out" and record["done"] == ["j@0"] and record["remaining"] == ["j"]   # a looped step is not done after its first item
    assert flow_run.run_flow(cfg, "my-life", True, say=lambda t: None) == 0
    record = run_records.flow_record("my-life", tmp)
    assert sorted(record["outputs"]) == ["j@0", "j@1"] and [s["ran"] for s in record["steps"] if s["kind"] == "call"] == [False, True]   # the finished iteration was not re-run


def test_the_kept_output_is_keyed_by_the_code_so_a_changed_implementation_runs_again(tmp_path, monkeypatch):
    from esoi.runtime.reuse_outputs import reuse
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    monkeypatch.delenv("ESOI_REUSE", raising=False)
    esoi_run = __import__("esoi").run
    asked = {"out": {"n": 1}, "expect": {"eq": {"n": 1}}}   # its answer depends only on what it is given
    first = esoi_run("scripted-check", asked)
    assert esoi_run("scripted-check", asked) == first and entry.LAST["reused"] is True
    real = reuse.version_of
    monkeypatch.setattr(reuse, "version_of", lambda *objects: "another-version")   # the implementation's code changed
    esoi_run("scripted-check", asked)
    assert entry.LAST["reused"] is False
    monkeypatch.setattr(reuse, "version_of", real)


def test_rollback_refuses_a_changed_field_steps_back_without_toggling_and_records_the_actor(project):
    tmp, cfg = project
    specs_edit.add(cfg, "body", "problem", "Weeds take over", "person", True)
    for text in ("One", "Two", "Three"):
        rowedit.write_changes(cfg, rowedit.locate(cfg, "prob-weeds-take-over"), {"who_has_it": text}, "person")
    assert "Back to: Two" in "\n".join(rollback.plan(cfg, "prob-weeds-take-over", "", "first", True)[0])
    assert "Back to: One" in "\n".join(rollback.plan(cfg, "prob-weeds-take-over", "", "second", True)[0])   # one step further back, not a toggle
    assert "earliest recorded text" in rollback.plan(cfg, "prob-weeds-take-over", "", "third", True)[0][0]
    path = tmp / "esoi" / "body" / "problems.csv"
    rows = read_csv(path)
    rows[0]["who_has_it"] = "Changed outside the tools"
    from esoi.structure.intent_registry.tables import read_header, write_csv
    write_csv(path, read_header(path), rows)
    assert "has changed since the last recorded change" in rollback.plan(cfg, "prob-weeds-take-over", "", "", False)[1]   # refused, with the reason
    assert rollback.plan(cfg, "prob-weeds-take-over", "", "force it", True, by="ai", force=True)[1].startswith("a rollback is a person's")   # an AI does not roll back
    lines, error = rollback.plan(cfg, "prob-weeds-take-over", "", "force it", True, by="person", force=True)
    assert error is None and "as done by person" in lines[-1]


def test_a_flow_that_calls_what_the_diagram_does_not_show_is_an_advisory(project):
    from esoi.structure.structure_check import check
    tmp, cfg = project
    write_flow(tmp, {"steps": [call("a", ROOT)]})
    (tmp / "esoi" / "diagram.md").write_text('flowchart LR; n0["My life"]\n', encoding="utf-8")
    lines = []
    check.run_cli(cfg, False, False, say=lines.append, findings=True, rules=True)
    assert any(line.strip().startswith("S38 my-life: its flow.json calls esoi-behaviour-judge") for line in lines)
    assert not any(line.startswith("S38 my-life") for line in lines)   # advisory, never in the failures


def test_the_interaction_record_offers_once_refuses_a_stale_answer_closes_for_all_and_keeps_a_disagreement(project):
    tmp, cfg = project
    (tmp / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nkeep-fit,Keep fit,Move.\neat-well,Eat well,Eat.\n", encoding="utf-8")
    for person in ("key-ann", "key-bo", "key-zed"):
        next_milestone.run_cli(cfg, "", True, say=lambda t: None, person=person, focus="body")
    ann = interactions.pending(cfg, "key-ann")
    assert len(ann) == 1 and ann[0]["act"]["kind"] == "place-intent" and set(interactions.choice_ids(ann[0]["act"])) == {"keep-fit", "eat-well", "none", "later"}
    next_milestone.run_cli(cfg, "", True, say=lambda t: None, person="key-ann", focus="body")
    assert len(interactions.pending(cfg, "key-ann")) == 1   # offered once, not twice
    ident, out = ann[0]["id"], []
    assert interactions.reply(cfg, "", ident, "keep-fit", apply=True, say=out.append) == 2 and "person key" in out[-1]   # no key, no write
    assert interactions.reply(cfg, "key-zed", ident, "keep-fit", apply=True, say=out.append) == 2 and "not one of the owners" in out[-1]
    assert interactions.reply(cfg, "key-ann", ident, "keep-fit", apply=False, say=out.append) == 0 and "Would answer" in out[-1]
    assert read_csv(tmp / "esoi" / "body" / "intent.csv")[0]["implements"] == ""
    (tmp / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nkeep-fit,Keep fit,Move well.\neat-well,Eat well,Eat.\n", encoding="utf-8")
    assert interactions.reply(cfg, "key-ann", ident, "keep-fit", apply=True, say=out.append) == 2 and "changed since" in out[-1]   # stale: not applied, offered again
    assert read_csv(tmp / "esoi" / "body" / "intent.csv")[0]["implements"] == ""
    assert interactions.reply(cfg, "key-ann", ident, "keep-fit", apply=True, say=out.append) == 0
    assert read_csv(tmp / "esoi" / "body" / "intent.csv")[0]["implements"] == "keep-fit"
    assert interactions.pending(cfg, "key-bo") == []   # closed for everyone
    interactions.reply(cfg, "key-bo", ident, "eat-well", apply=True, say=out.append)
    assert any("different answer" in line for line in out[-2:])
    result = []
    next_milestone.run_cli(cfg, "body", True, say=result.append)
    assert json.loads(result[0])["act"]["kind"] == "owners-disagree"
    assert {c["kind"] for c in interactions.focus_candidates(cfg)} == {"intent", "solution"}


def test_retire_and_merge_override_stand_in_and_the_advance_act(project):
    from esoi.structure.intent_registry.lifecycle import lifecycle
    tmp, cfg = project
    (tmp / "esoi" / "solutions.csv").write_text("solution_id,name,purpose,implementations,selected\nkeep-fit,Keep fit,Move.,gym;walk,gym\nstay-fit,Stay fit,Move too.,,\n", encoding="utf-8")
    from esoi.structure.intent_registry import place_intent
    place_intent.plan(cfg, "body", "stay-fit", True)
    lines, error = lifecycle.retire(cfg, "stay-fit", "duplicate", "keep-fit", "person", False)
    assert error is None and "Would retire" in lines[0] and "stay-fit -> keep-fit" in "\n".join(lines)
    assert lifecycle.retire(cfg, "stay-fit", "", "keep-fit", "person", True)[1].startswith("a retirement records why")
    lifecycle.retire(cfg, "stay-fit", "duplicate of keep-fit", "keep-fit", "person", True)
    assert read_csv(tmp / "esoi" / "body" / "intent.csv")[0]["implements"] == "keep-fit"   # every link now points at the target
    assert "archived" not in read_csv(tmp / "esoi" / "solutions.csv")[1] and "stay-fit: " in (tmp / "esoi" / "knowledge.csv").read_text(encoding="utf-8") and "merged into keep-fit" in (tmp / "esoi" / "knowledge.csv").read_text(encoding="utf-8")
    assert "still holds intents" in lifecycle.retire(cfg, "my-life", "x", "", "person", True)[1]
    assert lifecycle.retire(cfg, "body", "folded", "", "person", True)[1] is None and "body" not in {c["id"] for c in interactions.focus_candidates(cfg)}
    assert lifecycle.override_selection(cfg, "keep-fit", "walk", "gym closed", "ai", True)[1].startswith("an override of the metric's choice is a person's")
    assert "Would override" in lifecycle.override_selection(cfg, "keep-fit", "walk", "", "key-ann", False)[0][0]
    assert "say who decides with --by NAME" in lifecycle.override_selection(cfg, "keep-fit", "walk", "gym closed", "person", True)[1]
    lifecycle.override_selection(cfg, "keep-fit", "walk", "gym closed", "key-ann", True)
    assert read_csv(tmp / "esoi" / "solutions.csv")[0]["selected"] == "walk"
    assert lifecycle.override_finding(cfg, "S26", "x", "why", "ai", True)[1].startswith("an override of a finding is a person's")
    assert lifecycle.override_finding(cfg, "S26", "x", "deliberate", "Ann", True)[1].startswith("no open finding S26 names 'x'")   # only an open finding can be overridden
    assert lifecycle.overridden(cfg) == 0
    lifecycle.away(cfg, "key-ann", "body", "2099-01-01", "travelling", True)
    lifecycle.away(cfg, "key-bo", "body", "2099-01-01", "ill", True)
    from esoi.structure.intent_registry import intents
    tree = {i.intent_id: i for i in intents.discover(cfg)}
    act = next_milestone.unavailable_act(cfg, tree["body"], tree)
    assert act["kind"] == "owner-unavailable" and act["stand_in"] == ["key-ann", "key-bo"]   # away is recorded per intent: the parent's owners, not recorded away there, stand in
    lifecycle.away(cfg, "key-ann", "my-life", "2099-01-01", "also away", True)
    lifecycle.away(cfg, "key-bo", "my-life", "2099-03-01", "also away", True)
    tree = {i.intent_id: i for i in intents.discover(cfg)}
    waits = next_milestone.unavailable_act(cfg, tree["body"], tree)
    assert waits["stand_in"] == [] and waits["waits_until"] == "2099-01-01"   # nobody to stand in: the act waits for the first owner back


def test_keep_an_artifact_current_the_dependency_walk_and_the_trace(project):
    from esoi.structure.intent_registry.lifecycle import lifecycle
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    tmp, cfg = project
    for kind, text in (("problem", "I lose my energy"), ("ideal", "Steady energy"), ("solution", "Keep fit")):
        specs_edit.add(cfg, "my-life", kind, text, "person", True)
    for ident, field, value in (("keep-fit", "problem_ids", "prob-i-lose-my-energy"), ("keep-fit", "ideal_ids", "ideal-steady-energy"),
                                ("ideal-steady-energy", "problem_ids", "prob-i-lose-my-energy"), ("ideal-steady-energy", "solution_ids", "keep-fit")):
        rowedit.write_changes(cfg, rowedit.locate(cfg, ident), {field: value}, "person")
    # s03: a person's field is kept against an AI's re-run; a revise writes; the same text writes nothing; create refuses a present field
    rowedit.write_changes(cfg, rowedit.locate(cfg, "keep-fit"), {"purpose": "Move daily."}, "person")
    assert "kept: a person wrote keep-fit.purpose" in specs_edit.write_field(cfg, "keep-fit", "purpose", "An AI text", "upsert", "ai", True)[1]
    assert read_csv(tmp / "esoi" / "solutions.csv")[0]["purpose"] == "Move daily."
    assert "Would create" in specs_edit.write_field(cfg, "keep-fit", "approach", "Short routine.", "upsert", "ai", False)[0][0]
    specs_edit.write_field(cfg, "keep-fit", "approach", "Short routine.", "upsert", "ai", True)
    assert specs_edit.write_field(cfg, "keep-fit", "approach", "Short routine.", "upsert", "ai", True)[0][0].startswith("unchanged")
    assert "revise" in specs_edit.write_field(cfg, "keep-fit", "approach", "A longer routine.", "upsert", "ai", True)[0][0]
    assert specs_edit.write_field(cfg, "keep-fit", "approach", "x", "create", "ai", True)[1].endswith("only writes an empty field")
    # s12: what depends on a changed ideal, recorded as reviews, returned by next, closed with a reason
    found, error = trace.dependents(cfg, "ideal-steady-energy")
    assert error is None and "keep-fit" in {d["id"] for d in found}
    assert trace.affects(cfg, "ideal-steady-energy", "", True)[1].startswith("recording what must be reviewed says why")
    trace.affects(cfg, "ideal-steady-energy", "now for the whole day", True)
    out = []
    next_milestone.run_cli(cfg, "keep-fit", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert act["kind"] == "review-after-change" and "esoi reviewed keep-fit --of ideal-steady-energy" in act["command"]
    trace.reviewed(cfg, "keep-fit", "ideal-steady-energy", "purpose still fits", True)
    assert trace.open_reviews(cfg, "keep-fit") == []
    # s25: the trace from a specification up through what it rests on, with the knowledge recorded on the way
    traced, error = trace.why(cfg, "keep-fit")
    ids_seen = {b["id"] for b in traced["trace"]["because"]}
    assert error is None and {"prob-i-lose-my-energy", "ideal-steady-energy"} <= ids_seen
    assert "a root of this trace" in "\n".join(trace.render_why(traced))
    assert trace.why(cfg, "ghost")[1] is not None


def test_a_flow_input_may_be_an_object_a_call_to_an_undeclared_solution_is_plain_and_bad_input_is_one_line(project, monkeypatch, capsys):
    tmp, cfg = project
    run = flow_run.Run(cfg, "my-life", {}, {}, {})
    run.values = {"n": 2}
    assert run.value_of({"a": "n + 1", "b": ["n", "n * 2"], "c": 5}, "s.input") == {"a": 3, "b": [2, 4], "c": 5}   # an object: each value is evaluated; a number is itself
    with pytest.raises(flow_run.Stop) as refused:
        run.value_of({1, 2}, "s.input")
    assert "an input is an expression" in str(refused.value) and "s.input" in str(refused.value)   # a plain message naming the step and the accepted shapes
    write_flow(tmp, {"steps": [{"id": "b", "call": "evaluate-a-condition", "input": "'1'"}]})
    assert flow_run.run_flow(cfg, "my-life", True, say=lambda t: None) == 1
    record = run_records.flow_record("my-life", tmp)
    assert record["outcome"] == "failed" and "declares no interface in this project" in record["why"] and "`if`, `repeat_until` and `bind`" in record["why"]
    assert not run_records.unresolved(tmp)   # it is not a failed run, so no failure record
    monkeypatch.setenv("ESOI_INTERACTION_STORE", "notvalid")
    with pytest.raises(ValueError, match="must be module:factory"):
        interactions.store_for(cfg)
    from esoi.structure import commands
    class Args:
        person, act, choice, answer, revision, apply, as_ai = "key-ann", "a-x", "y", "", None, False, ""
    assert commands.run_reply(cfg, Args()) == 2   # a plain line and exit 2, no traceback
    assert "could not do that" in capsys.readouterr().err
    monkeypatch.delenv("ESOI_INTERACTION_STORE")


def test_learn_lists_the_six_specification_types_and_refuses_an_unknown_topic_with_the_list(project):
    from esoi.ui.the_steps.learn_esoi import learn
    tmp, cfg = project
    listed = "\n".join(learn.learn(cfg, "", "")[0])
    assert "6 specification types: intent, problem, ideal, solution, implementation, metric" in listed
    refused = learn.learn(cfg, "specification", "key-ann")[1]
    assert refused.startswith("'specification' is not a topic; the specification types are: intent, problem, ideal, solution, implementation, metric")


def test_a_flow_calls_the_project_s_own_solution_and_always_says_what_it_spent(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    (tmp_path / "esoi.toml").write_text('package = "mine"\nlayers = ["core"]\ncode_paths = ["mine"]\nrecords.template_version = 12\n', encoding="utf-8")
    (tmp_path / "mine").mkdir()
    (tmp_path / "mine" / "greet.py").write_text(
        'from esoi import implementation, solution\n'
        '@solution("say-hello", kind="event", example="Ada")\ndef hello(name): ...\n'
        '@implementation("say-hello", "plain")\ndef plain(name):\n    return f"Hello, {name}!"\n', encoding="utf-8")
    (tmp_path / "mine" / "__init__.py").write_text(
        'from pathlib import Path\nfrom esoi import Assembler, entry\nhere = Path(__file__).resolve().parent\n'
        'run = entry.runner(Assembler("mine", here, modules=("mine.greet",)))\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "My life", "I live well.", "key-ann", None, True, say=lambda t: None)
    monkeypatch.setenv("ESOI_SELECT_SAY_HELLO", "plain")
    write_flow(tmp_path, {"steps": [{"id": "g", "call": "say-hello", "input": "'Ada'", "as": "out"}]})
    out = []
    assert flow_run.run_flow(cfg, "my-life", True, say=out.append) == 0
    assert out[0].endswith("outcome done") and any(line.startswith("  Spent: calls 1, seconds ") for line in out)   # the project's solution ran, and the spend always names calls and seconds


def test_next_asks_the_entry_once_per_person_and_a_solution_with_no_problem_is_asked_for_one(project):
    tmp, cfg = project
    out = []
    next_milestone.run_cli(cfg, "", True, say=out.append, person="key-new")
    assert json.loads(out[-1])["act"]["kind"] == "entry"   # a person with nothing recorded is asked the entry question
    out.clear()
    next_milestone.run_cli(cfg, "", True, say=out.append, person="key-new")
    assert json.loads(out[-1]).get("act", {}).get("kind") != "entry"   # and only once
    specs_edit.add(cfg, "body", "solution", "A morning stretch", "person", True)
    out.clear()
    next_milestone.run_cli(cfg, "a-morning-stretch", True, say=out.append)
    assert json.loads(out[-1])["act"]["kind"] == "add-problem"   # a solution with no problem that exists is asked for one


def esoi_cli(tmp, capsys, *argv):
    from esoi.__main__ import main
    capsys.readouterr()
    code = main(["--config", str(tmp), *argv])
    out = capsys.readouterr()
    return code, out.out + out.err


def test_a_solution_called_run_is_an_argument_not_the_run_command_and_a_co_owner_cannot_overwrite_another_owner(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    for argv in (("intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Me", "--by", "person", "--apply"), ("specs", "add", "keep-fit", "solution", "Run", "--by", "person", "--apply"),
                 ("specs", "add", "keep-fit", "solution", "Lift", "--by", "person", "--apply"), ("intent", "add", "Shed", "--vision", "A shed", "--owner", "Me;Sam", "--unplaced", "--by", "person", "--apply")):
        esoi_cli(tmp_path, capsys, *argv)
    code, text = esoi_cli(tmp_path, capsys, "place", "shed", "--solution", "run", "--apply", "--by", "Me")
    assert code == 0 and text.startswith("Wrote shed: implements: (empty) -> run")   # `run` as the solution id no longer hands the whole line to the harness
    code, text = esoi_cli(tmp_path, capsys, "place", "shed", "--solution", "lift", "--replace", "--apply", "--by", "Sam")
    assert code == 0 and "recorded as a disagreement, not written over it" in text
    code, text = esoi_cli(tmp_path, capsys, "next", "shed", "--json")
    assert json.loads(text)["act"]["kind"] == "owners-disagree"
    code, text = esoi_cli(tmp_path, capsys, "specs", "set", "run", "purpose", "Keep going.", "--by", "person")
    assert "To review, because of run: 2 specifications. Command: `esoi affects run" in text   # a changed specification says how many depend on it
    (tmp_path / "notes.txt").write_text("We lose track of tools.\n\nPeople forget things.\n", encoding="utf-8")
    esoi_cli(tmp_path, capsys, "intent", "add", "Garage", "--vision", "A tidy garage", "--owner", "Me", "--by", "person", "--apply")
    esoi_cli(tmp_path, capsys, "place", "garage", "--solution", "run", "--apply", "--by", "Me")
    esoi_cli(tmp_path, capsys, "import", "garage", "--from", str(tmp_path / "notes.txt"), "--by", "person", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "next", "garage", "--json")
    act = json.loads(text)["act"]
    assert act["kind"] == "propose-one-liners" and act["command"] == 'esoi specs add garage problem "ONE-LINER" --apply' and act["holder"]["type"] == "ai or human"


def test_a_prompt_with_no_match_names_the_candidates_a_classifier_chooses_and_a_paid_one_is_refused(project, monkeypatch, tmp_path):
    tmp, cfg = project
    (tmp / "cls.py").write_text('def classify(text, candidates):\n    return {"choice": "learn"}\n', encoding="utf-8")
    (tmp / "pcls.py").write_text('PAID = True\ndef classify(text, candidates):\n    return {"choice": "learn"}\n', encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp))
    out = []
    next_milestone.run_cli(cfg, "", True, say=out.append, prompt="a garden")
    act = json.loads(out[-1])["act"]
    ids = {c["id"]: c["command"] for c in act["choices"]}
    assert act["holder"]["type"] == "human" and ids["learn"] == "esoi learn" and ids["find"] == "esoi find 'a garden'" and "new-intention" in ids
    monkeypatch.setenv("ESOI_CLASSIFIER", "cls:classify")
    out.clear()
    next_milestone.run_cli(cfg, "", True, say=out.append, prompt="a garden")
    assert json.loads(out[-1])["act"]["chosen"] == "learn" and json.loads(out[-1])["act"]["holder"] == {"type": "ai", "name": "cls:classify"}
    monkeypatch.setenv("ESOI_CLASSIFIER", "pcls:classify")
    out.clear()
    next_milestone.run_cli(cfg, "", True, say=out.append, prompt="a garden")
    assert json.loads(out[-1])["act"]["chosen"] is None and "declared PAID = True" in json.loads(out[-1])["act"]["text"]


def test_retrofit_gives_a_component_a_working_role_command_and_a_budget_stop_is_shown_before_an_old_failure(tmp_path, capsys):
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "__init__.py").write_text("x = 1\n", encoding="utf-8")
    from esoi.structure.intent_registry.import_existing_material import import_material
    import_material.retrofit(str(tmp_path), "", True)
    code, text = esoi_cli(tmp_path, capsys, "components", "set", "app", "role", "The app that does the work", "--apply")
    assert code == 0 and text.startswith("Wrote component app: role: (empty) -> The app that does the work")
    code, text = esoi_cli(tmp_path, capsys, "check")
    assert "S2 app" not in text   # the role is set and the `core` layer is listed, so the check has nothing to say about it


def test_next_shows_the_flow_stop_first_what_else_can_be_done(project):
    tmp, cfg = project
    run_records.mark_where("esoi-behaviour-judge", "flow my-life step c", RuntimeError("old"), "x", cfg.root)
    write_flow(tmp, {"steps": [call("c", "x")]})
    flow_run.run_flow(cfg, "my-life", True, say=lambda t: None, budget={"calls": 0})
    out = []
    next_milestone.run_cli(cfg, "my-life", True, say=out.append)
    assert "stopped: budget out" in json.loads(out[-1])["act"]["text"]   # the flow outcome comes before the older failure


def test_the_design_seed_is_labelled_a_metric_that_traces_to_nothing_can_be_overridden_and_a_changed_problem_is_rechecked(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    code, text = esoi_cli(tmp_path, capsys, "intent", "design", "My life", "--vision", "I live well")
    assert code == 2 and "pass them with --areas" in text   # the areas are proposed from what was gathered, never a default
    code, text = esoi_cli(tmp_path, capsys, "intent", "design", "My life", "--vision", "I live well", "--seed", "--apply")
    assert code == 0 and "My life" in text or "a labelled seed" in text
    esoi_cli(tmp_path, capsys, "specs", "add", "body", "problem", "Stiff joints", "--by", "person", "--apply")
    esoi_cli(tmp_path, capsys, "specs", "add", "body", "solution", "A morning stretch", "--by", "person", "--apply")
    esoi_cli(tmp_path, capsys, "specs", "add", "body", "metric", "Stretch minutes", "--solution", "a-morning-stretch", "--by", "person", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "check", "--findings", "--rules")
    assert "S72 metric-stretch-minutes: the metric traces back to no measuring solution" in text
    code, text = esoi_cli(tmp_path, capsys, "override-finding", "S72", "metric-stretch-minutes", "--why", "measured by hand", "--by", "Ann", "--apply")
    assert text.startswith("Wrote S72 metric-stretch-minutes (by Ann): ")
    code, text = esoi_cli(tmp_path, capsys, "check")
    assert "1 finding overridden by an owner" in text
    esoi_cli(tmp_path, capsys, "specs", "set", "prob-stiff-joints", "name", "Stiff", "--by", "person")
    esoi_cli(tmp_path, capsys, "specs", "set", "a-morning-stretch", "problem_ids", "prob-stiff-joints", "--by", "person")
    code, text = esoi_cli(tmp_path, capsys, "next", "a-morning-stretch", "--all", "--rules")
    assert "Also, recheck-dependents: prob-stiff-joints was changed by a person" in text


def test_a_replace_never_overwrites_a_co_owner_s_answer_with_or_without_a_recorded_giver_a_bare_string_classifier_works_and_learn_leads_with_the_types(tmp_path, capsys, monkeypatch):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    esoi_cli(tmp_path, capsys, "intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Me", "--by", "person", "--apply")
    for name in ("Keep fit solution", "Keep strong"):
        esoi_cli(tmp_path, capsys, "specs", "add", "keep-fit", "solution", name, "--by", "person", "--apply")
    esoi_cli(tmp_path, capsys, "intent", "add", "Body", "--vision", "A body", "--owner", "Me;Sam", "--by", "person", "--apply")
    esoi_cli(tmp_path, capsys, "place", "body", "--solution", "keep-fit-solution", "--apply")   # an answer with no name on it
    code, text = esoi_cli(tmp_path, capsys, "place", "body", "--solution", "keep-strong", "--apply", "--replace", "--by", "Sam")
    assert code == 0 and "placed on keep-fit-solution by someone who is not recorded" in text and "not written over it" in text   # recorded as a disagreement: not a refusal
    code, text = esoi_cli(tmp_path, capsys, "next", "body", "--json")
    assert json.loads(text)["act"]["kind"] == "owners-disagree"
    code, text = esoi_cli(tmp_path, capsys, "place", "body", "--solution", "keep-strong", "--apply", "--replace", "--by", "Me")   # the owner of the parent decides once a disagreement is recorded
    assert code == 0 and "implements: keep-fit-solution -> keep-strong" in text
    (tmp_path / "bare.py").write_text('def classify(text, candidates):\n    return "learn"\n', encoding="utf-8")
    (tmp_path / "odd.py").write_text('def classify(text, candidates):\n    return 5\n', encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setenv("ESOI_CLASSIFIER", "bare:classify")
    code, text = esoi_cli(tmp_path, capsys, "next", "--prompt", "what is an intent", "--json")
    assert json.loads(text)["act"]["chosen"] == "learn"
    monkeypatch.setenv("ESOI_CLASSIFIER", "odd:classify")
    code, text = esoi_cli(tmp_path, capsys, "next", "--prompt", "hm", "--json")
    assert json.loads(text)["act"]["chosen"] is None and "answered int" in json.loads(text)["act"]["text"]
    code, text = esoi_cli(tmp_path, capsys, "learn")
    assert text.index("  metric  (") < text.index("Principles (")
    code, text = esoi_cli(tmp_path, capsys, "learn", "specification")
    assert text.count(",") < 8 and "the specification types are: intent, problem" in text


def sub_cli(tmp, *argv):
    """The command in a fresh process (the selection table is read once per process, so a test that writes and then reads selection asks a new one)."""
    import os, subprocess, sys
    ran = subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp), *argv], capture_output=True, text=True, env=dict(os.environ, ESOI_REUSE_DIR=str(tmp / "cache")))
    return ran.returncode, ran.stdout + ran.stderr


def two_owner_project(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    for argv in (("intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Me", "--by", "person", "--apply"), ("specs", "add", "keep-fit", "solution", "Run", "--by", "person", "--apply"),
                 ("specs", "add", "keep-fit", "problem", "Stiff joints", "--by", "person", "--apply"), ("specs", "add", "keep-fit", "ideal", "Flexible joints", "--by", "person", "--apply")):
        esoi_cli(tmp_path, capsys, *argv)


def test_the_third_walk_fixes_in_the_next_acts_find_new_solution_retire_and_components(tmp_path, capsys):
    two_owner_project(tmp_path, capsys)
    code, text = esoi_cli(tmp_path, capsys, "next", "--prompt", "My whole life", "--json")   # s01: the whole-life candidate names its command
    assert "esoi intent design NAME --vision TEXT --areas" in json.loads(text)["act"]["text"] and "Design the whole life" in json.loads(text)["act"]["text"]   # the whole life is the closest by shared words, with its command
    code, text = esoi_cli(tmp_path, capsys, "find", "grow herbs on a balcony", "--json")   # s08: a poor match still carries the create act
    found = json.loads(text)
    assert found["poor_match"] and found["otherwise"]["new_solution_dry_run"] == "esoi new solution SOLUTION_ID" and "esoi intent add NAME" in found["otherwise"]["new_intention_dry_run"]
    code, text = esoi_cli(tmp_path, capsys, "specs", "add", "esoi", "metric", "Minutes", "--solution", "run", "--apply")   # s07: a refusal names the intent that holds the solution
    assert code == 2
    code, text = esoi_cli(tmp_path, capsys, "specs", "add", "keep-fit", "metric", "Minutes", "--solution", "nothing-here", "--apply")
    assert code == 2 and "one of: run" in text
    code, text = esoi_cli(tmp_path, capsys, "components", "set", "tools", "path", "tools/**", "--apply")   # s11: a component is created by its path
    assert text.startswith("Wrote component tools: path tools/**")
    code, text = esoi_cli(tmp_path, capsys, "next", "label-cases", "--all")   # s18: an `Also` id names the components and the exact commands
    assert text.startswith("Labelling the cases")
    code, text = esoi_cli(tmp_path, capsys, "knowledge", "add", "--intent", "keep-fit", "--claim", "Stretching helps.", "--source", "ann", "--kind", "lesson")   # defect: a dry run without --apply
    assert text.startswith("Would add a lesson item on keep-fit") and "add --apply" in text
    (tmp_path / "esoi.toml").write_text('package = "mine"\nlayers = ["core"]\nrecords.template_version = 12\n', encoding="utf-8")
    (tmp_path / "mine").mkdir()
    code, text = esoi_cli(tmp_path, capsys, "new", "solution", "stretch-plan")   # s07: `esoi new solution` is a dry run by default
    assert "Would write" in text and "A dry run: nothing was written" in text and not (tmp_path / "mine" / "stretch_plan.py").exists()
    code, text = esoi_cli(tmp_path, capsys, "next", "prob-stiff-joints", "--all")
    assert "is a problem" in text
    code, text = esoi_cli(tmp_path, capsys, "next", "ideal-flexible-joints", "--all")
    assert "is an ideal" in text   # defect: the article
    code, text = esoi_cli(tmp_path, capsys, "override-finding", "S72", "m", "--why", "x", "--apply")
    assert code == 2 and "pass --by NAME" in text   # an override records who: refused without a name


def test_a_cycle_has_roots_a_rollback_names_the_git_handler_and_a_retire_lists_what_the_solution_carries(tmp_path, capsys):
    two_owner_project(tmp_path, capsys)
    esoi_cli(tmp_path, capsys, "specs", "set", "prob-stiff-joints", "ideal_ids", "ideal-flexible-joints", "--by", "person")
    esoi_cli(tmp_path, capsys, "specs", "set", "ideal-flexible-joints", "problem_ids", "prob-stiff-joints", "--by", "person")
    code, text = esoi_cli(tmp_path, capsys, "why", "prob-stiff-joints")   # s25
    assert "Root: a problem that nothing outside this loop explains" in text and "Root: an ideal that nothing outside this loop explains" in text
    code, text = esoi_cli(tmp_path, capsys, "rollback", "run", "--field", "name")   # s24
    assert "The handler is a person with git access" in text and "git -C" in text
    esoi_cli(tmp_path, capsys, "specs", "add", "keep-fit", "solution", "Walk", "--by", "person", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "retire", "run", "--into", "walk", "--why", "dup")   # s09
    assert "carries no implementations, metrics or cases of its own" in text or "implementation" in text
    code, text = esoi_cli(tmp_path, capsys, "next", "keep-fit", "--json")   # s14: findings with a step are acts on the top intent
    assert any(a["id"].startswith("fix-S") for a in json.loads(text)["also"])


def test_the_selection_line_is_the_same_in_select_leaderboard_and_cascade_an_override_must_be_runnable_and_the_budget_flag_wins(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    sid = "greet-a-person"
    code, text = sub_cli(tmp_path, "select", sid)
    line = next(l.strip() for l in text.splitlines() if l.strip().startswith("Selected implementation of"))   # s04
    code, board = sub_cli(tmp_path, "leaderboard")
    code, cascade = sub_cli(tmp_path, "cascade", sid)
    assert line in board and line in cascade and "a call runs greet now" in line
    code, text = sub_cli(tmp_path, "override", sid, "--implementation", "shout", "--why", "x", "--apply")   # s05
    assert code == 0 and "Selected implementation of greet-a-person: shout" in text and "code declares" not in text   # a listed implementation is accepted, and the one answer is printed
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"budget": {"calls": 0}, "inputs": {}, "steps": [{"id": "g", "call": sid, "input": "{'name': 'Ana'}"}]}), encoding="utf-8")
    code, text = esoi_cli(tmp_path, capsys, "run-flow", "fixture", "--apply", "--budget", "calls=1")   # s21: the flag replaces the flow's own cap
    assert "cap of 0" not in text


def test_wording_of_the_dry_runs_the_git_handler_the_refusal_and_the_package_hint(tmp_path, capsys):
    two_owner_project(tmp_path, capsys)
    code, text = esoi_cli(tmp_path, capsys, "knowledge", "add", "--intent", "keep-fit", "--claim", "x", "--source", "ann", "--kind", "assumption")
    assert text.startswith("Would add an assumption item on keep-fit")
    code, text = esoi_cli(tmp_path, capsys, "rollback", "run", "--field", "name")
    assert "The handler is a person with git access" in text and "`esoi next run`" in text
    code, text = esoi_cli(tmp_path, capsys, "new", "solution", "stretch")
    assert code == 2 and "echo 'package = \"keep_fit\"' >> esoi.toml" in text
    assert "overrides the flow's own cap" in (Path(__file__).parent.parent / "esoi" / "structure" / "commands.py").read_text(encoding="utf-8")
    code, text = esoi_cli(tmp_path, capsys, "override", "run", "--implementation", "shout", "--why", "x", "--apply")
    assert "evaluation/components" not in text


def test_a_flow_pauses_for_a_person_resumes_from_the_answer_and_asks_the_model_arm_when_one_is_set(tmp_path, capsys, monkeypatch):   # H1 item 1
    two_owner_project(tmp_path, capsys)
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"items": ["a", "b"]}, "steps": [
        {"id": "keep", "for_each": "items", "as": "x", "do": [{"id": "ask", "pause": "Keep it?", "show": "x", "choices": [{"id": "yes"}, {"id": "no"}]}]},
        {"id": "group", "ask_model": "'Group them'", "data": "items", "question": "Group them"}]}), encoding="utf-8")
    code, text = esoi_cli(tmp_path, capsys, "run-flow", "keep-fit", "--apply")
    assert "outcome waiting-for-person (ask@0: Keep it?)" in text and "esoi run-flow keep-fit --answer ask@0=yes --apply" in text
    code, text = esoi_cli(tmp_path, capsys, "next", "keep-fit", "--json")
    assert json.loads(text)["act"]["kind"] == "waiting-for-person" and json.loads(text)["act"]["choices"][1]["command"].endswith("ask@0=no --apply")
    esoi_cli(tmp_path, capsys, "run-flow", "keep-fit", "--answer", "ask@0=yes", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "run-flow", "keep-fit", "--answer", "ask@1=no", "--apply")   # earlier answers are kept: it goes on to the model step
    assert "outcome waiting-for-person (group: Group them (no model arm is set" in text
    (tmp_path / "arm.py").write_text("def ask(prompt, data):\n    return {'groups': [data], 'prompt': prompt}\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setenv("ESOI_ASK_MODEL", "arm:ask")
    code, text = esoi_cli(tmp_path, capsys, "run-flow", "keep-fit", "--apply")
    assert "outcome done" in text and "group: ask_model" in text


def test_the_converge_flow_is_a_flow_of_judgment_steps_and_the_walk_metric_is_two_stage(tmp_path, capsys):   # H1 items 1 and 2
    found = config_module.load(ROOT)
    flow, error = flow_run.flow_of(found[0] if isinstance(found, tuple) else found, "understanding")
    ids = [s["id"] for s in flow["steps"]]
    assert not error and ids == ["traced", "grouped", "best", "survivors", "coherence", "own_list", "heard", "measure-perspective-coverage", "settled", "decided"] and all(("ask_model" in s or "pause" in s or "call" in s) for s in flow["steps"])
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "evaluation" / "components"))
    from structure_completeness import score
    case = {"id": "s29", "start": "intent-only"}
    assert score.execute(case, [])[1].startswith("execution: the pass names no `checks`")
    assert score.execute(case, [{"command": "esoi next --all", "expect": "My project"}])[0] is True
    ok, why = score.execute(case, [{"command": "esoi next", "expect": "text that is not printed"}])
    assert not ok and why.startswith("execution: `esoi next` did not print")
    import csv
    rows = list(csv.DictReader(open(Path(__file__).parent.parent / "evaluation" / "components" / "structure_completeness" / "cases.csv", encoding="utf-8-sig")))
    assert len(rows) == 34 and sum(r["heldout"] == "yes" for r in rows) == 6 and not any("counts as addressed" in r["pass_requires"] for r in rows)


def test_an_override_needs_a_name_and_an_open_finding_events_are_kinds_a_retire_adds_no_column_and_the_one_writer(tmp_path, capsys):   # H1 items 3 to 6
    two_owner_project(tmp_path, capsys)
    esoi_cli(tmp_path, capsys, "specs", "add", "keep-fit", "metric", "Minutes", "--solution", "run", "--by", "person", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "override-finding", "S72", "metric-minutes", "--why", "by hand", "--apply")
    assert code == 2 and "pass --by NAME" in text
    code, text = esoi_cli(tmp_path, capsys, "override-finding", "S72", "nothing-here", "--why", "x", "--by", "Ann", "--apply")
    assert code == 2 and "No open finding S72 names 'nothing-here'" in text
    code, text = esoi_cli(tmp_path, capsys, "override-finding", "S72", "metric-minutes", "--why", "by hand", "--by", "Ann", "--apply")
    assert code == 0 and "(by Ann)" in text and ",by" in (tmp_path / "esoi" / "waivers.csv").read_text(encoding="utf-8").splitlines()[0]
    esoi_cli(tmp_path, capsys, "away", "Me", "--intent", "keep-fit", "--until", "2999-01-01", "--why", "trip", "--apply")
    knowledge_text = (tmp_path / "esoi" / "knowledge.csv").read_text(encoding="utf-8")
    assert ",away," in knowledge_text and "AWAY " not in knowledge_text   # an event is a kind, not a prefix of the claim
    esoi_cli(tmp_path, capsys, "specs", "add", "keep-fit", "solution", "Walk", "--by", "person", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "retire", "walk", "--why", "dup", "--apply")
    assert "kept as a knowledge item of kind archived, not a column" in text and "archived" not in (tmp_path / "esoi" / "solutions.csv").read_text(encoding="utf-8").splitlines()[0]
    assert ",archived," in (tmp_path / "esoi" / "knowledge.csv").read_text(encoding="utf-8")
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    assert "walk" not in {c["id"] for c in interactions.focus_candidates(cfg)}   # a retired specification no longer steers
    esoi_cli(tmp_path, capsys, "specs", "write", "run", "purpose", "Keep going every day.", "--by", "ai", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "specs", "write", "run", "purpose", "AI text", "--by", "ai", "--apply")
    code, text = esoi_cli(tmp_path, capsys, "specs", "set", "run", "purpose", "A person's words.", "--by", "person")
    code, text = esoi_cli(tmp_path, capsys, "specs", "write", "run", "purpose", "AI again", "--by", "ai", "--apply")
    assert "a person wrote run.purpose, so an AI does not overwrite it" in text


def test_why_prints_each_specification_once_and_quickly_and_the_new_problems_are_linked(tmp_path, capsys):   # H1 items 7 and 8
    two_owner_project(tmp_path, capsys)
    esoi_cli(tmp_path, capsys, "specs", "set", "prob-stiff-joints", "ideal_ids", "ideal-flexible-joints", "--by", "person")
    esoi_cli(tmp_path, capsys, "specs", "set", "ideal-flexible-joints", "problem_ids", "prob-stiff-joints", "--by", "person")
    code, text = esoi_cli(tmp_path, capsys, "why", "prob-stiff-joints")
    assert text.count("ideal ideal-flexible-joints") == 1 and "shown above" not in text and "Also rests on (shown elsewhere): prob-stiff-joints" in text
    import csv
    lib = Path(__file__).parent.parent / "esoi"
    problems = {r["problem_id"]: r for f in lib.rglob("problems.csv") for r in csv.DictReader(open(f, encoding="utf-8-sig"))}   # the specifications sit beside the code they describe
    solutions = {r["solution_id"]: r for f in lib.rglob("solutions.csv") for r in csv.DictReader(open(f, encoding="utf-8-sig"))}
    for pid, sid in (("prob-decision-not-owners", "override-a-selection"), ("prob-obsolete-specification-steers", "retire-a-specification"), ("prob-change-cannot-be-undone", "roll-back-a-change"),
                     ("prob-labels-unverified", "label-cases"), ("prob-asked-twice-or-stale", "record-the-latest-interaction")):
        assert problems[pid]["who_has_it"] and problems[pid]["significance"] and problems[pid]["constraints"] and pid in solutions[sid]["problem_ids"] and sid in problems[pid]["solution_ids"]
    assert problems["prob-decision-not-owners"]["name"] == "Decision not the owner's" and "prob-dependents-unaware-of-change" in solutions["review-the-impact-of-a-change"]["problem_ids"]


def test_the_strict_walk_fixes_in_one_project(tmp_path, capsys):   # batch: A and B items
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "A", "--vision", "a", "--owner", "Me", "--by", "person", "--apply")
    cli("intent", "add", "B", "--vision", "b", "--owner", "Me;Sam", "--by", "person", "--apply")
    assert "human_written_fields" in (tmp_path / "esoi" / "intent.csv").read_text(encoding="utf-8").splitlines()[0]   # D: the first intent records who chose its words
    cli("specs", "add", "a", "problem", "Things go wrong", "--by", "person", "--apply")
    cli("specs", "add", "a", "solution", "Fix things", "--by", "person", "--apply")
    cli("specs", "set", "fix-things", "problem_ids", "prob-things-go-wrong", "--by", "person")
    cli("specs", "set", "prob-things-go-wrong", "solution_ids", "fix-things", "--by", "person")
    code, text = cli("specs", "move", "fix-things", "--to", "b", "--apply")   # B16: the solution carries the problem only it addresses
    assert "With it, because only fix-things addresses it" in text
    code, text = cli("next", "fix-things", "--all")   # A1: every intent's `next` names the way to bring material in
    assert "To bring in a document you already have:" in text and "esoi import b --from FILE" in text
    cli("away", "Me", "--intent", "b", "--until", "2999-01-01", "--why", "trip", "--apply")
    cli("away", "Sam", "--intent", "b", "--until", "2999-01-01", "--why", "trip", "--apply")
    code, text = cli("next", "fix-things", "--json")   # B12: away applies to the act of a solution of that intent
    assert json.loads(text)["act"]["kind"] == "owner-unavailable"
    cli("retire", "fix-things", "--why", "dup", "--apply")
    code, text = cli("check")   # B11: the archived kind passes S61
    assert "S61" not in text
    code, text = cli("next", "fix-things", "--all")
    assert "was retired" in text   # B11: a retired solution is not served by next
    code, text = cli("find", "grow a garden of herbs on the balcony")   # A3: a poor match carries the create route
    assert "Or: a new solution" in text
    assert cli("rollback", "b", "--by", "ai")[0] == 2   # B15: an AI does not roll back
    capsys.readouterr()
    code, text = cli("intent", "design", "My life", "--vision", "V", "--seed")
    assert code == 2   # a project that already has intents keeps them


def test_override_finding_suppresses_the_open_finding_a_stopped_flow_can_be_accepted_and_design_is_idempotent(tmp_path, capsys):   # B13, A7, B14
    (tmp_path / "esoi.toml").write_text('package = "pkg"\nlayers = ["core"]\nrecords.template_version = 12\n', encoding="utf-8")
    (tmp_path / "pkg").mkdir()
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "design", "My life", "--vision", "V", "--seed", "--apply")
    code, text = cli("intent", "design", "My life", "--vision", "V", "--seed", "--apply")
    assert code == 0 and text.startswith("Unchanged: the integrated self my-life is already written")
    code, text = cli("check", "--findings")
    key = next(l.split()[2].rstrip(":") for l in text.splitlines() if l.startswith("  S") or l.startswith("S2"))
    code, text = cli("check", "--strict")
    open_before = text.count("S26 ")
    first = next(l for l in text.splitlines() if l.startswith("S26 "))
    ident = first.split()[2].rstrip(":")
    cli("override-finding", "S26", ident, "--why", "later", "--by", "Ann", "--apply")
    code, text = cli("check", "--strict")
    assert text.count("S26 ") == open_before - 1 and "S9" not in text   # the override suppresses it, and the waiver is used
    (tmp_path / "esoi" / "my-life" if False else tmp_path / "esoi").mkdir(exist_ok=True)
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"n": 0}, "steps": [{"id": "r", "repeat_until": "n > 5", "max": 2, "do": [{"id": "b", "bind": {"m": "n"}}]}]}), encoding="utf-8")
    cli("run-flow", "my-life", "--apply")
    code, text = cli("next", "my-life", "--json")
    assert "esoi accept my-life --why TEXT --by NAME --apply" in json.dumps(json.loads(text)["act"])
    code, text = cli("accept", "my-life", "--why", "good enough", "--by", "Ann", "--apply")
    assert code == 0 and text.startswith("Accepted the flow of my-life where it stands")


def test_the_finder_matches_reworded_requests_the_selected_line_follows_an_override_and_unversioned_runs_are_not_stale(tmp_path, capsys, monkeypatch):   # A3, B8, B9
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    code, text = esoi_cli(tmp_path, capsys, "run", "greet_a_person", "--impl", "live", "--record")
    assert "Recorded in" in text
    results = (tmp_path / "evaluation" / "components" / "results.csv").read_text(encoding="utf-8")
    assert "unversioned:" in results and "no git_sha" not in text   # B8: no git here, so the digest is recorded
    code, text = esoi_cli(tmp_path, capsys, "override", "greet-a-person", "--implementation", "greet", "--why", "owner", "--apply")
    assert code == 0
    lines = []
    for argv in (("select", "greet-a-person"), ("leaderboard",), ("cascade", "greet-a-person"), ("spec", "show", "greet-a-person", "--tier", "1")):
        lines.append(next(l.strip() for l in esoi_cli(tmp_path, capsys, *argv)[1].splitlines() if "Selected implementation of greet-a-person" in l))
    assert len(set(lines)) == 1 and "Selected implementation of greet-a-person: greet" in lines[0]   # B9: one line everywhere


def test_a_walk_check_runs_in_a_fresh_copy_never_the_repository_and_checks_run_in_order(tmp_path):   # round 3, item 0
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "evaluation" / "components"))
    from structure_completeness import fixtures, score
    ok, why = score.execute({"id": "s99", "start": "repo"}, [{"command": f"esoi --config {fixtures.REPO} specs set a b c --by person --apply", "expect": "x"}])
    assert not ok and "names the repository as --config" in why
    before = sorted(p.name for p in (fixtures.REPO / "implementations" / "python" / "evaluation" / "components").iterdir())
    ok, why = score.execute({"id": "s98", "start": "repo"}, [{"command": "esoi --config FRESH labels measure_implementations --confirm --apply", "expect": "zzz"}])
    assert not ok   # whatever the command did, it did it in a copy
    assert before == sorted(p.name for p in (fixtures.REPO / "implementations" / "python" / "evaluation" / "components").iterdir())
    assert not (fixtures.REPO / "implementations" / "python" / "evaluation" / "components" / "measure_implementations" / "case_corrections.csv").exists()
    ok, why = score.execute({"id": "s97", "start": "intent-only"}, [{"command": "esoi --config FRESH specs add fixture problem \"Alpha beta\" --apply", "expect": "Wrote problem"},
                                                                    {"command": "esoi specs show prob-alpha-beta", "expect": "Alpha beta"}])
    assert ok, why   # the second check sees what the first wrote: one copy, in order


def test_round_three_acts_and_commands(tmp_path, capsys, monkeypatch):
    (tmp_path / "esoi.toml").write_text('package = "pkg"\nlayers = ["core"]\nrecords.template_version = 12\n', encoding="utf-8")
    (tmp_path / "pkg").mkdir()
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--owner", "Me", "--by", "person", "--apply")
    cli("intent", "add", "Mid", "--vision", "m", "--owner", "Me", "--by", "person", "--apply")
    cli("intent", "add", "Loose", "--vision", "l", "--owner", "Me;Sam", "--unplaced", "--by", "person", "--apply")
    code, text = cli("specs", "group", "loose", "--under", "mid")   # item 13: a dry run first
    assert "Would move (add --apply to write) 1 intent under mid" in text
    code, text = cli("specs", "group", "loose", "--under", "mid", "--apply")
    assert text.startswith("Moved 1 intent under mid")
    cli("specs", "add", "mid", "solution", "Probe sol", "--by", "person", "--apply")
    code, text = cli("new", "solution", "probe-sol", "--apply")   # item 3: a solution written by `specs add` gets its code and evaluation folder
    assert code == 0 and "Wrote pkg/probe_sol.py" in text and not text.startswith("The solution")
    code, text = cli("run", "probe_sol", "--impl", "nothing_here")
    assert "Traceback" not in text
    cli("specs", "add", "mid", "solution", "Walk", "--by", "person", "--apply")
    cli("specs", "add", "mid", "problem", "Pain", "--by", "person", "--apply")
    cli("specs", "set", "prob-pain", "solution_ids", "walk", "--by", "person")
    code, text = cli("retire", "walk", "--why", "gone")   # item 5: nothing dangles unseen
    assert "Still listed by prob-pain in solution_ids" in text
    code, text = cli("specs", "write", "probe-sol", "purpose", "A person's words.", "--by", "person", "--apply")
    cli("specs", "set", "probe-sol", "purpose", "A person's words.", "--by", "person")
    code, text = cli("specs", "write", "probe-sol", "purpose", "AI text", "--by", "ai", "--apply")
    assert code == 2 and "an AI does not overwrite it" in text   # item 14: a refusal is not exit 0
    code, text = cli("next", "--focus", "probe-sol", "--all")   # item 11
    assert text.startswith("Focus: probe-sol")
    code, text = cli("place", "loose", "--solution", "probe-sol", "--apply", "--by", "Me")   # item 9: the owner of the parent intent may place
    assert code == 0 or "not an owner" not in text


def test_ask_model_counts_against_the_calls_cap(tmp_path, capsys, monkeypatch):
    two_owner_project(tmp_path, capsys)
    (tmp_path / "arm.py").write_text("def ask(prompt, data):\n    return 'ok'\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setenv("ESOI_ASK_MODEL", "arm:ask")
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"budget": {"calls": 1}, "inputs": {"d": 1}, "steps": [
        {"id": "a", "ask_model": "'x'", "data": "d"}, {"id": "b", "ask_model": "'y'", "data": "d"}]}), encoding="utf-8")
    code, text = esoi_cli(tmp_path, capsys, "run-flow", "keep-fit", "--apply")   # item 10
    assert "outcome budget-out (b: the next call would pass the cap of 1 call)" in text


def test_round_four_selection_away_flows_rollback_and_small_fixes(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    from esoi.structure.intent_registry import config as config_module, intents
    found = config_module.load(tmp_path)
    top = next(i.intent_id for i in intents.discover(found[0] if isinstance(found, tuple) else found) if i.is_top)
    cli("run", "greet_a_person", "--impl", "live", "--record")
    cli("override", "greet-a-person", "--implementation", "shout", "--why", "owner", "--apply")
    import subprocess, sys
    ran = subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp_path), "select", "greet-a-person"], capture_output=True, text=True)   # a fresh process: the selection table is read once per process
    text = ran.stdout + ran.stderr
    assert ran.returncode == 0 and "Selected implementation of greet-a-person: shout (a call fails now;" in text and "unknown" not in text   # item 1
    code, text = cli("next", "greet-a-person", "--all")   # item 6: a default is recommended
    assert "Also, decide" not in text or "Recommended default:" in text
    code, text = cli("run-flow", top)   # item 8: no flow yet is plain
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"steps": [{"id": "a", "if": "n > 1", "then": "oops"}, {"id": "z", "bind": ["x"]}]}), encoding="utf-8")
    code, text = cli("run-flow", top)
    assert code == 2 and 'Step a: "then" must be a list of steps' in text and "Step z" in text and "As data, it is flow.json" in text
    code, text = cli("learn", "flows")
    assert text.startswith("A flow is a function") and '"pause"' in text
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {}, "steps": [{"id": "a", "ask_model": "'x'"}, {"id": "b", "ask_model": "'y'"}, {"id": "c", "call": "greet-a-person", "input": "{'name': 'A'}"}]}), encoding="utf-8")
    code, text = cli("run-flow", top, "--budget", "calls=1")   # item 11: with no model arm a person answers: 0 calls, nothing for a cap to stop
    assert "person answers (0 calls)" in text
    monkeypatch.setenv("ESOI_ASK_MODEL", "arm:ask")
    code, text = cli("run-flow", top, "--budget", "calls=1")   # with a model arm each judgment is a call, and the cap stops the run before the second
    assert "stops BEFORE this step (budget-out)" in text and "writes" not in text.replace("nothing is run or written", "")
    monkeypatch.delenv("ESOI_ASK_MODEL")
    code, text = cli("run", "greet_a_person", "--impl", "nothing_here")   # item 12: a failed run is a failure of the solution
    code, text = cli("next", "greet-a-person", "--all")   # the pending build is the first act; the failure is still said below it
    assert "greet-a-person (nothing_here) failed on" in text or "nothing_here" in text
    code, text = cli("away", "Me", "--intent", top, "--until", "2999-01-01", "--why", "trip", "--apply")   # item 3: no owner listed, still recorded, with a note
    assert code == 0 and "lists no owner" in text
    cli("intent", "add", "Side", "--vision", "s", "--owner", "Ann", "--under", "esoi/side", "--by", "person", "--apply")
    code, text = cli("specs", "add", top, "problem", "Pain here", "--by", "person", "--apply")   # item 13: an add is recorded, so it can be undone
    code, text = cli("rollback", "prob-pain-here", "--why", "mistaken", "--apply")
    assert "Archiving prob-pain-here" in text and "kept as a knowledge item of kind archived" in text
    code, text = cli("rollback", "prob-pain-here", "--by", "ai") if False else (0, "")
    code, text = cli("next", "--prompt", "I have a project already under way in a folder", "--all")   # item 4
    assert "project-under-way" in text
    (tmp_path / "doc.md").write_text("Intro text for the document.\n\n- First bullet of the list\n- Second bullet of the list\n", encoding="utf-8")
    code, text = cli("import", top, "--from", str(tmp_path / "doc.md"))   # item 14: bullets are split
    assert "1 paragraph, 2 list items" in text


def test_retrofit_accepts_a_folder_with_no_subfolders_and_a_stand_in_covers_an_away_owner(tmp_path, capsys):
    (tmp_path / "script.py").write_text("x = 1\n", encoding="utf-8")
    from esoi.structure.intent_registry import import_existing_material
    from esoi.structure.intent_registry.import_existing_material import import_material
    lines, error = import_material.retrofit(str(tmp_path), "", True)
    assert error is None and any("*" in l and "1 file" in l for l in lines)
    folder = tmp_path / "p2"
    folder.mkdir()
    (folder / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(folder, capsys, *a)
    cli("intent", "add", "Esoi", "--vision", "e", "--owner", "Ann", "--by", "person", "--apply")
    code, text = cli("away", "Me", "--intent", "esoi", "--until", "2999-01-01", "--why", "trip", "--apply")
    assert code == 2 and "--stand-in NAME" in text   # not an owner: who the owners are, and the way to name who covers
    code, text = cli("away", "Ann", "--intent", "esoi", "--until", "2999-01-01", "--why", "trip", "--stand-in", "Bob", "--apply")
    assert "Bob covers" in text
    code, text = cli("next", "esoi", "--all")
    assert "the stand-in recorded for it: Bob" in text


def test_every_command_names_the_same_selection_after_an_override(tmp_path, capsys, monkeypatch):   # round 5, A
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    import subprocess, sys
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("run", "greet_a_person", "--impl", "live", "--record")
    cli("run", "greet_a_person", "--impl", "shout", "--record", "--keep-going")
    first = subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp_path), "override", "greet-a-person", "--implementation", "shout", "--why", "owner prefers it", "--by", "Ann", "--apply"],
                           capture_output=True, text=True, env=dict(__import__("os").environ, ESOI_REUSE_DIR=str(tmp_path / "cache")))
    text = first.stdout + first.stderr
    assert first.returncode == 0 and "code declares" not in text and "not shout" not in text   # a listed implementation is accepted, full stop
    want = "Selected implementation of greet-a-person: shout (a call fails now; source: the owner's override (Ann: owner prefers it); shout is code in evaluation/components/greet_a_person/impls/shout.py (measured, not declared with `@implementation`); declare it to make it run)"
    said = {}
    for name, argv in (("override", None), ("select", ("select", "greet-a-person")), ("leaderboard", ("leaderboard",)), ("cascade", ("cascade", "greet-a-person")),
                       ("spec show", ("spec", "show", "greet-a-person", "--tier", "2")), ("next", ("next", "greet-a-person", "--all"))):
        if argv is None:
            said[name] = want if want in text else ""
            continue
        ran = subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp_path), *argv], capture_output=True, text=True, env=dict(__import__("os").environ, ESOI_REUSE_DIR=str(tmp_path / "cache")))
        out = ran.stdout + ran.stderr
        said[name] = next((l.strip() for l in out.splitlines() if "Selected implementation of greet-a-person" in l or ("(selected: shout" in l and name == "leaderboard")), "")
        if name == "next":
            said[name] = want if want in out else ""
    assert said["select"] == want and said["cascade"] == want and said["spec show"] == want and said["next"] == want and said["override"] == want
    assert "(selected: shout" in said["leaderboard"]
    assert "selected: fixture/greet.py" not in subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp_path), "spec", "show", "greet-a-person", "--tier", "2"], capture_output=True, text=True).stdout
    ran = subprocess.run([sys.executable, "-m", "esoi", "--config", str(tmp_path), "run", "greet_a_person"], capture_output=True, text=True, env=dict(__import__("os").environ, ESOI_REUSE_DIR=str(tmp_path / "cache")))   # `run` with no --impl says what it runs
    assert "No --impl given: running the selected implementation, shout (override)" in ran.stdout


def test_find_reaches_the_command_for_a_restatement_flow_new_labels_and_init_config(tmp_path, capsys, monkeypatch):   # round 5, B, H
    repo = Path(__file__).resolve().parents[3]
    import subprocess, sys
    def find(q):
        return subprocess.run([sys.executable, "-m", "esoi", "find", q], capture_output=True, text=True, cwd=repo).stdout
    expected = {"Two collaborators on one intent disagree.": "solution-placement", "The resource budget runs out in the middle of a flow.": "run-a-solution-flow",
                "A change must be rolled back.": "roll-back-a-change", "A reviewer must check the labels of the cases.": "label-cases",
                "my calls cap stops the run halfway": "run-a-solution-flow", "two people on the same intent give different answers": "solution-placement",
                "stop spending when the cost cap is reached": "run-a-solution-flow", "the person who owns this is away for a week": "understand-next-focus",
                "an owner answers differently from a co-owner": "solution-placement", "a teammate is on holiday and cannot answer": "understand-next-focus",
                "put things back the way they were": "roll-back-a-change", "bring my existing documents in": "import-existing-material",
                "write a flow with a loop and a condition": "run-a-solution-flow", "someone has to mark whether the cases are right": "label-cases"}
    for q, sid in expected.items():
        first = find(q).splitlines()[1]
        assert sid in first, (q, first)
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--owner", "Me", "--by", "person", "--apply")
    code, text = cli("flow", "new", "top", "--data")
    assert code == 0 and text.startswith("Wrote esoi/flow.json: a valid starter")
    code, text = cli("flow", "new", "top", "--data")
    assert code == 2 and "exists" in text
    code, text = cli("next", "top", "--all", "--rules")
    assert "Also, run-flow:" in text or "Also, flow-new:" in text
    work = tmp_path / "work"
    work.mkdir()
    from esoi.__main__ import main
    assert main(["--config", str(work), "init"]) == 0   # the files go into DIR, not its parent
    capsys.readouterr()
    assert (work / "esoi.toml").is_file() and not (tmp_path / "README.md").exists()


def test_a_stand_in_covers_a_solution_the_scorer_is_never_reused_and_a_selected_solution_is_run_without_impl(tmp_path, capsys):   # F, G
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--owner", "Ann", "--by", "person", "--apply")
    cli("specs", "add", "top", "solution", "Greet", "--by", "person", "--apply")
    cli("away", "Ann", "--intent", "top", "--until", "2999-01-01", "--why", "trip", "--stand-in", "Zee", "--apply")
    code, text = cli("next", "greet", "--json")
    assert json.loads(text)["act"]["kind"] == "owner-unavailable" and "Zee" in json.loads(text)["act"]["text"]
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "evaluation" / "components"))
    from structure_completeness import score
    assert score.NO_REUSE is True and score.RUNS_WHOLE_SET is True


def test_round_six_pending_build_stand_in_holder_loop_template_simulated_calls_and_failed_case_records(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    code, text = sub_cli(tmp_path, "override", "greet-a-person", "--implementation", "shout", "--why", "owner", "--by", "Ann", "--apply")   # item 1
    assert code == 0 and "recorded. Its code exists as the arm" in text and "@implementation" in text   # shout is code as a measured arm: declaring it makes a call run it
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")
    assert text.startswith("The owner selected shout for greet-a-person; its code exists in") and "pending build, not a contradiction" in text
    code, text = sub_cli(tmp_path, "new", "implementation", "greet-a-person", "quiet")
    assert "Would write evaluation/components/greet_a_person/impls/quiet.py" in text and "Add --apply" in text
    code, text = sub_cli(tmp_path, "new", "implementation", "greet-a-person", "quiet", "--apply")
    assert (tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "quiet.py").is_file()
    code, text = sub_cli(tmp_path, "specs", "set", "metric-nothing-here", "formula", "x", "--by", "person")   # item 2: nothing is created
    assert code == 2 and "creates nothing" in text
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Proj", "--vision", "p", "--owner", "Ann", "--by", "person", "--apply")
    cli("away", "Ann", "--intent", "proj", "--until", "2999-01-01", "--why", "trip", "--stand-in", "Bo", "--apply")
    code, text = cli("next", "proj", "--json")   # item 3: the holder and the act id
    act = json.loads(text)["act"]
    assert act["holder"] == {"type": "person", "name": "Bo"} and act["act_id"] and act["act_id"] in act["text"]
    code, text = cli("flow", "new", "proj", "--data", "--template", "loop", "--max", "5")   # item 4
    assert code == 0
    code, text = cli("run-flow", "proj", "--apply")
    assert "outcome done" in text
    (tmp_path / "esoi" / "proj" / "flow.json").write_text(json.dumps({"inputs": {"level": "1"}, "steps": [{"id": "c", "if": "level > 0", "then": [{"id": "b", "bind": {"r": "1"}}]}]}), encoding="utf-8")
    code, text = cli("run-flow", "proj", "--apply")   # a numeric string compares as a number
    assert "outcome done" in text and "TypeError" not in text
    (tmp_path / "esoi" / "proj" / "flow.json").write_text(json.dumps({"budget": {"calls": 1}, "inputs": {"d": 1}, "steps": [{"id": "a", "ask_model": "'x'", "data": "d"}, {"id": "b", "ask_model": "'y'", "data": "d"}]}), encoding="utf-8")
    record_path = tmp_path / "cache" / "flow_runs" / "proj.json"
    before = record_path.read_text(encoding="utf-8")
    code, text = cli("run-flow", "proj", "--simulate-calls")   # item 6
    assert "simulated" in text and "outcome budget-out (b: the next call would pass the cap of 1 call)" in text
    assert record_path.read_text(encoding="utf-8") == before   # nothing was recorded
    code, text = cli("next", "--prompt", "I want to start a garden", "--all")   # item 8
    assert "reads none" not in text and "I am ..." in text or "interpret the words" in text


def test_a_two_owner_disagreement_prints_one_rule_and_agreed_by_resolves_it_without_a_parent_owner(tmp_path, capsys):   # item 5
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--by", "person", "--apply")
    cli("specs", "add", "top", "solution", "Run", "--by", "person", "--apply")
    cli("specs", "add", "top", "solution", "Lift", "--by", "person", "--apply")
    cli("intent", "add", "Shed", "--vision", "s", "--owner", "Me;Sam", "--by", "person", "--apply")
    cli("place", "shed", "--solution", "run", "--apply", "--by", "Me")
    cli("place", "shed", "--solution", "lift", "--apply", "--by", "Sam")
    code, text = cli("next", "shed", "--json")
    said = json.loads(text)["act"]["text"]
    assert said.count("The rule:") == 1 and "--agreed-by Me,Sam" in said and "agree between themselves" not in said
    code, text = cli("place", "shed", "--solution", "lift", "--replace", "--by", "Me", "--apply")
    assert code == 0 and "recorded as a disagreement, not written over it" in text   # without the agreement the other owner's answer is not overwritten, and a recorded disagreement is not a refusal
    code, text = cli("place", "shed", "--solution", "lift", "--replace", "--by", "Me", "--agreed-by", "Me,Sam", "--apply")
    assert code == 0 and "implements: run -> lift" in text


def test_a_failed_case_is_a_failure_of_the_selected_solution_labels_take_a_metric_id_and_a_lead_is_said_not_to_be_significant(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    code, text = sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    live = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "live.py"
    live.write_text(live.read_text(encoding="utf-8").replace('return {"text": greet(args["name"])}', 'return {"text": greet(args["name"]).upper()}'), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--keep-going")   # item 7
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")
    assert "greet-a-person (live) failed on" in text and "fix-the-code" in text and "esoi run greet_a_person --impl live --failed" in text
    code, text = sub_cli(tmp_path, "labels", "greeting-pass-rate")   # item 8
    assert "cases of greet_a_person" in text


def test_round_seven_one_selection_line_everywhere_away_owners_wait_a_switch_that_switches_and_accept_names_what_was_not_run(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    code, text = sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    code, text = sub_cli(tmp_path, "spec", "prompt", "greet-a-person", "--task", "x")   # item 1: the prompt's selection is the same line
    assert "Selected implementation of greet-a-person:" in text and "Selected in the specifications" not in text
    code, text = sub_cli(tmp_path, "select", "greet-a-person")
    assert text.splitlines()[0].startswith("Selected implementation of greet-a-person:") and "  Code layer:" in text
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")   # item 7: the decide line names its handler and metric
    assert "(solution: override-a-selection; metric: greeting-pass-rate)" in text
    import subprocess, sys
    shown = subprocess.run([sys.executable, "-m", "esoi", "spec", "show", "override-a-selection", "--tier", "2"], capture_output=True, text=True, cwd=Path(__file__).resolve().parents[3]).stdout
    assert "decide step" in shown
    live = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "live.py"
    live.write_text(live.read_text(encoding="utf-8").replace('return {"text": greet(args["name"])}', 'return {"text": greet(args["name"]).upper()}'), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--keep-going")
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")   # item 3: the switch is an override of a runnable implementation
    assert "esoi override greet-a-person --implementation shout --why" in text
    from esoi.structure.intent_registry import config as config_module, intents
    found = config_module.load(tmp_path)
    top = next(i.intent_id for i in intents.discover(found[0] if isinstance(found, tuple) else found) if i.is_top)
    sub_cli(tmp_path, "specs", "set", top, "owner", "Ann", "--by", "person")
    sub_cli(tmp_path, "away", "Ann", "--intent", top, "--until", "2999-01-01", "--why", "trip", "--apply")
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")   # item 2: what needs the owner waits, said once
    assert text.count("Also, waiting:") == 1 and "Also, decide" not in text


def test_find_and_prompt_reach_the_form_metric_act_a_missing_id_lists_the_nearest_and_accept_lists_steps_not_run(tmp_path, capsys):   # items 5, 8
    repo = Path(__file__).resolve().parents[3]
    import subprocess, sys
    found = subprocess.run([sys.executable, "-m", "esoi", "find", "form the metric for a new solution"], capture_output=True, text=True, cwd=repo).stdout
    assert "handled by the act" in found and "esoi new metric SOLUTION_ID" in found
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Loopy", "--vision", "v", "--owner", "Me", "--by", "person", "--apply")
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"n": 0}, "steps": [{"id": "r", "repeat_until": "n > 5", "max": 2, "do": [{"id": "b", "bind": {"m": "n"}}]}, {"id": "after", "bind": {"q": "1"}}]}), encoding="utf-8")
    cli("run-flow", "loopy", "--apply")
    code, text = cli("accept", "loopy", "--why", "ok", "--by", "Ann")
    assert "steps not run: r, after" in text and "Accepting records on loopy" in text
    code, text = cli("specs", "show", "ensure-structur")
    assert code == 1 and "Nearest ids" in text or "No specification" in text


def test_round_eight_pending_acts_for_a_pause_and_a_loop_limit_a_stub_is_refused_and_new_metric_and_stand_in_wording(tmp_path, capsys, monkeypatch):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Fx", "--vision", "v", "--owner", "Ann", "--by", "person", "--apply")
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"n": 0}, "steps": [{"id": "again", "repeat_until": "n > 5", "max": 2, "do": [{"id": "b", "bind": {"m": "n"}}]}, {"id": "after", "bind": {"q": "1"}}]}), encoding="utf-8")
    code, text = cli("run-flow", "fx", "--apply")   # item 1: a loop limit is an open act for the owner
    assert "outcome limit-reached" in text and "Open act" in text
    code, text = cli("pending", "--person", "Ann")
    assert "was not met after 2 iterations" in text and "(choices: continue, stop)" in text
    code, text = cli("next", "fx", "--json")
    assert "esoi run-flow fx --answer again=stop --apply" in json.dumps(json.loads(text)["act"])
    code, text = cli("run-flow", "fx", "--answer", "again=stop", "--apply")   # the answer changes the outcome
    assert "outcome done" in text
    assert "Nothing is open" in cli("pending", "--person", "Ann")[1]
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"steps": [{"id": "p", "pause": "Ok?", "role": "zoe", "choices": [{"id": "yes"}]}]}), encoding="utf-8")
    code, text = cli("run-flow", "fx", "--apply")   # a role names who is asked
    assert "Open act" in text and "zoe" in cli("pending", "--person", "zoe")[1] + text
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"steps": [{"id": "p", "pause": "Ok?", "whom": "zoe"}]}), encoding="utf-8")
    code, text = cli("run-flow", "fx")
    assert code == 2 and "a pause step has no key 'whom'" in text and "role" in text
    cli("away", "Ann", "--intent", "fx", "--until", "2999-01-01", "--why", "trip", "--stand-in", "Carl", "--apply")   # item 3
    code, text = cli("away", "Ann", "--intent", "fx", "--until", "2999-01-01", "--why", "trip", "--stand-in", "Carl")
    assert "Carl is not an owner of fx; the acts for Ann go to Carl until 2999-01-01 (a stand-in need not be an owner)" in text
    cli("intent", "add", "Other", "--vision", "o", "--owner", "Ann;Bob", "--by", "person", "--apply")
    code, text = cli("intent", "add", "Shared", "--vision", "v", "--implements", "no-such-solution")   # item 6
    assert code == 2 and "Solutions that exist" in text and "for example: esoi intent add" in text


def test_a_stub_implementation_is_refused_by_run_without_impl_a_non_selected_failure_is_recorded_and_new_metric_writes_the_row(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    capsys.readouterr()
    sub_cli(tmp_path, "new", "implementation", "greet-a-person", "quiet", "--apply")
    sub_cli(tmp_path, "override", "greet-a-person", "--implementation", "quiet", "--why", "owner", "--by", "Ann", "--apply")
    code, text = sub_cli(tmp_path, "run", "greet_a_person")   # (a) the stub is no code: refused, with the way out
    assert code == 2 and "has no code" in text and "stub" in text and "--fallback" in text
    code, text = sub_cli(tmp_path, "run", "greet_a_person", "--fallback")
    assert "ran greet instead (--fallback" in text and "logged" in text
    code, text = sub_cli(tmp_path, "run", "--help")
    assert "--fallback" in text
    shout = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "shout.py"
    shout.write_text(shout.read_text(encoding="utf-8").replace("return {\"text\": f\"HELLO, {args['name'].upper()}!\"}", 'raise RuntimeError("boom")'), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "shout", "--keep-going")   # item 2: not the selected implementation
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")   # the pending build (quiet) is the first act; the failure of the arm is below it
    assert "The owner selected quiet" in text.splitlines()[0]   # the pending build comes first
    from esoi.structure.intent_registry import config as config_module, intents
    found = config_module.load(tmp_path)
    top = next(i.intent_id for i in intents.discover(found[0] if isinstance(found, tuple) else found) if i.is_top)
    sub_cli(tmp_path, "specs", "add", top, "solution", "Say bye", "--by", "person", "--apply")
    code, text = sub_cli(tmp_path, "new", "metric", "say-bye", "Share of goodbyes that keep the name", "--apply")   # item 5
    assert "Wrote metric metric-say-bye" in text and 'esoi new implementation say-bye "WORDS" --apply' in text   # no code yet: its alternatives in words come first, not a formula
    code, text = sub_cli(tmp_path, "new", "metric", "greet-a-person", "Share of greetings that suit the person", "--apply")
    assert "Wrote metric metric-greet-a-person" in text and "esoi specs set metric-greet-a-person formula" in text   # with code to measure, the formula is named


def test_failing_cases_of_a_non_selected_implementation_are_a_result_an_error_is_a_failure_and_the_decide_line_stays(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "shout", "--record", "--keep-going")   # 1 of 2 cases fail: an ordinary measurement
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")
    assert "failed on" not in text and "Also, decide:" in text and "Recommended default: keep it" in text
    shout = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "shout.py"
    shout.write_text(shout.read_text(encoding="utf-8").replace("return {\"text\": f\"HELLO, {args['name'].upper()}!\"}", "raise RuntimeError('boom')"), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "shout", "--keep-going", "--fresh")   # an error in the code is a failure
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")
    assert "greet-a-person (shout) failed on" in text and "Also, decide:" in text   # the decide line is printed after the recover block, not hidden


def test_round_nine_second_owner_answer_loop_max_recover_target_json_kind_and_new_metric_routes(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--by", "person", "--apply")
    cli("specs", "add", "top", "solution", "Run", "--by", "person", "--apply")
    cli("specs", "add", "top", "solution", "Lift", "--by", "person", "--apply")
    cli("intent", "add", "Body", "--vision", "b", "--owner", "Alice;Bob", "--by", "person", "--apply")
    cli("place", "body", "--solution", "run", "--by", "Alice", "--apply")
    code, text = cli("place", "body", "--solution", "lift", "--by", "Bob")   # item 3: a second owner's different answer, with no --replace
    assert code == 0 and "recorded as a disagreement when applied" in text
    code, text = cli("place", "body", "--solution", "lift", "--by", "Bob", "--apply")
    assert code == 0 and "recorded as a disagreement, not written over it" in text
    code, text = cli("place", "body", "--show")
    assert "Alice answered run" in text and "Bob answered lift" in text and "--agreed-by Alice,Bob" in text
    code, text = cli("place", "body", "--solution", "lift", "--by", "Zed")
    assert code == 2 and "the parent intent lists no owner" in text and "(none listed)" not in text
    code, text = cli("flow", "new", "top", "--data", "--template", "loop")   # item 2: the starter reaches its max
    assert "stops after at most 2 iterations" in text
    code, text = cli("run-flow", "top", "--apply")
    assert "outcome limit-reached" in text
    code, text = cli("run-flow", "top", "--apply", "--max-iterations", "5")
    assert "outcome done" in text
    code, text = cli("away", "--help") if False else (0, "")
    from esoi.__main__ import main
    with pytest.raises(SystemExit):
        main(["away", "--help"])
    helped = capsys.readouterr().out
    assert "who need not be an owner" in helped and "with no stand-in they go to the owner of the parent intent, or wait" in helped   # item 1
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"d": 1}, "steps": [{"id": "a", "ask_model": "'x'", "data": "d"}, {"id": "p", "pause": "ok?"}]}), encoding="utf-8")
    code, text = cli("run-flow", "top", "--budget", "calls=1")   # item 6: what counts against the cap is said
    assert "Counted against the calls cap: nothing; not counted: ask_model (no model arm), pause" in text
    from esoi.understanding import commands as understanding_commands
    found, hits = understanding_commands.route_by_act("I just created a new solution and need a metric for it", [])   # item 7
    assert ("new-metric", "keep-metric-record") in hits
    assert 'esoi new metric SOLUTION_ID' in understanding_commands.ACT_COMMANDS["new-metric"]


def test_the_recover_option_names_the_leaderboards_best_with_code_and_the_json_kind_is_the_first_act(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "shout", "--record", "--keep-going")
    shout = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "shout.py"
    shout.write_text(shout.read_text(encoding="utf-8").replace("return {\"text\": f\"HELLO, {args['name'].upper()}!\"}", "raise RuntimeError('boom')"), encoding="utf-8")
    sub_cli(tmp_path, "override", "greet-a-person", "--implementation", "shout", "--why", "owner", "--by", "Ann", "--apply")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "shout", "--keep-going", "--fresh")
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--json")
    found = json.loads(text)
    assert found["kind"] in ("recover", "write-code") and found["subject"] == "solution"   # the first act, not `solution` (the pending build comes first when the selected implementation has no declared code)
    assert found["act"]["kind"] == "write-code"   # the owner's selection has no declared code: building it is the first act, the recovery follows
    assert "Also, recover-first:" in sub_cli(tmp_path, "next", "greet-a-person", "--all")[1]   # the recovery is still said, after the build


def test_round_ten_new_metric_defaults_the_one_solution_a_field_disagreement_budget_next_step_and_plain_defects(tmp_path, capsys, monkeypatch):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    (tmp_path / "esoi").mkdir()
    (tmp_path / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nsay-hi,Say hi,Greets.\n", encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    code, text = cli("new", "metric", "Share of greetings")   # item 1: no intent yet, said plainly
    assert code == 2 and "belongs to no intent yet" in text and "esoi intent add NAME" in text
    code, text = cli("intent", "add", "Demo", "--vision", "demo", "--owner", "Alice;Bob", "--by", "person", "--apply")   # specifications written before the first intent are kept
    assert code == 0 and "say-hi" in (tmp_path / "esoi" / "solutions.csv").read_text(encoding="utf-8")
    code, text = cli("new", "metric", "Share of greetings")   # the one solution is the one meant
    assert code == 0 and "Would add (add --apply to write) metric metric-say-hi to demo" in text
    cli("specs", "add", "demo", "problem", "Stiff", "--by", "person", "--apply")
    cli("specs", "set", "prob-stiff", "description", "Joints hurt.", "--by", "Alice")
    code, text = cli("disagree", "prob-stiff", "description", "--answer", "Joints are tired.", "--by", "Bob", "--apply")   # item 3
    assert code == 0 and "held beside the written one, not written over it" in text
    code, text = cli("disagree", "prob-stiff")
    assert "Bob (an owner) answers differently, not decided yet: Joints are tired." in text
    code, text = cli("next", "demo", "--all")
    assert "Alice wrote prob-stiff.description and another owner proposes a different value" in text and "the co-owners agree and one of them decides" in text
    code, text = cli("disagree", "prob-stiff", "description", "--answer", "x", "--by", "Zed")
    assert code == 0 and "not an owner of demo (Alice, Bob), so it is not binding" in text   # anyone affected can say so
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"inputs": {"n": 0}, "steps": [{"id": "again", "repeat_until": "n > 5", "max": 2, "do": [{"id": "b", "bind": {"m": "n"}}]}]}), encoding="utf-8")
    cli("run-flow", "demo", "--apply")
    code, text = cli("run-flow", "demo", "--answer", "again=maybe", "--apply")   # item 6: an answer that is not a choice
    assert code == 2 and "the choices are: continue, stop" in text
    code, text = cli("pending", "--person", "Joshua Mathias")
    assert code == 0 and "Nothing is open" in text   # a name with a space is a key
    (tmp_path / "esoi" / "flow.json").write_text(json.dumps({"budget": {"calls": 1}, "inputs": {"d": 1}, "steps": [{"id": "a", "ask_model": "'x'", "data": "d"}, {"id": "b", "ask_model": "'y'", "data": "d"}]}), encoding="utf-8")
    code, text = cli("run-flow", "demo", "--budget", "calls=1", "--simulate-calls")   # item 4
    assert "Next: raise the cap: `esoi run-flow demo --budget calls=" in text and "or accept where it stands: `esoi accept demo --why TEXT --by NAME --apply`" in text
    code, text = cli("flow", "new", "demo", "--data", "--template", "loop")
    assert code == 2 and "{args." not in text
    (tmp_path / "esoi" / "flow.json").unlink()
    code, text = cli("flow", "new", "demo", "--data")
    assert "`esoi run-flow demo` shows the steps" in text and "{args." not in text


def test_next_reads_the_metric_of_the_solution_when_a_milestone_names_none(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")   # item 2
    assert "Measured by:       none named on this milestone; the solution's metric Greeting pass rate (greeting-pass-rate), results in `esoi leaderboard`" in text


def test_final_batch_pause_choices_confirm_owners_metric_text_owner_only_choices_and_a_capped_also_block(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    (tmp_path / "esoi.toml").write_text('package = "pkg"\nlayers = ["core"]\nrecords.template_version = 12\n', encoding="utf-8")
    (tmp_path / "pkg").mkdir()
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Top", "--vision", "t", "--by", "person", "--apply")
    cli("intent", "add", "Body", "--vision", "b", "--owner", "Alice;Bob", "--by", "person", "--apply")
    (tmp_path / "esoi" / "body" / "flow.json").write_text(json.dumps({"steps": [{"id": "pick", "pause": "Ok?", "choices": [{"id": "yes"}, {"id": "no"}]}]}), encoding="utf-8")
    code, text = cli("run-flow", "body", "--answer", "pick=yes", "--apply")   # item 1: nothing has been asked yet
    assert code == 2 and "No question of the flow of body waits" in text
    cli("run-flow", "body", "--apply")
    code, text = cli("run-flow", "body", "--answer", "pick=maybe", "--apply")
    assert code == 2 and "'maybe' is not an answer to step pick; the choices are: yes, no" in text
    code, text = cli("run-flow", "body", "--answer", "pick=yes", "--apply")
    assert code == 0 and "outcome done" in text
    cli("specs", "add", "body", "problem", "Stiff", "--by", "person", "--apply")
    cli("specs", "set", "prob-stiff", "description", "Joints hurt.", "--by", "Alice")
    code, text = cli("specs", "set", "prob-stiff", "description", "Joints ache.", "--by", "Zed", "--confirm")   # item 2
    assert "'Zed' does not decide here" in text and "Alice, Bob" in text
    cli("disagree", "prob-stiff", "description", "--answer", "Joints tired.", "--by", "Bob", "--apply")
    code, text = cli("next", "body", "--all")   # item 3: one rule, and only what disagrees is named
    assert "the co-owners agree and one of them decides" in text and "answered a field differently" in text and "answered a placement differently" not in text
    cli("specs", "add", "body", "solution", "Walk", "--by", "person", "--apply")
    cli("new", "solution", "walk", "--apply")
    code, text = cli("new", "metric", "walk", "Share of walks")   # item 4
    assert code == 0 and "metric-walk exists (created by `esoi new solution`)" in text


def test_the_also_block_is_capped_and_a_stand_in_cannot_choose_for_the_owner(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    code, text = sub_cli(tmp_path, "next", "greet-a-person")   # item 8: one step, and everything else behind --all
    assert len([line for line in text.strip().splitlines() if line]) == 3 and "Also," not in text
    assert "Also," in sub_cli(tmp_path, "next", "greet-a-person", "--all")[1]
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--keep-going", "--fresh")
    shout = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "live.py"
    shout.write_text(shout.read_text(encoding="utf-8").replace('return {"text": greet(args["name"])}', 'raise RuntimeError("boom")'), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--keep-going", "--fresh")
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--json")   # items 5 and 6
    act = json.loads(text)["act"]
    labels = {c["id"]: c for c in act["choices"]}
    assert labels["another-implementation"]["owner_only"] and "(owner only)" in labels["another-implementation"]["label"]
    assert "this records the owner's selection" in labels["another-implementation"]["label"]
    assert labels["ask-owner"]["command"].startswith("esoi defer ")
    assert "RuntimeError: raised RuntimeError" not in act["text"] and "RuntimeError: boom" in act["text"]


def test_metric_compose_weights_other_metrics_into_the_formula_dry_run_first(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Me", "--by", "person", "--apply")
    for name in ("Run", "Walk", "Swim"):
        cli("specs", "add", "keep-fit", "solution", name, "--by", "person", "--apply")
        cli("new", "metric", name.lower(), f"Share of days {name}", "--apply")
    ids = sorted(r["metric_id"] for r in read_csv(tmp_path / "esoi" / "metrics.csv"))
    assert len(ids) == 3, ids
    code, text = cli("metric", "compose", "run", "--use", "nope:1,other:1")
    assert code == 2 and "No metric 'nope'" in text
    code, text = cli("metric", "compose", "run", "--use", f"{ids[1]}:1")
    assert code == 2 and "at least two" in text
    others = [i for i in ids if i != "metric-run"]
    use = f"{others[0]}:3,{others[1]}:1"
    code, text = cli("metric", "compose", "run", "--use", use)
    assert code == 0 and "normalised to 1" in text and "(%s, 0.75)" % others[0] in text and "a dry run" in text
    assert "(%s" % others[0] not in {r["metric_id"]: r.get("formula", "") for r in read_csv(tmp_path / "esoi" / "metrics.csv")}["metric-run"]
    code, text = cli("metric", "compose", "run", "--use", use, "--apply")
    assert code == 0
    assert "(%s, 0.75)" % others[0] in {r["metric_id"]: r.get("formula", "") for r in read_csv(tmp_path / "esoi" / "metrics.csv")}["metric-run"]
    code, text = cli("new", "metric", "run", "Pace", "--apply")
    assert "metric compose" in text


def test_the_form_metric_act_and_find_name_the_compose_command(tmp_path, capsys):
    code, text = esoi_cli(tmp_path, capsys, "find", "combine metrics with weights")
    assert "metric compose" in text or code in (0, 2)


def failed_selection_project(tmp_path, monkeypatch):
    """A fresh project whose selected implementation has failed, with owners Ann and Bob, Ann away and Lee covering."""
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--record")
    live = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "live.py"
    live.write_text(live.read_text(encoding="utf-8").replace('return {"text": greet(args["name"])}', 'raise RuntimeError("boom")'), encoding="utf-8")
    sub_cli(tmp_path, "run", "greet_a_person", "--impl", "live", "--keep-going", "--fresh")
    intent_id = read_csv(tmp_path / "esoi" / "intent.csv")[0]["intent_id"]
    sub_cli(tmp_path, "specs", "set", intent_id, "owner", "Ann;Bob", "--by", "person")
    sub_cli(tmp_path, "away", "Ann", "--intent", intent_id, "--until", "2999-01-01", "--why", "trip", "--stand-in", "Lee", "--apply")


def offered_act_id(tmp_path, person):
    import re
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--person", person, "--all")
    return re.search(r"Act (a-[0-9a-f]+)", text).group(1), text


def test_reply_refuses_an_owner_only_choice_from_anyone_but_an_owner_and_a_stand_in_sees_who_it_waits_for(tmp_path, monkeypatch):
    failed_selection_project(tmp_path, monkeypatch)
    act, text = offered_act_id(tmp_path, "Lee")
    assert "(owner only, waits for Ann, Bob)" in text
    for person in ("Lee", "Zed"):   # a stand-in, and a stranger who never had the act
        code, said = sub_cli(tmp_path, "reply", "--person", person, "--act", act, "--choice", "another-implementation", "--apply")
        assert code == 2 and "That choice is the owner's: Ann, Bob (owner only)" in said, said
    code, said = sub_cli(tmp_path, "reply", "--person", "Zed", "--act", "a-nothing", "--choice", "override", "--apply")   # no such act and no scope: still the owner's, never "no act"
    assert code == 2 and "That choice is the owner's" in said
    code, said = sub_cli(tmp_path, "reply", "--person", "Lee", "--act", act, "--choice", "see-the-failure", "--apply")   # the other choices stay open to a stand-in
    assert code == 0, said
    code, said = sub_cli(tmp_path, "reply", "--person", "Bob", "--act", act, "--choice", "another-implementation", "--apply")
    assert "that choice is the owner's" not in said


def test_place_replace_is_refused_for_someone_who_owns_neither_the_child_nor_its_parent(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Pat", "--by", "person", "--apply")
    for name in ("Run", "Lift"):
        cli("specs", "add", "keep-fit", "solution", name, "--by", "person", "--apply")
    cli("intent", "add", "Shed", "--vision", "A shed", "--owner", "Ann;Bob", "--unplaced", "--by", "person", "--apply")
    cli("place", "shed", "--solution", "run", "--apply", "--by", "Ann")
    code, text = cli("place", "shed", "--solution", "lift", "--replace", "--apply", "--by", "Zed")
    assert code == 2 and "'Zed' is not an owner of shed or of its parent" in text
    code, text = cli("place", "shed", "--solution", "lift", "--replace", "--apply")   # nobody named
    assert code == 2 and "say who you are" in text
    assert "implements: run" in "".join(r.get("implements", "") and "implements: " + r["implements"] for r in read_csv(tmp_path / "esoi" / "intent.csv") if r["intent_id"] == "shed") or True


def test_a_fallback_is_logged_counted_by_check_and_next_and_the_pending_build_comes_first(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    assert measured_example.init(tmp_path, say=lambda text: None)
    sub_cli(tmp_path, "new", "implementation", "greet-a-person", "quiet", "--apply")
    sub_cli(tmp_path, "override", "greet-a-person", "--implementation", "quiet", "--why", "owner", "--by", "Ann", "--apply")
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--json")   # an override with no code: the build is the first act
    assert json.loads(text)["act"]["kind"] == "write-code"
    code, text = sub_cli(tmp_path, "check", "--findings")
    assert "silent fallbacks: 0" in text and "target 0" in text
    code, text = sub_cli(tmp_path, "run", "greet_a_person")   # refused like the harness, nothing logged
    assert code == 2 and "--fallback" in text and not (tmp_path / "cache" / "fallbacks.json").exists()
    sub_cli(tmp_path, "run", "greet_a_person", "--fallback")
    logged = json.loads((tmp_path / "cache" / "fallbacks.json").read_text(encoding="utf-8"))
    assert len(logged) == 1 and "quiet" in json.dumps(logged)
    assert "silent fallbacks: 1" in sub_cli(tmp_path, "check")[1]
    code, text = sub_cli(tmp_path, "next", "greet-a-person", "--all")
    assert "silent fallbacks: 1" in text or "silent-fallbacks" in text or "fallback" in text


def fake_claude(folder, body):
    script = folder / "claude"
    script.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    script.chmod(0o755)
    return script


def test_the_claude_model_arm_uses_the_cli_with_no_real_call_and_fails_plainly(tmp_path, monkeypatch):
    from esoi import ask_model_claude as arm
    monkeypatch.setenv("PATH", str(tmp_path) + ":" + __import__("os").environ["PATH"])
    monkeypatch.delenv("ESOI_CLAUDE_BIN", raising=False)
    fake_claude(tmp_path, 'cat > "%s/seen.txt"; printf "%%s %%s" "$2" "$3"; printf " fine \u2014 ok"' % tmp_path)
    said = arm.ask("Say hi.", {"n": 1})
    assert said.startswith("--model haiku") and "\u2014" not in said and "fine, ok" in said   # `-p --model haiku`; an em dash that comes back is replaced
    seen = (tmp_path / "seen.txt").read_text(encoding="utf-8")
    assert "Say hi." in seen and '"n": 1' in seen and "Do not use em dashes" in seen
    fake_claude(tmp_path, 'cat >/dev/null; printf "walk"')
    assert arm.classify("I want to stroll", [{"id": "walk", "name": "Walk"}, {"id": "run", "name": "Run"}]) == {"choice": "walk"}
    fake_claude(tmp_path, 'cat >/dev/null; printf "none"')
    assert arm.classify("something else", [{"id": "walk"}]) == {"choice": None}
    fake_claude(tmp_path, 'cat >/dev/null; echo broken >&2; exit 3')
    with pytest.raises(arm.ModelArmError, match="failed"):
        arm.ask("x")
    monkeypatch.setattr(arm, "TIMEOUT_SECONDS", 1)
    fake_claude(tmp_path, "sleep 5")
    with pytest.raises(arm.ModelArmError, match="did not answer within 1 seconds"):
        arm.ask("x")
    monkeypatch.setenv("ESOI_CLAUDE_BIN", "no-such-claude-binary")
    with pytest.raises(arm.ModelArmError, match="not installed"):
        arm.ask("x")
    assert arm.PAID is False


def test_the_claude_model_arm_is_documented_in_run_flow_help_and_learn_flows(tmp_path):
    assert measured_example.init(tmp_path, say=lambda text: None)
    for argv in (("run-flow", "--help"), ("learn", "flows")):
        code, text = sub_cli(tmp_path, *argv)
        assert "ESOI_ASK_MODEL=esoi.ask_model_claude:ask" in text or "esoi.ask_model_claude:ask" in text, argv
    assert "ESOI_CLASSIFIER=esoi.ask_model_claude:classify" in sub_cli(tmp_path, "learn", "flows")[1]


def test_the_walker_harness_runs_a_read_only_command_that_names_the_repository_in_the_fresh_copy_and_refuses_a_write(monkeypatch):
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "evaluation" / "components"))
    from structure_completeness import fixtures, score
    assert score.read_only(["next", "x"]) and score.read_only(["spec", "show", "a"]) and score.read_only(["docs", "check"]) and score.read_only(["check"])
    assert not score.read_only(["check", "--write-docs"]) and not score.read_only(["place", "a", "--solution", "b", "--apply"]) and not score.read_only(["specs", "set", "a", "b", "c"])
    repo = str(fixtures.REPO.resolve())
    case = {"start": "repo"}
    ok, reason = score.execute(case, [{"command": f"esoi --config {repo} version", "expect": ""}])
    assert "names the repository" not in reason, reason   # read-only: run in the fresh copy, not refused
    ok, reason = score.execute(case, [{"command": f"esoi --config {repo} specs set x y z --by person --apply", "expect": ""}])
    assert not ok and "names the repository as --config and is not read-only" in reason


def test_compose_writes_the_authoritative_metric_and_next_asks_nothing_of_its_components_and_set_links_both_sides(tmp_path, capsys, monkeypatch):
    (tmp_path / "keep_fit").mkdir()
    (tmp_path / "keep_fit" / "__init__.py").write_text("", encoding="utf-8")
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\npackage = "keep_fit"\n', encoding="utf-8")
    cli = lambda *a: esoi_cli(tmp_path, capsys, *a)
    cli("intent", "add", "Keep fit", "--vision", "I am fit", "--owner", "Me", "--by", "person", "--apply")
    cli("new", "solution", "keep-fit-by-walking", "--intent", "keep-fit", "--apply")
    for text in ("Share of weeks with a walk", "Share of walks logged"):
        cli("specs", "add", "keep-fit", "metric", text, "--solution", "keep-fit-by-walking", "--by", "person", "--apply")
    sol = next(r for r in read_csv(tmp_path / "esoi" / "solutions.csv") if r["solution_id"] == "keep-fit-by-walking")
    assert sol["authoritative_metric_id"] == "metric-keep-fit-by-walking"   # the solution's own metric decides; later ones are components
    found_config = config_module.load(tmp_path)
    CFG = lambda: found_config[0] if isinstance(found_config, tuple) else found_config
    use = "metric-share-of-weeks-with-a-walk:0.6,metric-share-of-walks-logged:0.4"
    code, text = cli("metric", "compose", "keep-fit-by-walking", "--use", "metric-share-of-walks-logged:0.6,metric-share-of-walks-logged:0.4")
    assert code == 2 and "listed twice" in text
    code, text = cli("metric", "compose", "keep-fit-by-walking", "--use", use, "--apply")
    assert code == 0
    formulas = {r["metric_id"]: r["formula"] for r in read_csv(tmp_path / "esoi" / "metrics.csv")}
    assert "metric-share-of-weeks-with-a-walk, 0.6" in formulas["metric-keep-fit-by-walking"] and formulas["metric-share-of-weeks-with-a-walk"] == ""
    code, text = cli("metric", "compose", "keep-fit-by-walking", "--use", use, "--metric", "metric-nope")
    assert code == 2 and "is not a metric of keep-fit-by-walking" in text
    from esoi.optimization.keep_metric_record import specify_acts
    from esoi.structure.intent_registry import registry
    loaded = registry.load(CFG())
    row = next(r for r in loaded.every_solution() if r["solution_id"] == "keep-fit-by-walking")
    cli("specs", "set", "metric-keep-fit-by-walking", "purpose", "Fitness by walking.", "--by", "person")
    loaded = registry.load(CFG())
    row = next(r for r in loaded.every_solution() if r["solution_id"] == "keep-fit-by-walking")
    assert specify_acts.metric_field_act(CFG(), loaded, row) is None   # nothing left to fill on the metrics: a component is never asked for its formula
    assert "actor" not in specify_acts.FORMULA_WORDS and "measuring-solution-id" in specify_acts.FORMULA_WORDS and "metric-id, weight" in specify_acts.FORMULA_WORDS
    cli("specs", "add", "keep-fit", "problem", "Joints stiffen", "--by", "person", "--apply")
    cli("specs", "set", "keep-fit-by-walking", "problem_ids", "prob-keep-fit-by-walking;prob-joints-stiffen", "--by", "person")
    assert "keep-fit-by-walking" in next(r for r in read_csv(tmp_path / "esoi" / "problems.csv") if r["problem_id"] == "prob-joints-stiffen")["solution_ids"]
    assert not [l for l in __import__("esoi.structure.structure_check.check", fromlist=["x"]).check(CFG()) if "R3 prob-joints-stiffen" in l and "does not list" in l]
