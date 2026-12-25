"""``esoi.run`` serves a repeated identical call from the kept output and recomputes when the input changes."""
from pathlib import Path

import esoi
from esoi.runtime.assemble_by_name import entry

ROOT = Path(__file__).resolve().parents[3]


def test_a_second_identical_run_is_kept_and_a_changed_input_runs_again(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    monkeypatch.delenv("ESOI_REUSE", raising=False)
    asked = {"out": {"n": 1}, "expect": {"eq": {"n": 1}}}   # its answer depends only on what it is given
    first = esoi.run("scripted-check", asked)
    assert entry.LAST["reused"] is False
    assert esoi.run("scripted-check", asked) == first and entry.LAST["reused"] is True
    assert esoi.run("scripted-check", {**asked, "out": {"n": 2}}) != first and entry.LAST["reused"] is False


def test_an_answer_that_rests_on_files_is_worked_out_each_time(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    monkeypatch.delenv("ESOI_REUSE", raising=False)
    first = esoi.run("esoi-behaviour-judge", str(ROOT))
    assert esoi.run("esoi-behaviour-judge", str(ROOT)) == first and entry.LAST["reused"] is False
    other = tmp_path / "project"
    (other / "evaluation" / "components" / "judge_esoi_behaviour").mkdir(parents=True)
    (other / "esoi.toml").write_text('package = "x"\nevaluation_dir = "evaluation/components"\n', encoding="utf-8")
    (other / "evaluation" / "components" / "judge_esoi_behaviour" / "cases.csv").write_text("id\na\n", encoding="utf-8")
    assert esoi.run("esoi-behaviour-judge", str(other)) != first and entry.LAST["reused"] is False
    monkeypatch.setenv("ESOI_REUSE", "never")
    esoi.run("esoi-behaviour-judge", str(ROOT))
    assert entry.LAST["reused"] is False


def acting(tmp_path, monkeypatch, name, **declared):
    """A solution whose arm counts its runs, reached through the one-line entry."""
    from esoi.runtime.implementation_selection import declare
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    monkeypatch.delenv("ESOI_REUSE", raising=False)
    runs = []

    class Entry:
        kind, entry, keep = "event", "apply", declared.get("keep", "always")

    class Arm:
        def apply(self, change):
            runs.append(change)
            return {"status": "applied" if len(runs) == 1 else "already there"}

    def call(options):
        arm = Arm()
        return entry.kept_answer(name, Entry, {"edit": 1}, {}, options, {}, lambda: arm.apply, lambda: arm.apply({"edit": 1}))
    assert declare.solution("a-solution-that-is-only-declared", scope="tests-kept-run", keep="never")(lambda x: x)
    return call, runs


class SameAddress:
    """Two clients whose text is the same, as two objects given one address in memory one after the other."""

    def __str__(self):
        return "<Client object at 0x7f00>"
    __repr__ = __str__


def test_a_call_that_holds_an_object_always_runs_since_only_its_address_names_it(tmp_path, monkeypatch):
    call, runs = acting(tmp_path, monkeypatch, "write-through-a-client")
    assert call({"client": SameAddress()})["status"] == "applied"
    assert call({"client": SameAddress()})["status"] == "already there" and len(runs) == 2 and entry.LAST["reused"] is False
    assert call({"url": "u"}) and call({"url": "u"}) and len(runs) == 3 and entry.LAST["reused"] is True       # plain data is still kept


def test_a_solution_that_changes_something_is_never_answered_from_a_kept_output(tmp_path, monkeypatch):
    call, runs = acting(tmp_path, monkeypatch, "write-with-plain-options", keep="never")
    assert call({"url": "u"})["status"] == "applied" and call({"url": "u"})["status"] == "already there" and len(runs) == 2


def test_a_run_finds_the_specification_folders_once_however_many_solutions_it_judges(monkeypatch):
    from pathlib import Path

    from esoi.runtime.assemble_by_name import packaged_specs
    from esoi.structure.intent_registry import intents
    found, located = [], intents.located
    monkeypatch.setattr(intents, "located", lambda config: found.append(1) or located(config))
    packaged_specs.read_specs(Path(__file__).resolve().parents[3])
    assert len(found) == 1, f"the folders were searched {len(found)} times; each search reads the whole tree"
