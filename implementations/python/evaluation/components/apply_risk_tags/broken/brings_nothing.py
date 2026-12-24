"""VALIDITY: tags are kept and nothing follows from them, as before this solution existed; the cases must refuse it."""
from shared_fixtures.interface import tags_fixture
from esoi.understanding.risk_tags.interface import Called


def build(meter):
    return tags_fixture.applyer(lambda found, table, standards: Called())
