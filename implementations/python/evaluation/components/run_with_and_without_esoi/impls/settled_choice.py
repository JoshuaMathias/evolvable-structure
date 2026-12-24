"""CURRENT: solutions as ``esoi`` calls them, the choice of implementation kept between calls and checked for change. Zero model calls."""
from shared_fixtures.interface import overhead_fixture
import esoi


def build(meter):
    return overhead_fixture.runner(esoi)
