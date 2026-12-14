"""The one field that says where an implementation exists: entries, kinds, the code reference, the page form, the advisory rule S64 and the migration from filepath."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import artifacts, registry, rowedit
from esoi.structure.intent_registry.tables import read_csv
from esoi.understanding.readable_records import record_fields as rf
from esoi.understanding.specification_correction import record_page_sync as sync
from test_beside_code import beside
from test_record_pages import SAY, page_of, written

CELL = ("x/y.py::C | the code;docs/a.md | the steps;https://example.org/g | the guide;$ esoi run a --impl b;"
        "The thesis paragraph | where the technique is applied;src/")


def test_each_entry_has_a_reference_a_note_and_a_kind_read_from_its_form():
    found = artifacts.parse(CELL)
    assert [(a.kind, a.reference, a.note) for a in found] == [
        ("code", "x/y.py::C", "the code"), ("code", "docs/a.md", "the steps"), ("url", "https://example.org/g", "the guide"),
        ("command", "$ esoi run a --impl b", ""), ("text", "The thesis paragraph", "where the technique is applied"), ("folder", "src/", "")]
    assert artifacts.kind_of("registry.csv::stripe") == "code" and artifacts.kind_of("essay") == "text" and artifacts.kind_of("a b/c.py") == "text"


def test_the_code_reference_is_the_first_code_or_folder_entry_and_old_filepath_cells_are_still_read():
    assert artifacts.code_reference("The thesis; src/a.py::K; b.py") == "src/a.py::K" and artifacts.code_reference("a description only") == ""
    assert artifacts.code_of({"artifacts": "p/q.py::A"}) == "p/q.py::A" and artifacts.code_of({"filepath": " p/q.py "}) == "p/q.py"
    assert artifacts.code_of({"artifacts": "", "filepath": "p/q.py"}) == ""   # a migrated row has one home
    assert artifacts.add("a.py", "b.py", "note") == "a.py;b.py | note" and artifacts.add("a.py", "a.py") == "a.py"


def test_the_page_shows_each_entry_as_a_bullet_with_a_link_when_it_resolves_and_reads_it_back_exactly():
    resolve = lambda token, solution: "../" + token.partition("::")[0] if token.startswith(("x/", "docs/", "src/")) else None  # noqa: E731
    lines = rf.render_lines("artifacts", CELL, "implementation_id", "s", resolve, {})
    assert lines[1] == "- [x/y.py::C](../x/y.py) | the code" and "- [https://example.org/g](https://example.org/g) | the guide" in lines
    assert "- $ esoi run a --impl b" in lines and "- The thesis paragraph | where the technique is applied" in lines
    assert rf.parse_lines("artifacts", "implementation_id", "", lines[1:]) == CELL.replace("; ", ";")


def test_an_artifact_edited_on_a_page_reaches_the_cell_and_nothing_else(cfg):
    folder, after = beside(cfg)
    written(after)
    impl = read_csv(folder / "implementations.csv")[0]
    path = page_of(after, folder)
    text = path.read_text()
    line = next(l for l in text.splitlines() if l.startswith("- [") and "| " not in l and impl["artifacts"].split("::")[0] in l) if impl["artifacts"] else None
    assert impl["artifacts"] == "" or line
    anchor = f"### {impl['implementation_id']}"
    path.write_text(text.replace(anchor, anchor, 1).replace("**Artifacts**:", "**Artifacts**:", 1), encoding="utf-8")
    rowedit.set_fields(after, impl["implementation_id"], {"artifacts": "docs/guide.md | the steps;Where the technique is applied"})
    sync.sync(after, lambda: registry.load(after), "write", say=SAY)
    shown = path.read_text()
    assert "- docs/guide.md | the steps" in shown and "- Where the technique is applied" in shown
    path.write_text(shown.replace("- docs/guide.md | the steps", "- docs/guide.md | the steps people follow"), encoding="utf-8")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "implementations.csv")[0]["artifacts"] == "docs/guide.md | the steps people follow;Where the technique is applied"


def test_a_selected_implementation_with_no_artifacts_is_information_and_never_a_failure(cfg):
    from esoi.structure.structure_check import check
    folder, after = beside(cfg)
    rowedit.set_fields(after, "speak-a-greeting:by-voice", {"artifacts": ""})
    problems, advisory = check.check_all(after)
    assert [p for p in problems if p.startswith("S64")] == []
    assert any(line.startswith("S64 speak-a-greeting:by-voice: no artifacts yet") for line in advisory)
    rowedit.set_fields(after, "speak-a-greeting:by-voice", {"artifacts": "Spoken aloud at the door"})
    assert not any(line.startswith("S64") for line in check.check_all(after)[1])
