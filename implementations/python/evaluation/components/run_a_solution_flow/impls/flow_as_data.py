"""CURRENT: ``esoi.runtime.run_a_solution_flow.flow_run`` on flows written as data in ``flow.json``. Zero model calls."""
from shared_fixtures.interface import flow_fixture
from esoi.runtime.run_a_solution_flow import flow_run


def build(meter):
    return flow_fixture.runner(flow_fixture.written_as_data, flow_run)
