"""What a project without code meets first: a document brought in whole, a dissent kept beside a field, and answers in plain words whose commands work."""
import re
import shlex
import zipfile

import pytest

from esoi.__main__ import build_parser, main
from esoi.structure.intent_registry.import_existing_material import import_material, read_document
from esoi.structure.intent_registry.tables import read_csv

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


@pytest.fixture
def cli(tmp_path, capsys):
    """A project kept by hand, with two owners, one solution and a metric; returns the command line as a function."""
    def run(*argv):
        capsys.readouterr()
        code = main(["--config", str(tmp_path), *argv])
        said = capsys.readouterr()
        return code, said.out + said.err
    main(["init", str(tmp_path)])
    run("intent", "add", "Flood ready", "--vision", "Nobody is surprised by the river.", "--owner", "Ana;Ben", "--by", "person", "--apply")
    run("new", "solution", "warn-people", "Warn people in time", "--apply")
    run("new", "metric", "warn-people", "Share of people warned", "--higher-is-better", "--apply")
    return run


def printed_commands(text):
    """Every whole command a text prints: between backticks, or on an indented line of its own."""
    found = re.findall(r"`(esoi [^`]+)`", text) + re.findall(r"^ +(esoi .+)$", text, re.M)
    return [one.strip() for line in found for one in line.split("; ")]


def assert_they_parse(text):
    found = printed_commands(text)
    assert found
    for line in found:
        words = shlex.split(line)[1:]
        try:
            build_parser().parse_args(words)
        except SystemExit as stopped:
            raise AssertionError(f"this printed command does not work: {line}") from stopped


def test_no_word_of_a_document_is_lost_and_each_instruction_is_an_item(cli, tmp_path):
    long = " ".join(f"Operative {n} must close gate {n} before the water comes, and then reports it." for n in range(40))
    (tmp_path / "plan.md").write_text(f"# Plan\n\nZone A\n\n{long}\n\nDo this:\n1. Go.\n2. Close the big\n   door.\n- Call Ana\n\n| Gate | Who |\n|---|---|\n| 3 | Bo |\n| 4 | Cy |\n\n## Later\n", encoding="utf-8")
    code, text = cli("import", "flood-ready", "--from", str(tmp_path / "plan.md"), "--apply")
    assert code == 0 and "3 list items, 2 table rows" in text and "split where a sentence ends" in text
    rows = read_csv(tmp_path / "esoi" / "knowledge.csv")
    claims = [r["claim"] for r in rows]
    assert " ".join(c for c in claims if c.startswith("Operative")) == long and max(map(len, claims)) <= import_material.LONG
    assert claims[-6:] == ["1. Go.", "2. Close the big door.", "Call Ana", "Gate: 3; Who: Bo", "Gate: 4; Who: Cy", "Later"]
    assert rows[0]["context"] == "Plan > Zone A" and next(r for r in rows if r["claim"] == "1. Go.")["context"] == "Plan > Zone A > Do this:"
    assert f"0 new, {len(rows)} already held" in cli("import", "flood-ready", "--from", str(tmp_path / "plan.md"), "--apply")[1]


def test_the_same_instruction_in_two_places_is_two_items_and_one_long_sentence_stays_whole():
    found = import_material.passages("# North\n\nClose the gate now.\n\n# South\n\nClose the gate now.\n\n" + "word " * 400)
    assert [(p.text, p.under) for p in found[:2]] == [("Close the gate now.", "North"), ("Close the gate now.", "South")]
    assert found[2].text == ("word " * 400).strip()


def test_a_document_of_several_hundred_pages_is_taken(cli, tmp_path):
    (tmp_path / "long.txt").write_text("\n\n".join(f"Ward {n}: close gate {n} before the water comes." for n in range(20_000)), encoding="utf-8")
    code, text = cli("import", "flood-ready", "--from", str(tmp_path / "long.txt"), "--apply")
    assert code == 0 and "20000 new" in text and len(read_csv(tmp_path / "esoi" / "knowledge.csv")) == 20_000


def test_the_text_of_a_word_document_is_read_with_its_headings_lists_and_tables(cli, tmp_path):
    p = lambda text, pr="": f"<w:p><w:pPr>{pr}</w:pPr><w:r><w:t>{text}</w:t></w:r></w:p>"
    cell = lambda text: f"<w:tc>{p(text)}</w:tc>"
    body = (p("Gates", '<w:pStyle w:val="Heading1"/>') + p("The river rises fast in spring.") + p("Close gate 1", "<w:numPr/>") + p("Close gate 2", "<w:numPr/>")
            + f"<w:tbl><w:tr>{cell('Gate')}{cell('Who')}</w:tr><w:tr>{cell('3')}{cell('Ana')}</w:tr></w:tbl>" + "<w:p><w:del><w:r><w:delText>gone</w:delText></w:r></w:del><w:ins><w:r><w:t>Added words stay here.</w:t></w:r></w:ins></w:p>")
    with zipfile.ZipFile(tmp_path / "plan.docx", "w") as made:
        made.writestr("word/document.xml", f'<?xml version="1.0"?><w:document {W}><w:body>{body}</w:body></w:document>')
        made.writestr("word/footnotes.xml", f"<w:footnotes {W}><w:t>A note</w:t></w:footnotes>")
    code, text = cli("import", "flood-ready", "--from", str(tmp_path / "plan.docx"), "--apply")
    assert code == 0 and "its footnotes were not read" in text
    rows = read_csv(tmp_path / "esoi" / "knowledge.csv")
    assert [r["claim"] for r in rows] == ["The river rises fast in spring.", "Close gate 1", "Close gate 2", "Gate; Who", "3; Ana", "Added words stay here."] and rows[0]["context"] == "Gates"


@pytest.mark.parametrize("name, raw, says", [("q.pdf", b"%PDF-1.4\nstream", "pdftotext"), ("r.docx", b"PK\x03\x04broken", "can't be opened"), ("old.doc", b"\xd0\xcf\x11\xe0" + b"\0" * 40, "save it as .docx"),
                                             ("photo.png", b"\x89PNG\r\n\x1a\n\0\0\0", "is not text"), ("a.rtf", b"{\\rtf1 hi}", "plain text"), ("empty.txt", b"\n\n", "nothing to import")])
def test_what_cannot_be_read_is_refused_with_how_to_convert_it(cli, tmp_path, name, raw, says):
    (tmp_path / name).write_bytes(raw)
    code, text = cli("import", "flood-ready", "--from", str(tmp_path / name), "--apply")
    assert code == 2 and says in text and not (tmp_path / "esoi" / "knowledge.csv").is_file()


def test_text_that_is_not_utf_8_keeps_its_letters(tmp_path):
    (tmp_path / "old.txt").write_bytes("Größe und Übung".encode("cp1252"))
    text, notes = read_document.read(tmp_path / "old.txt")
    assert text == "Größe und Übung" and "Windows-1252" in notes[0]


def test_every_command_that_import_knowledge_disagree_and_next_print_can_be_run(cli, tmp_path):
    (tmp_path / "plan.md").write_text("Close the gate before the water comes.\n", encoding="utf-8")
    said = [cli("import", "flood-ready", "--from", str(tmp_path / "plan.md"), *more)[1] for more in ((), ("--apply",))]
    cli("specs", "set", "warn-people", "approach", "Ring the bell", "--by", "Ana")
    said += [cli("knowledge", "add", "--solution", "warn-people", "--claim", "The bell is heard.", "--kind", "evidence", "--source", "Facebook", *more)[1] for more in ((), ("--apply",))]
    said += [cli("disagree", "warn-people")[1]]
    said += [cli("disagree", "warn-people", "approach", "--answer", "Send a text", "--by", who, *more)[1] for who in ("Ben", "Neighbour 7") for more in ((), ("--apply",))]
    said += [cli("specs", "set", "warn-people", "approach", "Ring twice", "--by", "Ana", "--confirm")[1]]
    said += [cli(*words)[1] for words in (("next",), ("next", "--all"), ("next", "--all", "--rules"), ("next", "warn-people"), ("next", "warn-people", "--all"))]
    for text in said:
        if printed_commands(text):
            assert_they_parse(text)
    assert "Close the gate" in cli("knowledge", "--intent", "flood-ready")[1]   # `list` is what it does when nothing else is said


def test_anyone_affected_can_record_a_dissent_that_the_page_shows_and_nothing_waits_for(cli, tmp_path):
    cli("specs", "set", "warn-people", "approach", "Ring the bell", "--by", "Ana")
    assert "--by NAME" in cli("disagree", "warn-people", "approach", "--answer", "x")[1]
    code, text = cli("disagree", "warn-people", "approach", "--answer", "I can't hear a bell", "--by", "Neighbour 7", "--apply")
    assert code == 0 and "not an owner" in text and "not binding" in text
    cli("check", "--write-docs")
    page = (tmp_path / "esoi" / "SPECS.md").read_text(encoding="utf-8")
    assert "> - Neighbour 7 dissents (not an owner, not binding): I can't hear a bell" in page
    assert "differently" not in cli("next")[1]
    assert cli("specs", "apply")[0] == 0 and read_csv(tmp_path / "esoi" / "solutions.csv")[0]["approach"] == "Ring the bell"   # what the page adds is not read back
    cli("specs", "set", "warn-people", "approach", "Ring the bell twice", "--by", "Ana")
    assert "Neighbour 7 dissents" in cli("disagree", "warn-people")[1]   # writing again does not take it away; agreeing does
    cli("disagree", "warn-people", "approach", "--answer", "Ring the bell twice", "--by", "Neighbour 7", "--apply")
    assert "Neighbour 7" not in cli("disagree", "warn-people")[1]


def test_one_owner_cannot_erase_the_differing_text_of_another(cli, tmp_path):
    cli("specs", "set", "warn-people", "approach", "Ring the bell", "--by", "Ana")
    cli("disagree", "warn-people", "approach", "--answer", "Send a text", "--by", "Ben", "--apply")
    code, text = cli("specs", "set", "warn-people", "approach", "No texts", "--by", "Ana", "--confirm")
    assert code == 2 and "Ana alone does not decide" in text and "--agreed-by Ana,Ben" in text
    cli("specs", "set", "warn-people", "approach", "Ring twice", "--by", "Ana")   # her own text again, without a decision
    assert "Ben (an owner) answers differently, not decided yet: Send a text" in cli("disagree", "warn-people")[1]
    code, text = cli("specs", "set", "warn-people", "approach", "Ring, and send a text", "--by", "Ana", "--confirm", "--agreed-by", "Ana,Ben")
    assert code == 0 and "Ben (an owner)" not in cli("disagree", "warn-people")[1]
    assert any(r["source"].startswith("person:Ana") and "says that Ben agreed" in r["source"] for r in read_csv(tmp_path / "esoi" / "knowledge.csv"))


def test_after_the_owner_above_decided_the_other_text_stays_visible_and_nothing_waits(cli):
    cli("intent", "add", "Bridge", "--vision", "It holds.", "--owner", "Cy;Di", "--by", "person", "--apply")
    cli("specs", "add", "bridge", "problem", "It shakes", "--by", "person", "--apply")
    cli("specs", "set", "prob-it-shakes", "description", "It shakes in wind.", "--by", "Cy")
    cli("disagree", "prob-it-shakes", "description", "--answer", "It never shakes.", "--by", "Di", "--apply")
    assert cli("specs", "set", "prob-it-shakes", "description", "It shakes at times.", "--by", "Ana", "--confirm")[0] == 0
    assert "Di (an owner) still answers differently: It never shakes." in cli("disagree", "prob-it-shakes")[1]
    assert "different value" not in cli("next", "bridge", "--json")[1]


def test_a_name_that_is_no_owner_is_said_when_it_writes(cli):
    assert "Nobody is not a listed owner" in cli("specs", "set", "warn-people", "approach", "Shout", "--by", "Nobody")[1]


def test_knowledge_added_to_a_solution_is_on_its_page_and_evidence_nobody_can_check_gets_a_remark(cli, tmp_path):
    add = ("knowledge", "add", "--solution", "warn-people", "--apply", "--claim")
    assert "nobody can look up 'Facebook'" in cli(*add, "The school closes in June.", "--kind", "evidence", "--source", "Facebook")[1]
    assert "note:" not in cli(*add, "The land was sold.", "--kind", "evidence", "--source", "url:https://registry.example/12 grade A")[1]
    assert "note:" not in cli(*add, "The pool may close.", "--source", "a parent")[1]
    cli("check", "--write-docs")
    page = (tmp_path / "esoi" / "SPECS.md").read_text(encoding="utf-8")
    assert "- The school closes in June. *(evidence, not checked; Facebook)*" in page and "- The pool may close. *(best guess; a parent)*" in page and "The land was sold." in page


def test_a_knowledge_field_that_holds_text_is_kept_and_migrating_it_lists_both(cli, tmp_path):
    cli("specs", "set", "warn-people", "knowledge", "Bells carry a mile.", "--by", "person")
    assert "esoi knowledge migrate --apply" in cli("knowledge", "add", "--solution", "warn-people", "--claim", "Dogs bark first.", "--source", "Ana", "--apply")[1]
    assert read_csv(tmp_path / "esoi" / "solutions.csv")[0]["knowledge"] == "Bells carry a mile."
    cli("knowledge", "migrate", "--apply")
    assert read_csv(tmp_path / "esoi" / "solutions.csv")[0]["knowledge"].count("k-warn-people-") == 2


def test_a_project_without_code_is_answered_in_plain_words_unless_it_asks_for_the_rules(cli):
    for words in (("next", "--all"), ("next", "warn-people", "--all"), ("check",), ("check", "--findings")):
        text = cli(*words)[1]
        assert not re.search(r"\bS\d+\b|\bR\d\b|fix-S|migrate|measuring solution|override-finding|flow\.py|_", text), text
    assert "warn-people: not linked to a problem yet" in cli("check", "--findings")[1]
    assert "S26 R3 warn-people: addresses no problem" in cli("check", "--findings", "--rules")[1]
    assert "Also, fix-S26" in cli("next", "--all", "--rules")[1]


def test_a_project_without_code_is_told_what_is_wrong_without_a_rule_number(cli):
    cli("specs", "set", "warn-people", "problem_ids", "prob-nowhere", "--by", "person")
    code, text = cli("check")
    assert code == 1 and "warn-people: problem_ids names 'prob-nowhere'" in text and "to put it right:" in text and not re.search(r"\bS\d+\b", text)
