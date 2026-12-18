"""Rule S49: the review prompt for a solution whose implementations may serve different purposes (a prompt, never a verdict)."""
from types import SimpleNamespace

from esoi.structure.structure_check.rules import intents as rules


def ctx(solutions, implementations=(), waivers=()):
    registry = SimpleNamespace(every_solution=lambda: solutions, implementations=list(implementations))
    return SimpleNamespace(registry=registry, waived=lambda rule, key: (rule, key) in set(waivers))


def test_implementations_with_little_in_common_get_a_review_prompt_and_alike_ones_do_not():
    unlike = [{"solution_id": "acting", "implementation_id": f"acting:{n}", "name": n, "description": d} for n, d in (
        ("One-call edit", "writes one file with a single request"), ("MCP write", "forwards an operation to a connected server"),
        ("Claude Code runner", "launches a coding agent that carries out an open goal across a repository"))]
    found = rules.review_prompts(ctx([], unlike))
    assert len(found) == 1 and found[0].startswith("S49 acting:") and "review prompt" in found[0] and "SAME job" in found[0] and "MCP write" in found[0]
    alike = [{"solution_id": "store", "implementation_id": f"store:{n}", "name": n, "description": "keeps cards in a local store on disk and finds cards by meaning"}
             for n in ("memory", "disk", "sqlite")]
    assert rules.review_prompts(ctx([], alike)) == []
    assert rules.review_prompts(ctx([], unlike[:2])) == []                                  # two arms are not enough to read as a list
    assert rules.review_prompts(ctx([], unlike, waivers=[("S49", "acting")])) == []
