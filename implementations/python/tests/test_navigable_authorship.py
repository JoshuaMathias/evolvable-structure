"""The authorship check of the navigable_specs scorer: the page that names a solution is marked with the library it is adopted from."""
import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "evaluation" / "components")]
score = importlib.import_module("navigable_specs.score")


def page(tmp_path, text):
    folder = tmp_path / "intent"
    folder.mkdir()
    (folder / "README.md").write_text(text, encoding="utf-8")
    return folder


def test_a_line_naming_the_solution_and_its_library_is_read(tmp_path):
    folder = page(tmp_path, "- [Finder](x.md) (`finder`): Finds it. Adopted from the library `shared`.\n- (`other`): Mine.\n")
    assert score.marked_with_library(tmp_path, folder, "finder") == {"shared"}
    assert score.marked_with_library(tmp_path, folder, "other") == set()


def test_a_specialized_solution_and_an_unresolved_reference_are_read(tmp_path):
    folder = page(tmp_path, "- (`a`): Specializes the library `lib`.\n- `b` (adopted `@lib2/b`, not resolved)\n")
    assert score.marked_with_library(tmp_path, folder, "a") == {"lib"}
    assert score.marked_with_library(tmp_path, folder, "b") == {"lib2"}


def test_authorship_holds_only_when_the_marks_match_the_references(tmp_path, monkeypatch):
    folder = page(tmp_path, "- (`finder`): Finds it. Adopted from the library `shared`.\n- (`own`): Mine.\n")
    refs = [SimpleNamespace(library="shared", local_id="finder")]
    monkeypatch.setattr(score, "references", lambda cfg, loaded: (refs, []))
    assert score.authorship(None, None, tmp_path, folder, "finder") and score.authorship(None, None, tmp_path, folder, "own")
    monkeypatch.setattr(score, "references", lambda cfg, loaded: ([], []))
    assert not score.authorship(None, None, tmp_path, folder, "finder")   # marked as adopted but the specifications say it is its own
    monkeypatch.setattr(score, "references", lambda cfg, loaded: (refs + [SimpleNamespace(library="x", local_id="own")], []))
    assert not score.authorship(None, None, tmp_path, folder, "own")      # adopted in the specifications but the page does not say so
