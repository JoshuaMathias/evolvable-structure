"""One check run does each piece of work once: the entry child runs, the coherence report and the port scan are shared, and a
generated file rewritten with the same text does not make the entry child run again."""
import os

from esoi.structure.intent_registry import config
from esoi.structure.structure_check import check
from esoi.structure.structure_check.rules import entry_rules, registry_rules

from test_entry_rules import project  # noqa: F401  (the fixture)


def count_children(monkeypatch):
    calls = []
    real = entry_rules.child_json
    monkeypatch.setattr(entry_rules, "child_json", lambda ctx, args: calls.append(args) or real(ctx, args))
    return calls


def test_writing_docs_does_not_make_the_entry_children_run_again(project, monkeypatch):
    calls = count_children(monkeypatch)
    cfg = config.load(project)
    check.check_report(cfg)
    first = len(calls)
    assert first >= 1
    check.write_docs(cfg, say=lambda text: None)
    check.check_report(cfg)
    assert len(calls) == first   # the docs came out the same text, so what the entry check read did not change


def test_a_rewrite_with_the_same_text_keeps_the_entry_answer_but_a_changed_module_asks_again(project, monkeypatch):
    calls = count_children(monkeypatch)
    cfg = config.load(project)
    check.check_report(cfg)
    first = len(calls)
    page = project / "esoi" / "COMPONENTS.md"
    page.write_text(page.read_text(encoding="utf-8"), encoding="utf-8")
    os.utime(page, ns=(1, 2_000_000_000_000_000_000))   # only the modification time moved
    check.check_report(cfg)
    assert len(calls) == first
    module = project / "demo" / "greet.py"
    module.write_text(module.read_text(encoding="utf-8") + "\nCHANGED = 1\n", encoding="utf-8")
    check.check_report(cfg)
    assert len(calls) > first


def test_one_check_scans_the_ports_and_builds_the_coherence_report_once(project, monkeypatch):
    from esoi.structure.structure_check import coherence
    scans, reports = [], []
    real_ports, real_check = registry_rules.read_ports, coherence.check
    monkeypatch.setattr(registry_rules, "read_ports", lambda ctx: scans.append(1) or real_ports(ctx))
    monkeypatch.setattr(coherence, "check", lambda *a, **k: reports.append(k) or real_check(*a, **k))
    check.check_report(config.load(project))
    assert len(scans) == 1
    assert len(reports) == 1   # S38 and S50 both read the one report
