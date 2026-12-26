"""A page that the program wrote is read back as it was written, whatever the names and the sources in it are."""
import pytest

from esoi import __main__ as cli
from esoi.understanding.solution_consideration.knowledge import unchecked_evidence
from esoi.understanding.specification_correction.spec_page_parse import NEW


@pytest.fixture
def project(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*args, code=0):
        capsys.readouterr()
        assert cli.main(list(args)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run("init")
    return run


@pytest.mark.parametrize("name", ["new-companies-stay", "new-hires", "newsletter", "new"])
def test_an_id_that_begins_with_new_is_no_new_entry(project, name):
    project("intent", "add", name, "--vision", "They stay", "--apply")
    project("new", "solution", f"{name}-first-week", "Help in the first week", "--apply")
    assert "Structure check: ok" in project("check") and "Structure check: ok" in project("check", "--write-docs")
    project("specs", "apply")
    assert bool(NEW.match(name)) == (name == "new")


@pytest.mark.parametrize("heading, title", [("new", ""), ("New: Bake bread", "Bake bread"), ("New - Bake bread", "Bake bread"), ("new Bake bread", "Bake bread")])
def test_a_heading_that_a_person_types_for_a_new_entry_is_one(heading, title):
    assert NEW.match(heading)[1] == title


def test_the_doubt_about_a_source_stays_with_the_claim_on_the_page(project, tmp_path):
    project("intent", "add", "local-news", "--vision", "Readers know what is true", "--apply")
    project("new", "solution", "follow-one-story", "Follow one story", "--apply")
    said = project("knowledge", "add", "--solution", "follow-one-story", "--claim", "The home left people without water", "--kind", "evidence", "--source", "someone told me", "--apply")
    assert "nobody can look up" in said
    page = next(p for p in tmp_path.rglob("SPECS.md") if "without water" in p.read_text())
    assert "*(evidence, not checked; someone told me)*" in page.read_text()
    assert "Structure check: ok" in project("check")      # read back, it is the same claim of the same kind
    page.write_text(page.read_text().replace("The home left people", "The home on Mill Street left people"))
    project("specs", "apply")
    assert "Mill Street" in (tmp_path / "esoi" / "knowledge.csv").read_text() and "not checked" not in (tmp_path / "esoi" / "knowledge.csv").read_text()


def test_a_work_with_a_name_and_a_year_can_be_looked_up_and_hearsay_with_a_year_cannot():
    assert not unchecked_evidence("evidence", "Rogers, Diffusion of Innovations, 1962")
    assert unchecked_evidence("evidence", "Mrs Miller told me in 2026") and unchecked_evidence("evidence", "a friend")


def test_a_solution_and_a_way_called_new_are_read_back_and_a_new_heading_still_starts_one(project, tmp_path):
    project("intent", "add", "Baking", "--vision", "Everybody eats", "--apply")
    project("new", "solution", "new", "Bake what is new", "--apply")
    project("new", "implementation", "new", "New", "--apply")
    page = tmp_path / "esoi" / "SPECS.md"
    page.write_text(page.read_text(encoding="utf-8").replace("Bake what is new", "Bake what is newer"), encoding="utf-8")
    project("specs", "apply")
    table = tmp_path / "esoi" / "solutions.csv"
    assert "Bake what is newer" in table.read_text(encoding="utf-8") and "Structure check: ok" in project("check")
    text = page.read_text(encoding="utf-8")
    at = text.index("## Solutions")
    page.write_text(text[:at] + "## Solutions\n\n### New: Deliver it\n\n- **Purpose:** Bring it to them\n" + text[at + len("## Solutions"):], encoding="utf-8")
    project("specs", "apply")
    assert "Bring it to them" in table.read_text(encoding="utf-8")
