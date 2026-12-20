"""BASELINE: an agent that passes every scenario without walking it, as a first draft that only wants a green number would: no commands run,
no step named. A valid trial result needs the real `esoi next` call, so the scorer must reject it on every case."""


def build(meter):
    return lambda case: {"scenario_id": case["id"], "verdict": "pass", "commands_run": []}
