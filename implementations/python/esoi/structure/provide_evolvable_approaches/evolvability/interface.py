"""The approaches to staying changeable that are carried out in code: each is a function, and an implementation applies one by filling in its parameters. Importing this module runs nothing."""
from typing import Any

from esoi.runtime.implementation_selection.declare import solution
from esoi.structure.provide_evolvable_approaches.evolvability.data_model import DataModel, Shape

__all__ = ["DataModel", "Shape", "evolve_data_model"]


@solution("evolve-data-model", kind="event", example={"shapes": (Shape("one word", str.isalpha, str.lower, str),), "examples": {"Ada": "ada"}})
def evolve_data_model(shapes: Any, examples: Any) -> DataModel:
    """The one way in to stored data whose shape may change: ``shapes`` from the oldest to the newest, and ``examples`` of real stored data with the facts each holds."""
