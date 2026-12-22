"""The simplest rule: whatever is least settled comes first, in the order listed, and anything may ask. It does not look at what the next priority needs."""
from esoi.optimization.keep_metric_record import next_focus as rules
from next_focus.impls.needs_first import label


def build(meter):
    def focus(kind, args):
        found = rules.next_focus(args)
        ranked = sorted(found.candidates, key=lambda c: (c.rank, -1.0 if c.certainty is None else c.certainty))
        return {"priority": (found.priority.milestone or found.priority.work_id) if found.priority else "", "order": [label(c) for c in ranked], "asks": [label(c) for c in ranked], "tied": 1 if ranked else 0}
    return focus
