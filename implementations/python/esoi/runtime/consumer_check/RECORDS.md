# Records of consumer_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Inside Other People's Running Code](../RECORDS.md#runtime)

## Problems

### prob-embedding-soundness-unknown

<!-- esoi-base: name=8f18deb7 description=ebd99a32 who_has_it=977223a2 significance=6aebf157 impediment=6d1685c4 workarounds=84c1a976 solution_ids=fa09114c ideal_ids=9baa4450 parent_problem_ids=1749fd6d -->

**Name**: Embedding soundness unknown

**Description**: A system builds on a library's solutions with its own stores and prompts, but cannot see which library solution each of its parts serves, whether its parts meet the library's own cases, or how far its pinned version lags.

**Who has it**: Developers of any system built on a library that uses this structure.

**Significance**: The embedding is where users meet the library, so an unsound integration undoes the library's quality.

**Impediment**: Two repositories, one public and one private, change at different rates under different rules.

**Workarounds**: Version pins, changelogs, contract tests, integration test suites.

**Solution ids**:
- [consumer-check](#consumer-check) (Consumer Check)

**Ideal ids**:
- [ideal-sound-integration](#ideal-sound-integration) (Sound integration)

**Parent problem ids**:
- [prob-others-cannot-adopt](../../understanding/the_standard/RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-sound-integration

<!-- esoi-base: name=88327749 principle=c0da825d state_description=3ade7aa5 hints_of_measurement=228442c5 problem_ids=727d2e2b solution_ids=fa09114c parent_ideal_ids=82e33341 -->

**Name**: Sound integration

**Principle**: A system built on a library meets the same standard as the library, through the library's own checks and cases.

**State description**: The embedding system knows which library solution each of its parts serves, its own stores pass the library's cases, and it sees at once when its pin falls behind.

**Hints of measurement**: The embedding's check passes with no unmapped part, no unscored store and no unexplained lag.

**Problem ids**:
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Embedding soundness unknown)

**Solution ids**:
- [consumer-check](#consumer-check) (Consumer Check)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../understanding/the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

## Solutions

### consumer-check

<!-- esoi-base: name=bf85fbbe description=a75b08e4 purpose=0333dc82 approach=10e16333 out_of_scope=66aecef9 measures_of_success=d4d75fc5 milestones=830d94e3 knowledge=bdbf2131 parameters=6182d5d2 inputs=b64e1bbc outputs=1bbbc46e effects=903ea500 usage_notes=8a7c2fa5 problem_ids=727d2e2b ideal_ids=9baa4450 metric_ids=9c675ef7 interface_name=448921cc implementations=0e9b2eac selected=ea7013f2 delegates_to=51cfee52 change_driver=82edf9a2 -->

> Chosen now: [Consumer command](#consumer-checkconsumer-command) (it is the one selected). The metric's leader is `live_consumer_check`.

**Name**: Consumer Check

**Description**: Lets a system built on the library prove it uses the library's solutions correctly, without copying the library's checks or exposing its own data.

**Purpose**: Let a system built on the library show which library solution each part serves, score its parts on the library's cases by building on the library's metric, and see how far its pins trail.

**Approach**: Map each integration point to a library solution, score the consumer's stores with the library's cases, and report how far its pinned version trails.

**Out of scope**: Copying the library's checks; putting the consumer's private data in the library; switching the consumer's selection for it.

**Measures of success**: The consumer passes with nothing unmapped, unscored or unexplained. Standing conditions: Every integration point maps to a library solution; every consumer store is scored by the library's cases; the pin's lag is visible.

**Milestones**: 1. Consumer soundness: no unmapped integration point, no consumer store unscored by the library's cases, and the pin lag visible, and all consumer cases pass. [met: 2026-10-26]

**Knowledge**:
- Consumer-driven contract testing. *(best guess; the solution's knowledge field of consumer-check, migrated 2026-11-08)* <!-- k-consumer-check-1 -->
- the library's own structure check and cases. *(best guess; the solution's knowledge field of consumer-check, migrated 2026-11-08)* <!-- k-consumer-check-2 -->

**Parameters**: The consumer's registry, root, requirements, solutions and results files; whether lag fails.

**Inputs**: The consumer repository.

**Outputs**: Violations and notes.

**Effects**: None.

**Usage notes**: Run in the consumer's tests; bump the pin after the library's changes land.

**Problem ids**:
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Embedding soundness unknown)

**Ideal ids**:
- [ideal-sound-integration](#ideal-sound-integration) (Sound integration)

**Metric ids**:
- [metric-consumer-soundness](#metric-consumer-soundness) (Consumer soundness)

**Interface name**: ConsumerChecking

**Implementations**:
- [consumer-command](#consumer-checkconsumer-command) (Consumer command)
- [contract-test-plugin](#consumer-checkcontract-test-plugin) (Contract tests the consumer installs)

**Selected**: [consumer-command](#consumer-checkconsumer-command) (Consumer command)

**Delegates to**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)
- [measurement-harness](../../optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### consumer-check:consumer-command

<!-- esoi-base: solution_id=fa09114c name=374347b9 description=864ba8f8 advantages=704c3041 disadvantages=609570a7 artifacts=7e5663ef uses_solution_ids=88d8e555 -->

**Solution id**: [consumer-check](#consumer-check) (Consumer Check)

**Name**: Consumer command

**Description**: `esoi consumer check` reads the consumer's own registry, requirements and results, and the library's cases score the consumer's stores through `--impl module:build`.

**Advantages**: One implementation of the checks for every consumer; private cases stay private. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: The consumer must keep its registry in the library's shape.

**Artifacts**:
- [implementations/python/esoi/runtime/consumer_check/interface.py::ConsumerCommand](interface.py)

**Uses solution ids**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### consumer-check:contract-test-plugin

<!-- esoi-base: solution_id=fa09114c name=b536bffa description=1c269a88 advantages=2b39d597 disadvantages=18341d0b -->

**Solution id**: [consumer-check](#consumer-check) (Consumer Check)

**Name**: Contract tests the consumer installs

**Description**: Ships the library's cases as a test plugin that the consumer's own test suite runs against its stores.

**Advantages**: Runs inside the consumer's usual tests, with no separate command.

**Disadvantages**: Only works for consumers in the same language, and the version lag still needs a report of its own.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-consumer-soundness

<!-- esoi-base: name=3124a4de purpose=5db7d4a1 record=282be34f solution_ids=fa09114c command=70fa7d9d parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Consumer soundness

**Purpose**: Unmapped integration points, consumer stores not scored by the library's cases, and commits of pin lag.

**Record**: The unmapped integration points, the consumer stores not scored by the library's cases, and the commits of pin lag, per consumer check.

**Solution ids**:
- [consumer-check](#consumer-check) (Consumer Check)

**Command**: esoi run check_a_consumer --impl live_consumer_check

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
