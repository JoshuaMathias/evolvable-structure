"""CURRENT: ``esoi.runtime.run_a_solution_flow.flow_function`` on the same flows written as functions, with each call recorded. Zero model calls."""
from shared_fixtures.interface import flow_fixture
from esoi.runtime.run_a_solution_flow import flow_run


def build(meter):
    return flow_fixture.runner(flow_fixture.written_as_function, flow_run)
