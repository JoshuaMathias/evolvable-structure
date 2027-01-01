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


def test_solution_relevance_uses_the_shipped_finder_when_none_is_adopted_and_says_which(monkeypatch):
    from pathlib import Path
    from esoi.understanding.find_applicable_solution import lexical_finder
    from esoi.understanding.solution_relevance import relevance_cases
    monkeypatch.setitem(find_applicable.adopted_by_call, "finder", None)
    monkeypatch.delenv(find_applicable.FINDER_ENV, raising=False)
    root = next(p for p in Path(__file__).resolve().parents if (p / "esoi.toml").is_file())
    case = {"args": {"text": "leaderboard"}, "expect": {"gold": ["leaderboard"]}}
    row = relevance_cases.score_case(relevance_cases.runner(root, "lexical_index"), case)
    shipped = "esoi.understanding.find_applicable_solution.lexical_finder:lexical_finder"
    assert row["ok"] and row["finder"] == shipped and relevance_cases.aggregate([row])["finder"] == shipped
    chosen = relevance_cases.runner(root, "", rank=lambda index, text, limit: [{"solution_id": "leaderboard", "score": 1.0, "via": ["model"]}])
    assert "finder" not in relevance_cases.aggregate([relevance_cases.score_case(chosen, case)])      # a model that reads every solution uses none
    monkeypatch.setenv(find_applicable.FINDER_ENV, "nowhere:nothing")
    with pytest.raises(find_applicable.FinderNotAdopted, match="cannot be imported"):
        find_applicable.or_shipped()
    assert find_applicable.or_shipped(lexical_finder.lexical_finder) is lexical_finder.lexical_finder


def spec(ident, kind, title, *refs, **words):
    return {"id": ident, "kind": kind, "title": title, "summary": "", "refs": list(refs), **words}


def test_the_shipped_finder_reads_the_id_and_carries_what_is_linked_to_its_solution():
    from esoi.understanding.find_applicable_solution.lexical_finder import NO_CANDIDATE_BELOW, best_likelihoods, lexical_finder
    entries = [spec("leaderboard", "solution", "Compare ways", "prob-old-champion"), spec("prob-old-champion", "problem", "An old champion stays although a rival overtook it", "leaderboard"),
               spec("send-mail", "solution", "Send mail", "send-mail:batch", purpose="Send mail to many people"), spec("send-mail:batch", "implementation", "Send mail in batches", "send-mail"),
               spec("send-mail:single", "implementation", "Send mail one by one", "send-mail")]
    of = lambda job: {c["id"]: c["likelihood"] for c in lexical_finder(entries, job)}  # noqa: E731
    assert next(iter(of("a leaderboard"))) == "leaderboard"
    champion = of("a rival overtook the champion")
    assert champion["prob-old-champion"] == 1.0 and champion["leaderboard"] == 0.5     # half of what was missing
    assert of("mail in batches")["send-mail"] < 1.0 and of("mail")["send-mail"] == 1.0
    assert lexical_finder(entries, "") == lexical_finder(entries, "knit a scarf") == []
    assert max(of("knit a scarf for the winter and send it").values()) < NO_CANDIDATE_BELOW < best_likelihoods(entries, ["knit a scarf", "send it"])["send-mail"]


@pytest.mark.no_finder
def test_the_shipped_finder_still_finds_what_a_request_concerns_and_nothing_for_other_jobs():
    """A floor under the 86 cases of solution relevance and under jobs that no solution here does: a change of the finder that loses a third of them shows here, also where nobody measures again."""
    import json
    from pathlib import Path
    from esoi.structure.intent_registry import config
    from esoi.understanding.find_applicable_solution.lexical_finder import lexical_finder
    from esoi.understanding.commands import POOR_MATCH
    from esoi.understanding.solution_relevance import relevance_cases
    from esoi.understanding.spec_search import spec_index
    root = next(p for p in Path(__file__).resolve().parents if (p / "esoi.toml").is_file())
    find = relevance_cases.runner(root, "index_with_links")
    cases = json.loads((root / "implementations/python/evaluation/components/solution_relevance/cases.json").read_text())
    assert relevance_cases.aggregate([relevance_cases.score_case(find, case) for case in cases])["f2"] > 0.3
    entries = spec_index.build(config.load(root))["entries"]
    solutions = {e["id"] for e in entries if e["kind"] == "solution"}
    for job in ("grow herbs on a balcony", "book a flight to Lisbon in March", "find a dentist for my mother", "choose a school for my daughter", "paint the front door", "teach children to swim"):
        assert max((c["likelihood"] for c in lexical_finder(entries, job, count=len(entries)) if c["id"] in solutions), default=0) < POOR_MATCH, job


def test_a_result_rests_on_the_finder_that_was_chosen_by_a_setting(tmp_path, monkeypatch):
    from esoi.optimization.measurement_harness.seen_inputs import Inputs, digest_of, watching
    from esoi.structure.intent_registry import config
    (tmp_path / "esoi.toml").write_text('package = "shop"\n')
    ours = tmp_path / "shop" / "our_finder.py"
    ours.parent.mkdir()
    ours.write_text("def finder(entries, *rest):\n    return []\n")
    monkeypatch.syspath_prepend(str(ours.parent))
    monkeypatch.setitem(find_applicable.adopted_by_call, "finder", None)
    monkeypatch.setenv(find_applicable.FINDER_ENV, "our_finder:finder")
    with watching() as seen:
        find_applicable.find(ENTRIES, "count the things")
    assert Inputs(config.load(tmp_path), []).noted(seen)["inputs"]["shop/our_finder.py"] == digest_of(ours)      # what `esoi stale` compares later (``what_it_read``)
