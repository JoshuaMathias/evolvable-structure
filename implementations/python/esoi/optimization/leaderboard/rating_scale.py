"""Rating scales whose every value is defined, and ratings given as answers on them (the skill's principle 10: "the meaning of every rating value
must be specified"; the owner, 2026-12-12: no number whose meaning the metric does not define, ever given directly).

A scale states what psychometrics asks of a rating scale, then its levels, as ``;``-separated parts, each part one of:

* ``construct: <the quality judged>``, ``object: <what one rating is of>``, ``domain: <what evidence counts and what is out of bounds>``;
* ``levels because: <why this many levels: the distinctions between implementations that each boundary changes in selection>``;
* ``direction: higher is better`` (the default) or ``direction: lower is better``;
* ``<value> means <the whole construct at that level, for the object>``, one per value (an anchor), and ``n/a means <...>`` for the
  unscored answer "the domain says too little to judge", which no score counts;
* ``questions: <question> = <weight>, <question> = <weight>`` with ``weights because: <why those weights>``, when the metric rates its own
  questions, ``questions: case kinds`` for one question per kind of case of the metric's component weighted by its share of the cases (the
  efficient choice when the levels describe a share of the cases), or ``questions: cases`` for one per case (otherwise ESOI's default
  questions apply, ``DEFAULT_QUESTIONS_BECAUSE``);
* ``pass: <value>``: the level the weighted answers must reach on balance (their weighted rank position at least that level's position), and
  ``floor: <value>``: the level no single answer may fall below, so a weak answer cannot hide in the average. Both are defined levels, never
  free numbers. A rating with any ``n/a`` answer cannot pass: it means "cannot judge yet".

Four parts let a scale say what each value means for each question, and a standard makes them required where several questions share one scale
(the owner, 2026-12-12: a level's meaning written for one area misdescribes another, and "exact" says nothing for a level that is only about
precision; several ratings in one metric share one base that says what each value represents, and each describes the values in its own terms, so
values stay comparable and no description written for one rating is applied to another):

* a level may carry a representative phrase, ``<value> (<Phrase>) means <meaning>`` and ``n/a (<Phrase>) means <meaning>``: often one word, it may
  be several (``No spare word``), neutral across areas in the base, never containing parentheses or ``;``. A scale gives every base value a phrase or none;
* ``areas: <Area>, <Area>, ...``: one short name per question, in the questions' order (none for ``questions: cases`` or ``case kinds``, which
  have no fixed questions). A count that differs from the number of questions, or a duplicate, is refused;
* a level may be defined for one area, ``<value> for <Area> means <meaning>``, with its own phrase when wanted, ``<value> for <Area> (<Phrase>)
  means <meaning>`` (within one area every value has a phrase or none). The base ``<value> means`` stays required, because it is what every area
  builds on and what n/a uses; an area that defines any value defines every scored value, each one a value the base defines, none twice.
  ``Scale.meaning(value, area)`` and ``Scale.phrase(value, area)`` give the area's when it has its own, else the base's, and an answer keeps the
  meaning and phrase for its question's area;
* the standard (``problem``, reported by rule S32): a scale that declares more than one question of its own (not ``cases``, not ``case kinds``,
  not ESOI's default questions) declares ``areas:``, gives every base value a phrase, and gives every area its own meaning and phrase for every
  scored value.

The same parts can be rows of a CSV (``value,meaning``: ``construct``, ``object``, ... or a number). ``default`` is ESOI's scale for a
"How likely would ..." question about an implementation's specification (``DEFAULT_SPEC``); ``metric-fit`` is the scale for a metric's metric
(``METRIC_FIT_SPEC``); ``specification-quality`` is the root scale for any specification (``SPECIFICATION_QUALITY_SPEC``); ``content-quality`` is the root foundation for content in any medium (``CONTENT_QUALITY_SPEC``), ``writing-quality`` builds on it (``WRITING_QUALITY_SPEC``), ``specification-quality`` builds on ``writing-quality``, and ``screen-quality`` builds on ``content-quality`` for one screen of an interface (``screen_quality_scale``); ``leverage`` rates how much one candidate step would change what matters in the long run (``leverage_scale``); a second hierarchy is for effective measurement: ``measurement-quality`` (``MEASUREMENT_QUALITY_SPEC``: validity, reliability, economy of a measure) is its root and ``rating-quality`` (``RATING_QUALITY_SPEC``) builds on it to judge a rating scale only (``rate_scale`` rates one); ``metric-fit`` belongs under ``measurement-quality`` and moves there when it is re-rated on five levels (its four levels already have recorded ratings, and values are fixed along a chain); a third hierarchy is for applying ESOI: ``critical-thinking`` (``CRITICAL_THINKING_SPEC``: Evidence read in the intent's context, and Perspectives, each base level a stated degree of likelihood that a judgement holds) is its root and ``approach-choice`` (``APPROACH_CHOICE_SPEC``: Effectiveness, Perspectives and the Skill of whatever carries the approach) builds on it for choosing an intent's solutions, its weighted levels combined by ``approach_forecast`` into one forecast that recorded outcomes test; ``certainty`` is the scale for how settled a person's own answer to an Application Question is (``CERTAINTY_SPEC``, one rating per answer, no questions of its own; ``by_priority`` orders answers lowest certainty first); ``structure-fit`` is the foundation for how well a change serves progress over time (``structure_fit_scale``). ``named_scale(name)`` returns a named scale to an adopter. A named scale may add parts after it (``default; pass: 0.75``). Every part not recognised is refused, as are duplicate values: a scale is read exactly or not at all.

Building on a foundation scale (``FOUNDATION_SCALES``, today ``content-quality``, ``writing-quality``, ``measurement-quality``, ``rating-quality``, ``critical-thinking`` and ``structure-fit``; the owner, 2026-12-15: a general content-quality metric is the
reusable base, the chain being content-quality, then writing-quality, then specification-quality, because the three areas (precision, efficiency, clarity) do not depend on words, and "every application of the metric should specify its own version of meaning for each rating value"): a scale text that starts
with a foundation (or with a named scale built on one, such as ``specification-quality``) and adds parts does not repeat the base's parts, it
replaces them: any keyed part (construct, object, domain, levels because, questions, weights because, areas, pass, floor), any base level meaning
or phrase, and any ``<value> for <Area>`` meaning or phrase. The value set stays the base's (a value cannot be added or removed, so values stay
comparable across applications), ``pass:`` and ``floor:`` may be kept or raised and never lowered (a building-on scale tightens, never loosens),
and a replaced ``questions:`` needs a replaced ``areas:`` of the same count. ``Scale.builds_on`` names the base. The standard (``problem``) adds
that such a scale gives its own ``object:`` and, in every area, its own meaning for the scored values rather than the base's. A plain named
scale (``default; pass: 0.75``) still refuses a part its base already has. A scale built on a foundation may itself be built on: the nearest base is the one whose parts it must replace, whose ``pass:`` and ``floor:`` it may not lower, and against which the standard asks for its own meanings.

How many levels: the fewest that separate the implementations selection must choose between (the owner, 2026-12-12). Too few and
implementations that differ share a level; too many and the levels claim a precision no rater applies reliably. ``ties`` finds the first in the
ratings. A score is computed, never given: each answer's level is placed by its rank among the scale's levels (0 for the worst, 1 for the best,
in the stated direction, the levels taken as equally spaced in rank, whatever numbers name them), and the questions' declared weights combine
them.

A level is given as its number or as its phrase, both on every scale (``Scale.value_of``: ``0.75``, ``"0.75"`` and ``"Sound"`` are the same
level, a phrase in any case, ``n/a`` where the scale defines it), and ``Scale.name_of`` gives a defined value's phrase. What is stored stays
the number. A computed number that is not itself a level, such as a weighted average of 0.6875, is shown as its number with the level it
reaches (``Scale.level_at``: the highest defined level the number reaches, in the scale's direction, so 0.6875 reads as 0.5 and never rounds
up to 0.75); the number is kept, never replaced by the level."""
from __future__ import annotations

import csv
import math
import re
from dataclasses import dataclass
from statistics import NormalDist
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard.stats import CONFIDENCE
from esoi.optimization.leaderboard.leverage_scale import LEVERAGE_SPEC
from esoi.optimization.leaderboard.screen_quality_scale import SCREEN_QUALITY_SPEC
from esoi.optimization.leaderboard.structure_fit_scale import STRUCTURE_FIT_SPEC

DEFAULT_NAME = "default"
METRIC_FIT_NAME = "metric-fit"
SPECIFICATION_QUALITY_NAME = "specification-quality"
CERTAINTY_NAME = "certainty"
CONTENT_QUALITY_NAME = "content-quality"
WRITING_QUALITY_NAME = "writing-quality"
MEASUREMENT_QUALITY_NAME = "measurement-quality"
RATING_QUALITY_NAME = "rating-quality"
CRITICAL_THINKING_NAME = "critical-thinking"
APPROACH_CHOICE_NAME = "approach-choice"
STRUCTURE_FIT_NAME = "structure-fit"
SCREEN_QUALITY_NAME = "screen-quality"
LEVERAGE_NAME = "leverage"
FOUNDATION_SCALES = {CONTENT_QUALITY_NAME, WRITING_QUALITY_NAME, MEASUREMENT_QUALITY_NAME, RATING_QUALITY_NAME, CRITICAL_THINKING_NAME, STRUCTURE_FIT_NAME}   # reusable bases: a scale that starts with one builds on it, replacing its parts with its own
NOT_APPLICABLE = "n/a"
NUMBER = re.compile(r"^-?\d+(?:\.\d+)?$")
LEVEL = re.compile(r"^(?:a\s+)?(-?\d+(?:\.\d+)?|n/a)(?:\s*\(([^()]+)\))?\s+means\s+(.+)$", re.I | re.S)
AREA_LEVEL = re.compile(r"^(-?\d+(?:\.\d+)?)\s+for\s+([^()]+?)(?:\s*\(([^()]+)\))?\s+means\s+(.+)$", re.I | re.S)
KEYED = re.compile(r"^(construct|object|domain|levels because|direction|questions|areas|weights because|pass|floor|scope)\s*:\s*(.+)$", re.I | re.S)
QUESTION = re.compile(r"\s*(.+?)\s*=\s*(\d+(?:\.\d+)?)\s*(?:,|$)", re.S)
PARTS = ("construct", "object", "domain")
LEVEL_VALUE = re.compile(r"^(?:-?\d+(?:\.\d+)?|n/a)(?:\s+for\s+[^()]+?)?(?:\s*\([^()]+\))?$", re.I)   # a CSV row's value that is a level: `0.5`, `0.5 (Phrase)`, `0.5 for Area (Phrase)`
BUILDS_ON = re.compile(r"^builds on\s*:\s*(\S+)$", re.I)

DEFAULT_SPEC = (
    "construct: how likely the implementation brings about the whole of what the question names (the metric's purpose, a problem solved or "
    "an ideal reached) for the solution it implements, judged by how fully its specification provides for it; "
    "object: one implementation of the solution, as its specification describes it, before it is built or run; "
    "domain: the specifications the brief shows (the intent, the solution with its problems and ideals, the specification rated, the metric), and not results, "
    "code, run status or anything outside the brief; "
    "levels because: five levels separate what changes which implementation is worth building first: nothing provided, a part provided, a "
    "plausible whole with a major part open, a concrete whole with details open, and a concrete whole with its working shown, and a finer split "
    "is a precision a reading of a specification does not support; "
    "direction: higher is better; "
    "0 means its specification leaves out or contradicts what the question names: nothing in it would bring that about; "
    "0.25 means its specification touches what the question names only in part or in passing, with no mechanism for the rest; "
    "0.5 means its specification gives a plausible mechanism for what the question names, but a major part of it is left open; "
    "0.75 means its specification gives a concrete mechanism for every part of what the question names, and only details are left open; "
    "1 means its specification gives a concrete mechanism for every part of what the question names and shows, within the domain, why it works; "
    "n/a means the specifications in the domain say too little about what the question names to judge it")

METRIC_FIT_SPEC = (
    "construct: how validly the metric measures what its solution needs: the whole of the solution's purpose covered, resistant to being won "
    "without doing the job, and on cases like the ones the solution meets; "
    "object: one metric specification, with its cascade, cases, case sources and the status of its stages; "
    "domain: the metric record, its solution's specifications, its cascade and the recorded status and counts of its runs, and not the implementations' "
    "code or anything outside the brief; "
    "levels because: four levels separate what changes whether a metric can be trusted to choose, each boundary one test: whether its design "
    "measures what the solution needs at all, whether it measures all of it and closes the ways to win without the job, and whether runs on "
    "representative cases show it, and a finer split is a precision a reading of a metric does not support; "
    "direction: higher is better; "
    "0 means its design measures something other than what its solution needs, or can be won without doing the job; "
    "0.33 means its design measures part of what its solution needs: a major part of the purpose is not measured, or a way to score well "
    "without doing that part of the job is open; "
    "0.67 means its design measures the whole of what its solution needs and closes the ways to score well without doing the job, and no "
    "recorded run is on cases representative of the ones the solution meets (fixtures, a synthetic repository or proxies mined from history "
    "are not representative); "
    "1 means its design measures the whole of what its solution needs and closes the ways to score well without doing the job, and recorded "
    "runs on cases representative of the ones the solution meets show it working; "
    "n/a means the specifications in the domain say too little about the metric to judge it; "
    "questions: How validly does the metric measure what its solution needs (its purpose covered, resistant to being won without doing the "
    "job, on cases like the ones the solution meets)? = 1; "
    "weights because: one question, because each level already describes the whole of validity, and a metric weak on any one facet chooses "
    "wrongly whatever the others hold, so the facets are judged together rather than averaged; "
    "pass: 0.67")

CONTENT_QUALITY_SPEC = (
    "construct: how fully the content has the quality the question asks for, for its owner and its audience; "
    "object: one piece of content in any medium (writing, a video, an image, a diagram, a slide, audio, or a part of one), as its audience meets it, before its results are known; "
    "domain: the content, its owner's own words and stated purpose, who its audience is and what background they bring, and the application's own meaning for each level, and not its results (reach, replies, sales) or anything outside the brief; "
    "levels because: five levels separate what the maker does next: start again from the owner's intent, rework most of it, mend the part that falls short, fix what the reasons name and publish or build on it, or leave it alone, and a finer split is a precision a judgement does not support; "
    "direction: higher is better; "
    "0 (Absent) means it lacks the quality the question asks for, or works against it; "
    "0.25 (Slight) means it has the quality only in small part; "
    "0.5 (Partial) means it has the quality in most of the content, and the rest falls short in a way likely to affect its audience; "
    "0.75 (Sound) means it has the quality throughout, and what remains to improve is unlikely to affect its audience; "
    "1 (Full) means it has the quality throughout, and nothing remains to improve; "
    "n/a (Unknown) means neither the owner's words nor the content's stated purpose say what is meant for this content; "
    "questions: How likely would the content convey, with a scientist's precision, all that its owner means and nothing the owner did not mean, with every claim true to its source? = 0.5, How likely would the content carry its owner's meaning with a poet's efficiency: does every part of it (words, images, sounds, time) carry as much of the meaning and its connotations as possible, while avoiding unintended meaning and anything that could obscure or waste the audience's attention from what matters most? = 0.25, How likely would the content's audience understand it with a teacher's clarity: would someone who brings only the background its audience shares, and what the content itself gives, understand it as its owner would want? = 0.25; "
    "areas: Precision, Efficiency, Clarity; "
    "0 for Precision (Wrong) means hardly any of it conveys what its owner means, or its claims do not hold; "
    "0.25 for Precision (Mostly off) means little of it conveys what its owner means; "
    "0.5 for Precision (Partly off) means most of it conveys what its owner means, and the rest adds, omits, overstates or changes something likely to affect its audience; "
    "0.75 for Precision (Loosely right) means all of it conveys what its owner means, loosely in places, in ways unlikely to affect its audience; "
    "1 for Precision (Exact) means all of it conveys exactly what its owner means, every claim true to its source, nothing added and nothing missing; "
    "0 for Efficiency (Hollow) means its parts together carry little of the meaning; "
    "0.25 for Efficiency (Thin) means its parts together carry part of the meaning, diluted by many that add nothing; "
    "0.5 for Efficiency (Uneven) means its parts together carry most of the meaning, and some dilute or blur it; "
    "0.75 for Efficiency (Dense) means its parts together carry the whole meaning, and a few still dilute it or imply what was not meant; "
    "1 for Efficiency (Distilled) means every part carries the best known representation to translate its owner's intuition to the intuition of its audience, without wasting their attention; "
    "0 for Clarity (Opaque) means such a person could not tell what is meant; "
    "0.25 for Clarity (Subject only) means such a person would grasp the subject and little else; "
    "0.5 for Clarity (Must ask on some) means such a person would understand most of it as its owner would want, and have to ask or guess about the rest; "
    "0.75 for Clarity (With effort) means such a person would come to understand all of it as its owner would want, with effort in places; "
    "1 for Clarity (Readily) means such a person would understand what they came to understand at first encounter, as its owner would want; "
    "weights because: precision carries half because content that conveys what its owner did not mean fails whatever else it does, and efficiency and clarity share the other half as the two ways right content still fails to reach its audience, each question asking for one quality of the skill's principle 13 so none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding; "
    "pass: 0.75; "
    "floor: 0.75")

WRITING_QUALITY_SPEC = (
    "content-quality; "
    "construct: how fully the writing has the quality the question asks for, for its owner and its readers; "
    "object: one piece of writing (a page, a post, an email, a script, a specification or a part of one), as its readers meet it, before its results are known; "
    "domain: the writing, its owner's own words and stated purpose, who its readers are and what background they bring, and the application's own meaning for each level, and not its results (reach, replies, sales) or anything outside the brief; "
    "levels because: five levels separate what the writer does next: start again from the owner's words, rework most of it, mend the part that falls short, fix what the reasons name and publish or build on it, or leave it alone, and a finer split is a precision a reading does not support; "
    "0.5 (Partial) means it has the quality in most of the writing, and the rest falls short in a way likely to affect readers; "
    "0.75 (Sound) means it has the quality throughout, and what remains to improve is unlikely to affect readers; "
    "n/a (Unknown) means neither the owner's words nor the writing's stated purpose say what is meant for this writing; "
    "questions: How likely would the writing say, with a scientist's precision, all that its owner means and nothing the owner did not mean, with every claim true to its source? = 0.5, How likely would the writing carry its owner's meaning with a poet's efficiency: do its words together carry as much of the meaning and its connotations as possible, while avoiding unintended meaning and words that could obfuscate or waste the readers' attention from what matters most? = 0.25, How likely would the writing's readers understand it with a teacher's clarity: would a reader who brings only the background its readers share, and what the writing itself gives, understand it as its owner would want? = 0.25; "
    "0 for Precision (Wrong) means hardly any of it says what its owner means, or its claims do not hold; "
    "0.25 for Precision (Mostly off) means little of it says what its owner means; "
    "0.5 for Precision (Partly off) means most of it says what its owner means, and the rest adds, omits, overstates or changes something likely to affect readers; "
    "0.75 for Precision (Loosely right) means all of it says what its owner means, loosely in places, in ways unlikely to affect readers; "
    "1 for Precision (Exact) means all of it says exactly what its owner means, every claim true to its source, nothing added and nothing missing; "
    "0 for Efficiency (Hollow) means its words together carry little of the meaning; "
    "0.25 for Efficiency (Thin) means its words together carry part of the meaning, diluted by many that add nothing; "
    "0.5 for Efficiency (Uneven) means its words together carry most of the meaning, and some dilute or blur it; "
    "0.75 for Efficiency (Dense) means its words together carry the whole meaning, and a few still dilute it or imply what was not meant; "
    "1 for Efficiency (Distilled) means every word carries the best known representation to translate its owner's intuition to the intuition of its readers, without wasting their attention; "
    "0 for Clarity (Opaque) means such a reader could not tell what is meant; "
    "0.25 for Clarity (Subject only) means such a reader would grasp the subject and little else; "
    "0.5 for Clarity (Must ask on some) means such a reader would understand most of it as its owner would want, and have to ask or guess about the rest; "
    "0.75 for Clarity (With effort) means such a reader would come to understand all of it as its owner would want, with effort in places; "
    "1 for Clarity (Readily) means such a reader would understand what they came to understand at first read, as its owner would want; "
    "weights because: precision carries half because writing that says what its owner did not mean fails whatever else it does, and efficiency and clarity share the other half as the two ways right words still fail to reach their readers, each question asking for one quality of the skill's principle 13 so none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding")

MEASUREMENT_QUALITY_SPEC = (
    "construct: how fully the measure has the quality the question asks for, so that its result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals; "
    "object: one measure (a metric, a rating scale, a set of cases, a check, or a part of one), as its specification and recorded runs describe it; "
    "domain: the measure's specification, the solution it measures with that solution's purpose, problems and ideals, and its recorded runs and ratings where they exist, and not the implementations it ranks or anything outside the brief; "
    "levels because: five levels separate what the measure's owner does next: replace it, rework most of it, mend the part that falls short, fix what the reasons name and measure with it, or leave it alone, and a finer split is a precision a judgement of a measure does not support; "
    "direction: higher is better; "
    "0 (Absent) means it lacks the quality the question asks for, or works against it; "
    "0.25 (Slight) means it has the quality only in small part; "
    "0.5 (Partial) means it has the quality in most of the measure, and the rest falls short in a way likely to change a selection; "
    "0.75 (Sound) means it has the quality throughout, and what remains to improve is unlikely to change a selection; "
    "1 (Full) means it has the quality throughout, and nothing remains to improve; "
    "n/a (Unknown) means the specifications in the domain say too little about the measure to judge it; "
    "questions: How likely would the measure be valid: does its result reflect the whole likelihood that the solution measured fulfills its role to bring about its intent's ideals, and nothing else, so that it cannot be won without fulfilling that role? = 0.5, How likely would the measure be reliable: would another rater or another run, given the same domain, reach the same result? = 0.25, How likely would the measure be economical: does it use the fewest levels, cases and costs that still separate the choices it must make? = 0.25; "
    "areas: Validity, Reliability, Economy; "
    "0 for Validity (Off target) means its result tracks something other than the solution's role toward its intent's ideals, or can be won without fulfilling that role; "
    "0.25 for Validity (Narrow) means its result reflects a small part of the solution's role toward its intent's ideals; "
    "0.5 for Validity (Gapped) means its result reflects most of the solution's role toward its intent's ideals, and a part of the role or an ideal left out, or a way to score well without fulfilling the role, is likely to change a selection; "
    "0.75 for Validity (On target) means its result reflects the solution's whole role toward every ideal it serves, with gaps unlikely to change a selection; "
    "1 for Validity (Whole) means its result reflects exactly the likelihood that the solution fulfills its whole role toward every ideal it serves, with no way to score well without fulfilling it; "
    "0 for Reliability (Arbitrary) means another rater or run would reach an unrelated result; "
    "0.25 for Reliability (Loose) means another rater or run would agree only on the extremes; "
    "0.5 for Reliability (Wavering) means another rater or run would usually agree, and disagree where it is likely to change a selection; "
    "0.75 for Reliability (Steady) means another rater or run would agree except at boundaries unlikely to change a selection; "
    "1 for Reliability (Repeatable) means another rater or run, given the same domain, would reach the same result; "
    "0 for Economy (Wasteful) means its levels, cases or costs bear no relation to the choices it must make; "
    "0.25 for Economy (Bloated) means most of its levels, cases or costs separate nothing the choices need, or too few levels merge choices that differ; "
    "0.5 for Economy (Uneven) means most of it separates the choices it must make, and some of it is spent on distinctions no choice needs or misses one a choice needs; "
    "0.75 for Economy (Lean) means it separates the choices it must make with little spent on anything else; "
    "1 for Economy (Minimal) means it uses the fewest levels, cases and costs that still separate every choice it must make; "
    "weights because: validity carries half because a measure that does not reflect the solution's role toward its ideals selects wrongly however steady and cheap it is, and reliability and economy share the other half as the two ways a valid measure still fails its owner (results that do not repeat, and cost that buys no distinction), with the floor at the pass level because a measure weak on any one of them selects wrongly whatever the others hold; "
    "pass: 0.75; "
    "floor: 0.75")

RATING_QUALITY_SPEC = (
    "measurement-quality; "
    "construct: how fully a rating scale has the quality the question asks for, so that the levels raters reach reflect the likelihood that what they rate fulfills its role to bring about its intent's ideals; "
    "object: one rating scale (its construct, object, domain, levels, the phrase and meaning of each level, its questions, areas and each area's meanings), before or between uses; "
    "domain: the scale's text, the metric and solution that use it, recorded ratings on it and agreement between raters where they exist, and not the things it rates or anything outside the brief; "
    "0 for Validity (Off target) means its levels describe something other than how likely the rated thing fulfills its role toward its intent's ideals; "
    "0.25 for Validity (Narrow) means its levels describe a small part of that likelihood, or most levels cannot be checked against the domain it names; "
    "0.5 for Validity (Gapped) means its levels describe most of that likelihood, and a level, an area or the domain leaves out or confuses a part likely to change a rating; "
    "0.75 for Validity (On target) means every level describes a degree of that likelihood in terms checkable against its domain, and each area describes every value in its own terms, with wording in places unlikely to change a rating; "
    "1 for Validity (Whole) means every level describes a degree of that likelihood exactly, checkable against its domain, each area in its own terms rising with the value; "
    "0 for Reliability (Arbitrary) means two raters with the same domain would choose levels at random; "
    "0.25 for Reliability (Loose) means two raters would agree only on the top or bottom level; "
    "0.5 for Reliability (Wavering) means two raters would usually agree, and some neighbouring levels overlap or leave a gap likely to split them; "
    "0.75 for Reliability (Steady) means neighbouring levels are distinct with no gap, and two raters would differ only at boundaries unlikely to matter; "
    "1 for Reliability (Repeatable) means each level's meaning names what a rater can see, so two raters with the same domain choose the same level; "
    "0 for Economy (Wasteful) means its levels and areas bear no relation to the decisions its ratings feed; "
    "0.25 for Economy (Bloated) means most of its levels or areas separate nothing a decision needs, or too few levels merge decisions that differ; "
    "0.5 for Economy (Uneven) means most levels separate a decision, and a level or area is spent on a distinction no decision needs or misses one a decision needs; "
    "0.75 for Economy (Lean) means every level separates a decision, with phrases or meanings longer in places than a rater needs; "
    "1 for Economy (Minimal) means it has the fewest levels that separate the decisions its ratings feed, each phrase readable at a glance; "
    "questions: How likely would the scale be valid: does each level describe how likely the rated thing fulfills its role toward its intent's ideals, checkable against the domain it names? = 0.5, How likely would the scale be reliable: would two raters with the same domain choose the same level? = 0.25, How likely would the scale be economical: are its levels the fewest that separate the decisions its ratings feed, each readable at a glance? = 0.25; "
    "weights because: as measurement-quality's, applied to one scale.")

SPECIFICATION_QUALITY_SPEC = (
    "writing-quality; "
    "construct: how fully the specification has the quality the question asks for; "
    "object: one specification of any type (intent, problem, ideal, solution, implementation or metric), before anything is built, chosen or measured from it; "
    "domain: the specification, the specifications it connects to, the template's prompt for each of its fields, the skill's principles (which decide what is worth specifying and where to stop) and the owner's own words where the brief shows them, and not code, results or anything outside the brief; "
    "levels because: five levels separate what the writer does next: start again from the owner's words, rework most of it, mend the part that falls short, fix what the reasons name and build on it, or leave it alone, and a finer split is a precision a reading does not support; "
    "0.5 (Partial) means it has the quality in most of the specification, and the rest falls short in a way likely to affect readers; "
    "n/a (Unknown) means neither the owner's words nor the specifications it connects to say what is meant for this specification; "
    "questions: How likely would the specification achieve the purpose of this metric with a scientist's precision: does each field answer its template prompt with all the intent owner means, and nothing the intent owner did not mean? = 0.5, How likely would the specification solve this problem (intent lost in its specification) with a poet's efficiency: do the specification's words together carry as much meaning and connotations as possible to represent the intent, while avoiding unintended meaning and words that could obfuscate or waste the reader's attention from what matters most? = 0.25, How likely would the specification bring about this ideal (exact specification) with a teacher's clarity: would a reader with no other context than the specification fields and connections of this intent, understand it as the intent owner would want? = 0.25; "
    "0 for Precision (Wrong) means hardly any of it says what the intent owner means; "
    "0.25 for Precision (Mostly off) means little of it says what the intent owner means; "
    "0.5 for Precision (Partly off) means most of it says what the intent owner means, and the rest adds, omits or changes something likely to affect readers; "
    "0.75 for Precision (Loosely right) means all of it says what the intent owner means, loosely in places, in ways unlikely to affect readers; "
    "1 for Precision (Exact) means all of it says exactly what the intent owner means, nothing added and nothing missing; "
    "0 for Efficiency (Hollow) means its words together carry little of the intent; "
    "0.25 for Efficiency (Thin) means its words together carry part of the intent, diluted by many that add nothing; "
    "0.5 for Efficiency (Uneven) means its words together carry most of the intent, and some dilute or blur it; "
    "0.75 for Efficiency (Dense) means its words together carry the whole intent, and a few still dilute it or imply what was not meant; "
    "1 for Efficiency (Distilled) means every word carries the best known representation to translate the intent owner's intuition to the intuition of readers (whose backgrounds match the intent's background field while being different in all other respects), without wasting the readers' attention; "
    "0.5 for Clarity (Must ask on some) means such a reader would understand most of it as the intent owner would want, and have to ask or guess about the rest; "
    "0.75 for Clarity (With effort) means such a reader would come to understand all of it as the intent owner would want, with effort in places; "
    "1 for Clarity (Readily) means such a reader would understand what they came to understand at first read, as the intent owner would want; "
    "weights because: ESOI's default split, half on the metric's purpose and half shared by the one problem and the one ideal of the metric's solution, with each question asking for one quality of the skill's principle 13 (precision, efficiency, clarity) so that none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding")

CERTAINTY_SPEC = (
    "construct: how settled a person's own answer to an Application Question is; "
    "object: one answer given for one use of a solution; "
    "domain: what the person said about their answer, in their words, at that use, and not how good the answer is, nor anything an AI inferred that the person has not seen; "
    "levels because: five levels separate what is done next with the answer: explore for candidates, explore the options before comparing any, compare the named options, use the value while the rivals stay measured against it, and use the value alone, and no finer distinction changes what is done, while the lower the level the higher the priority of clarifying the answer with the person or experimenting on it; "
    "direction: higher is better; "
    "0 (Open) means the person does not know, so nothing more is asked and exploration finds candidates; "
    "0.25 (Guessing) means the person answered because they were asked, so the answer is a draft and options are explored before any are compared; "
    "0.5 (Between a few) means the person can name the options and cannot choose, so no value counts as settled and the named options are compared on the solution's metric; "
    "0.75 (Leaning) means the person prefers this and it is safe to act on, while a better answer is likely to exist, so the value is used and its rivals stay worth measuring; "
    "1 (Decided) means the person has chosen and would change it only on new evidence, so the value is used and only it is measured; "
    "n/a (Unseen) means an AI drafted the answer and the person has not yet seen it, so it carries no certainty of theirs; "
    "pass: 0.75; floor: 0.75")

# Critical thinking: how well ESOI is applied, as the likelihood a judgement made in applying it holds (the owner, 2026-12-16: "critical
# thinking would be a parent"; "In other words it's about applying ESOI."). A third foundation chain beside content-quality and
# measurement-quality. Its two parts are two values of ESOI's epistemology (principles/epistemology.md): evidence, as much as reasonably
# possible and read in the intent's context, and alternative perspectives. approach-choice builds on it for the step of choosing an intent's
# solutions and adds the part only that step needs, the skill of whatever carries an approach. Each base level states the likelihood it stands
# for (APPROACH_PRIORS) until recorded outcomes calibrate it; outcomes test the reasoning and never enter an intent's own score.
CRITICAL_THINKING_SPEC = (
    "construct: how likely a judgement made in applying ESOI to an intent (a solution or implementation chosen, a metric set, a next step taken) is to hold, as critical thinking weighs it before its outcome is known: from the evidence for judgements of its kind, read in the intent's context, and from the perspectives considered; "
    "object: one judgement made in applying ESOI to an intent, before its outcome is known; "
    "domain: the evidence and perspectives the judgement rests on, as its reasons and sources state them, and the intent's context (its ideals, problems, owner and constraints), and not its outcome (which later tests the reasoning), the intent's own metrics, or the people who made it. Evidence is read for the intent's context: the strongest evidence that applies sets the level, evidence gathered where the people, scale or conditions differ from those the intent's problems and constraints name sets it one level below what its kind would, and a judgement already found to fail in this intent's own context is Against; "
    "levels because: five levels, each a stated degree of likelihood, separate what is done next with a judgement: reverse it, hold it only until a better one is found, compare it with its rivals, act on it, or act on it and check only its outcome, and a finer split claims a precision a judgement before outcomes does not support; "
    "direction: higher is better; "
    "0 (Unlikely) means it is unlikely to hold, a stated prior of about 1 in 10; "
    "0.25 (Doubtful) means it is less likely than not to hold, about 3 in 10; "
    "0.5 (Even) means it is as likely as not to hold, about 5 in 10; "
    "0.75 (Probable) means it is more likely than not to hold, about 7 in 10; "
    "1 (Highly likely) means it is highly likely to hold, about 9 in 10; "
    "n/a (Unknown) means nothing on this part was found, for or against, and the reason says what was searched; "
    "questions: How likely does the evidence for judgements of this kind, read in this intent's context, make it that this one holds? = 0.75, "
    "How likely is the judgement to hold across the perspectives considered, including those that would disagree? = 0.25; "
    "areas: Evidence, Perspectives; "
    "0 for Evidence (Against) means the strongest evidence that applies points the other way, or the judgement already failed in this intent's context; "
    "0.25 for Evidence (Accounts only) means only accounts or a stated rationale support it, with nothing a reader can check; "
    "0.5 for Evidence (Recorded results) means recorded results of like judgements support it, with no comparison against an alternative; "
    "0.75 for Evidence (Compared) means comparisons against alternatives (studies or measured runs) support it, mixed, uncontrolled or indirect; "
    "1 for Evidence (Controlled) means controlled comparisons, replicated or not refuted, support it in a context like this intent's; "
    "0 for Perspectives (Contradicted) means more of the perspectives found, the proposer's included, give reasons against it than speak for it, and its evidence does not answer them; "
    "0.25 for Perspectives (One voice) means only the perspective that proposed it speaks for it; "
    "0.5 for Perspectives (Some agreement) means an independent perspective of another kind speaks for it, but none likely to disagree was sought, or an objection found is left unanswered; "
    "0.75 for Perspectives (Converging) means independent perspectives of another kind speak for it, at least one likely to disagree was sought, and every objection found is answered; "
    "1 for Perspectives (Robust) means all that Converging asks, and the perspectives most likely to disagree were sought, each named in the reason, and they agree or have every objection answered; "
    "weights because: evidence carries three quarters because it is the part most open to quantitative comparison and least bent by what the reasoner hopes, and perspectives the rest as the way evidence is still misread when only one view reads it (ESOI's epistemology: as much data as reasonably possible, objectivity relative to context, alternative perspectives), and the weights are stated priors, recalibrated once outcomes are recorded")


# Approach choice: critical thinking at the step of choosing an intent's solutions (the Approach choice solution, understanding/approach_choice).
# A candidate approach (what a solution's Approach field holds) is judged before it has runs on three parts, as the owner named them
# (2026-12-16): its effectiveness, "scientific perspective/likelihood in general (which then needs to be contextuated to the individual
# they're applied to)", the perspectives on it, and the demonstrated skill of whatever carries it; its reach is a data point shown beside the
# forecast, not a part. The weighted levels are the forecast: each base level states the likelihood it stands for (APPROACH_PRIORS) until
# outcomes calibrate the measure. Outcomes test this reasoning; they never enter an intent's own score.
APPROACH_CHOICE_SPEC = (
    "critical-thinking; "
    "construct: how likely, as critical thinking judges it before the approach has runs of its own, an approach is to fulfill its role for an intent, bringing about the intent's ideals and resolving its problems: the forecast made from its effectiveness (the general scientific evidence for approaches of its kind, read in the intent's context), the perspectives considered and the demonstrated skill of whatever carries it; "
    "object: one approach (the Approach of a candidate solution, or one way of carrying it out: a method, a program, a practice, or a person's or an organisation's way of working), for one intent; "
    "domain: scientific and public evidence about approaches of this kind, the intent's context (its ideals, problems, owner, background and constraints), the perspectives that speak for and against the approach, and public evidence of the skill of whatever carries it, and not its reach (how many it has served, a data point shown beside the forecast), its results in this intent once it has runs (the intent's own metric), or the people themselves. Effectiveness is read for the intent's context: the strongest evidence that applies sets the level, evidence gathered where the people, scale or conditions differ from those the intent's problems and constraints name sets it one level below what its kind would, and an approach the owner has already found to fail for them is Against. For skill the strongest evidence sets the level, and an independent check that found no skill holds it at Reported until later independent evidence is positive. It rates the evidence, not the people; "
    "levels because: five levels, each a stated degree of likelihood, separate what an intent owner does next with a candidate: drop it, keep it only if nothing better is found, compare it with its rivals, try it first, or adopt it and measure only it, and a finer split claims a precision a judgement before runs does not support; "
    "0 (Unlikely) means it is unlikely to fulfill its role for this intent, a stated prior of about 1 in 10; "
    "0.25 (Doubtful) means it is less likely than not to fulfill its role, about 3 in 10; "
    "0.5 (Even) means it is as likely as not to fulfill its role, about 5 in 10; "
    "0.75 (Probable) means it is more likely than not to fulfill its role, about 7 in 10; "
    "1 (Highly likely) means it is highly likely to fulfill its role, about 9 in 10; "
    "n/a (Unknown) means no evidence on this part was found, for or against, and the reason says what was searched; "
    "questions: How likely does the general scientific evidence for approaches of this kind, read in this intent's context, make it that this approach brings about these ideals and resolves these problems? = 0.5, "
    "How likely is the approach to hold across the perspectives considered: do independent perspectives of another kind, including those that would disagree, point the same way? = 0.25, "
    "How likely does public evidence make it that whatever carries the approach has demonstrated skill in what the approach is for? = 0.25; "
    "areas: Effectiveness, Perspectives, Skill; "
    "0 for Effectiveness (Against) means the strongest evidence that applies finds no effect of approaches of this kind on these ideals or problems, or those who follow it report no one reaching them, or the owner has already found it fails for them; "
    "0.25 for Effectiveness (Accounts only) means only the accounts of those who use it, or a stated rationale, support it, with nothing a reader can check; "
    "0.5 for Effectiveness (Recorded results) means people or systems other than its originator reached the ideals on record, or it reports outcomes in numbers, with no comparison group; "
    "0.75 for Effectiveness (Studied) means published studies or measured comparisons of approaches of this kind show effects on the ideals or on steps toward them, mixed or without controls for the ideals themselves; "
    "1 for Effectiveness (Controlled) means controlled studies, replicated or not refuted, show approaches of this kind bringing about the ideals in a context like this intent's; "
    "0 for Perspectives (Contradicted) means more of the perspectives found, its own included, give reasons it fails than speak for it, and its evidence does not answer them; "
    "0.25 for Perspectives (One voice) means only its own perspective (its originators and adherents) speaks for it; "
    "0.5 for Perspectives (Some agreement) means an independent perspective of another kind speaks for it, but none likely to disagree was sought, or an objection found is left unanswered; "
    "0.75 for Perspectives (Converging) means independent perspectives of another kind (research, other traditions or practitioners, the people it serves) speak for it, at least one likely to disagree was sought, and every objection found is answered; "
    "1 for Perspectives (Robust) means all that Converging asks, and the perspectives most likely to disagree were sought, each named in the reason, and they agree or have every objection answered; "
    "0 for Skill (Claim) means nothing public goes beyond the carrier's own claim of skill in what the approach is for; "
    "0.25 for Skill (Reported) means the carrier's own accounts or testimonies of those it served describe the skill, with nothing a reader can inspect or check; "
    "0.5 for Skill (Shown) means public work, recordings or records that anyone can inspect show the skill, with no independent check; "
    "0.75 for Skill (Witnessed) means independent people or institutions observed or attested the skill, or independent checks gave mixed results; "
    "1 for Skill (Verified) means independent, checkable records verify the skill (an assessed credential, a competition or licensing record, a published test), and no later critique explains it away; "
    "weights because: effectiveness carries half because general evidence read in context is the part most open to quantitative comparison and least bent by what the reasoner hopes, and perspectives and skill share the rest equally as the two ways an effective approach still fails here (a view its evidence did not hear, and a carrier who cannot carry it out), and the weights are stated priors, recalibrated once outcomes are recorded")

APPROACH_PRIORS = {0.0: 0.1, 0.25: 0.3, 0.5: 0.5, 0.75: 0.7, 1.0: 0.9}   # the likelihood each level stands for (stated priors drafted 2026-12-16 for the owner to confirm), until outcomes calibrate it
APPROACH_PRIOR_STRENGTH = 4.0   # the stated prior counts as this many recorded outcomes in the Beta update (likelihood-calibration:prior-and-update)

DEFAULT_QUESTIONS_BECAUSE = ("the purpose question carries half the weight because the metric's purpose is what selection serves; the other "
                             "half is shared equally by the solution's problems and ideals, which no specification ranks against each other")
NAMED = {DEFAULT_NAME: DEFAULT_SPEC, METRIC_FIT_NAME: METRIC_FIT_SPEC, CONTENT_QUALITY_NAME: CONTENT_QUALITY_SPEC,
         WRITING_QUALITY_NAME: WRITING_QUALITY_SPEC, MEASUREMENT_QUALITY_NAME: MEASUREMENT_QUALITY_SPEC, RATING_QUALITY_NAME: RATING_QUALITY_SPEC,
         SPECIFICATION_QUALITY_NAME: SPECIFICATION_QUALITY_SPEC, CERTAINTY_NAME: CERTAINTY_SPEC,
         CRITICAL_THINKING_NAME: CRITICAL_THINKING_SPEC, APPROACH_CHOICE_NAME: APPROACH_CHOICE_SPEC,
         STRUCTURE_FIT_NAME: STRUCTURE_FIT_SPEC, SCREEN_QUALITY_NAME: SCREEN_QUALITY_SPEC, LEVERAGE_NAME: LEVERAGE_SPEC}


class ScaleError(ValueError):
    """A scale that does not define what it must, or an answer that is not one of its levels."""


@dataclass(frozen=True)
class Scale:
    levels: Tuple[Tuple[float, str], ...]   # (value, meaning), worst first in the stated direction
    source: str = DEFAULT_NAME
    construct: str = ""
    object: str = ""
    domain: str = ""
    levels_because: str = ""
    lower_is_better: bool = False
    not_applicable: str = ""                # the meaning of n/a, or "" when the scale has none
    questions: Tuple[Tuple[str, float], ...] = ()
    weights_because: str = ""
    pass_level: Optional[float] = None
    floor_level: Optional[float] = None
    phrases: Tuple[Tuple[float, str], ...] = ()                  # (value, phrase) for every value, or empty when the scale gives none
    not_applicable_phrase: str = ""
    areas: Tuple[str, ...] = ()                                  # one per question, in the questions' order, or empty
    area_levels: Tuple[Tuple[str, Tuple[Tuple[float, str], ...]], ...] = ()   # (area, ((value, meaning), ...)) for each area that defines its own
    area_phrases: Tuple[Tuple[str, Tuple[Tuple[float, str], ...]], ...] = ()  # (area, ((value, phrase), ...)) for each area that gives its own
    builds_on: str = ""                     # the foundation scale this one builds on (its own parts replacing the base's), or ""

    @property
    def values(self) -> List[float]:
        return [v for v, _ in self.levels]

    @property
    def scope(self) -> str:
        return "; ".join(f"{name}: {text}" for name, text in (("construct", self.construct), ("object", self.object), ("domain", self.domain)) if text)

    def missing(self) -> List[str]:
        return [name for name in PARTS + ("levels because",) if not getattr(self, name.replace(" ", "_"))]

    def phrase(self, value, area: str = "") -> str:
        """The representative phrase of a value for ``area`` when that area gives its own, else the base phrase (``""`` when there is none)."""
        if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE:
            return self.not_applicable_phrase
        own = dict(self.area_phrases).get(area, ())
        return next((n for v, n in own if abs(v - float(value)) < 1e-9), "") or next((n for v, n in self.phrases if abs(v - float(value)) < 1e-9), "")

    def name_of(self, value, area: str = "") -> str:
        """The phrase of a defined value (``0.75`` is ``Sound``), ``""`` when the scale gives none, and ``ScaleError`` for a value it does not define."""
        self.meaning(value)
        return self.phrase(value, area)

    def levels_text(self, area: str = "") -> str:
        """Every defined level with its phrase, as ``0 Absent, 0.25 Slight, ...`` (n/a last when defined)."""
        shown = [self.label(v, area) for v in self.values] + ([self.label(NOT_APPLICABLE, area)] if self.not_applicable else [])
        return ", ".join(shown)

    def value_of(self, given, area: str = ""):
        """The defined value a person or model gave, as a number or as text: a float or int, a numeric string (``"0.75"``), or a level's phrase
        (``"Sound"``, ``"between a few"``: any case, surrounding space ignored; ``n/a`` or its phrase where the scale defines n/a). Returns the
        defined value as a float, or ``"n/a"``. Anything else raises ``ScaleError`` naming the defined levels with their phrases."""
        refusal = ScaleError(f"{given!r} is not a level this scale defines; the levels are {self.levels_text(area)}")
        if isinstance(given, bool) or given is None:
            raise refusal
        if isinstance(given, str):
            text = " ".join(given.split())
            if not text:
                raise refusal
            if NUMBER.match(text):
                given = float(text)
            else:
                key = text.lower()
                if self.not_applicable and key in (NOT_APPLICABLE, self.phrase(NOT_APPLICABLE).lower()):
                    return NOT_APPLICABLE
                own = dict(self.area_phrases).get(area, ())
                for value, name in tuple(own) + self.phrases:
                    if name.lower() == key:
                        return float(value)
                raise refusal
        if not isinstance(given, (int, float)) or math.isnan(given):
            raise refusal
        if not any(abs(v - float(given)) < 1e-9 for v in self.values):
            raise refusal
        return float(next(v for v in self.values if abs(v - float(given)) < 1e-9))

    def level_at(self, number: float) -> float:
        """The highest defined level a computed number reaches, in the scale's direction: 0.6875 reads as 0.5 and 0.75 as 0.75 where those are levels
        (for a scale where lower is better, the best level whose value is at least the number). A computed score is shown as its number with the
        level it reaches, never rounded up. ``ScaleError`` for a number that reaches no level."""
        if isinstance(number, bool) or not isinstance(number, (int, float)) or math.isnan(number):
            raise ScaleError(f"{number!r} is not a number")
        reached = [v for v in self.values if (v >= number - 1e-9 if self.lower_is_better else v <= number + 1e-9)]
        if not reached:
            raise ScaleError(f"{number:g} reaches no level of this scale; the levels are {self.levels_text()}")
        return float(reached[-1])

    def area_at(self, index: int, count: int) -> str:
        """The area of the question at ``index`` of ``count`` questions asked, or ``""`` when the scale declares none for them."""
        return self.areas[index] if self.areas and count == len(self.areas) and 0 <= index < count else ""

    def meaning(self, value, area: str = "") -> str:
        """What a value means: for ``area`` when that area defines its own meanings, else the base meaning."""
        if area and area not in self.areas:
            raise ScaleError(f"{area!r} is not an area of this scale ({', '.join(self.areas) or 'it declares none'})")
        if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE:
            if not self.not_applicable:
                raise ScaleError("this scale defines no n/a level")
            return self.not_applicable
        found = next((m for v, m in self.levels if abs(v - float(value)) < 1e-9), None)
        if found is None:
            raise ScaleError(f"{value} is not a value this scale defines ({', '.join(f'{v:g}' for v in self.values)})")
        own = dict(self.area_levels).get(area, ())
        return next((m for v, m in own if abs(v - float(value)) < 1e-9), found)

    def defined(self, value) -> str:
        """A level by value, base phrase and base meaning: ``0.75 Sound (it has ...)``, or ``0.75 (it has ...)`` when the scale has no phrases."""
        return f"{self.label(value)} ({self.meaning(value)})"

    def label(self, value, area: str = "") -> str:
        """A value as shown: ``0.75 Sound`` with a phrase, ``0.75`` without."""
        shown = "n/a" if isinstance(value, str) else f"{float(value):g}"
        return f"{shown} {self.phrase(value, area)}" if self.phrase(value, area) else shown

    def position(self, value: float) -> float:
        """A defined value placed by its rank among the levels: 0 for the worst, 1 for the best."""
        self.meaning(value)
        rank = next(i for i, (v, _) in enumerate(self.levels) if abs(v - float(value)) < 1e-9)
        return rank / (len(self.levels) - 1)

    def text(self) -> str:
        """The scale as a rater or reader sees it: what is judged, of what, from what, every level, and each area's own levels."""
        lines = [f"Construct (what is judged): {self.construct}", f"Object (what one rating is of): {self.object or 'not stated'}",
                 f"Domain (what counts, what is out of bounds): {self.domain or 'not stated'}",
                 f"Why these levels: {self.levels_because or 'not stated'}",
                 "Levels (each describes the whole construct, worst first" + (", the base every area builds on" if self.areas else "") + "):"]
        lines += [f"- {self.label(v)}: {m}" for v, m in self.levels]
        if self.not_applicable:
            lines.append(f"- {self.label(NOT_APPLICABLE)} (not scored): {self.not_applicable}")
        for area, own in self.area_levels:
            number = self.areas.index(area) + 1
            question = self.questions[number - 1][0] if number <= len(self.questions) else ""
            lines.append(f"Levels for {area} (question {number}: {question}):")
            lines += [f"- {self.label(v, area)}: {m}" for v, m in own]
        if self.pass_level is not None:
            lines.append(f"Passes when the weighted answers reach, on balance, level {self.defined(self.pass_level)}"
                         + (f", with no answer below level {self.defined(self.floor_level)}" if self.floor_level is not None else "")
                         + ", and no answer n/a")
        return "\n".join(lines)


def named_scale(name: str) -> Scale:
    """The scale ESOI names (``default``, ``metric-fit``, ``specification-quality``, ``certainty``), for an adopter to read levels from, give
    levels by phrase or number and show a computed number's level: ``esoi.named_scale("certainty").value_of("Leaning")``."""
    if name not in NAMED:
        raise ScaleError(f"{name!r} is not a named scale; the named scales are {', '.join(sorted(NAMED))}")
    return parse(name)


@dataclass(frozen=True)
class ScaleRating:
    """A rating of a rating scale on ``rating-quality``: the answers, the number they come to, the level it reaches and whether it passes (and why not)."""
    answers: Tuple["Answer", ...]
    score: float
    level: float
    passed: bool
    why: str
    scale_problem: str   # what the rated scale's own standard finds wrong with it, or ""


def rate_scale(scale_spec: str, given: Sequence[Tuple[object, str]], root: Optional[Path] = None) -> ScaleRating:
    """Rate the scale ``scale_spec`` (its text, a named scale or a CSV path) on ``rating-quality``: ``given`` is ``(level, reason)`` for validity,
    reliability and economy in that order, each level by number or phrase and each reason required. ``esoi.rate_scale(text, [(0.75, "..."), ...])``."""
    rated = parse(scale_spec, root)   # the scale rated must itself be read exactly
    judge = parse(RATING_QUALITY_NAME)
    given_answers = answers(judge, judge.questions, given)
    number = score(judge, given_answers)
    ok, why = passes(judge, given_answers)
    return ScaleRating(tuple(given_answers), number, judge.level_at(number), ok, why, problem(scale_spec, root) if rated else "")


def by_priority(items: Sequence, key=None) -> List:
    """``items`` ordered for clarifying or experimenting, most urgent first, for a scale where higher is better, such as ``certainty``: a
    value or ``"n/a"`` is read from each item (``key`` when given), the lower the value the higher the priority, and n/a first, because an
    answer the person has not yet seen is shown to them before any of that. Items of equal priority keep their order."""
    def urgency(item):
        value = key(item) if key else item
        return (0, 0.0) if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE else (1, float(value))
    return sorted(items, key=urgency)


def split_parts(spec: str) -> List[str]:
    return [p.strip() for p in spec.split(";") if p.strip()]


def read_csv_parts(path: Path) -> List[str]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.DictReader(fh) if (r.get("value") or "").strip()]
    out = []
    for r in rows:
        value, meaning = r["value"].strip(), (r.get("meaning") or "").strip()
        out.append(f"{value} means {meaning}" if LEVEL_VALUE.match(value) else f"{value}: {meaning}")
    return out


def parse_questions(text: str) -> Tuple[Tuple[str, float], ...]:
    """``<question> = <weight>, <question> = <weight>``: each question ends at the ``= <number>`` that weighs it, so commas and numbers inside a
    question's text stay part of it."""
    found, at = [], 0
    for match in QUESTION.finditer(text):
        if match.start() != at:
            break
        found.append((match.group(1).strip().lstrip(",").strip(), float(match.group(2))))
        at = match.end()
    if not found or text[at:].strip():
        raise ScaleError(f"questions: {text[at:at + 60]!r} is not `<question> = <weight>, ...`")
    return tuple(found)


def parse(spec: str, root: Optional[Path] = None) -> Scale:
    """The scale a metric names (see the module docstring), or ``ScaleError`` when anything in it is not read exactly."""
    spec = (spec or "").strip() or DEFAULT_NAME
    head, _, rest = spec.partition(";")
    name = head.strip() if head.strip() in NAMED else ""
    builds_on = ""
    path = (Path(root) / spec) if root and not Path(spec).is_absolute() else Path(spec)
    if name:
        parts, builds_on = expand_named(name, split_parts(rest))   # a named scale may add parts: `default; pass: 0.75`
    elif spec.endswith(".csv") and path.is_file():
        parts = read_csv_parts(path)
        base = next((BUILDS_ON.match(p).group(1) for p in parts if BUILDS_ON.match(p)), "")   # a row `builds on,<named scale>` makes the file an adaptation
        if base:
            if base not in NAMED:
                raise ScaleError(f"builds on: {base!r} is not a named scale; the named scales are {', '.join(sorted(NAMED))}")
            parts, builds_on = expand_named(base, [p for p in parts if not BUILDS_ON.match(p)])
    else:
        parts = split_parts(spec)
    source = name or (spec if spec.endswith(".csv") else "the metric's scale text")
    if builds_on and (rest.strip() or not name):
        source = "the metric's scale text"
    keyed: Dict[str, str] = {}
    levels: Dict[float, str] = {}
    not_applicable, not_applicable_phrase = "", ""
    names: Dict[float, str] = {}
    own_levels: List[Tuple[str, float, str, str]] = []   # (area, value, meaning, phrase) in the order written
    for position, part in enumerate(parts):
        level, key, own = LEVEL.match(part), KEYED.match(part), AREA_LEVEL.match(part)
        if own:
            area, value = own.group(2).strip(), float(own.group(1))
            if any(a == area and v == value for a, v, _, _ in own_levels):
                raise ScaleError(f"value {value:g} is defined twice for {area}")
            own_levels.append((area, value, own.group(4).strip().rstrip("."), (own.group(3) or "").strip()))
        elif level:
            given_name = (level.group(2) or "").strip()
            if level.group(1).lower() == NOT_APPLICABLE:
                not_applicable, not_applicable_phrase = level.group(3).strip().rstrip("."), given_name
                continue
            value = float(level.group(1))
            if value in levels:
                raise ScaleError(f"value {value:g} is defined twice")
            levels[value] = level.group(3).strip().rstrip(".")
            if given_name:
                names[value] = given_name
        elif key:
            if key.group(1).lower() in keyed:
                raise ScaleError(f"{key.group(1).lower()}: is written twice")
            keyed[key.group(1).lower()] = key.group(2).strip()
        elif position == 0:
            keyed["construct"] = part   # a scale written before its parts were named: its opening text is its construct
        else:
            raise ScaleError(f"{part[:60]!r} is not a part a scale can have (construct, object, domain, levels because, direction, questions, "
                             "weights because, pass, areas, or `<value> means <meaning>`)")
    construct = keyed.get("construct") or keyed.get("scope", "")
    if not construct:
        raise ScaleError("the scale states no construct: write `construct: <the quality judged>; object: <what one rating is of>; domain: <what "
                         "evidence counts and what is out of bounds>;` before its levels")
    if len(levels) < 2:
        raise ScaleError("the scale defines fewer than two values: write `<value> means <meaning>` for every value")
    if any(not m for m in levels.values()):
        raise ScaleError("a value has no meaning written")
    direction = keyed.get("direction", "higher is better").lower()
    if direction not in ("higher is better", "lower is better"):
        raise ScaleError("direction: is `higher is better` or `lower is better`")
    lower = direction == "lower is better"
    ordered = tuple(sorted(levels.items(), reverse=lower))
    if "questions" in keyed and keyed["questions"].strip().lower() in ("cases", "case kinds"):
        # one equally weighted question per case of the metric's component, or one per kind of case weighted by its share of the cases
        questions: Tuple[Tuple[str, float], ...] = ((keyed["questions"].strip().lower(), 1.0),)
    else:
        questions = parse_questions(keyed["questions"]) if "questions" in keyed else ()
    if any(w <= 0 or math.isnan(w) for _, w in questions):
        raise ScaleError("every question's weight is a positive number")
    if names or not_applicable_phrase:
        unnamed = [f"{v:g}" for v in levels if v not in names] + (["n/a"] if not_applicable and not not_applicable_phrase else [])
        if unnamed:
            raise ScaleError(f"a scale gives every value a phrase or none: {', '.join(unnamed)} has none (write `<value> (<Phrase>) means ...`)")
        if len(set(n.lower() for n in names.values())) != len(names):
            raise ScaleError("two values share a phrase: each value's phrase is its own")
    areas: Tuple[str, ...] = ()
    if "areas" in keyed:
        areas = tuple(a.strip() for a in keyed["areas"].split(",") if a.strip())
        if not questions or questions[0][0] in ("cases", "case kinds"):
            raise ScaleError("areas: names the scale's questions, so the scale needs `questions: <question> = <weight>, ...` (not cases or case kinds)")
        if len(areas) != len(questions):
            raise ScaleError(f"areas: names {amount(len(areas), 'area')} for {amount(len(questions), 'question')}: one per question, in the questions' order")
        if len(set(areas)) != len(areas):
            raise ScaleError("areas: names an area twice")
    area_levels, area_phrases = area_levels_of(areas, [v for v, _ in ordered], own_levels)
    bars = {}
    for name in ("pass", "floor"):
        bars[name] = float(keyed[name]) if name in keyed else None
        if bars[name] is not None and bars[name] not in levels:
            raise ScaleError(f"{name}: {bars[name]:g} is not a level the scale defines")
    rank = {v: i for i, (v, _) in enumerate(ordered)}
    if bars["pass"] is not None and bars["floor"] is not None and rank[bars["floor"]] > rank[bars["pass"]]:
        raise ScaleError(f"floor: {bars['floor']:g} is above pass: {bars['pass']:g}")
    if builds_on:
        held = parse(builds_on)
        if lower != held.lower_is_better:
            raise ScaleError(f"a scale that builds on {builds_on} keeps its direction")
        for bar, kept in (("pass", held.pass_level), ("floor", held.floor_level)):
            if kept is not None and (bars[bar] is None or rank[bars[bar]] < [v for v, _ in held.levels].index(kept)):
                raise ScaleError(f"{bar}: {bars[bar]:g} is below {builds_on}'s {kept:g}: a scale that builds on {builds_on} tightens, never loosens")
    return Scale(ordered, source, construct, keyed.get("object", ""), keyed.get("domain", ""), keyed.get("levels because", ""), lower,
                 not_applicable, questions, keyed.get("weights because", ""), bars["pass"], bars["floor"], tuple(sorted(names.items(), reverse=lower)),
                 not_applicable_phrase, areas, area_levels, area_phrases, builds_on)


def part_key(part: str):
    """What a part is about, so a building-on scale's part replaces the base's same part: a keyed part, a base value, or one area's value."""
    own, level, key = AREA_LEVEL.match(part), LEVEL.match(part), KEYED.match(part)
    if own:
        return ("area", float(own.group(1)), own.group(2).strip())
    if level:
        return ("level", NOT_APPLICABLE if level.group(1).lower() == NOT_APPLICABLE else float(level.group(1)))
    if key:
        return ("key", "construct" if key.group(1).lower() == "scope" else key.group(1).lower())
    return None


def expand_named(name: str, added: Sequence[str], seen: Tuple[str, ...] = ()) -> Tuple[List[str], str]:
    """``(parts, builds_on)`` of a named scale followed by the parts a text adds. A named scale whose own text starts with another named scale
    is resolved through it (a cycle is refused). When the base is a foundation scale (or builds on one), the added parts replace the base's;
    otherwise they are appended, and a part the base already has is refused later as written twice."""
    if name in seen:
        raise ScaleError(f"named scales refer to each other in a cycle: {' -> '.join(seen + (name,))}")
    own = split_parts(NAMED[name])
    base, held = list(own), ""
    if own and own[0] in NAMED:
        base, held = expand_named(own[0], own[1:], seen + (name,))
    foundation = name if name in FOUNDATION_SCALES else held
    if foundation and added:
        return replace_parts(base, added, foundation), foundation
    if foundation:
        return base, held
    return base + list(added), ""


def replace_parts(base: Sequence[str], added: Sequence[str], foundation: str) -> List[str]:
    """``base`` with each part of ``added`` replacing the base's same part, a value's phrase kept when the replacement gives none; values cannot
    be added (the value set stays the base's), and a part written twice in ``added`` is refused."""
    merged = list(base)
    values = {part_key(p)[1] for p in base if part_key(p) and part_key(p)[0] == "level"}
    if any(part_key(p) == ("key", "areas") for p in added):
        new_areas = {a.strip() for p in added if part_key(p) == ("key", "areas") for a in KEYED.match(p).group(2).split(",")}
        merged = [p for p in merged if not (part_key(p) or ("",))[0] == "area" or part_key(p)[2] in new_areas]
    seen = set()
    for part in added:
        key = part_key(part)
        if key is None:
            merged.append(part)   # not a part: refused when read
            continue
        if key in seen:
            raise ScaleError(f"{key[-1] if key[0] == 'key' else part[:40]!r} is written twice")
        seen.add(key)
        if key[0] == "level" and key[1] not in values:
            raise ScaleError(f"a scale that builds on {foundation} keeps its values: {key[1]} is not one of them (no value is added or removed, "
                             "so values stay comparable across applications)")
        if key[0] == "area" and key[1] not in values:
            raise ScaleError(f"a scale that builds on {foundation} keeps its values: {key[1]:g} is not one of them")
        at = next((i for i, p in enumerate(merged) if part_key(p) == key), None)
        if at is None:
            merged.append(part)
            continue
        if key[0] in ("level", "area"):
            old, new = (AREA_LEVEL if key[0] == "area" else LEVEL).match(merged[at]), (AREA_LEVEL if key[0] == "area" else LEVEL).match(part)
            kept = (old.group(3) if key[0] == "area" else old.group(2))
            given = new.group(3) if key[0] == "area" else new.group(2)
            if kept and not given:
                lead = f"{key[1]:g} for {key[2]}" if key[0] == "area" else (NOT_APPLICABLE if key[1] == NOT_APPLICABLE else f"{key[1]:g}")
                part = f"{lead} ({kept.strip()}) means {new.group(4) if key[0] == 'area' else new.group(3)}"
        merged[at] = part
    return merged


def area_levels_of(areas: Sequence[str], base: Sequence[float], written: Sequence[Tuple[str, float, str, str]]):
    """``(levels, phrases)`` of each area's own levels as written, checked: the area is declared, the value is one the base defines, an area that
    defines any value defines every one (in the base's order, worst first), and within an area every value has a phrase or none."""
    found: Dict[str, Dict[float, Tuple[str, str]]] = {}
    for area, value, meaning, phrase in written:
        if area not in areas:
            raise ScaleError(f"`{value:g} for {area} means ...`: {area!r} is not a declared area ({', '.join(areas) or 'the scale has no areas:'})")
        if value not in base:
            raise ScaleError(f"`{value:g} for {area} means ...`: {value:g} is not a value the base defines")
        if not meaning:
            raise ScaleError(f"{value:g} for {area} has no meaning written")
        found.setdefault(area, {})[value] = (meaning, phrase)
    levels, phrases = [], []
    for area in areas:
        if area not in found:
            continue
        missing = [f"{v:g}" for v in base if v not in found[area]]
        if missing:
            raise ScaleError(f"{area} defines its own levels but not {', '.join(missing)}: an area defines every scored value or none")
        given = [v for v in base if found[area][v][1]]
        if given and len(given) != len(base):
            raise ScaleError(f"{area} gives a phrase to some of its values and not others: every value has a phrase or none")
        levels.append((area, tuple((v, found[area][v][0]) for v in base)))
        if given:
            phrases.append((area, tuple((v, found[area][v][1]) for v in base)))
    return tuple(levels), tuple(phrases)


def approach_forecast(given: Sequence[Answer], successes: int = 0, trials: int = 0, scale: Optional[Scale] = None) -> Dict[str, object]:
    """The forecast of ``approach-choice`` (or an application of it): the likelihood that an approach fulfills its role for an intent, from
    the answers on its parts. The weighted number of the scored answers (an n/a part is left out; with none scored there is no forecast) is
    mapped onto the likelihoods the levels state (``APPROACH_PRIORS``, linear between levels); given recorded outcomes of approaches forecast
    alike (``successes`` of ``trials``), it is updated as a Beta-binomial with the prior counting as ``APPROACH_PRIOR_STRENGTH`` outcomes, which is
    how outcomes test the reasoning. Returns the number, the level it reaches, the stated prior, the probability, an approximate interval
    (normal approximation at ``stats.CONFIDENCE``) and its basis."""
    scale = scale or named_scale(APPROACH_CHOICE_NAME)
    if trials < 0 or not 0 <= successes <= trials:
        raise ScaleError(f"{successes} successes of {trials} trials is not a count of outcomes")
    number = score(scale, given)
    low, high = APPROACH_PRIORS[0.0], APPROACH_PRIORS[1.0]
    prior = round(low + (high - low) * number, 4)
    a, b = prior * APPROACH_PRIOR_STRENGTH + successes, (1 - prior) * APPROACH_PRIOR_STRENGTH + (trials - successes)
    mean = a / (a + b)
    spread = NormalDist().inv_cdf(1 - (1 - CONFIDENCE) / 2) * math.sqrt(mean * (1 - mean) / (a + b + 1))
    return {"number": number, "level": scale.level_at(number), "prior": prior, "probability": round(mean, 4),
            "interval": (round(max(0.0, mean - spread), 4), round(min(1.0, mean + spread), 4)),
            "basis": "stated prior" if not trials else f"stated prior updated on {amount(trials, 'recorded outcome')}"}


def problem(spec: str, root: Optional[Path] = None) -> str:
    """What is wrong with a scale, or an empty string: anything unread, or a part psychometrics expects left unstated."""
    try:
        scale = parse(spec, root)
    except (ScaleError, ValueError) as exc:
        return str(exc)
    if scale.missing():
        return f"the scale states no {', '.join(scale.missing())}: a rater must know what is rated, from what, and why the levels are these"
    if scale.questions and not scale.weights_because:
        return "the scale weights its questions without `weights because:`, so the weights are numbers whose meaning nothing states"
    taken_over = scale.source not in NAMED and any(scale.weights_because in spec for spec in NAMED.values())      # the reason of the scale it builds on, which may ask more than it does
    if not taken_over and (other := named_beside_no_weight(scale)):
        return f"`weights because:` gives the reason for a weight of {other}, and no question has it: write the reason for the weights as they are now"
    standard = standard_problem(scale) or building_problem(scale)
    if standard:
        return standard
    single = len(scale.questions) == 1 and scale.questions[0][0] not in ("cases", "case kinds")
    if scale.pass_level is not None and scale.floor_level is None and not single:
        return ("the scale passes on balance (`pass:`) over several questions with no `floor:`, so one answer at its worst level can hide in "
                "the average; write the level no answer may fall below")
    return ""


SHARE_NAMES = {"half": 1 / 2, "a third": 1 / 3, "one third": 1 / 3, "two thirds": 2 / 3, "a quarter": 1 / 4, "one quarter": 1 / 4, "three quarters": 3 / 4,
         "a fifth": 1 / 5, "one fifth": 1 / 5, "two fifths": 2 / 5, "three fifths": 3 / 5, "four fifths": 4 / 5}
CARRIES = re.compile(rf"\bcarr(?:y|ies) (?:(?P<part>{'|'.join(SHARE_NAMES)})|(?P<number>0?\.\d+))\b")


def named_beside_no_weight(scale: Scale) -> str:
    """The share that the reason for the weights says a question carries ("carries half") when no question has that weight, so the reason is for other weights; else blank."""
    weights = [weight for _, weight in scale.questions]
    for found in CARRIES.finditer(scale.weights_because.lower()) if weights else ():
        if not any(abs((SHARE_NAMES.get(found["part"] or "") or float(found["number"] or 0)) - weight / sum(weights)) < 0.005 for weight in weights):
            return found["part"] or found["number"]
    return ""


def standard_problem(scale: Scale) -> str:
    """What a scale of several questions of its own lacks of the standard (areas, base phrases, each area's own meaning and phrase for every scored
    value), as the finding that says what to write and why, or an empty string."""
    if len(scale.questions) < 2 or scale.questions[0][0] in ("cases", "case kinds"):
        return ""
    lacks = []
    if not scale.areas:
        lacks.append("`areas: <Area>, <Area>, ...` (one short name per question, in the questions' order)")
    if not scale.phrases:
        lacks.append("a phrase for every base value (`<value> (<Phrase>) means <meaning>`)")
    if scale.areas:
        own = dict(scale.area_levels)
        phrased = dict(scale.area_phrases)
        short = [a for a in scale.areas if a not in own]
        unphrased = [a for a in scale.areas if a in own and a not in phrased]
        if short:
            lacks.append(f"`<value> for <Area> (<Phrase>) means <meaning>` for every scored value of {', '.join(short)}")
        if unphrased:
            lacks.append(f"a phrase for every value of {', '.join(unphrased)}")
    if not lacks:
        return ""
    return ("the scale rates several questions of its own, so it needs " + "; ".join(lacks) + ": several ratings in one metric share one base that says "
            "what each value represents, and each describes the values in its own terms, so values stay comparable and no description written for "
            "one rating is applied to another")


def building_problem(scale: Scale) -> str:
    """What a scale that builds on a foundation scale lacks: its own ``object:`` and, in every area, its own meaning for the scored values (the
    owner, 2026-12-15), or an empty string. The base value meanings may stay the base's."""
    if not scale.builds_on:
        return ""
    held = parse(scale.builds_on)
    lacks = []
    if scale.object == held.object:
        lacks.append("its own `object:`")
    base_own = dict(held.area_levels)
    own = dict(scale.area_levels)
    same = [a for a in scale.areas if own.get(a, base_own.get(a, ())) == base_own.get(a, None) or a not in own and a in base_own]
    if same:
        lacks.append("its own meaning for every value in " + ", ".join(same))
    if not lacks:
        return ""
    return (f"a scale that builds on {scale.builds_on} gives its own object and its own meaning for every value in every area (the owner, 2026-12-15: "
            "every application specifies its own meaning of each rating value), so a level means something checkable for this writing; "
            + "; ".join(f"it lacks {x}" for x in lacks) + (f"; {', '.join(same)} still uses the base's meanings" if same else ""))


@dataclass(frozen=True)
class Answer:
    question: str
    weight: float
    level: object        # a defined value, or "n/a"
    meaning: str
    reason: str
    scope: str = ""
    question_id: str = ""
    area: str = ""       # the area of the question (``Scale.areas``), whose meaning and phrase of the level ``meaning`` and ``phrase`` hold
    phrase: str = ""

    @property
    def scored(self) -> bool:
        return not (isinstance(self.level, str) and self.level.lower() == NOT_APPLICABLE)

    def as_dict(self) -> Dict[str, object]:
        return dict(question=self.question, question_id=self.question_id, weight=self.weight, level=self.level, meaning=self.meaning,
                    reason=self.reason, scope=self.scope, area=self.area, phrase=self.phrase)


def level_of(value):
    if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE:
        return NOT_APPLICABLE
    return float(value)


def answer(scale: Scale, question: str, weight: float, level, reason: str, question_id: str = "", area: str = "") -> Answer:
    """One answer: a level the scale defines, given as its number or its phrase (or n/a when it defines one), and the reason for it; ``meaning`` is the level's meaning for ``area``."""
    if not (reason or "").strip():
        raise ScaleError(f"the answer to {question!r} gives no reason for its level")
    if not (weight > 0 and not math.isnan(weight)):
        raise ScaleError(f"the weight of {question!r} is not a positive number")
    value = scale.value_of(level, area)
    return Answer(question, float(weight), value, scale.meaning(value, area), reason.strip(), scale.scope, question_id or question, area, scale.phrase(value, area))


def answers(scale: Scale, asked: Sequence[Tuple[str, float]], given: Sequence[Tuple[object, str]], ids: Sequence[str] = (),
            areas: Sequence[str] = ()) -> List[Answer]:
    """One answer per question asked, in order: ``given`` is ``(level, reason)`` for each. The area of each question is the scale's, by position,
    unless ``areas`` gives them."""
    if len(given) != len(asked):
        raise ScaleError(f"{len(given)} answers for {len(asked)} questions; answer every question")
    ids = list(ids) or [q for q, _ in asked]
    areas = list(areas) or [scale.area_at(i, len(asked)) for i in range(len(asked))]
    return [answer(scale, q, w, level, reason, qid, area) for (q, w), (level, reason), qid, area in zip(asked, given, ids, areas)]


def score(scale: Scale, given: Sequence[Answer]) -> float:
    """The number the answers come to: each scored answer's rank position, weighted by its question (weights normalized). With no scored answer
    there is no number, and that is an error, never a zero."""
    scored = [a for a in given if a.scored]
    total = sum(a.weight for a in scored)
    if not scored or total <= 0:
        raise ScaleError("no question was answered with a scored level, so there is no number")
    return round(sum(a.weight * scale.position(a.level) for a in scored) / total, 4)


def passes(scale: Scale, given: Sequence[Answer]) -> Tuple[bool, str]:
    """Whether a rating passes: no answer n/a (that is "cannot judge yet"), no answer below the ``floor`` level, and the weighted answers at least
    the ``pass`` level's position on balance; and why not."""
    if scale.pass_level is None:
        return False, "the scale states no `pass:` level, so only the owner's explicit choice passes"
    unjudged = [a.question for a in given if not a.scored]
    if unjudged:
        return False, f"it cannot judge {amount(len(unjudged), 'question')} yet (n/a), and a rating that does not judge every question does not pass"
    if scale.floor_level is not None:
        low = [a.question for a in given if scale.position(a.level) < scale.position(scale.floor_level) - 1e-9]
        if low:
            return False, f"{amount(len(low), 'answer')} below the floor, level {scale.floor_level:g} ({scale.meaning(scale.floor_level)})"
    if score(scale, given) + 1e-9 >= scale.position(scale.pass_level):
        return True, ""
    return False, f"on balance it is below level {scale.pass_level:g} ({scale.meaning(scale.pass_level)})"


def ties(rated: Dict[str, Sequence[Answer]]) -> List[Tuple[str, ...]]:
    """Groups of two or more implementations answered at the same level on every question: the scale did not distinguish them."""
    groups: Dict[Tuple, List[str]] = {}
    for arm, given in rated.items():
        groups.setdefault(tuple((a.question_id, str(a.level)) for a in given), []).append(arm)
    return [tuple(sorted(arms)) for arms in groups.values() if len(arms) > 1]


def ranks(values: Sequence[float]) -> List[float]:
    """Ranks from 1, ties given their average rank."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for m in range(i, j + 1):
            out[order[m]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    """Spearman's rank correlation, or ``None`` for fewer than three pairs or no variation."""
    if len(xs) < 3 or len(xs) != len(ys):
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    sy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if sx == 0 or sy == 0:
        return None
    return round(sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sx * sy), 4)
