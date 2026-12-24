"""BASELINE: what the author wrote on the solution. Zero model calls."""
from shared_fixtures.interface import tags_fixture
from esoi.understanding.risk_tags import interface


def build(meter):
    return tags_fixture.finder(interface.stated_only)
