"""``esoi.run`` serves a repeated identical call from the kept output and recomputes when the input changes."""
from pathlib import Path

import esoi
from esoi.runtime.assemble_by_name import entry

ROOT = Path(__file__).resolve().parents[3]


def test_a_second_identical_run_is_kept_and_a_changed_input_runs_again(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    monkeypatch.delenv("ESOI_REUSE", raising=False)
    first = esoi.run("esoi-behaviour-judge", str(ROOT))
    assert entry.LAST["reused"] is False
    assert esoi.run("esoi-behaviour-judge", str(ROOT)) == first and entry.LAST["reused"] is True
    other = tmp_path / "project"
    (other / "evaluation" / "components" / "judge_esoi_behaviour").mkdir(parents=True)
    (other / "esoi.toml").write_text('package = "x"\nevaluation_dir = "evaluation/components"\n', encoding="utf-8")
    (other / "evaluation" / "components" / "judge_esoi_behaviour" / "cases.csv").write_text("id\na\n", encoding="utf-8")
    assert esoi.run("esoi-behaviour-judge", str(other)) != first and entry.LAST["reused"] is False
    monkeypatch.setenv("ESOI_REUSE", "never")
    esoi.run("esoi-behaviour-judge", str(ROOT))
    assert entry.LAST["reused"] is False
