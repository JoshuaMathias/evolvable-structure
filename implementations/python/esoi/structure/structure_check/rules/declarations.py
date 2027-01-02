"""Rule S30: what the code declares (``@solution``, ``@implementation``, ``register``) is in the specifications.

The code is read, not imported (``esoi.structure.intent_registry.specify_from_code.declarations.scan``), so the check runs wherever the source is.
"""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S30": "Every solution and implementation declared in the measured code (@solution, @implementation, register) has "
           "its solutions.csv row and implementations.csv specification, and the specification's filepath is the declaring file; "
           "`esoi specs sync` writes the missing rows. A solution declared with several implementations has one selected, or every call of it fails.",
}


def run(ctx: Context) -> List[str]:
    measured = {*declarations.code_files(ctx.config), *declarations.kept_comparisons(ctx.config)}   # the code under measurement and the ways of kept comparisons, not tests or fixtures
    declared = declarations.scan(ctx.config, [f for f in ctx.files if f in measured])
    return declarations.drift(ctx.config, ctx.registry, declared)


READS = frozenset({"tree", "records", "code", "config"})   # declarations: @solution declarations in code against specifications
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
