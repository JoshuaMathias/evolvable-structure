"""Evolve a data model in code: readers get facts and writers state facts, and only the shapes know how the facts are stored.

A fact is a value of a frozen dataclass, the stable part everyone else uses. A ``Shape`` is one way the facts have been stored: how to recognise it, how to
read facts from it and, for the newest one, how to write them. ``DataModel`` reads whichever shape it is given and writes the newest, so a reader never
learns that the shape changed. Adding to the facts is safe when the new field has a default: old data has no value for it, and old readers don't ask.

    from esoi import Shape, evolve_data_model

    greeting_store = evolve_data_model(
        shapes=(Shape("name only", recognises=lambda s: "," not in s, read=lambda s: Greeting(s)),
                Shape("name, language", recognises=lambda s: "," in s, read=..., write=...)),
        examples={"Ada": Greeting("Ada"), "Ada,fr": Greeting("Ada", "fr")})
    greeting_store.read("Ada")        # the same facts, whichever shape they were stored in

``examples`` are real stored data with the facts each one holds, at least one for every shape. They are what shows that dependents still work, so
``disturbed`` runs all of them, and a test needs only ``assert not model.disturbed()``. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, List, Mapping, Optional, Tuple

from esoi.runtime.implementation_selection.declare import implementation


@dataclass(frozen=True)
class Shape:
    """One way the facts are or were stored."""
    name: str
    recognises: Callable[[Any], bool]
    read: Callable[[Any], Any]
    write: Optional[Callable[[Any], Any]] = None   # needed for the newest shape; an older one keeps it only while its writers remain


@dataclass(frozen=True)
class DataModel:
    """The one way in to stored data whose shape may change. ``shapes`` go from the oldest to the newest."""
    shapes: Tuple[Shape, ...]
    examples: Tuple[Tuple[Any, Any], ...]

    def shape_of(self, stored: Any) -> Shape:
        """The newest shape that recognises the stored data."""
        for shape in reversed(self.shapes):
            if shape.recognises(stored):
                return shape
        raise ValueError(f"no known shape recognises {stored!r}; known, oldest first: {', '.join(shape.name for shape in self.shapes)}")

    def read(self, stored: Any) -> Any:
        """The facts, whichever shape they are stored in."""
        return self.shape_of(stored).read(stored)

    def write(self, facts: Any) -> Any:
        """The facts in the newest shape."""
        return self.shapes[-1].write(facts)

    def disturbed(self) -> List[str]:
        """Each example whose facts a reader would no longer get, read as stored or after it is moved to the newest shape. Empty means nobody is disturbed."""
        problems = []
        for stored, facts in self.examples:
            shape = self.shape_of(stored).name
            if self.read(stored) != facts:
                problems.append(f"{shape}: {stored!r} reads as {self.read(stored)!r}, not {facts!r}")
            elif self.read(self.write(facts)) != facts:
                problems.append(f"{shape}: {stored!r} loses facts when moved to {self.shapes[-1].name}: {self.read(self.write(facts))!r}, not {facts!r}")
        covered = {self.shape_of(stored).name for stored, _ in self.examples}
        return problems + [f"{shape.name}: no example, so nothing shows that its readers still work" for shape in self.shapes if shape.name not in covered]


@implementation("evolve-data-model", "facts-over-shapes")
def facts_over_shapes(shapes: Any, examples: Any) -> DataModel:
    """Refuses a model that could not keep its promise: no shape, two of one name, or a newest shape nothing can be written in."""
    listed = tuple(shapes)
    names = [shape.name for shape in listed]
    if not listed or len(set(names)) != len(names):
        raise ValueError(f"a data model needs shapes with different names, oldest first; got {names}")
    if listed[-1].write is None:
        raise ValueError(f"the newest shape {names[-1]!r} has no write, so nothing could be stored in it")
    return DataModel(listed, tuple(examples.items() if isinstance(examples, Mapping) else examples))
