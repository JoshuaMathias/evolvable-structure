"""VALIDITY: the choice is worked out again on every call, as it was before it was kept; the ceilings must refuse it."""
from shared_fixtures.interface import overhead_fixture
import esoi


def build(meter):
    return overhead_fixture.runner(esoi, "from esoi.runtime.implementation_selection import settled_choice; settled_choice.settle = lambda *given: None")
