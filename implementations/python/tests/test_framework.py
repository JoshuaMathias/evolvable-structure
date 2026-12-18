"""The interpretive framework: the author's layer as data, Interpret philosophy's merge, the one place it is set, the context that carries it,
Apply philosophy with Reuse unchanged outputs, and Weighing under it. Offline: a fake provider answers where a model would; the live proof at the
end runs only when ESOI_MODEL_COMMAND is set."""
import json
import os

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
    """Answers like a model: Interpret's judge says Pat's axiological assumption contradicts the author's farthest-future one; Apply's judge names an assumption."""

    def __init__(self):
        self.calls = 0

    def answer(self, messages, model=None, system=None):
        self.calls += 1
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
    assert all(a["id"] and a["text"] and a["source"] == "author" for a in found["assumptions"])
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


@pytest.mark.parametrize("said, weights", [('{"a": "1/2", "b": "50%"}', {"a": 0.5, "b": 0.5}), ("{'a': 3, 'b': 1}", {"a": 0.75, "b": 0.25})])
def test_weighing_reads_the_judgement_as_weights(said, weights):
    judge = lambda decision, solution: {"judgement": said, "assumptions_applied": [{"id": "x"}], "framework": "f"}
    out = framework_judged.weigh(["a", "b"], {"known": []}, judge)
    assert out["weights"] == pytest.approx(weights) and "f" in out["source"]


def test_weighing_refuses_weights_for_other_parts():
    with pytest.raises(ValueError, match="not the parts"):
        framework_judged.weigh(["a", "b"], {}, lambda d, s: {"judgement": '{"a": 1, "c": 1}', "assumptions_applied": [], "framework": "f"})


@pytest.mark.skipif(not os.environ.get("ESOI_MODEL_COMMAND"), reason="live proof: needs ESOI_MODEL_COMMAND (a cheap model command)")
def test_live_a_persons_assumption_changes_a_weighing_decision(tmp_path, monkeypatch):
    import esoi
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    parts = ["accuracy", "cost", "time"]
    person = {"holder": "Test person", "assumptions": [{"kind": "epistemological", "text": "Evidence counts more than perspective: what someone only believes or prefers does not make one option count more than another until evidence supports it."}]}
    perspective = [{"claim": "the owner says accuracy matters more than cost or time", "basis": "perspective"}]

    def weigh(layer, known):
        with call_context.using_framework(layer):
            return esoi.run("weighing-metric-parts", {"parts": parts, "evidence": {"known": known}}, arms={"weighing-metric-parts": "framework-judged"})["weights"]
    nothing_known = weigh(None, [])
    assert all(abs(v - 1 / 3) < 0.01 for v in nothing_known.values())             # the author's D2: equal shares
    author, person_view = weigh(None, perspective), weigh(person, perspective)
    assert author["accuracy"] > 0.4                                                # the author's framework lets the owner's perspective count
    assert all(abs(v - 1 / 3) < 0.01 for v in person_view.values())                # the person's assumption removes that
