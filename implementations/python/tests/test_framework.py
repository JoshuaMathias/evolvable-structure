"""The interpretive framework: the author's layer as data, Interpret philosophy's merge, the one place it is set, the context that carries it,
Apply philosophy with Reuse unchanged outputs, and Weighing under it. Offline: a fake provider answers where a model would; the live proof at the
end runs only when ESOI_MODEL_COMMAND is set."""
import json
import os
from pathlib import Path

import pytest

from esoi.optimization.measurement_harness.weighing import framework_judged
from esoi.runtime.implementation_selection import call_context
from esoi.runtime.reuse_outputs import reuse
from esoi.standards.apply_philosophy.interface import ModelJudge
from esoi.standards.interpret_philosophy import framework, model_call
from esoi.standards.interpret_philosophy.interface import AuthorLayer, JudgedMerge

PERSON = {"holder": "Pat", "assumptions": [{"kind": "epistemological", "text": "Evidence counts more than perspective."},
                                           {"kind": "axiological", "text": "The nearest future comes first."}]}


class Fake:
    models = []

    """Answers like a model: Interpret's judge says Pat's axiological assumption contradicts the author's farthest-future one; Apply's judge names an assumption."""

    def __init__(self):
        self.calls = 0

    def answer(self, messages, model=None, system=None):
        self.calls += 1
        self.models.append(model)
        text = messages[0]["content"]
        if "Person's assumptions" in text:
            return json.dumps({"contradictions": [{"person": "pat-axiological-2", "author": ["axiology-farthest-future"], "reason": "opposite"}]})
        held = "pat-epistemological-1" in text
        return json.dumps({"judgement": "unequal" if held else "equal", "assumptions_applied": [{"id": "epistemology-unknowns-equal", "how": "x"}, {"id": "nope", "how": "y"}]})


@pytest.fixture
def fake(monkeypatch, tmp_path):
    provider = Fake()
    monkeypatch.setattr(model_call, "provider_from", lambda command="", environ=None: provider)
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    call_context.CACHE.clear()
    return provider


def test_the_authors_framework_is_data_with_every_assumption_sourced():
    found = framework.author_framework()
    assert {a["kind"] for a in found["assumptions"]} == set(framework.KINDS)
    assert all(a["id"] and a["text"] and a["source"] and a["holder"] for a in found["assumptions"])
    assert all(found["kinds"][k]["judgement_follows"] for k in framework.KINDS)
    assert found["fingerprint"] == framework.author_framework()["fingerprint"]


def test_no_layer_needs_no_model_and_the_deterministic_arm_refuses_a_layer(fake):
    assert JudgedMerge().interpret()["fingerprint"] == AuthorLayer().interpret()["fingerprint"] and fake.calls == 0
    with pytest.raises(ValueError, match="judged-merge"):
        AuthorLayer().interpret(person_layer=PERSON)


def test_the_persons_layer_replaces_only_what_it_contradicts(fake):
    merged = JudgedMerge().interpret(person_layer=PERSON)
    ids = {a["id"] for a in merged["assumptions"]}
    assert "axiology-farthest-future" not in ids and "pat-axiological-2" in ids
    assert {"epistemology-unknowns-equal", "axiology-communal-benefit", "ontology-structure", "pat-epistemological-1"} <= ids   # everything unstated keeps the author's
    assert merged["replaced"] == [{"id": "axiology-farthest-future", "by": "pat-axiological-2"}]
    assert merged["fingerprint"] != framework.author_framework()["fingerprint"]
    JudgedMerge().interpret(person_layer=PERSON)
    assert fake.calls == 1   # the same layer is judged once: Reuse unchanged outputs
    assert fake.models[-1] == "claude-sonnet-5-5"   # the merge is foundational: kept, and read by every judgement after it, so not the cheapest tier


def test_one_place_caller_then_project_then_author(fake, tmp_path, tmp_path_factory):
    (tmp_path / "mine.json").write_text(json.dumps({"holder": "Org", "assumptions": [{"kind": "methodological", "text": "Ranks are enough."}]}))
    (tmp_path / "esoi.toml").write_text('[philosophy]\nassumptions = "mine.json"\n')
    author = framework.author_framework()["fingerprint"]
    project = call_context.resolve(None, tmp_path)
    assert any(a["id"].startswith("org-methodological") for a in project["assumptions"]) and project["fingerprint"] != author
    with call_context.using_framework(PERSON) as person:
        assert not any(a["id"].startswith("org-") for a in person["assumptions"])   # the caller's layer wins over the project's
        assert call_context.framework() is person                                    # and every call inside carries it
    assert call_context.resolve(None, tmp_path_factory.mktemp("bare"))["fingerprint"] == author


def test_contextual_selection_reads_the_framework_the_call_carries(fake):
    from esoi.runtime.implementation_selection import declare, selection_cascade
    with call_context.using_framework(None) as held:
        assert selection_cascade.choose("interpret-philosophy", scope="esoi").framework == held["fingerprint"]
    assert declare.framework is call_context.framework


def test_upstream_walks_from_the_judgement_to_its_assumptions_and_asks_the_owner(fake):
    judge = ModelJudge()
    held = JudgedMerge().interpret(person_layer=PERSON)
    record = judge.apply("how to share?", "weighing-metric-parts", held)
    found = judge.upstream(record, "how to share?", "weighing-metric-parts", held)
    steps = [s["step"] for s in found["upstream"]]
    assert steps == ["application", "judgement", "earlier judgements", "assumptions applied", "framework"]
    applied = found["upstream"][3]["assumptions"][0]
    assert applied["id"] == "epistemology-unknowns-equal" and applied["holder"] == "the author" and applied["text"]
    assert found["upstream"][4]["fingerprint"] == held["fingerprint"] and found["upstream"][4]["replaced"]
    assert "[epistemology-unknowns-equal]" in found["owner_question"] and "how to share?" in found["owner_question"] and chr(0x2014) not in found["owner_question"]
    assert fake.calls == 2   # one merge and one judgement; the walk calls no model


def test_the_owners_words_are_assumptions_with_their_holder_date_and_source():
    held = {a["id"]: a for a in framework.author_framework()["assumptions"]}
    for key, kind in (("epistemology-owner-perspective", "epistemological"), ("methodology-metric-probabilities", "methodological")):
        assert held[key]["kind"] == kind and held[key]["holder"] == "Joshua" and held[key]["date"] == "2026-12-17" and held[key]["cited"] == "conversation with Claude Code"
    assert held["epistemology-owner-perspective"]["text"] == "Yes intent owner perspective counts"
    assert held["methodology-metric-probabilities"]["source"].startswith("the root assumption is not at the word rating")


RECORDED = json.loads((Path(framework_judged.__file__).with_name("derived_judgements.json")).read_text(encoding="utf-8"))


def test_the_owners_confirmed_d4_equals_the_structural_arm_for_the_same_case():
    d4 = RECORDED["judgements"]["D4"]
    assert d4["confirmed"]["by"] == "Joshua" and len(d4["drafts_corrected"]) == 3
    assert "A gets 0.5" in d4["judgement"] and "explicit" in d4["judgement"]
    structure = d4["confirmed"]["structure"]
    parts = framework_judged.leaves(structure)
    # the arm, judging the same case (a known "A matters more" and two parts with no known difference) as the confirmed structure, shares exactly as the owner's judgement says
    arm = framework_judged.weigh(parts, {"known": [{"claim": "A matters more than B or C", "basis": "owner"}]},
                                 lambda decision, solution: {"judgement": json.dumps(structure), "assumptions_applied": [], "framework": "f"})
    assert arm["weights"] == pytest.approx({"A": 0.5, "B": 0.25, "C": 0.25})
    many = ["A"] + [f"P{i}" for i in range(6)]
    assert framework_judged.share_out(["A", many[1:]])["A"] == pytest.approx(0.5)        # with any number of others, A is 0.5 and the rest split the other half equally
    assert framework_judged.share_out(["A", many[1:]])["P0"] == pytest.approx(0.5 / 6)


def test_derive_never_regenerates_a_confirmed_judgement_and_passes_it_on():
    seen = []

    class Judge:
        def apply(self, decision, solution, model="", prior=()):
            seen.append((decision, [p["id"] for p in prior]))
            return {"judgement": f"made {decision}", "assumptions_applied": [], "earlier_applied": [], "framework": "f"}
    entries = {k: {"decision": k} for k in framework_judged.DEPENDS}
    entries["D4"] = {"decision": "D4", "judgement": "the owner's", "confirmed": {"by": "Joshua"}}
    found = framework_judged.derive(Judge(), entries, ["D5", "D4"], "m")
    assert found["D4"]["judgement"] == "the owner's" and [d for d, _ in seen if d == "D4"] == []
    assert ("D5", ["D4"]) in seen                                                         # D5 is derived with the owner's D4 as its prior


def confirmed_entries():
    entries = {k: {"decision": k} for k in framework_judged.DEPENDS}
    entries["D4"] = {"decision": "D4", "judgement": "the owner's", "assumptions_applied": [{"id": "methodology-explicit-structure"}, {"id": "ontology-structure"}],
                     "confirmed": {"by": "Joshua"}}
    return entries


class Counting:
    def __init__(self):
        self.asked = []

    def apply(self, decision, solution, model="", prior=()):
        self.asked.append(decision)
        return {"judgement": f"made {decision}", "assumptions_applied": [], "earlier_applied": [], "framework": "f"}


def test_a_confirmed_judgement_carries_over_to_a_persons_framework_unless_a_replaced_assumption_was_applied():
    unrelated, judge = ["epistemology-owner-perspective"], Counting()
    kept = framework_judged.derive(judge, confirmed_entries(), ["D4"], "m", replaced=unrelated)      # the merge replaced an assumption D4 did not apply
    assert kept["D4"]["judgement"] == "the owner's" and "rederived_because" not in kept["D4"] and judge.asked == []
    judge = Counting()
    again = framework_judged.derive(judge, confirmed_entries(), ["D4"], "m", replaced=["ontology-structure", "axiology-individuation"])   # one D4 applied was replaced
    assert again["D4"]["judgement"] == "made D4" and again["D4"]["rederived_because"] == ["ontology-structure"] and judge.asked.count("D4") == 1


def test_the_owners_correction_is_a_lesson_the_judge_reads_on_later_judgements(fake):
    from esoi.standards.apply_philosophy.interface import lessons
    assert "never average over invented sizes" in lessons() and "(1 + 1/2 + ... + 1/n)/n" in lessons()
    seen = []
    class Spy(Fake):
        def answer(self, messages, model=None, system=None):
            seen.append(messages[0]["content"])
            return super().answer(messages, model, system)
    fake_provider = Spy()
    ModelJudge(provider=fake_provider).apply("anything", "s", framework.author_framework())
    assert "never average over invented sizes" in seen[0]


def test_a_second_framework_in_sequence_never_sees_the_first_ones_state(fake, monkeypatch):
    """Order dependence would be a bug: after the author's framework has judged (and kept) a decision, a person's framework judges the same decision from its own
    framework, its own roots and its own keys, with no kept output and no context carried over."""
    prompts = []
    original = fake.answer
    fake.answer = lambda messages, model=None, system=None: prompts.append(messages[0]["content"]) or original(messages, model, system)
    author = call_context.resolve(None)
    with call_context.using_framework(None):
        first = ModelJudge().apply("how to share?", "weighing-metric-parts")
        again = ModelJudge().apply("how to share?", "weighing-metric-parts")
    assert (first["reused"], again["reused"], first["framework"]) == (False, True, author["fingerprint"])
    before = len(prompts)
    with call_context.using_framework(PERSON) as persons:
        second = ModelJudge().apply("how to share?", "weighing-metric-parts")
        assert call_context.framework() is persons and persons["fingerprint"] != author["fingerprint"]
    assert second["reused"] is False and second["framework"] == persons["fingerprint"]       # the author's kept judgement is not returned for the person
    asked = "\n".join(prompts[before:])
    assert persons["fingerprint"] in asked and author["fingerprint"] not in asked and "pat-epistemological-1" in asked
    assert call_context.RESOLVED.get() is None or call_context.RESOLVED.get()["fingerprint"] == author["fingerprint"]   # leaving the block leaves nothing of the person's behind


def test_apply_philosophy_reuses_until_the_framework_changes(fake):
    judge = ModelJudge()
    first = judge.apply("how to share?", "weighing-metric-parts", framework.author_framework())
    again = judge.apply("how to share?", "weighing-metric-parts", framework.author_framework())
    assert (first["reused"], again["reused"], fake.calls) == (False, True, 1)
    assert [a["id"] for a in first["assumptions_applied"]] == ["epistemology-unknowns-equal"]   # an id the framework does not hold is dropped
    changed = judge.apply("how to share?", "weighing-metric-parts", JudgedMerge().interpret(person_layer=PERSON))
    assert changed["reused"] is False and changed["judgement"] == "unequal" and changed["framework"] != first["framework"]


def test_a_kept_output_is_never_returned_after_its_implementation_changes(tmp_path):
    reuse.record("s", {"a": 1}, {}, "v1", {"x": 1}, directory=str(tmp_path))
    assert reuse.lookup("s", {"a": 1}, {}, "v1", directory=str(tmp_path))["reused"]
    assert not reuse.lookup("s", {"a": 1}, {}, "v2", directory=str(tmp_path))["reused"]
    assert not reuse.lookup("s", {"a": 1}, {}, "v1", keep="never", directory=str(tmp_path))["reused"]
    told = []
    reuse.DEPENDENTS["s"] = [lambda name, old, new: told.append((name, old, new))]
    reuse.record("s", {"a": 1}, {}, "v2", {"x": 2}, directory=str(tmp_path))
    reuse.DEPENDENTS.clear()
    assert told == [("s", "v1", "v2")] and reuse.stale({"s": "v3"}, str(tmp_path)) == ["s"]


@pytest.mark.parametrize("said, weights", [
    ('["a", "b", "c"]', {"a": 1 / 3, "b": 1 / 3, "c": 1 / 3}),                       # D2: no known difference, equal shares
    ("['a', ['b', 'c']]", {"a": 0.5, "b": 0.25, "c": 0.25}),                          # D3 and D2: a is its own node beside {b, c}
    ('["a", ["b", ["c", "d"]]]', {"a": 0.5, "b": 0.25, "c": 0.125, "d": 0.125})])     # every group is a named node
def test_weighing_shares_the_judged_structure_in_code(said, weights):
    parts = sorted(weights)
    judge = lambda decision, solution: {"judgement": said, "assumptions_applied": [{"id": "x"}], "framework": "f"}
    out = framework_judged.weigh(parts, {"known": []}, judge)
    assert out["weights"] == pytest.approx(weights) and "f" in out["source"]


def test_a_judgement_that_writes_weights_instead_of_a_structure_is_refused():
    with pytest.raises(ValueError, match="no structure"):
        framework_judged.weigh(["a", "b"], {}, lambda d, s: {"judgement": '{"a": 0.6, "b": 0.4}', "assumptions_applied": [], "framework": "f"})


def test_weighing_refuses_a_structure_for_other_parts():
    with pytest.raises(ValueError, match="not exactly the parts"):
        framework_judged.weigh(["a", "b"], {}, lambda d, s: {"judgement": '["a", "c"]', "assumptions_applied": [], "framework": "f"})


def test_the_holders_interpretation_is_part_of_the_framework():
    found = framework.author_framework()
    structure = next(a for a in found["assumptions"] if a["id"] == "ontology-structure")
    assert structure["interpretations"][0]["holder"] == "Joshua" and "likelihood is always present" in structure["interpretations"][0]["text"]
    assert "likelihood is always present" in framework.render(found)
    bare = {**found, "assumptions": [{k: v for k, v in a.items() if k != "interpretations"} for a in found["assumptions"]]}
    assert framework.fingerprint(bare) != found["fingerprint"]


@pytest.mark.skipif(not os.environ.get("ESOI_MODEL_COMMAND"), reason="live proof: needs ESOI_MODEL_COMMAND (a cheap model command)")
def test_live_a_persons_assumption_changes_a_weighing_decision(tmp_path, monkeypatch):
    """The model judges only the structure; code shares the weight, so the numbers are exact. The author's framework counts evidence and the intent owner's
    own perspective as knowing a difference, and not anyone else's untested view; a person's assumption that evidence counts more than perspective removes the owner's."""
    import esoi
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    parts = ["accuracy", "cost", "time"]
    thirds = {p: 1 / 3 for p in parts}
    halved = {"accuracy": 0.5, "cost": 0.25, "time": 0.25}
    claim = "accuracy matters more than cost or time"
    owner, evidence, other = ([{"claim": f"the intent owner states that {claim}" if basis == "owner" else f"a test shows that {claim}" if basis == "evidence" else f"a colleague thinks that {claim}", "basis": basis}] for basis in ("owner", "evidence", "perspective"))
    evidence_first = {"holder": "Sam", "assumptions": [{"kind": "epistemological", "text": "Evidence counts more than perspective: what someone only believes or prefers does not make one option count more than another until evidence supports it."}]}

    def weigh(layer, known):
        with call_context.using_framework(layer):
            return esoi.run("weighing-metric-parts", {"parts": parts, "evidence": {"known": known}}, arms={"weighing-metric-parts": "framework-judged"})["weights"]
    assert weigh(None, []) == pytest.approx(thirds)                      # the author's D2: no known difference, equal shares
    assert weigh(None, evidence) == pytest.approx(halved)                # D3 with D2: accuracy is its own node beside {cost, time}
    assert weigh(None, owner) == pytest.approx(halved)                   # the author's framework: the intent owner's perspective counts as knowing
    assert weigh(None, other) == pytest.approx(thirds)                   # and a colleague's untested view does not
    assert weigh(evidence_first, owner) == pytest.approx(thirds)         # a person's "evidence counts more than perspective" removes the owner's claim too
