"""Evolve a data model: readers get the same facts whichever shape held them, and the examples show when they would not."""
import pytest

from esoi.structure.provide_evolvable_approaches.evolvability.interface import Shape, evolve_data_model

OLD = Shape("name", recognises=lambda s: "," not in s, read=lambda s: (s, "en"))
NEW = Shape("name and language", recognises=lambda s: "," in s, read=lambda s: tuple(s.split(",")), write=",".join)
EXAMPLES = {"Ada": ("Ada", "en"), "Ada,fr": ("Ada", "fr")}


def test_a_reader_gets_the_same_facts_from_every_shape_and_the_newest_is_written():
    model = evolve_data_model(shapes=(OLD, NEW), examples=EXAMPLES)
    assert model.read("Ada") == ("Ada", "en") and model.read("Ada,fr") == ("Ada", "fr")
    assert model.write(model.read("Ada")) == "Ada,en" and model.disturbed() == []


def test_a_shape_that_changes_what_readers_get_or_loses_a_fact_is_shown():
    wrong = Shape("name", OLD.recognises, read=lambda s: (s, ""))
    lossy = Shape(NEW.name, NEW.recognises, NEW.read, write=lambda facts: facts[0] + ",en")
    assert "reads as" in evolve_data_model(shapes=(wrong, NEW), examples=EXAMPLES).disturbed()[0]
    assert "loses facts" in evolve_data_model(shapes=(OLD, lossy), examples=EXAMPLES).disturbed()[0]


def test_a_shape_with_no_example_is_shown_because_nothing_proves_its_readers_still_work():
    assert "name: no example" in evolve_data_model(shapes=(OLD, NEW), examples={"Ada,fr": ("Ada", "fr")}).disturbed()[0]


def test_a_model_that_could_not_keep_its_promise_is_refused():
    for shapes in ((), (OLD, OLD), (NEW, OLD)):
        with pytest.raises(ValueError):
            evolve_data_model(shapes=shapes, examples={})
    with pytest.raises(ValueError, match="no known shape"):
        evolve_data_model(shapes=(NEW,), examples={}).read("Ada")
