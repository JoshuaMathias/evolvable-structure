# Records of discriminating_cases

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../RECORDS.md#optimization)

## Solutions

### discriminating-cases

<!-- esoi-base: name=0f1a50ef description=1d2be398 purpose=506ff92f approach=6d4e47d3 out_of_scope=031912c5 measures_of_success=58cd199c milestones=fadaa00a knowledge=53745294 parameters=903ea500 inputs=2c0f991b outputs=50216101 effects=903ea500 usage_notes=3bc6b806 problem_ids=db4d8db9 ideal_ids=a7e324b5 metric_ids=5cfe2d79 interface_name=052a618e implementations=6cb03f96 selected=03b34d3d delegates_to=140bedbf change_driver=fdf9ba08 -->

> Chosen now: [Broken baselines](#discriminating-casesbroken-baselines) (it is the one selected).

**Name**: Discriminating Cases

**Description**: Shows that a solution's cases can actually fail, which is the only evidence a measure has when the solution has no rival to compare against.

**Purpose**: Prove that a solution's cases can tell a sound implementation from a naive one, even when only one implementation exists.

**Approach**: Write deliberately naive implementations and show that each one fails the cases.

**Out of scope**: Inventing rivals that exist only to lose a comparison.

**Measures of success**: No case set passes everything that is put in front of it. Standing conditions: Every invariant solution has at least one naive baseline that fails its cases.

**Milestones**: 1. Case discrimination: a recorded run of the share of solutions whose naive baselines all fail their cases.

**Knowledge**:
- Mutation testing. *(best guess; the solution's knowledge field of discriminating-cases, migrated 2026-11-08)* <!-- k-discriminating-cases-1 -->
- the gap between a passing test and a meaningful one. *(best guess; the solution's knowledge field of discriminating-cases, migrated 2026-11-08)* <!-- k-discriminating-cases-2 -->

**Parameters**: None.

**Inputs**: A solution's cases and its naive baselines.

**Outputs**: A pass or fail per baseline.

**Effects**: None.

**Usage notes**: Write the naive version a first draft would produce, not a deliberately silly one.

**Problem ids**:
- [prob-evaluation-detached-from-shipped-code](../RECORDS.md#prob-evaluation-detached-from-shipped-code) (Evaluation detached from shipped code)
- [prob-measurements-untrusted](../../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

**Ideal ids**:
- [ideal-faithful-measurement](../../../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-case-discrimination](#metric-case-discrimination) (Case discrimination)

**Interface name**: DiscriminatingCases

**Implementations**:
- [broken-baselines](#discriminating-casesbroken-baselines) (Broken baselines)
- [mutation-testing](#discriminating-casesmutation-testing) (Mutants of the selected implementation)

**Selected**: [broken-baselines](#discriminating-casesbroken-baselines) (Broken baselines)

**Delegates to**:
- none

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### discriminating-cases:broken-baselines

<!-- esoi-base: solution_id=3cfab6e1 name=9b63db0c description=58aa6eb0 advantages=45a61f29 disadvantages=cdb82bcb artifacts=a54c1740 -->

**Solution id**: [discriminating-cases](#discriminating-cases) (Discriminating Cases)

**Name**: Broken baselines

**Description**: Each solution with a single implementation keeps naive implementations in its `broken/` folder, and one test proves each fails the cases.

**Advantages**: Cheap proof that the cases mean something. Selected because: it is the only arm built, and one test proves each naive implementation fails its cases.

**Disadvantages**: Proves only against the naive versions someone thought to write.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py::BrokenBaselines](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### discriminating-cases:mutation-testing

<!-- esoi-base: solution_id=3cfab6e1 name=6813846c description=1a1c24c7 advantages=4c1bbfe2 disadvantages=ad78af2d -->

**Solution id**: [discriminating-cases](#discriminating-cases) (Discriminating Cases)

**Name**: Mutants of the selected implementation

**Description**: Changes the selected implementation automatically, one small mutation at a time, and counts the mutants the cases fail to catch.

**Advantages**: Needs no hand-written naive implementations and finds gaps nobody thought to write.

**Disadvantages**: Slow on a large module, and many mutants behave the same as the original, which inflates the count of survivors.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-case-discrimination

<!-- esoi-base: name=8b69b0e4 purpose=dc6fd994 record=4f871f87 solution_ids=3cfab6e1 parent_metric_ids=c6bc4732 -->

**Name**: Case discrimination

**Purpose**: Share of solutions with a single implementation whose naive baselines all fail the cases. One test proves each baseline fails its cases; the share itself is not reported by a run.

**Record**: The share of invariant solutions whose naive baselines all fail the cases, counted by the proof that each baseline fails.

**Solution ids**:
- [discriminating-cases](#discriminating-cases) (Discriminating Cases)

**Parent metric ids**:
- [metric-provenance-completeness](../RECORDS.md#metric-provenance-completeness) (Provenance completeness)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals, Command, Run policy ids.
