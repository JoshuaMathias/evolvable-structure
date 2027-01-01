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


def test_a_check_parses_each_specification_file_once(cfg, monkeypatch):
    """The whole check shares what it loads: no specification file is parsed twice, however many rules ask for it."""
    from esoi.structure.structure_check import check
    calls = count_parses(monkeypatch)
    check.check_reusing(cfg, reuse=False)
    spec_parses = [c for c in calls if c.endswith(".csv")]
    assert spec_parses, "the check read no specification"
    assert len(spec_parses) == len(set(spec_parses)), sorted(c for c in set(spec_parses) if spec_parses.count(c) > 1)


def test_a_snapshot_answers_once_and_a_written_specification_ends_it(tmp_path):
    calls = []

    def derive():
        calls.append(1)
        return len(calls)

    assert tables.once_per_snapshot(("k",), derive) == 1 and tables.once_per_snapshot(("k",), derive) == 2   # nothing is held outside a snapshot
    with tables.snapshot():
        assert [tables.once_per_snapshot(("k",), derive) for _ in range(3)] == [3, 3, 3]
        tables.write_csv(tmp_path / "x.csv", ["a"], [{"a": "1"}])
        assert tables.once_per_snapshot(("k",), derive) == 4
    assert not tables.SNAPSHOT


def test_what_a_file_says_is_worked_out_once_until_the_file_changes(tmp_path):
    log, worked = tmp_path / "runs.csv", []

    def derive():
        worked.append(1)
        return log.read_text()
    log.write_text("a")
    assert [tables.once_per_file("text", log, derive) for _ in range(3)] == ["a"] * 3 and len(worked) == 1
    log.write_text("a, and a later row")
    assert tables.once_per_file("text", log, derive) == "a, and a later row" and len(worked) == 2
