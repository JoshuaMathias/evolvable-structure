"""The interface of Find an applicable solution: purpose is the only required input, candidates carry a likelihood and an adapting parameter, scope narrows
the libraries searched, and a missing implementation is visible."""
import pytest

from esoi.understanding.find_applicable_solution import find_applicable

ENTRIES = [
    {"id": "a", "kind": "solution", "title": "A", "summary": "", "refs": [], "intent": "one", "library": "esoi"},
    {"id": "b", "kind": "solution", "title": "B", "summary": "", "refs": [], "intent": "two", "library": "hub"},
]


def seen(box):
    def finder(entries, purpose, approach, problems, ideals, count):
        box.update(ids=[e["id"] for e in entries], purpose=purpose, approach=approach, problems=problems, ideals=ideals, count=count)
        return [{"id": entries[0]["id"], "likelihood": 0.8, "adapting_parameter": "count=3"}, (entries[-1]["id"], 0.2)]
    return finder


def test_candidates_carry_likelihood_and_adapting_parameter_and_count_cuts_them():
    box = {}
    found = find_applicable.find(ENTRIES, "count the things", finder=seen(box), count=1)
    assert found == [{"id": "a", "likelihood": 0.8, "adapting_parameter": "count=3"}]
    assert box["count"] == 1 and box["approach"] == "" and box["problems"] == "" and box["ideals"] == ""
    both = find_applicable.find(ENTRIES, "count the things", finder=seen({}))
    assert both[1] == {"id": "b", "likelihood": 0.2, "adapting_parameter": ""}


def test_scope_names_the_libraries_or_intents_searched():
    box = {}
    find_applicable.find(ENTRIES, "x", finder=seen(box), scope=["hub"])
    assert box["ids"] == ["b"]
    find_applicable.find(ENTRIES, "x", finder=seen(box), scope=["one"])
    assert box["ids"] == ["a"]
    find_applicable.find(ENTRIES, "x", finder=seen(box))
    assert box["ids"] == ["a", "b"]


def test_no_purpose_or_nothing_in_scope_returns_nothing_without_calling_the_finder():
    assert find_applicable.find(ENTRIES, "  ", finder=lambda *a: 1 / 0) == []
    assert find_applicable.find(ENTRIES, "x", scope=["none"], finder=lambda *a: 1 / 0) == []


@pytest.mark.no_finder
def test_with_no_finder_adopted_the_search_says_so():
    with pytest.raises(find_applicable.FinderNotAdopted):
        find_applicable.find(ENTRIES, "x")


@pytest.mark.no_finder
def test_the_environment_can_name_the_finder(monkeypatch):
    monkeypatch.setenv(find_applicable.FINDER_ENV, "finder_double:finder")
    entries = [{"id": "alpha-tool", "kind": "solution", "title": "Alpha tool", "summary": "", "refs": [], "intent": "one"}]
    assert find_applicable.find(entries, "alpha tool")[0]["id"] == "alpha-tool"
    monkeypatch.setenv(find_applicable.FINDER_ENV, "nothing")
    with pytest.raises(find_applicable.FinderNotAdopted):
        find_applicable.find(ENTRIES, "x")


def test_a_solution_is_found_by_its_id_or_its_name_whatever_the_finder_makes_of_the_words():
    entries = [{"id": "one", "kind": "solution", "title": "Ward of a note", "refs": []}, {"id": "two", "kind": "solution", "title": "", "refs": []}]
    for text in ("one", " One", "ward of a NOTE"):
        assert find_applicable.find(entries, text, finder=lambda *a: [("two", 0.4), ("one", 0.1)]) == [
            {"id": "one", "likelihood": 1.0, "adapting_parameter": ""}, {"id": "two", "likelihood": 0.4, "adapting_parameter": ""}]
    assert find_applicable.find(entries, "?", finder=lambda *a: []) == []
