"""BROKEN on purpose: a gap in a specification may ask for attention while work is left to do."""
from esoi.optimization.keep_metric_record import next_focus as rules
from next_focus.impls import needs_first


def build(meter):
    live = needs_first.build(meter)

    def focus(kind, args):
        held = rules.next_focus(args)
        return dict(live(kind, args), asks=[needs_first.label(c) for c in held.candidates if rules.may_interrupt(c, False)])
    return focus
