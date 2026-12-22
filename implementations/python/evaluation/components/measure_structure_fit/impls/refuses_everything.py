"""VALIDITY: refuses every change without reading it. No mistake passes, and the metric must still place it far below its bar. No model is called."""


def build(meter):
    return lambda kind, args: {"passes": False, "Belongs": None, "Builds": None}
