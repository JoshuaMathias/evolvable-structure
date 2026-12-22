"""CURRENT: the live rules, ``esoi.optimization.keep_metric_record.next_focus``: what the next priority needs, then the framework's own order, then the least certain. Zero model calls."""
from esoi.optimization.keep_metric_record import next_focus as rules


def label(c):
    if c.kind == rules.DO:
        return f"do:{c.about[0]}"
    return f"specify/{c.lack}:{c.solution_id or (c.about[0] if c.about else c.intent_id)}" if c.kind == rules.SPECIFY else f"{c.kind}:{c.solution_id}"


def build(meter):
    def focus(kind, args):
        found = rules.next_focus(args)
        return {"priority": (found.priority.milestone or found.priority.work_id) if found.priority else "", "order": [label(c) for c in found.candidates], "asks": [label(c) for c in found.interrupting],
                "tied": len(rules.tied(found.candidates))}
    return focus
