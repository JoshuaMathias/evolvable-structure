"""BROKEN on purpose: a problem with no signal is asked about and lowers the score, which is what makes a writer invent one."""
from ground_problems.impls import recorded_signals


def build(meter):
    live = recorded_signals.build(meter)

    def ground(kind, args):
        out = live(kind, args)
        empty = [i for i, state in out["states"].items() if state == "assumed"]
        out["asked"] = sorted(set(out["asked"]) | set(empty))
        out["score"] = round((out["score"] or 0) * (1 - len(empty) / max(len(out["states"]), 1)), 4)
        return out
    return ground
