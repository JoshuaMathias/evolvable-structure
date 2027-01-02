"""The correcting step of each rule of ``esoi check``: why the finding matters, what to do in words, and the command, with the ids of the first finding of that rule filled in."""
from __future__ import annotations

import re
from typing import Dict, List, Tuple

#: The correcting step of a rule, for the rules where one is known: why the finding matters, the next step in words (printed once under the problems of that rule), and the exact
#: command for an AI (only in ``esoi check --json``). A rule not listed has no step written yet.
FIXES = {
    "S1": ("a file is not listed under any component, so ESOI cannot say what part of the structure it belongs to",
           "add it to the component that owns its folder, or give it a component of its own: `esoi components set COMPONENT_ID path \"GLOB\" --apply` (creates the component when the id is new; a project with no code components needs none)", "esoi components set COMPONENT_ID path \"GLOB\" --apply"),
    "S24": ("a metric names a result nothing has recorded, so its number cannot be read", "run it and record the result (`esoi run COMPONENT --impl NAME --record`), or override the finding as the owner with a reason",
            "esoi run COMPONENT --impl NAME --record  (or: esoi override-finding S24 KEY --why TEXT --by person --apply)"),
    "S22": ("a usage note states a number, but numbers live in the results log", "name what was measured in the usage note, and leave the number to `esoi leaderboard`", "esoi specs set SOLUTION_ID usage_notes \"TEXT WITHOUT THE NUMBER\" --by person"),
    "S2": ("a component has no role, or a layer the project does not use", "say what the folder is for: `esoi components set COMPONENT role \"TEXT\" --apply` (a role is the owner's to say)",
           "esoi components set COMPONENT_ID role \"TEXT\" --apply  (and layer, to one the project uses)"),
    "S76": ("a tag calls for a setting or a measuring solution that does not exist, so it changes nothing", "correct its row in `tags.csv`; the finding names the settings there are",
            "a tag sets how a solution runs, so a misspelled setting takes its caution away unseen"),
    "S72": ("a metric names no measuring solution and no parent metric, so its way of measuring cannot be traced", "name the measuring solution it comes from, or override the finding as the owner with a recorded reason",
            "esoi specs set METRIC_ID measuring_solution_ids MEASURING_SOLUTION_ID --by person  (or: esoi override-finding S72 METRIC_ID --why TEXT --apply)"),
    "S73": ("a solution in an intent's top list is connected to nothing and no person marked it, so nowhere shows where it fits", "place it beside its code, record who calls it, or mark it as a top solution",
            "esoi specs place --apply  (or: esoi specs set IMPLEMENTATION_ID uses_solution_ids SOLUTION_ID --by person)"),
    "S7": ("a specification names something that isn't there: a file, a way, or a column", "add what the finding names, or correct the name", "esoi specs set ID FIELD VALUE"),
    "S34": ("the specifications follow an older version of the forms", "take over the changes the findings name, then record the version", "esoi fields migrate --apply; esoi version --record"),
    "S8": ("a generated page is older than the specifications it is made from",
           "regenerate the pages", "esoi readmes; esoi check --write-docs"),
    "S17": ("the review tracker is older than the specifications it is built from", "rebuild the tracker", "esoi tracker build"),
    "S26": ("a specification has an empty field the template asks for, or names something the other side does not name back",
            "correct the name the line gives; for what is empty, run `esoi next INTENT_ID`: it names the type to specify next (problems, then ideals, then solutions) and proposes one-liners; a single empty field is written with `esoi specs set ID FIELD VALUE`",
            "esoi next INTENT_ID --json (the act names the solution to apply); esoi specs set ID FIELD VALUE"),
    "S28": ("an intent doesn't say yet what it is for, or which solution it helps carry out",
            "run `esoi next INTENT_ID` for it: it asks, in plain words, for what is missing",
            "esoi place INTENT_ID --solution SOLUTION_ID --apply"),
    "S12": ("an evaluation file neither runs the project's code nor says that it is an alternative, or the implementation that is selected or measured is only such an alternative, so the number would not be about what is used",
            "let the file call the project's own code, or open its docstring with `ALTERNATIVE:` and how it differs; where the finding names a selected or measured one, name the live implementation instead",
            "esoi specs set SOLUTION_ID selected IMPLEMENTATION"),
    "S19": ("a component serves no solution, so nothing says why its files exist", "name the solution its files serve; if they serve none, they can go", "esoi components set COMPONENT_ID solutions SOLUTION_ID --apply"),
    "S10": ("another implementation is shown to be better than the one in use", "let the results choose, or keep the one in use as the owner with a recorded reason", "esoi select SOLUTION_ID --promote"),
    "S20": ("a solution lacks a link it is compared by, or its recorded result can't be trusted", "write the link the finding names, or record the run again on committed code", "esoi run COMPONENT --impl NAME --record"),
    "S25": ("the cases have been tried on one implementation only, so nothing shows that they notice a bad one", "write the naive first draft in the folder `broken/` beside the cases, and see that it fails some of them",
            "esoi run COMPONENT --impl COMPONENT.broken.NAME:build"),
    "S30": ("the code and the specifications don't say the same, so a call may fail or run something nobody recorded", "let the specifications take over what the code declares; what ran before stays selected", "esoi specs sync"),
    "S32": ("the stages a metric is measured in can't be read, so nothing can be chosen by it", "write the stages again as the finding says; a single stage that runs every case is enough to begin with",
            'esoi specs set METRIC_ID cascading_conditionals "whole [sample=full | real=yes | gate=all-pass | tier=1]"'),
    "S33": ("another implementation is selected than the one the results choose", "let the results choose, or keep the selection as the owner with a recorded reason", "esoi select SOLUTION_ID --promote"),
}

#: The command for one finding of a rule whose findings differ: a pattern of the finding, and the command with what the pattern holds. The first that fits is taken.
EXACT: Dict[str, List[Tuple[str, str]]] = {
    "S7": [(r"(\S+): harness command names ([^/\s]+)/([^,\s]+),", "write evaluation/components/{1}/score.py and impls/{2}.py beside it; if people carry {0} out, empty the metric's `command` and note each try with `esoi attest {0} NAME --result RESULT`"),
           (r"(\S+): selected ", "esoi specs set {0} selected NAME_OF_ONE_THAT_IS_THERE"), (r"(\S+): implementation path (\S+) does", "write {1}, or correct its row: `esoi specs set IMPLEMENTATION_ID artifacts PATH`"),
           (r"(\S+): metric script (\S+) does", "write {1}, or name another: `esoi specs set METRIC_ID command COMMAND`"), (r"(\S+\.csv): missing", "add the column to the first line of {0}")],
    "S34": [(r".*?(run `esoi .*)", "{0}")],
    "S12": [(r"(\S+): neither wraps", 'open {0} and begin its docstring with "ALTERNATIVE: how it differs", or call the project\'s code in it'),
            (r"(\S+): selected ", "esoi specs set {0} selected NAME_OF_THE_LIVE_ONE"),
            (r"(\S+): the measured implementation (\S+) is", "esoi new implementation {0} LIVE --apply  (then call the project's code in the file it writes, and name it in the metric's command in place of {1})")],
    "S19": [(r"(\S+): serves no solution", "esoi components set {0} solutions SOLUTION_ID --apply")],
    "S10": [(r"(\S+): ", "esoi select {0} --promote")],
    "S20": [(r"(\S+): `metric_ids` is empty", 'esoi new metric {0} "WHAT IT MEASURES" --apply'), (r"(\S+): `(\w+)` is empty", "esoi specs set {0} {1} ID"),
            (r"(\S+): lists no implementation", 'esoi new implementation {0} "WORDS" --apply'), (r".*`(esoi run [^`]+)`", "{0}")],
    "S25": [(r"(\S+): \S*?([^/\s]+)/broken/ has no", "write {1}/broken/naive.py with a function `build`, then `esoi run {1} --impl {1}.broken.naive:build`: some cases must fail")],
    "S26": [(r"R2 (\S+): template fields? not filled: (\w+)", 'esoi specs set {0} {1} "TEXT"'), (r"R2 (\S+): command is empty", 'esoi specs set {0} command "esoi run COMPONENT --impl NAME"'),
            (r"R3 (\S+): lists .*? but (\S+) does not list it in (\w+)", 'esoi specs set {1} {2} "WHAT IT LISTS NOW;{0}"  (or take {1} out of {0})'),
            (r"R3 (\S+): addresses no problem", "esoi specs set {0} problem_ids PROBLEM_ID"), (r"R3 (\S+): has no ideal", "esoi specs set {0} ideal_ids IDEAL_ID"),
            (r"R3 (\S+): has no metric", 'esoi new metric {0} "WHAT IT MEASURES" --apply'), (r"R3 (\S+): (\w+) names", 'esoi specs set {0} {1} "THE IDS THAT EXIST"')],
    "S30": [(r"\S+: ", "esoi specs sync")],
    "S32": [(r"metrics\.csv (\S+): ", 'esoi specs set {0} cascading_conditionals "whole [sample=full | real=yes | gate=all-pass | tier=1]"')],
    "S33": [(r"(\S+): selected is \S+, which is", "esoi specs set {0} selected NAME_OF_ANOTHER"), (r"(\S+): selected is", "esoi select {0} --promote")],
}


SAYS_ITS_STEP = "nothing else measured here may replace it"      # such a finding names its own step, and the general one of its rule doesn't fit it


def exact_step(line: str) -> str:
    """The step for one finding, with its own ids in it; empty when the rule has only its general step."""
    code, _, said = line.partition(" ")
    for pattern, step in EXACT.get(code, []):
        found = re.match(pattern, said)
        if found:
            return step.format(*found.groups())
    return ""


def fix_codes(bad: List[str]) -> List[str]:
    return sorted({line.split()[0] for line in bad if re.match(r"^S\d+ ", line) and SAYS_ITS_STEP not in line}, key=lambda c: int(c[1:]))


def fix_lines(bad: List[str]) -> List[str]:
    """``fix`` lines for the rules among the problems that have a correcting step (why, the next step in words, and the command for the first finding of the rule), and one line naming
    those that have none."""
    codes = fix_codes(bad)
    out = []
    for code in codes:
        if code in FIXES:
            exact = exact_step(next(line for line in bad if line.startswith(code + " ") and SAYS_ITS_STEP not in line))
            out.append(f"Fix {code}: {FIXES[code][0]}. Next: {FIXES[code][1]}." + (f"\n  For the first: {exact}" if exact else ""))
    none = [c for c in codes if c not in FIXES]
    return out + ([f"No correcting step is written yet for: {', '.join(none)}"] if none else [])


def fixes_json(bad: List[str]) -> List[dict]:
    """The same fixes as data, with the exact command an AI runs."""
    return [{"code": c, "why": FIXES[c][0], "next": FIXES[c][1], "command": exact_step(next(line for line in bad if line.startswith(c + " ") and SAYS_ITS_STEP not in line)) or FIXES[c][2]} for c in fix_codes(bad) if c in FIXES]
