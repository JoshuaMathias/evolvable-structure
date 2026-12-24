"""CURRENT: the standards that have the tag, and the settings and measures of its row. Zero model calls."""
from shared_fixtures.interface import tags_fixture
from esoi.understanding.risk_tags import interface


def build(meter):
    return tags_fixture.applyer(interface.from_the_tag_table)
