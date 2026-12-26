"""Per-case gates: a case marked ``gate`` fails the run, bars the arm from selection and promotion, and is named by id."""
import csv
import datetime
import importlib
from types import SimpleNamespace

from esoi.optimization.leaderboard import board_report, cascade_stages, gate_cases, stage_standings, tiers
from esoi.optimization.measurement_harness import case_loading, component_folder, per_case_log, run_component
from esoi.optimization.promote_the_winner import promote
from esoi.structure.intent_registry.config import Config

TODAY = datetime.date(2026, 12, 16)
BUILD = 'def build(meter):\n    def run(kind, args):\n        meter.record()\n        return {"n": args["n"]}\n    return run\n'


def make(tmp_path, name, cases):
    comp = tmp_path / "evaluation" / "components" / name
    (comp / "impls").mkdir(parents=True)
    for init in (comp / "__init__.py", comp / "impls" / "__init__.py"):
        init.write_text("")
    (comp / "score.py").write_text("from esoi import expect\n\n\ndef score_case(fn, case):\n    return expect.score_kind_case(fn, case)\n")
    (comp / "impls" / "live.py").write_text(BUILD)
    (comp / "cases.json").write_text(cases)
    return Config(root=tmp_path, package="nopkg")


def case(cid, n, ok=True, gate=False):
    gated = ', "gate": true' if gate else ""
    return f'{{"id": "{cid}", "kind": "k", "args": {{"n": {n}}}, "expect": {{"eq": {{"n": {n if ok else n + 1}}}}}{gated}}}'


def run(tmp_path, name, cases, extra=()):
    cfg = make(tmp_path, name, "[" + ",".join(cases) + "]")
    component_folder.prepare_path(cfg)
    score = importlib.import_module(f"{name}.score")
    lines = []
    summary, rows = run_component.run_component(name, score.score_case, ["--impl", "live", "--record", "--keep-going", *extra], cfg, lines.append)
    return cfg, summary, lines


def row(**kwargs):
    return dict(dict(component="c", impl="a", passed="9", cases="10", date="2026-12-15", cases_sha="x", git_sha="s1", heldout="0/0", model_calls="0",
                     tokens_in="0", tokens_out="0", cost_usd="0", seconds="1", sample="", model="none"), **kwargs)


def test_a_gate_is_a_true_or_yes_case_field():
    assert gate_cases.is_gate({"gate": True}) and gate_cases.is_gate({"gate": "Yes"}) and gate_cases.is_gate({"gate": "1"})
    assert not gate_cases.is_gate({}) and not gate_cases.is_gate({"gate": False}) and not gate_cases.is_gate({"gate": ""}) and not gate_cases.is_gate({"gate": "no"})


def test_a_failed_gate_case_fails_the_run_whatever_the_pass_rate_and_is_recorded_by_id(tmp_path):
    cases = [case(f"c{i}", i) for i in range(8)] + [case("g1", 1, ok=False, gate=True), case("g2", 2, gate=True)]
    cfg, summary, lines = run(tmp_path, "gate_fail", cases)
    assert summary["passed"] == 9 and summary["cases"] == 10   # 90% pass rate
    assert summary["gate_failed"] == "g1" and summary["gates"] == "2/2"
    assert any("GATE FAILED: g1" in line for line in lines)
    written = list(csv.DictReader(cfg.results_path.open()))[0]
    assert written["gate_failed"] == "g1" and written["gates"] == "2/2"
    per = {r["case_id"]: r for r in per_case_log.read_per_case(cfg)}
    assert per["g1"]["gate"] == "yes" and per["g2"]["gate"] == "yes" and per["c0"]["gate"] == "" and per["g1"]["ok"] == "0"


def test_a_set_without_gate_cases_records_neither_column_and_a_sample_that_skips_gates_says_so(tmp_path):
    cfg, summary, lines = run(tmp_path, "gate_none", [case("a", 1), case("b", 2)])
    assert "gates" not in summary and "gate_failed" not in summary and "gates" not in list(csv.DictReader(cfg.results_path.open()))[0]
    cases = [case("a", 1), case("b", 2), case("g1", 3, gate=True)]
    cfg, summary, lines = run(tmp_path / "s", "gate_only", cases, ["--only", "a"])
    assert summary["gates"] == "0/1" and summary["gate_failed"] == "" and gate_cases.not_run(summary) == (0, 1)
    assert any("only 0 of 1 gate cases were run" in line for line in lines)


def test_a_sheet_gate_cell_marks_a_gate_case(tmp_path):
    comp = tmp_path / "evaluation" / "components" / "gate_sheet"
    comp.mkdir(parents=True)
    (comp / "__init__.py").write_text("")
    (comp / "score.py").write_text("")
    (comp / "cases.csv").write_text("id,heldout,gate\na,no,\nb,TRUE,Y\n")
    found = case_loading.written_cases("gate_sheet", Config(root=tmp_path, package="nopkg"))
    assert [(c["id"], c["gate"], c["heldout"]) for c in found] == [("a", False, False), ("b", True, True)]


def test_slices_and_pools_carry_the_failed_gate_cases():
    assert gate_cases.fields([{"id": "a"}], [{"id": "a"}], [{"ok": True}]) == {}
    assert gate_cases.union([row(gates="3/3", gate_failed=""), row(gates="2/3", gate_failed="g2;g1"), row(gates="3/3", gate_failed="g1")]) == {"gate_failed": "g2;g1", "gates": "2/3"}
    assert gate_cases.union([row(), row()]) == {}
    pooled = stage_standings.pooled_row([row(gates="2/2", gate_failed=""), row(gates="2/2", gate_failed="g1")])
    assert gate_cases.failed_ids(pooled) == ["g1"]
    assert gate_cases.why_failed(row(gate_failed="g1;g2")) == "failed gate cases g1, g2" and gate_cases.why_failed(row(gate_failed="g1")) == "failed gate case g1"


def stages_of(cell):
    found, errors = cascade_stages.parse(f"whole [sample=full | real=yes | {cell}]")
    assert errors == []
    return found


def fresh(r):
    return ""


def test_a_stage_gate_and_the_cascade_fail_on_a_gate_case_even_at_a_competitive_stage():
    stage = stages_of("gate=competitive")[0]
    assert stage_standings.gate_met(stage, row(), None)[0]
    met, why = stage_standings.gate_met(stage, row(gate_failed="g1"), None)
    assert not met and why == "failed gate case g1"


def test_decide_makes_an_arm_that_failed_a_gate_case_unselectable_and_names_it():
    stages = stages_of("gate=competitive")
    rows = {"best": row(impl="best", passed="10", gates="2/2", gate_failed="g2"), "next": row(impl="next", passed="9", gates="2/2", gate_failed="")}
    standing = stage_standings.standings(stages, {i: [dict(r, impl=i)] for i, r in rows.items()}, TODAY, fresh)
    found = stage_standings.decide(stages, standing)
    assert found.winner == "next" and found.leader == "next"
    assert any("best is not selectable" in n and "failed gate case g2" in n for n in found.notes)
    every = stage_standings.decide(stages, stage_standings.standings(stages, {"best": [dict(rows["best"])]}, TODAY, fresh))
    assert every.winner == "" and any("no arm passes every gate case" in n for n in every.notes)


def test_the_board_names_the_failed_gate_cases_by_id():
    lines = board_report.format_rows({"a": row(impl="a", gate_failed="g1;g3"), "b": row(impl="b", passed="8")}, "b")
    assert any("GATE FAILED: g1, g3" in line for line in lines) and sum("GATE FAILED" in line for line in lines) == 1


def test_a_tier_stage_with_an_absolute_bar_is_not_passed_by_a_failed_gate_case():
    stages = stages_of("gate=all-pass")
    standing = stage_standings.standings(stages, {"a": [row(passed="10")], "b": [row(passed="10", gate_failed="g1")]}, TODAY, fresh)
    cascade = SimpleNamespace(stages=stages, standing=standing, stopped={})
    assert tiers.bar_passed(cascade, "a", 0) == (True, "")
    assert tiers.bar_passed(cascade, "b", 0) == (False, "failed gate case g1")


def test_promotion_is_blocked_for_an_arm_that_failed_or_did_not_run_a_gate_case():
    subject = SimpleNamespace(current="old", stale_reason=lambda r: "", table={}, solution={"solution_id": "s"})
    choice = SimpleNamespace(winner="new", claim_policy=SimpleNamespace(require_stage=""))
    own = row(impl="old")
    assert promote.block_reason(subject, choice, own, row(impl="new", gates="2/2", gate_failed="")) == ""
    assert promote.block_reason(subject, choice, own, row(impl="new")) == ""
    assert promote.block_reason(subject, choice, own, row(impl="new", gates="2/2", gate_failed="g2")) == "new cannot be promoted: failed gate case g2"
    assert promote.block_reason(subject, choice, own, row(impl="new", gates="1/2", gate_failed="")) == "new cannot be promoted: only 1 of 2 gate cases were run"
