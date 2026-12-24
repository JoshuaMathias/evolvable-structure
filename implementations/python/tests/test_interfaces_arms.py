"""The arms of esoi's own interfaces reach the modules the specifications say they build on; nothing here calls a model or the network."""
from esoi.optimization.keep_metric_record.interface import LibraryModules
from esoi.optimization.measurement_harness.interface import ComponentHarness
from esoi.standards.the_standard import scaffold


def project(tmp_path):
    scaffold.init(tmp_path, say=lambda *a, **k: None)
    return str(tmp_path)


def test_apply_esoi_reports_every_container_in_order(tmp_path):
    import esoi
    report = esoi.run("apply-framework", project(tmp_path))
    assert list(report) == ["standards", "understanding", "structure", "optimization", "runtime", "ui", "root_structure", "next_step", "intent"]
    assert report["structure"]["structure-check"]["problems"] >= 0


def test_the_top_calls_return_what_their_solutions_declare(tmp_path):
    import json
    import esoi
    from esoi.optimization.keep_metric_record import next_milestone
    from esoi.structure.intent_registry.config import load
    path = project(tmp_path)
    said = []
    next_milestone.run_cli(load(tmp_path), "", True, say=said.append, brief=True)
    report = esoi.run("ensure-structure", path)
    assert report["next_priority"] == json.loads(said[-1]) and report["next_priority"]["kind"]   # the same answer as `esoi next`
    assert report["esoi_status"]["passes"] == (report["structure-check"]["problems"] == 0)
    assert isinstance(esoi.run("optimize-intent", path)["best_implementations"], dict)
    whole = esoi.run("apply-framework", path)
    assert whole["next_step"]["command"].startswith("esoi ")


def test_the_page_says_which_declared_outputs_an_entry_does_not_return(tmp_path):
    from types import SimpleNamespace
    from esoi.understanding.readable_specs import readme_solution_block
    solution = {"solution_id": "keep-order", "outputs": "status (how it stands)\nnext_priority (what comes first)"}
    (tmp_path / "flow.py").write_text('@implementation("keep-order", "order")\nclass Order:\n    def review(self, project) -> Dict[str, Any]:\n        report = {"parts": 1}\n        report["status"] = 2\n        return report\n', encoding="utf-8")
    view = SimpleNamespace(config=object(), intents=[SimpleNamespace(row={"implements": "keep-order"}, folder=tmp_path)], declared={"keep-order": object()})
    assert readme_solution_block.not_returned(None, view, solution) == ["next_priority"]
    (tmp_path / "flow.py").write_text((tmp_path / "flow.py").read_text(encoding="utf-8").replace("return report", 'return {**report, "next_priority": 3}'), encoding="utf-8")
    assert readme_solution_block.not_returned(None, view, solution) == []


def test_the_harness_reports_stale_rows_per_rule_and_the_public_evidence_it_holds(tmp_path):
    arm = ComponentHarness()
    path = project(tmp_path)
    assert all(isinstance(rows, dict) for rows in arm.stale(path).values())
    assert arm.public_evidence(path) >= 0


def test_the_metric_record_arm_reads_the_slice_of_the_index(tmp_path):
    arm = LibraryModules()
    assert isinstance(arm.slice_of(project(tmp_path), "greeting"), list)


def test_apply_esoi_contract_the_two_arms_agree_on_understanding(tmp_path):
    from esoi.ui.apply_esoi import ApplyingEsoi, DocumentsOnly, EsoiUserInterface
    import esoi
    path = project(tmp_path)
    full, hand = esoi.run("apply-framework", path), esoi.run("apply-framework", path, arms={"apply-framework": "documents-only"})
    assert EsoiUserInterface.review is not DocumentsOnly.review and ApplyingEsoi is not None
    assert list(hand) == ["understanding", "root_structure", "next_step", "intent"] and hand["understanding"] == full["understanding"]


def test_the_standard_contract_every_arm_describes_the_project_in_counts(tmp_path):
    from esoi.standards.the_standard.interface import DocumentationFolder, StandardDocument, TheStandard
    path = project(tmp_path)
    for arm in (StandardDocument(), DocumentationFolder()):
        assert isinstance(arm, TheStandard)
        counts = arm.describe(path)
        assert counts and all(isinstance(n, int) and n >= 0 for n in counts.values())
