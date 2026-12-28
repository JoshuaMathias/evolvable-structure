"""``esoi run`` refuses the cases of a tier while an earlier stage of the component's metric has not passed."""
import importlib

import pytest

from esoi.optimization.measurement_harness import component_folder, run_command, run_component, run_errors
from esoi.optimization.when_metrics_are_run import run_log
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_provenance, stale_reasons
from esoi.structure.intent_registry import tables
from esoi.structure.intent_registry.config import Config

BUILD = ('def build(meter):\n    def run(kind, args):\n        meter.record()\n        return {"n": args["n"] if args["n"] != '
         'int(__import__("os").environ.get("ESOI_TEST_BAD", "0")) else 0}\n    return run\n')
CASCADE = ("unit [sample=full | real=no | gate=all-pass] > one [only:CHK-1 | real=yes | gate=all-pass] > "
           "overall [only:OVR-* | real=yes | min-pass-rate=0.5] > breadth [only:BRD-* | real=yes | gate=all-pass]")
CASCADE = CASCADE.replace("[only:", "[sample=only:")
IDS = ["CHK-1", "OVR-1", "OVR-2", "BRD-1", "BRD-2"]


def make(tmp_path, monkeypatch, name, cascade=CASCADE):
    monkeypatch.delenv("ESOI_TEST_BAD", raising=False)
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setattr(stale_reasons, "code_reason", lambda *a, **k: "")
    comp = tmp_path / "evaluation" / "components" / name
    (comp / "impls").mkdir(parents=True)
    for init in (comp / "__init__.py", comp / "impls" / "__init__.py"):
        init.write_text("")
    (comp / "score.py").write_text("from esoi import expect\n\n\ndef score_case(fn, case):\n    return expect.score_kind_case(fn, case)\n")
    (comp / "impls" / "live.py").write_text(BUILD)
    cases = ",".join(f'{{"id": "{cid}", "kind": "k", "args": {{"n": {i}}}, "expect": {{"eq": {{"n": {i}}}}}}}' for i, cid in enumerate(IDS, 1))
    (comp / "cases.json").write_text(f"[{cases}]")
    cfg = Config(root=tmp_path, package="nopkg")
    cfg.paid_arms.append(f"{name}/live")
    cfg.structure.mkdir(parents=True, exist_ok=True)
    tables.write_csv(cfg.structure / "metrics.csv", ["metric_id", "command", "cascading_conditionals"],
                     [dict(metric_id="m-tiers", command=f"esoi run {name} --impl live", cascading_conditionals=cascade)])
    component_folder.prepare_path(cfg)
    return cfg, importlib.import_module(f"{name}.score").score_case


def run(cfg, score, name, *flags):
    lines = []
    summary, rows = run_component.run_component(name, score, ["--impl", "live", *flags], cfg, lines.append)
    return summary, [r["id"] for r in rows], lines


def refused(cfg, score, name, *flags):
    with pytest.raises(run_errors.TierNotReached) as caught:
        run(cfg, score, name, *flags)
    return str(caught.value)


def test_named_cases_of_a_later_tier_are_refused_before_anything_starts(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, monkeypatch, "to_named")
    for flags in (("--only", "BRD-*"), ("--only", "BRD-2"), ("--only", "CHK-1"), ("--only", "OVR-1,BRD-1", "--record"), ("--sample", "4")):
        why = refused(cfg, score, "to_named", *flags)
        assert "stopped at unit (tier 2): not run" in why and "running cannot pass it" in why   # a model-calling arm and a real=no stage
    assert not run_log.read(cfg.root / cfg.runs_log)   # nothing started


def test_each_tier_opens_the_next_and_a_part_of_a_lower_tier_is_that_tier(tmp_path, monkeypatch):
    cascade = CASCADE.replace("unit [sample=full | real=no | gate=all-pass] > ", "")
    cfg, score = make(tmp_path, monkeypatch, "to_open", cascade)
    why = refused(cfg, score, "to_open", "--only", "BRD-*", "--max-calls", "9")
    assert "these cases are tier" in why and "`esoi run to_open --impl live --only 'CHK-1' --max-calls N --record`" in why
    run(cfg, score, "to_open", "--only", "CHK-1", "--record")
    why = refused(cfg, score, "to_open", "--only", "BRD-1")
    assert "overall (tier 4): not run" in why and "--only 'OVR-*' --record" in why
    assert run(cfg, score, "to_open", "--only", "OVR-2")[1] == ["OVR-2"]      # a named part of the tier in hand
    run(cfg, score, "to_open", "--only", "OVR-*", "--record")
    assert run(cfg, score, "to_open", "--only", "BRD-*")[1] == ["BRD-1", "BRD-2"]
    assert run(cfg, score, "to_open", "--only", "CHK-1", "--record")[1] == ["CHK-1"]   # a lower tier stays open


def test_the_plain_command_does_not_move_on_until_the_tier_is_recorded(tmp_path, monkeypatch):
    cascade = CASCADE.replace("unit [sample=full | real=no | gate=all-pass] > ", "")
    cfg, score = make(tmp_path, monkeypatch, "to_plain", cascade)
    assert run(cfg, score, "to_plain")[1] == ["CHK-1"]
    assert "--only 'CHK-1' --record" in refused(cfg, score, "to_plain")


def test_force_needs_a_reason_and_records_it(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, monkeypatch, "to_force")
    with pytest.raises(run_errors.RunError, match="--force needs a reason"):
        run(cfg, score, "to_force", "--only", "BRD-*", "--force", "  ")
    summary, ids, lines = run(cfg, score, "to_force", "--only", "BRD-*", "--force", "skip-a-tier: looking at one failure")
    assert ids == ["BRD-1", "BRD-2"] and "forced past tier order: looking at one failure" in summary["details"]
    assert any(line.startswith("Forced past tier order") for line in lines)


def test_a_free_stage_on_the_full_set_stays_runnable(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, monkeypatch, "to_free")
    cfg.paid_arms.clear()
    (cfg.evaluation / "to_free" / "impls" / "live.py").write_text(BUILD.replace("        meter.record()\n", ""))   # an arm with no model
    assert run(cfg, score, "to_free", "--only", "BRD-1")[1] == ["BRD-1"]     # a part of the free stage in hand
    assert len(run(cfg, score, "to_free", "--record")[1]) == 5
    assert "one (tier 4): not run" in refused(cfg, score, "to_free", "--only", "BRD-1")


def test_the_command_line_refuses_without_recording_a_failure(tmp_path, monkeypatch):
    cfg, _ = make(tmp_path, monkeypatch, "to_cli")
    failures, lines = [], []
    monkeypatch.setattr(run_command, "record_run_failure", lambda *a: failures.append(a))
    assert run_command.run_cli(["to_cli", "--impl", "live", "--only", "BRD-*"], cfg, lines.append) == 2
    assert not failures and "is not run: these cases are tier" in lines[-1] and "\n" not in lines[-1]
