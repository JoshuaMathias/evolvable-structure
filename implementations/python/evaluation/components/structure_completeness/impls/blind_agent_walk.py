"""ALTERNATIVE: a blind agent walks each scenario through the Apply ESOI flow with the real ``esoi`` commands and submits a trial result.

``esoi run structure_completeness --impl blind_agent_walk --brief [--scenario ID]`` prints what the agent needs; ``--submit FILE`` validates
the agent's JSON result and stores it under ``trials/<scenario id>.json`` (a resubmission replaces it); a plain run (with ``--record`` to
log it) scores the stored results. The agent calls no model through the harness, so the run costs nothing here; the agent's own spend is its own.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TRIALS = HERE / "trials"
KINDS = ("missing", "ambiguous", "contradictory")
TEXT_FIELDS = ("failing_step", "doc_section", "missing_handler", "suggested_fix")
READ = ("docs/explanation/how-a-solution-is-applied-from-start-to-finish.md",
        "docs/reference/how-a-solution-is-applied-ai-detail.md")
EXAMPLE = {"scenario_id": "s00", "verdict": "fail", "kind": "missing", "failing_step": "the step where the walk stopped, in your words",
           "doc_section": "the heading of the section of the docs that should say it", "missing_handler": "the solution or person role that should handle it",
           "suggested_fix": "one sentence naming what to specify", "commands_run": ["esoi next", "esoi spec show ensure-structure"]}
CHECK_EXAMPLE = {"command": "esoi next", "expect": "a phrase the working command prints when it handles the scenario"}


def trial_problems(result, known_ids):
    """What is wrong with a submitted trial result, as sentences that say how to fix it; empty when it is valid."""
    if not isinstance(result, dict):
        return ["the file must hold one JSON object (see the example in the brief)"]
    wrong = []
    allowed = {"scenario_id", "verdict", "kind", "commands_run", "checks", "notes", "holder", *TEXT_FIELDS}
    if extra := sorted(set(result) - allowed):
        wrong.append(f"unknown field(s) {', '.join(extra)}: remove them (allowed: {', '.join(sorted(allowed))})")
    if result.get("scenario_id") not in known_ids:
        wrong.append(f"scenario_id {result.get('scenario_id')!r} is not one of {known_ids[0]} to {known_ids[-1]}: copy the id from the brief")
    if result.get("verdict") not in ("pass", "fail"):
        wrong.append('verdict must be exactly "pass" or "fail"')
    commands = result.get("commands_run")
    if not isinstance(commands, list) or not commands or not all(isinstance(c, str) and c.strip() for c in commands):
        wrong.append('commands_run must be a non-empty list of the exact commands you ran, for example ["esoi next", "esoi specs show ensure-structure"]')
    elif not any(re.search(r"\besoi\b(?:\s+--config\s+\S+)?\s+next\b", c) for c in commands):
        wrong.append("commands_run must include at least one `esoi next ...` call: the walk goes through the real next, not from memory")
    checks = result.get("checks", [])
    if not isinstance(checks, list) or not all(isinstance(c, dict) and set(c) <= {"command", "expect"} and str(c.get("command", "")).strip() and str(c.get("expect", "")).strip() for c in checks):
        wrong.append('checks, when given, is a list of {"command": "esoi ...", "expect": "text the output must contain"}: the commands are run in a fresh copy of the start state and the text is looked for')
    if "holder" in result and not re.match(r"^(ai|human|code)(:\S+)?$", str(result["holder"])):
        wrong.append('holder, when given, names who did the walk: ai, human or code, optionally with a name, for example "ai:haiku" or "human:a-person"')
    if result.get("verdict") == "fail":
        if result.get("kind") not in KINDS:
            wrong.append(f'a fail needs kind, one of {", ".join(KINDS)}')
        for name in TEXT_FIELDS:
            if not str(result.get(name) or "").strip():
                wrong.append(f"a fail needs {name} (non-empty text)")
    elif result.get("verdict") == "pass":
        for name in ("kind", *TEXT_FIELDS):
            if str(result.get(name) or "").strip():
                wrong.append(f"a pass leaves {name} out: it describes a failing step (change the verdict to fail, or delete {name})")
    for name in (*TEXT_FIELDS, "notes"):
        if "\u2014" in str(result.get(name) or ""):
            wrong.append(f"{name} contains an em dash: use two sentences, a comma, a colon or parentheses")
    return wrong


def brief(case, cases, config):
    """The self-contained instructions for one scenario (or, with no case, for the list of them); a scenario's start state is built fresh."""
    from structure_completeness import fixtures
    root = str(config.root)
    from esoi.structure.intent_registry import registry
    known = {r.get("solution_id") for r in registry.load(config).every_solution()}
    example = next(i for i in ("intent-registry", "apply-framework", "ensure-structure") if i in known)   # an id read from the specifications
    src = f"{root}/{(config.python_path or ['.'])[0]}"
    cli = f"env PYTHONPATH={src} python3 -m esoi"   # the repository's own esoi, not a copy on PATH
    flow = f"{cli} --config {root}"
    submit = f"{flow} run structure_completeness --impl blind_agent_walk --submit FILE"
    lines = [
        "# Blind walk of the Apply ESOI flow", "",
        "Why: the Apply ESOI flow is complete only if everything people can do through it is specified. The metric is Measure structure "
        "completeness, tier 2 (scenario walks): the share of scenarios that complete through the flow's own specifications. You are the "
        "blind walker: use only what the repository says, not what you remember about ESOI.", "",
        "Pass rule: a scenario PASSES only if every step has a named handler (a solution, or a named person role, with an interface), "
        "nothing is ambiguous (two readers would act the same), and nothing contradicts another step or document. The Build rule applies: a step marked "
        "proposed or not built does NOT count; a working command must handle it end to end. It FAILS on any missing, ambiguous or contradictory step, and on a pass whose commands do not work when run.", "",
        f"The repository (the flow, its specifications and docs) is {root}. Read first: " + "; ".join(f"{root}/{d}" for d in READ) + ".",
        f"Use only the repository's own esoi, written out in every command below as `{cli}` (an `esoi` on your PATH may be an older copy). Check once: `env PYTHONPATH={src} python3 -c \"import esoi; print(esoi.__file__, esoi.__version__)\"` must print a path under {root}. "
        "Do not pipe esoi output into head or tail (it can fail with BrokenPipe): redirect to a file and read the file."]
    if case is None:
        lines += ["", "## Scenarios", *[f"- {c['id']} (start: {c.get('start', 'repo')}): {c['scenario']}" for c in cases], "",
                  f"Get one scenario's full instructions with `{flow} run structure_completeness --impl blind_agent_walk --brief --scenario ID` (a comma-separated list gives several), walk it, submit it, then take the next."]
    else:
        kind = case.get("start") or "repo"
        begin = case.get("begin_with") or ""
        where = config.root if kind == "repo" else fixtures.build(kind)
        state = f"{cli} --config {where}"
        lines += ["", f"## Scenario {case['id']}", case["scenario"], "",
                  f"Start state: {kind}, {fixtures.KINDS[kind]}. " + ("Work in this repository: it is the state." if kind == "repo" else
                  f"It has been built for you at {where} (your own copy; changing it is allowed). Every command below that has `{state}` reads or acts on that state; "
                  f"commands with `{flow}` read the flow itself, which is specified in the repository."),
                  "", "Run these (every one has been checked to work; cwd does not matter). Every command that writes (`intent add --apply`, `knowledge add`, `specs set`, `init`, `new`) must use the scenario's own folder as `--config`, never the repository: the repository is read-only for you, and only `--submit` writes there.",
                  f"1. `{state} next{(' ' + begin) if begin else ''}`: the next act for the person's state{f', starting from the solution {begin}' if begin else ' (the top intent)'}. Note who handles it and what the person sees.",
                  f"2. `{flow} spec show SOLUTION_ID --tier 2` (the full specification; without `--tier 2` long fields are cut with ...) for each solution a step names (for example `{example}`, which exists): its interface, inputs, outputs and effects. `{flow} spec related SOLUTION_ID` lists what it connects to. The acts that `next` prints name commands that begin with `esoi`: run them with the prefix above in place of `esoi`, never the `esoi` on PATH (it may be an older copy). A solution of the scenario\'s own project (its ids are printed by `next`) is read with `--config <the scenario folder>`, not the repository: `spec show`, `spec related` and `spec prompt` take the same `--config` as `next`. Use only these two to read specifications; do not run `spec index` or `spec intent`, which print hundreds of kilobytes.",
                  f"3. `{flow} spec prompt SOLUTION_ID --task \"{case['scenario']}\"` where a step asks what the AI should consider.",
                  *([f"4. `{state} specs show ID` for the person's own specifications (an id from step 1)." + (f" `{state} leaderboard` and `{state} cascade` show the recorded results and which implementation is selected." if kind == "scaffold-run" else "")]
                    if kind not in ("empty", "repo") else [f"4. `{flow} leaderboard` and `{flow} cascade ensure-structure` show recorded results where a step needs them." if kind == "repo" else "4. (This start state has no specifications of its own yet: that is the point of the scenario.)"]),
                  "5. Re-read the matching section of the two docs above. For each step of the scenario write down: the handler, what the person sees, and whether it is fully specified. Decide pass or fail by the rule above, stop at the first failing step and name it.", "",
                  "Submit: create the folder for the file first (`mkdir -p DIR`), write one JSON file in it and run "
                  f"`{submit}` (from any folder). `commands_run` is the list of EVERY esoi command you ran for this scenario, exactly as typed, and must include at least one `esoi next` call. A pass:",
                  "  " + json.dumps({"scenario_id": case["id"], "verdict": "pass", "commands_run": [f"{state} next", f"{flow} spec show {example}"], "checks": [{"command": f"{state} next", "expect": "TEXT THE WORKING COMMAND PRINTS WHEN IT HANDLES THIS SCENARIO"}]}),
                  "The `checks` are required for a pass: without them the second stage has nothing to run and the scenario counts as failed at execution. Each `command` is typed exactly as you ran it (it is re-run in a fresh copy of the start state, so it must not depend on what an earlier command wrote unless an earlier check wrote it too), and `expect` is text its output must contain.",
                  "A pass also lists `checks` (the second stage): the working commands that handle the scenario end to end, each with text its output must contain, e.g. " + json.dumps({"checks": [CHECK_EXAMPLE]}) + ". They are run in a fresh copy of the start state (exit 0, no traceback, the text present); a pass whose checks are missing or fail counts as a fail, with the reason shown.",
                  "A fail (all fields required; kind is missing, ambiguous or contradictory):",
                  "  " + json.dumps({**EXAMPLE, "scenario_id": case["id"]}),
                  "Optional fields: holder (who did the walk: ai, human or code, optionally :name, for example ai:haiku; stored with your result) and notes (free text). No em dashes anywhere. A malformed file is rejected with what to fix; resubmitting replaces your earlier file. "
                  f"Do not edit any file of the repository {root}."]
    lines += ["", f"After all are submitted, the person recording the metric runs `{flow} run structure_completeness --impl blind_agent_walk --record`."]
    return "\n".join(lines)


def submit(path, cases, config):
    """Validate a trial result file and store it; returns (the scenario id stored or None, message)."""
    try:
        result = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return None, f"cannot read {path} as JSON ({exc}): write one JSON object, then submit again"
    ids = sorted(str(c["id"]) for c in cases)
    wrong = trial_problems(result, ids)
    if wrong:
        return None, "rejected, nothing stored:\n" + "\n".join(f"- {w}" for w in wrong) + "\nFix the file and submit again."
    TRIALS.mkdir(exist_ok=True)
    (TRIALS / f"{result['scenario_id']}.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return result['scenario_id'], f"stored trials/{result['scenario_id']}.json ({result['verdict']})"


def build(meter):
    def walk(case):
        path = TRIALS / f"{case['id']}.json"
        if not path.is_file():
            return None
        result = json.loads(path.read_text(encoding="utf-8"))
        if wrong := trial_problems(result, [str(case["id"])]):
            raise ValueError("stored trial is malformed: " + "; ".join(wrong))
        return result
    return walk
