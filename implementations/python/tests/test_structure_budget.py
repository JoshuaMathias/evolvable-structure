"""structure-budget's written weighing rule reports each rule with the exceptions made to it, not only counts."""
from esoi.structure.structure_budget import interface


def test_each_rule_is_listed_with_its_exceptions_and_the_reasons_missing():
    waivers = [{"rule": "S10", "path": "a", "reason": "paid run waits for approval"}, {"rule": "S10", "path": "b", "reason": " "},
               {"rule": "S24", "path": "c", "reason": "because"}]
    found = interface.elements_of({"S10": "A selection follows measurements.", "S11": "Every solution is in a component."}, waivers)
    assert found == [{"element": "rule S10", "statement": "A selection follows measurements.", "exceptions": 2, "reasonless": 1},
                     {"element": "rule S11", "statement": "Every solution is in a component.", "exceptions": 0, "reasonless": 0}]


def test_describe_keeps_the_counts_and_adds_the_elements(tmp_path):
    from esoi.understanding.the_standard import scaffold
    scaffold.init(tmp_path, package="demo", say=lambda text: None)
    report = interface.WrittenWeighingRule().describe(str(tmp_path))
    assert report["rules"] == len(report["elements"]) and report["waivers"] == 0 and report["reasonless_waivers"] == 0
    assert all(e["element"].startswith("rule ") and e["statement"] for e in report["elements"])
