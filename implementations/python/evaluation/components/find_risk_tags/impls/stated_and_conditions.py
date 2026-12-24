"""CURRENT: what is stated, what general solutions have, and the conditions in the tag table. Zero model calls."""
from shared_fixtures.interface import tags_fixture
from esoi.understanding.risk_tags import interface


def build(meter):
    return tags_fixture.finder(interface.stated_and_conditions)
