"""A solution's choice is kept between calls and given up as soon as something it was decided from changes."""
import pytest

from esoi.runtime.implementation_selection import declare, selection_registry, settled_choice


@pytest.fixture
def greet(tmp_path, monkeypatch):
    (tmp_path / "esoi").mkdir()
    (tmp_path / "esoi.toml").write_text('package = "settledpkg"\n')
    (tmp_path / "esoi/intent.csv").write_text("intent_id,name\nsettledpkg,S\n")
    (tmp_path / "esoi/solutions.csv").write_text("solution_id,name,selected\nsettled-greet,Greet,plain\n")
    (tmp_path / "settledpkg").mkdir()
    (tmp_path / "settledpkg/__init__.py").write_text("")
    (tmp_path / "settledpkg/greet.py").write_text("from esoi import solution, implementation\n@solution('settled-greet')\ndef greet(n): ...\n"
                                                  "@implementation('settled-greet', 'plain')\ndef plain(n): return 'Hello ' + n\n@implementation('settled-greet', 'loud')\ndef loud(n): return 'HELLO ' + n\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    import importlib
    import sys
    yield importlib.import_module("settledpkg.greet").greet
    for name in [n for n in sys.modules if n.startswith("settledpkg")]:
        del sys.modules[name]
    selection_registry.forget("settled-greet")
    selection_registry.PROJECTS.pop(str(tmp_path.resolve()), None)


def test_the_choice_is_found_once(greet, monkeypatch):
    assert greet("Ann") == "Hello Ann" and greet.settled is not None
    monkeypatch.setattr(declare, "resolve", lambda *a, **k: pytest.fail("the choice was worked out again"))
    assert greet("Bo") == "Hello Bo"


def test_every_layer_still_decides_after_a_choice_was_kept(greet, monkeypatch):
    assert greet("Ann") == "Hello Ann"
    assert greet("Ann", using="loud") == "HELLO Ann"
    with declare.override("settled-greet", "loud"):
        assert greet("Ann") == "HELLO Ann"
    assert greet("Ann") == "Hello Ann"
    monkeypatch.setenv("ESOI_SELECT_SETTLED_GREET", "loud")
    assert greet("Ann") == "HELLO Ann"
    monkeypatch.delenv("ESOI_SELECT_SETTLED_GREET")
    assert greet("Ann") == "Hello Ann"
    declare.register("settled-greet", "plain", lambda n: "Hi " + n, scope="settledpkg", replace=True)
    assert greet("Ann") == "Hi Ann"


def test_nothing_is_kept_inside_an_override(greet):
    with declare.override("settled-greet", "loud"):
        assert settled_choice.settle("settled-greet", "settledpkg", None) is None


def test_a_failed_call_says_which_implementation_ran_where_and_why(greet):
    with pytest.raises(TypeError) as failed:
        greet(3)
    (note,) = failed.value.__notes__
    assert "settled-greet runs plain at " in note and "greet.py:4" in note and "chosen by project" in note
    assert greet.where(using="loud").startswith("settled-greet runs loud at ")
