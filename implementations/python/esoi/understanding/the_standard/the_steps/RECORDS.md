# Records of the_steps

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../RECORDS.md#understanding)

## Problems

### prob-no-order-to-follow

<!-- esoi-base: name=5161d148 description=9e59e4a8 who_has_it=d9249a70 significance=9b5873df impediment=0671117e workarounds=acc31e31 solution_ids=3def7e2c ideal_ids=c97a8476 parent_problem_ids=1749fd6d -->

**Name**: No order to follow

**Description**: People who want to apply ESOI have the five record types and the principles but no order to follow. They do not know what to do first, write implementations before deciding what best means, trust a metric before checking that it tells good from bad, skip the perspectives that would find gaps, and stop after the first build instead of looping back.

**Who has it**: Anyone applying ESOI to a project, product, course, process or code for the first time, the AI agents asked to apply it, and people who apply it often but skip steps under time pressure.

**Significance**: The records only optimize an intent when they are made in an order that decides best before building and keeps measuring after; without an order, ESOI is applied partially and the parts that address the biggest risks are the ones skipped.

**Impediment**: The work is a network, not a line, so any order is a simplification; small tasks and large projects need very different depth; and the order has to change as ESOI itself changes.

**Workarounds**: The 2020 Project Documentation board checklist (an order, but without metric checks, interfaces, the split test, perspectives or retirement); the one-hour guide in this repository (a short pass, no full order); general project-management and design-thinking processes, which do not compare implementations by metric.

**Solution ids**:
- [the-steps](#the-steps) (The ESOI Steps)

**Ideal ids**:
- [ideal-followable-process](#ideal-followable-process) (Followable process)

**Parent problem ids**:
- [prob-others-cannot-adopt](../RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-followable-process

<!-- esoi-base: name=3153aa4c principle=e15a9ce8 state_description=c51ed48a hints_of_measurement=de51ddd9 problem_ids=ec698463 solution_ids=3def7e2c parent_ideal_ids=82e33341 -->

**Name**: Followable process

**Principle**: Anyone applying ESOI can follow one stated order from purpose to selection by metric, sized to the work, and knows where to return when something changes.

**State description**: A newcomer or an AI agent opens the steps, works through them without asking what comes next, skips a step only with a stated reason, and ends with linked records, a metric shown to tell good from bad, and a selection made by it. When something changes they go straight to the step it touches.

**Hints of measurement**: Per trial: steps completed, skipped with a reason and skipped silently; times the person asked what to do next; whether the result passes the structure check with a checked metric. Silent skips and questions fall over trials.

**Problem ids**:
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Solution ids**:
- [the-steps](#the-steps) (The ESOI Steps)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../../RECORDS.md#ideal-adoptable-structure) (Consistent structure)

## Solutions

### the-steps

<!-- esoi-base: name=5927d673 description=43d2c727 purpose=49199af5 approach=4fbe730a out_of_scope=5ea254cf measures_of_success=3dc38ce0 milestones=45dc0d85 knowledge=0bb156e0 parameters=bc173956 inputs=19318d58 outputs=aa2e930d effects=19ab9782 usage_notes=f779c70e problem_ids=ec698463 ideal_ids=c97a8476 metric_ids=847a20fa interface_name=ff63a2fe implementations=edac2746 selected=bdc9407c delegates_to=01dc111a change_driver=59e094f3 -->

> Chosen now: [The ESOI steps](#the-stepsesoi-steps) (it is the one selected).

**Name**: The ESOI Steps

**Description**: Gives a person or an agent a stated order for applying ESOI, so the work neither stalls on what comes next nor skips the steps that matter.

**Purpose**: Give the order in which to define and apply ESOI to anything new or changed, and say where to loop back when something changes.

**Approach**: State the steps in order from why to what to how, mark the human steps, and name where to return when something changes.

**Out of scope**: Restating what each record type asks, prescribing tools, and shipping the steps with the skill.

**Measures of success**: Trials complete the steps without asking what comes next, with no silent skips, and end with a passing check and a checked metric. Standing conditions: Every principle is carried out by at least one step; human steps are marked; metrics and their checks come before implementations; the process names how it is itself improved.

**Milestones**: 1. Steps followed: one recorded trial by a newcomer and one by an agent following the steps on real work.

**Knowledge**:
- The 2020 Project Documentation board checklist. *(best guess; the solution's knowledge field of the-steps, migrated 2026-11-08)* <!-- k-the-steps-1 -->
- the author's skill (definitions, intent template, principles). *(best guess; the solution's knowledge field of the-steps, migrated 2026-11-08)* <!-- k-the-steps-2 -->
- trials of people and agents applying the steps. *(best guess; the solution's knowledge field of the-steps, migrated 2026-11-08)* <!-- k-the-steps-3 -->

**Parameters**: The size of the work (a sentence per step for a small change, full records for a project) and the next milestone that sets how much structure pays for itself.

**Inputs**: An intent stated by a person.

**Outputs**: Linked records, a checked metric, measured implementations and a recorded selection; a short summary of how the steps were applied.

**Effects**: None beyond the records written.

**Usage notes**: Read skill/evolvable-structure/steps.md; the one-hour guide is a short first pass through it. Edit steps.md in the author's skill and run `esoi skill sync`, never the copy here. Record a trial whenever someone follows the steps, and change the steps when a trial shows a confusing, skipped or missing step.

**Problem ids**:
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Ideal ids**:
- [ideal-followable-process](#ideal-followable-process) (Followable process)

**Metric ids**:
- [metric-steps-followed](#metric-steps-followed) (Steps followed)

**Interface name**: TheSteps

**Implementations**:
- [esoi-steps](#the-stepsesoi-steps) (The ESOI steps)
- [board-checklist](#the-stepsboard-checklist) (Project Documentation board checklist)
- [one-hour-pass](#the-stepsone-hour-pass) (One-hour first pass)
- [no-stated-order](#the-stepsno-stated-order) (No stated order)

**Selected**: [esoi-steps](#the-stepsesoi-steps) (The ESOI steps)

**Delegates to**:
- [the-standard](../RECORDS.md#the-standard) (The Standard)
- [skill-distribution](../skill_distribution/RECORDS.md#skill-distribution) (Skill Distribution)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### the-steps:esoi-steps

<!-- esoi-base: solution_id=3def7e2c name=79bafc01 description=f3710b57 advantages=d4b34396 disadvantages=3a7e496e artifacts=66fd167e -->

**Solution id**: [the-steps](#the-steps) (The ESOI Steps)

**Name**: The ESOI steps

**Description**: Twenty-three ordered steps in five parts, from purpose to selection by metric, with human steps marked, a map of where to loop back, and a section applying the steps to themselves.

**Advantages**: Carries out every principle, decides best before building, checks the metric before trusting it, and ships with the skill to every agent and reader. Selected because: a declared decision pending measurement: the steps are the only implementation that carries out every principle, and the choice stands until a recorded trial shows another does better.

**Disadvantages**: Longer than a newcomer may want for a small task, so it relies on sizing each step to the work.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-steps:board-checklist

<!-- esoi-base: solution_id=3def7e2c name=8bd0b510 description=e0fefa85 advantages=26eba2b2 disadvantages=d70c398b -->

**Solution id**: [the-steps](#the-steps) (The ESOI Steps)

**Name**: Project Documentation board checklist

**Description**: The eighteen-item 2020 Trello checklist the steps grew from: purpose, brainstorm, audience, problems, knowledge, ideals, coverage, difficulties, definitions, implementations, carrying out, better alternatives, keep improving.

**Advantages**: Short, proven on several boards, and needs only Trello.

**Disadvantages**: Leaves out the split test, interfaces, metric checks and cost, perspectives, a baseline, recorded selection and retirement.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### the-steps:one-hour-pass

<!-- esoi-base: solution_id=3def7e2c name=2cdd50f7 description=71e90611 advantages=54c45169 disadvantages=e55999d1 -->

**Solution id**: [the-steps](#the-steps) (The ESOI Steps)

**Name**: One-hour first pass

**Description**: The guide for applying ESOI by hand in about an hour (docs/how-to/apply-by-hand.md): an overall network, one detailed solution, a small metric, a recorded choice, then habits.

**Advantages**: Fast start that already ends in a measured choice.

**Disadvantages**: Covers early steps only briefly and skips the review from other perspectives.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### the-steps:no-stated-order

<!-- esoi-base: solution_id=3def7e2c name=75e5404b description=d2c5d6c3 advantages=5a5618f3 disadvantages=b6bdbe53 -->

**Solution id**: [the-steps](#the-steps) (The ESOI Steps)

**Name**: No stated order

**Description**: The record types and principles alone, applied in whatever order the person chooses.

**Advantages**: Nothing to learn or maintain.

**Disadvantages**: It leaves the problem this solution exists to address as it is.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-steps-followed

<!-- esoi-base: name=05b06ef4 purpose=3fe2d47f record=8bcb4bd1 solution_ids=3def7e2c parent_metric_ids=954550da -->

**Name**: Steps followed

**Purpose**: Measures how well a stated order lets a person or an agent apply ESOI to real work without help.

**Record**: Per trial, noted by hand: the implementation of the order used, the work it was applied to, steps completed, skipped with a reason and skipped silently, questions about what to do next, and whether the result passes the structure check with a checked metric.

**Solution ids**:
- [the-steps](#the-steps) (The ESOI Steps)

**Parent metric ids**:
- [metric-adoption-effort](../../../RECORDS.md#metric-adoption-effort) (Application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals, Command, Run policy ids.
