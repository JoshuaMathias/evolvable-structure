"""Within an ``intents.session`` a specification file is parsed once; outside one nothing is remembered."""
import os

from esoi.structure.intent_registry import intents, tables


def write(path, text):
    path.write_text(text, encoding="utf-8")


def count_parses(monkeypatch):
    calls = []
    real = tables.parse_csv

    def counting(path):
        calls.append(str(path))
        return real(path)

    monkeypatch.setattr(tables, "parse_csv", counting)
    return calls


def test_second_read_in_a_session_does_not_reopen(tmp_path, monkeypatch):
    path = tmp_path / "problems.csv"
    write(path, "problem_id,name\np1,One\n")
    calls = count_parses(monkeypatch)
    with intents.session():
        first = tables.read_csv(path)
        second = tables.read_csv(path)
    assert first == second == [{"problem_id": "p1", "name": "One"}]
    assert len(calls) == 1


def test_file_changed_in_a_session_is_read_fresh(tmp_path):
    path = tmp_path / "problems.csv"
    write(path, "problem_id,name\np1,One\n")
    with intents.session():
        assert tables.read_csv(path)[0]["name"] == "One"
        write(path, "problem_id,name\np1,Two\n")   # same size, so the modification time must tell
        os.utime(path, ns=(1, 1))
        assert tables.read_csv(path)[0]["name"] == "Two"
        write(path, "problem_id,name\np1,Three\np2,More\n")
        assert [r["name"] for r in tables.read_csv(path)] == ["Three", "More"]
        path.unlink()
        assert tables.read_csv(path) == []


def test_nothing_is_remembered_outside_a_session(tmp_path, monkeypatch):
    path = tmp_path / "problems.csv"
    write(path, "problem_id,name\np1,One\n")
    calls = count_parses(monkeypatch)
    tables.read_csv(path)
    tables.read_csv(path)
    assert len(calls) == 2
    with intents.session():
        tables.read_csv(path)
    assert not tables.READ_CACHE
    tables.read_csv(path)
    assert len(calls) == 4


def test_mutating_a_returned_row_leaves_the_next_read_alone(tmp_path):
    path = tmp_path / "problems.csv"
    write(path, "problem_id,name\np1,One\n")
    with intents.session():
        rows = tables.read_csv(path)
        rows[0]["name"] = "changed"
        rows.append({"problem_id": "p9"})
        assert tables.read_csv(path) == [{"problem_id": "p1", "name": "One"}]
