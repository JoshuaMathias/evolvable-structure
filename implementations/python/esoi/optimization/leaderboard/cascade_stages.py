"""Cascading conditionals: the ordered stages a costly metric is run in, and the selection rule they define.

A metric record may carry a ``cascading_conditionals`` cell (the skill's field of that name). The cell is an ordered list of
stages, cheapest first, joined by `` > ``. A stage is a name and, in brackets, the parameters that identify its results and
the condition for moving on, joined by `` | ``::

    offline [sample=full | real=no | gate=all-pass] > staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | when=a person approved the spend] > whole [sample=full | real=yes]

* ``sample``: which results log rows are this stage: ``full`` (the whole set), ``sample`` (any ``--sample N`` run), an
  exact label such as ``sample:10``, or omitted for any. ``real``: ``yes`` when the stage runs a model, ``no`` when it is the free
  stage (a simulated model counts as no). The case set and the sample place a row, not whether its arm called a model: a row that
  called a model belongs to the first stage that takes it, and a row that called none is a result of every stage that takes its
  cases (it is free, so it has done what each of them asks), so a free arm and a model arm on the same cases are at the same stage.
* ``gate``: what a result must show before the next stage is worth running: ``all-pass`` (every case passed) or
  ``competitive`` (the selected implementation does not have a strictly better result at this stage). ``min-pass-rate`` (a fraction)
  adds a floor, and ``limit`` (a plain number, for results noted by hand as amounts) the most a way may cost when lower is better, or the least it must give when higher is;
  it holds for the average, and with ``limit=0.5 each`` for every single reading.
  Every stage but the last needs a gate or a floor, since nothing else says when to move on (a stage with ``inherits`` takes the
  foundation's gate and needs none).
* ``inherits``: the name of a stage of the foundation metric this one builds on (``[builds_on]``, ``esoi.optimization.leaderboard.inherited_gate``). The stage is passed only
  when the foundation's stage of that name passed for the foundation arm the consumer's arm names, by the foundation's own gate, so the consumer
  inherits the gate instead of re-proving it. A gate or floor written beside ``inherits`` tightens the inherited one and never loosens it (S47).
* A stage named ``public`` (with ``real=no``; ``when`` is free text) stands for public evidence others measured
  (``esoi.optimization.when_metrics_are_run.public_evidence.evidence_grading``). It claims no results row, is never the stage a choice rests on, needs no gate, and is satisfied for an
  implementation when evidence rows exist for it and grade at least C. It never replaces our own first-stage result.
* ``requires``: ``<component>[:<floor>[:<runs>]]``, several joined by commas: at the stage the choice rests on an arm is selectable only with a
  counting result of that component (another metric's cases, or this one's) with that many repeated runs and a pooled pass rate at or above the floor, or with the floor ``peer`` one not significantly lower than the best arm's (a Fisher test at the stage's
  ``lead=significant`` alpha, else 0.05). A requirement nobody has the runs for yet is skipped.
* ``lead``, ``lead-on``, ``tie-break``: what lead a challenger needs over the selected arm at this stage (``any`` by default, ``margin:<x>``,
  ``significant:<alpha>``), for the whole metric or for a named part, and how arms whose lead is not shown are told apart (``esoi.optimization.leaderboard.lead_requirement``).
  The stage the choice rests on (the latest run) decides which requirement applies.
* ``sufficient``: ``yes`` on one stage makes it the metric's default sufficient tier: the best implementation is decided at that stage, as when an end user
  states ``sufficient_tier``, unless the user states another (a caller's statement overrides it). Validated here, where the list is read.
* ``max-age-days``: a result older than this has expired.
* A conditional's own text, kept out of the bracket (safe for prose with ` > `, ` | ` or ``]`` in it, unlike a bracket key):
  ``instruction`` (what is done in this conditional), ``rating`` (optional: the definition of the rating or value this
  conditional produces, and who rates and how ratings apply, when the metric's general ``record`` field does not say it),
  ``pass`` (the value required to move on to the next conditional, in words; it accompanies the machine-read ``gate``/``floor``
  bracket keys, it does not replace them) and ``when`` (only the condition under which the conditional is worth running; a
  short qualifier, now that instruction and pass carry what used to be crammed into it). None is required: a final tier
  needs no ``pass``, and a stage with nothing to add needs none of the four. They are reported, never evaluated, and are
  stored one JSON cell per field (``cascading_conditionals_instruction``, ``_rating``, ``_pass``, ``_when``), each from
  stage name to its text, beside the ``cascading_conditionals`` cell itself (``esoi.structure.intent_registry.edges``;
  ``TEXT_FIELDS`` below). Edit them on a specifications page under the stage's bullet (nested `` - **Instruction**: ...`` lines) or
  directly in the metric's CSV file.
* ``kind=idea`` (with ``scale``): a stage that needs no implementation. Qualitative questions about an idea are answered and
  converted to a number by ratings or weights, and ``scale`` says where the meaning of every rating value is written (a path or
  a sentence). It evaluates ideas before anything is built, claims no results row, is never the stage a choice rests on and needs
  no gate, like ``public``. ``scale=default`` is ESOI's default tier 1 scale and questions (``esoi.optimization.leaderboard.tiers``).
* ``tier``: the stage's standard tier from the skill's principle 10 (a whole number from 1, or ``final``). Blank, it is inferred: an idea stage is
  tier 1, a free stage (``real=no``) tier 2, fewer than 30 sampled cases tier 3, any other stage tier 4, never below the stage before it, and
  the last stage ``final`` once an earlier one is tier 4. Written tiers never fall, ``final`` is the last stage, and public evidence has none.
  A tier is passed when its stage's result clears an absolute bar (``all-pass`` or ``min-pass-rate``) and its other conditions
  (``esoi.optimization.leaderboard.tiers`` reads which tier an implementation passed and whether a tier may run).
* ``stop``: when a run of this stage stops early: ``failure`` (at the first failing case), ``failures:N`` (after N failing cases),
  ``failure-if-one`` (at the first failing case while only one implementation is under consideration) or ``never``. Blank, the tier's default
  applies: ``failure-if-one`` at tier 4, ``never`` otherwise.
* ``applies``: the id of the measuring solution the stage applies, with the stage's own keys (``sample``, ``real``, ``by``) and the metric's ``parameters`` as its parameters;
  applying the measuring solution of a tier (``tier_solutions``) gives the stage that tier's defaults for every key it leaves out; ``esoi next`` names it with the parts of the cases still without a passing result, and who performs it (the ``perspective`` on its ``specializes`` chain, ``automated`` when none).
* ``perspective``: the perspective the tier's measuring solution is applied from (an actor, the intent owner, a named person or rep, a domain expert), overriding the default its class chain gives (``perspective``, from ``measure-by-perspective`` down); the value is ``kind`` or ``kind:name`` (the kind is open, the name optional for any kind; ``automated`` needs no one).
* ``holder``: who applies the tier's measuring solution (``ai``, ``human`` or ``code``, each optionally ``:name``, the list open), overriding the default its class chain gives; separate from ``perspective``.
* ``by``: who performs the stage, ``ai``, ``human``, ``both`` (the two together) or ``either`` (an AI or a human, whichever is
  available); reported with the stage, and a person's corrections to an AI judgement are kept apart from it (tier 1:
  ``tier_one``; cases: ``case_corrections``).

Expiration (the metric's optional ``expiration`` field, the skill's "when do metrics need to be rerun?") is ``never`` or a number
of days (``90 days``). Precedence, most specific first: a stage's ``max-age-days``, the metric's ``expiration``, the project's
``[expiration] default`` in the configuration, and with none of them a result never expires by age. ``load_stages`` applies it.
It is separate from staleness: a result whose implementation, cases or measured code changed is stale and counts as not run
whatever the expiration says (the re-record after an implementation change).

The rules this module carries out, from the skill:

* A stage that was not run has no result (``None``), never an estimate.
* A result expires when the measured implementation or the cases changed since it was recorded (the harness's staleness
  test), or when it is older than the stage's ``max-age-days``. An expired result counts as not run.
* A stage that was run for an implementation version is not run again for a later stage: ``esoi run`` reuses the cases already run
  for the same implementation and cases (``esoi.optimization.when_metrics_are_run.run_log.reusable``), and runs them again only when the implementation changed.
  ``expectation_notes`` says when a list departs from the expected order (a free first stage, cases growing among the stages that call a model, the last stage no narrower than they are).
* An implementation's result at a stage is the pool of its repeated runs: the runs on the same cases, the same sample and the same commit
  (never uncommitted code) that still count, their pass counts summed and their balanced score and per-run figures averaged
  (``stage_standings.pooled_row``), so one lucky or unlucky run does not decide a ranking. A replayed run adds nothing, and a test counts each case
  once however often it was run. A single run is a pool of one. The check's rule S10 and the
  promotion read each arm's results the same way (``stage_standings.pooled_history``).
* Downstream users take the implementation with the highest result at the latest stage that has ever been run, unless
  another implementation scored higher at an earlier stage the two share and has not yet been run at the latest one: that
  implementation stays chosen until it is run there. The first implementation is compared with the others only on rows
  scored on the same cases and sample (``leaderboard.comparable``).

``esoi cascade`` reports all of it; rules S32 and S33 keep the specifications honest. The functions here take plain rows and a
staleness callable, so they need neither git nor the file system.

This module reads the stages: the ``cascading_conditionals`` parser, the expiration cells and the notes on a list's order."""
from __future__ import annotations

import dataclasses
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard.lead_requirement import Requirement, build_requirement
from esoi.optimization.leaderboard.results_log import Row
from esoi.optimization.leaderboard.tier_solutions import with_defaults
from esoi.structure.intent_registry import edges as edge_fields


SEPARATOR, PAIR_SEPARATOR = " > ", " | "
PUBLIC_STAGE = "public"
KEYS = ("sample", "real", "gate", "min-pass-rate", "max-age-days", "kind", "scale", "inherits", "lead", "lead-on", "tie-break", "requires",
        "tier", "stop", "by", "sufficient", "applies", "perspective", "holder", "limit")
FINAL_TIER = "final"
EACH = " each"   # after the number of a ``limit``: every single reading keeps it
STOPS = ("failure", "failure-if-one", "never")   # or failures:N, stop after N failing cases
STOP = re.compile(r"^(?:failure|failure-if-one|never|failures:[1-9]\d*)$")
PERFORMERS = ("ai", "human", "both", "either")   # by=: who performs the stage (the skill: "metrics may be performed by human, AI, or both"; "either" is ESOI's own addition, an AI or a human, whichever is available)
TEXT_COLUMN = "cascading_conditionals"
TEXT_FIELDS = ("instruction", "rating", "pass", "when")   # a conditional's own text, one JSON cell per field (edges.py), keyed by stage name
TIER = re.compile(r"^(?:[1-9]\d?|final)$")
IDEA_KIND = "idea"
KINDS = (IDEA_KIND,)
EXPIRATION = re.compile(r"^\s*(?:(never)|(\d+)\s*days?)\s*\.?\s*$", re.I)
GATES = ("all-pass", "competitive")
SAMPLE_LABEL = re.compile(r"^(full|sample|sample:\d+|only:\S+)$")
ITEM = re.compile(r"^\s*([a-z][a-z0-9-]*)\s*(?:\[(.*)\])?\s*$", re.S)
# The convention for prose an AI wrote and a person has not confirmed yet; it is not part of the list.
SAYS_NONE = re.compile(r"^\s*(?:none|no stages?|one stage)\b[^\[;]*$", re.I)   # somebody who has one way to measure says so in words
UNCONFIRMED = re.compile(r"^\s*unconfirmed:[^.]*?\bto confirm\.\s*", re.I)


@dataclass(frozen=True)
class Stage:
    """One tier of a metric's cascade as its specification writes it: what is run or asked, on how much, and what has to hold to go on to the next."""
    name: str
    sample: str = ""
    real: Optional[bool] = None
    gate: str = ""
    min_pass_rate: Optional[float] = None
    max_age_days: Optional[int] = None
    kind: str = ""
    scale: str = ""
    inherits: str = ""
    requirement: Requirement = Requirement()
    tier: str = ""                 # the written tier ("1".."99" or "final"); blank is inferred (``esoi.optimization.leaderboard.tiers.stage_tiers``)
    stop: str = ""                 # when a run of the stage stops early; blank takes the tier's default
    by: str = ""                   # who performs the stage: ai, human, both or either (blank: as its command runs)
    instruction: str = ""          # what is done in this conditional (TEXT_FIELDS; never in the bracket, see the module docstring)
    rating: str = ""               # optional: the rating or value this conditional produces, who rates and how, when `record` does not say it
    pass_text: str = ""            # the value required to move on, in words (the template's "pass" field; accompanies gate/floor, does not replace them)
    when: str = ""                 # only the condition under which the conditional is worth running
    holder: str = ""               # who applies the tier's measuring solution, narrower than its class's default: ``ai``, ``human`` or ``code``, each optionally ``:name``; open
    perspective: str = ""          # the perspective the tier's measuring solution is applied from, narrower than its class's default: ``kind`` or ``kind:name``, the kind open (automated needs no one)
    applies: str = ""              # the measuring solution this tier applies (blank: the metric's own); `esoi next` names it, its parameters and the parts still unmeasured
    limit: Optional[float] = None  # for plain numbers noted by hand: at most this when lower is better, at least this when higher is (``noted_standing``)
    limit_each: bool = False       # whether every single reading keeps the limit (``limit=0.5 each``), and not only the average
    sufficient: bool = False       # the metric's default sufficient tier: switching to the best implementation is decided at this stage when the caller states none

    @property
    def inherited(self) -> bool:
        """A stage that takes its gate from the foundation metric's stage of that name (``esoi.optimization.leaderboard.inherited_gate``): it is passed only when the
        foundation's stage passed. With no gate of its own and no sample or model of its own it is a pure inheritance and holds no results
        row; with a gate of its own the gate TIGHTENS the inherited one (it can never loosen it: rule S47)."""
        return bool(self.inherits)

    @property
    def idea(self) -> bool:
        """The stage that evaluates ideas before any implementation exists (see the module docstring); it holds no results row."""
        return self.kind == IDEA_KIND

    @property
    def unrun(self) -> bool:
        """A stage ``esoi run`` does not run and no results row belongs to: public evidence, an idea stage, or a pure inheritance."""
        return self.public or self.idea or (self.inherited and not self.gated and not self.sample and self.real is None)

    @property
    def gated(self) -> bool:
        return bool(self.gate) or self.min_pass_rate is not None

    @property
    def public(self) -> bool:
        """The stage that stands for public evidence (see the module docstring); it is not run, so it holds no results."""
        return self.name == PUBLIC_STAGE


def stage_values(name: str, body: str) -> Tuple[Dict[str, str], List[str]]:
    """The ``key=value`` pairs of one stage's bracket, and the pairs that are malformed."""
    values: Dict[str, str] = {}
    errors: List[str] = []
    for chunk in (c for c in body.split(PAIR_SEPARATOR) if c.strip()):
        key, equals, value = (piece.strip() for piece in chunk.partition("="))
        if not equals or key not in KEYS or not value:
            errors.append(f"stage {name}: `{chunk.strip()[:40]}` is not key=value with a key from {', '.join(KEYS)}")
        else:
            values[key] = value
    return values, errors


def parse_stage(position: int, part: str) -> Tuple[Optional[Stage], List[str]]:
    """The stage one item of a cascade cell stands for, and what is wrong with it; no stage when the item is not a stage at all."""
    found = ITEM.match(part)
    if not found:
        return None, [f"stage {position} ({part.strip()[:40]!r}) is not `name` or `name [key=value | key=value]`"]
    name = found.group(1)
    values, errors = stage_values(name, found.group(2) or "")
    stage, problems = build(name, values)
    errors.extend(f"stage {name}: {p}" for p in problems)
    if stage.public and stage.real is not False:
        errors.append(f"stage {name} stands for public evidence, so it needs real=no (it runs nothing)")
    return stage, errors


def sequence_problems(stages: List[Stage]) -> List[str]:
    """What is wrong across the stages: a name used twice, a stage with no gate that something follows."""
    names = [s.name for s in stages]
    errors = [f"stage name {n!r} is used twice" for n in sorted({n for n in names if names.count(n) > 1})]
    written = [(s.name, 99 if s.tier == FINAL_TIER else int(s.tier)) for s in stages if s.tier]
    errors.extend(f"stage {b[0]} has a lower tier than {a[0]} before it; tiers never fall along the cascade" for a, b in zip(written, written[1:]) if b[1] < a[1])
    errors.extend(f"stage {s.name} stands for public evidence, which is not a tier; remove tier=" for s in stages if s.public and s.tier)
    errors.extend(f"stage {s.name} is tier=final but is not the last stage" for s in stages[:-1] if s.tier == FINAL_TIER)
    marked = [s.name for s in stages if s.sufficient]
    if len(marked) > 1:
        errors.append(f"sufficient=yes is on {', '.join(marked)}; one stage at most is the default sufficient tier")
    errors.extend(f"stage {s.name} is marked sufficient but is not a stage that produces results" for s in stages if s.sufficient and s.unrun)
    return errors


def without_a_bar(stages: List[Stage]) -> List[str]:
    """Each stage that something follows and that says nothing about when to move on. A stage whose ``pass`` text states the gap (``Gap: ...``, no bar decided yet) says so:
    it is no mistake in the list, and no result passes it until a bar is written (``tiers.bar_passed``)."""
    return [f"stage {s.name} has no gate or min-pass-rate, so nothing says when to move on to {stages[i + 1].name}"
            for i, s in enumerate(stages[:-1]) if not s.gated and not s.unrun and not s.inherited and not s.pass_text.strip().lower().startswith("gap:")]


def parse(text: str) -> Tuple[List[Stage], List[str]]:
    """The stages in a ``cascading_conditionals`` cell and what is wrong with it. An empty cell is no cascade, and so is one that says so: ``None: one stage.``"""
    stages, errors = read(text)
    return stages, errors + without_a_bar(stages)


def read(text: str) -> Tuple[List[Stage], List[str]]:
    """``parse`` before the bars are asked for: a bar may be stated in words kept in another column."""
    text = UNCONFIRMED.sub("", text or "")
    if not text.strip() or SAYS_NONE.match(text):
        return [], []
    stages: List[Stage] = []
    errors: List[str] = []
    for position, part in enumerate(text.split(SEPARATOR), 1):
        stage, bad = parse_stage(position, part)
        errors.extend(bad)
        if stage is not None:
            stages.append(stage)
    return stages, errors + sequence_problems(stages)


def pass_floor(values: Dict[str, str], problems: List[str]) -> Optional[float]:
    """The ``min-pass-rate`` fraction, or None (with a problem when it is not a fraction)."""
    if "min-pass-rate" not in values:
        return None
    try:
        floor = float(values["min-pass-rate"])
        if not 0 <= floor <= 1:
            raise ValueError
    except ValueError:
        problems.append(f"min-pass-rate={values['min-pass-rate']} is not a fraction between 0 and 1")
        return None
    return floor


def plain_limit(values: Dict[str, str], problems: List[str]) -> Optional[float]:
    """The ``limit`` number, or None (with a problem when it is no plain number)."""
    if "limit" not in values:
        return None
    try:
        return float(values["limit"].removesuffix(EACH).replace(",", ""))
    except ValueError:
        problems.append(f"limit={values['limit']} is not a plain number such as 20000, or 20000 each for a limit that every reading keeps")
        return None


def max_age(values: Dict[str, str], problems: List[str]) -> Optional[int]:
    """The ``max-age-days`` count, or None (with a problem when it is not a positive whole number)."""
    if "max-age-days" not in values:
        return None
    if values["max-age-days"].isdigit() and int(values["max-age-days"]) > 0:
        return int(values["max-age-days"])
    problems.append(f"max-age-days={values['max-age-days']} is not a positive whole number")
    return None


def stage_kind(values: Dict[str, str], problems: List[str]) -> str:
    """The ``kind`` of a stage (blank when unknown), with the problems of its kind, its scale and its inherited stage."""
    kind = values.get("kind", "")
    if kind and kind not in KINDS:
        problems.append(f"kind={kind} is not one of {', '.join(KINDS)}")
        kind = ""
    if kind == IDEA_KIND and not values.get("scale"):
        problems.append("kind=idea needs scale=, where the meaning of every rating value is specified")
    if values.get("inherits") and not ITEM.match(values["inherits"]):
        problems.append(f"inherits={values['inherits']} is not the name of a foundation stage")
    return kind


def build(name: str, values: Dict[str, str]) -> Tuple[Stage, List[str]]:
    values = with_defaults(values)
    problems: List[str] = []
    sample = values.get("sample", "")
    if sample and not SAMPLE_LABEL.match(sample):
        problems.append(f"sample={sample} is not full, sample, sample:N or only:ids")
        sample = ""
    real = {"yes": True, "no": False}.get(values.get("real", ""))
    if "real" in values and real is None:
        problems.append(f"real={values['real']} is not yes or no")
    gate = values.get("gate", "")
    if gate and gate not in GATES:
        problems.append(f"gate={gate} is not one of {', '.join(GATES)}")
        gate = ""
    floor, age = pass_floor(values, problems), max_age(values, problems)
    kind = stage_kind(values, problems)
    required, bad = build_requirement(values)
    problems.extend(bad)
    tier, stop = values.get("tier", ""), values.get("stop", "")
    if tier and not TIER.match(tier):
        problems.append(f"tier={tier} is not a whole number from 1 to 99 or final")
        tier = ""
    if stop and not STOP.match(stop):
        problems.append(f"stop={stop} is not one of {', '.join(STOPS)} or failures:N")
        stop = ""
    by = values.get("by", "")
    if by and by not in PERFORMERS:
        problems.append(f"by={by} is not one of {', '.join(PERFORMERS)}")
        by = ""
    sufficient = values.get("sufficient", "")
    if sufficient and sufficient != "yes":
        problems.append(f"sufficient={sufficient} is not yes (it marks the stage that is sufficient for switching; leave it out elsewhere)")
    stage = Stage(name, sample, real, gate, floor, age, kind, values.get("scale", ""), values.get("inherits", ""), required, tier, stop, by)
    applies = values.get("applies", "")
    if applies and not re.match(r"^[a-z][a-z0-9-]*$", applies):
        problems.append(f"applies={applies} is not a solution id")
        applies = ""
    return dataclasses.replace(stage, limit=plain_limit(values, problems), limit_each=values.get("limit", "").endswith(EACH), sufficient=sufficient == "yes", applies=applies, perspective=values.get("perspective", ""), holder=values.get("holder", "")), problems


def parse_expiration(text: str) -> Tuple[Optional[int], str]:
    """``(days, problem)`` for an ``expiration`` cell: ``never`` or blank is ``None`` days, ``N days`` is N. A condition stated in words (four words or more) is
    ``None`` days too: a person or an AI judges it (``unwatched`` says so). Anything shorter is a problem. The unconfirmed marker is ignored, as in a cascade."""
    text = UNCONFIRMED.sub("", text or "")
    if not text.strip():
        return None, ""
    found = EXPIRATION.match(text)
    if not found and len(text.split()) >= 4:
        return None, ""   # a condition stated in words (the template asks "when do metrics need to be rerun?"): a person or an AI judges it, no day count applies
    if not found:
        return None, f"expiration {text.strip()[:40]!r} is not `never`, a number of days such as `90 days`, or a condition stated as a sentence"
    return (int(found.group(2)) if found.group(2) else None), ("expiration of 0 days would expire every result at once" if found.group(2) == "0" else "")


def unwatched(ident: str, text: str) -> str:
    """What to know about an ``expiration`` that is a sentence, or an empty string: nobody is told when it comes true, and how to be told."""
    text = " ".join(UNCONFIRMED.sub("", text or "").split())
    if not text or EXPIRATION.match(text) or parse_expiration(text)[1]:
        return ""
    return f"ESOI can't watch when this comes true, so you decide when to measure again: “{text[:120]}”. To be told after some days as well: `esoi specs set {ident} expiration \"90 days\"`"


def default_days(config) -> Tuple[Optional[int], str]:
    """The project's ``[expiration] default`` in days (``None`` for never or unset) and what is wrong with it."""
    return parse_expiration(str((getattr(config, "expiration", None) or {}).get("default", "")))


ATTR_OF_FIELD = {"pass": "pass_text"}   # a text field's Stage attribute, when it differs from the template's field name (`pass` is a Python keyword)


def stage_texts(metric: Row) -> Dict[str, Dict[str, str]]:
    """``{field: {stage name: text}}`` of a metric's conditional text fields (``TEXT_FIELDS``), from their JSON cells
    (``cascading_conditionals_instruction`` and so on; ``esoi.structure.intent_registry.edges``)."""
    out: Dict[str, Dict[str, str]] = {}
    for name in TEXT_FIELDS:
        try:
            values = edge_fields.read(metric.get(edge_fields.column(TEXT_COLUMN, name), ""))
        except ValueError:
            values = {}
        if values:
            out[name] = values
    return out


def with_texts(stages: List[Stage], texts: Dict[str, Dict[str, str]]) -> List[Stage]:
    """``stages`` with each one's text fields filled in from ``texts`` by stage name (see ``stage_texts``)."""
    out = []
    for stage in stages:
        changes = {ATTR_OF_FIELD.get(name, name): values[stage.name] for name, values in texts.items() if stage.name in values}
        out.append(dataclasses.replace(stage, **changes) if changes else stage)
    return out


def unknown_stage_text(stages: List[Stage], texts: Dict[str, Dict[str, str]]) -> List[str]:
    """Problems: a conditional text field names a stage the cascade does not have (a stale or mistyped key)."""
    names = {s.name for s in stages}
    return [f"{edge_fields.column(TEXT_COLUMN, field)}: text for stage {stage!r}, which is not one of this metric's stages"
            for field, values in texts.items() for stage in values if stage not in names]


def missing_instruction(stages: List[Stage]) -> List[str]:
    """The names of stages (other than ``public``, which stands for evidence we did not run) that have no ``instruction`` yet."""
    return [s.name for s in stages if not s.public and not s.instruction]


def load_stages(config, metric: Row) -> Tuple[List[Stage], List[str]]:
    """The stages of a metric's cascade with their expiry settled: a stage's own ``max-age-days``, else the metric's ``expiration``,
    else the project's default, else none (see the module docstring). Also the problems with the list and with the expiration cells."""
    stages, errors = read(metric.get("cascading_conditionals", ""))
    texts = stage_texts(metric)
    errors += unknown_stage_text(stages, texts)
    stages = with_texts(stages, texts)
    errors += without_a_bar(stages)
    days, problem = parse_expiration(metric.get("expiration", ""))
    errors = errors + ([problem] if problem else [])
    if not metric.get("expiration", "").strip():
        days, problem = default_days(config)
        errors += [f"[expiration] default: {problem}"] if problem else []
    if days is not None and not problem:
        stages = [s if s.max_age_days is not None or s.unrun else dataclasses.replace(s, max_age_days=days) for s in stages]
    return stages, errors


GATE_STRENGTH = {"": 0, "competitive": 1, "all-pass": 2}


def loosens(own: Stage, theirs: Stage) -> str:
    """Why an inheriting stage's own gate is looser than the foundation stage's it inherits, or an empty string. A consumer may tighten an
    inherited gate (``all-pass`` where the foundation says ``competitive``, a higher ``min-pass-rate``) and never loosen it. A stage with no
    gate of its own inherits the foundation's unchanged, which is not looser."""
    if own.gate and GATE_STRENGTH[own.gate] < GATE_STRENGTH[theirs.gate]:
        return f"gate={own.gate} is looser than the foundation's gate={theirs.gate}"
    if own.min_pass_rate is not None and theirs.min_pass_rate is not None and own.min_pass_rate < theirs.min_pass_rate:
        return f"min-pass-rate={own.min_pass_rate:g} is below the foundation's {theirs.min_pass_rate:g}"
    return ""


def breadth(stage: Stage) -> Optional[float]:
    """How many cases a stage's ``sample`` says it runs: ``full`` or a blank sample is the whole set (infinite here), ``sample:N`` is N,
    and ``sample`` or ``only:`` says nothing comparable (``None``)."""
    if stage.sample in ("", "full"):
        return float("inf")
    return float(stage.sample.split(":")[1]) if re.fullmatch(r"sample:\d+", stage.sample) else None


def expectation_notes(stages: List[Stage]) -> List[str]:
    """What a list does not do of the skill's expectations for cascading conditionals, as notes (never errors: a cascade that
    differs may have a reason, and no stage is required). The expected order:

      1. a stage that needs no implementation (``kind=idea``, qualitative questions turned into a number by ratings, with the
         meaning of every rating value in ``scale``), to evaluate ideas before building;
      2. a free stage on the implementation (``real=no``: a unit test, a syntax check);
      3. a real single case or end-to-end run (``real=yes``, ``sample=sample:1``; a simulated user counts as real);
      4. diverse representative cases, growing (3, 10, 30);
      last: as comprehensive and objective as possible, read as covering no fewer cases than any earlier model-calling stage (it
      need not be the whole set: it may be a real-use or public measure).

    Cases only need to grow among stages of the same cost kind, so a free full-set stage may be followed by one real case. A list
    with fewer than two stages that run, and a stage named ``public``, are not judged."""
    own = [s for s in stages if not s.unrun]
    if len(own) < 2:
        return []
    return order_notes(stages, own) + breadth_notes(own)


def order_notes(stages: List[Stage], own: List[Stage]) -> List[str]:
    """Notes on the idea stage and the first stage on the implementation."""
    notes: List[str] = []
    ideas = [s for s in stages if s.idea]
    if not ideas:
        notes.append("no stage evaluates ideas before implementation; consider a first stage with kind=idea and a scale= that says what every "
                     "rating value means (qualitative questions converted to a number)")
    elif not stages[0].idea:
        notes.append(f"the idea stage {ideas[0].name} should come first, before any stage that needs the implementation")
    if own[0].real is not False:
        notes.append(f"the first stage on the implementation, {own[0].name}, should cost nothing (a unit test or syntax check): "
                     "add real=no, or put a stage that needs no model first (see docs/explanation/first-stage-needs-no-model.md)")
    return notes


def narrower(after: Stage, before: Stage) -> bool:
    """Whether ``after`` is known to run fewer cases than ``before``."""
    low, high = breadth(before), breadth(after)
    return low is not None and high is not None and high < low


def breadth_notes(own: List[Stage]) -> List[str]:
    """Notes on the model-calling stages: a single real case first, then growing, the last the most comprehensive."""
    notes: List[str] = []
    paid = [s for s in own if s.real is not False]   # a free stage is cheap whatever it covers, so it is not compared for breadth
    if paid and breadth(paid[0]) not in (None, 1.0) and len(paid) > 1:
        notes.append(f"the first stage that calls a model, {paid[0].name}, should be a real single case or end-to-end run (sample=sample:1), "
                     "simulated if needed, before more cases")
    notes.extend(f"stage {after.name} runs fewer cases than {before.name} before it; later stages should be progressively more comprehensive"
                 for before, after in zip(paid, paid[1:]) if narrower(after, before))
    return notes + last_stage_notes(own, paid)


def last_stage_notes(own: List[Stage], paid: List[Stage]) -> List[str]:
    """A note when the last stage that calls a model covers fewer cases than an earlier one."""
    widest = max((b for b in (breadth(s) for s in paid[:-1]) if b is not None), default=None)
    last = breadth(own[-1])
    if own[-1].real is not False and widest is not None and last is not None and last < widest:
        return [f"the last stage, {own[-1].name}, should be the most comprehensive and as objective as possible, "
                "yet an earlier stage that calls a model covers more cases"]
    return []
