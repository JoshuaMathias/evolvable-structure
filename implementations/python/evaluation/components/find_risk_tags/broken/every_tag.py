"""VALIDITY: every tag of the table applies to everything; the cases must refuse it."""
from shared_fixtures.interface import tags_fixture
from esoi.understanding.risk_tags.interface import Found


def build(meter):
    return tags_fixture.finder(lambda specifications, files, table: [Found(tag, "always") for tag in table])
