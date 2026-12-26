"""The specification index: entries, links, tiers, narrowing by the adopted ranking, and the command line, over a scaffolded project."""
import json

import pytest

from esoi import __main__ as cli
from esoi.understanding.find_applicable_solution import find_applicable
from esoi.understanding.spec_search import spec_index


def test_every_spec_is_one_entry_with_its_own_id_and_two_way_links(cfg):
    index = spec_index.build(cfg)
    by_id = {e["id"]: e for e in index["entries"]}
    assert index["n"] == len(by_id) == len(index["entries"])
    assert {e["kind"] for e in index["entries"]} >= {"intent", "problem", "solution", "implementation", "ideal", "metric"}
    for entry in index["entries"]:
        for ref in entry["refs"]:
            assert entry["id"] in by_id[ref]["refs"], f"{entry['id']} links {ref} but not back"


def test_the_index_is_plain_json_and_its_digest_follows_the_records(cfg):
    first = spec_index.build(cfg)
    assert json.loads(json.dumps(first)) == first
    assert spec_index.build(cfg)["digest"] == first["digest"]
    path = cfg.structure / "problems.csv"
    path.write_text(path.read_text().replace("greet", "welcome", 1))
    assert spec_index.build(cfg)["digest"] != first["digest"]


def test_tiers_disclose_one_record_progressively(cfg):
    index = spec_index.build(cfg)
    entry = next(e for e in index["entries"] if e["kind"] == "solution")
    zero, one, two = (spec_index.show(cfg, index, entry["id"], t) for t in (0, 1, 2))
    assert zero.count("\n") == 0 and one.startswith(zero) and two.startswith(one)
    assert "solution_id:" in two and "solution_id:" not in one
    with pytest.raises(KeyError):
        spec_index.show(cfg, index, "no-such-record")


def test_find_ranks_with_the_adopted_ranking_and_never_guesses(cfg):
    index = spec_index.build(cfg)
    entry = next(e for e in index["entries"] if e["kind"] == "solution")
    assert spec_index.find_specs(index, entry["id"].replace("-", " "), 3)[0]["id"]
    assert spec_index.find_specs(index, "zebra quokka marmalade", 5) == []


@pytest.mark.no_finder
def test_with_no_finder_adopted_a_search_says_so_and_matches_no_words(cfg):
    index = spec_index.build(cfg)
    with pytest.raises(find_applicable.FinderNotAdopted, match="no implementation of Find an applicable solution is adopted"):
        spec_index.find_specs(index, "greet a person", 3)
    assert all("terms" not in e for e in index["entries"]) and "df" not in index


def test_a_finder_that_returns_an_unknown_id_is_refused(cfg):
    index = spec_index.build(cfg)
    with pytest.raises(ValueError, match="not among the entries"):
        spec_index.find_specs(index, "greet", 3, finder=lambda entries, purpose, approach, problems, ideals, count: [("no-such-entry", 1.0)])


def test_expand_adds_linked_specs_after_the_direct_hits(cfg):
    index = spec_index.build(cfg)
    entry = next(e for e in index["entries"] if e["kind"] == "solution" and e["refs"])
    hits = spec_index.find_specs(index, entry["id"].replace("-", " "), 1, 2)
    assert hits[0]["via"] == "" and all(h["via"] == hits[0]["id"] for h in hits[1:]) and len(hits) > 1


def test_the_command_line_finds_shows_and_writes_the_index(cfg, repo, tmp_path, capsys):
    out = tmp_path / "index.json"
    assert cli.main(["--config", str(repo), "spec", "index", "--out", str(out)]) == 0
    assert json.loads(out.read_text())["n"] > 0
    solution_id = next(e["id"] for e in json.loads(out.read_text())["entries"] if e["kind"] == "solution")
    assert cli.main(["--config", str(repo), "spec", "find", solution_id.replace("-", " ")]) == 0
    assert solution_id in capsys.readouterr().out
    assert cli.main(["--config", str(repo), "spec", "show", solution_id, "--tier", "2"]) == 0
    assert cli.main(["--config", str(repo), "spec", "show", "nope"]) == 2
    assert cli.main(["--config", str(repo), "spec", "find"]) == 2
