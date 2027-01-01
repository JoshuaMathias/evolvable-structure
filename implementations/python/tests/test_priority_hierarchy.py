from esoi.optimization.keep_metric_record import next_focus as rules
from esoi.optimization.keep_metric_record.schedule import Block, block_now


def intent(name, target, under=()):
    return {"intent_id": name, "solutions": [{"solution_id": f"s-{name}", "milestones": [{"key": "m", "target": target}]}] if target is not None else [],
            "under": [{"key": k, "target": t} for k, t in under]}


def names(value):
    return [i.intent_id for i in rules.branches(rules.situation(value))]


def test_the_soonest_date_leads_and_the_owners_order_only_settles_ties():
    held = {"now": "2027-01-01", "intents": [intent("late", "2027-03-01"), intent("none", None), intent("soon", "2027-01-05"), intent("tie", "2027-03-01")]}
    assert names(held) == ["soon", "late", "tie", "none"]
    assert rules.next_focus(held).priority.intent_id == "soon"


def test_the_highest_level_decides_before_anything_below_it():
    held = {"now": "2027-01-01", "intents": [intent("a", "2027-01-02", [("later", "2027-06-01")]), intent("b", "2027-05-01", [("sooner", "2027-02-01")]),
                                            intent("c", "2027-04-01", [("sooner", "2027-02-01")])]}
    assert names(held) == ["c", "b", "a"]


def test_a_scheduled_scope_comes_first_only_during_its_block():
    block = {"scope": "late", "start": "07:00", "end": "08:00", "actor": "me"}
    held = {"intents": [intent("soon", "2027-01-05"), intent("late", "2027-03-01")], "schedule": [block], "actor": "me"}
    assert names({**held, "now": "2027-01-04T07:30:00"}) == ["late", "soon"]
    assert names({**held, "now": "2027-01-04T09:00:00"}) == names({**held, "now": "2027-01-04T07:30:00", "actor": "someone else"}) == ["soon", "late"]


def test_the_most_particular_block_and_one_past_midnight():
    import datetime
    night, short = Block("night", "22:00", "02:00", (0,)), Block("short", "23:00", "23:30")
    assert block_now([night, short], datetime.datetime(2027, 1, 4, 23, 10)).scope == "short"
    assert block_now([night], datetime.datetime(2027, 1, 5, 1, 0)).scope == "night", "began Monday"
    assert block_now([night], datetime.datetime(2027, 1, 5, 23, 0)) is None
