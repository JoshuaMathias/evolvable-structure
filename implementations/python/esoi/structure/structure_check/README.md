# Check the structure rules

**Purpose:** Keep a structure true to its own rules as it changes.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Check the structure rules

Part of [Structure Tools](../README.md)

## [Check the structure rules](README.md) ([`structure-check`](SPECS.md#structure-check))

**Approach:** Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies.

**Application question:** What intent should be checked, and what rules should its structure keep?

**Out of scope:** Whether a rule deserves to exist. It's also not the mending of what it reports; it gives whoever mends direction.

- **Problems:**
  - **[Structure rules decay](SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
  - **[Purpose untraceable](../SPECS.md#prob-purposeless-oversized-code):** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
  - **[Progress waits on people](../../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
  - **[Results untrusted](../../optimization/SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](../../optimization/SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Structural integrity](SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
  - **[Self-sustaining progress](../../SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
  - **[Trustworthy evidence](../../optimization/SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Hold intent specifications](../intent_registry/README.md), [Map parts to purposes](../ownership_map/README.md), [Follow the specification template](../intent_registry/template_sync/README.md), [Assess how a structure divides work](../structure_quality/README.md), [Display specifications readably](../../understanding/readable_specs/README.md), [Correct specifications in place](../../understanding/specification_correction/README.md), [Review intents with their results](../../understanding/review_tracker/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Select implementations by context](../../runtime/implementation_selection/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Weigh structure against its cost](../structure_budget/README.md), [Measure structure fit](../../optimization/provide_measuring_solutions/measuring/structure_fit/README.md), [Ensure structure](../../README.md)
- **Entry call:** `esoi.run("structure-check", '.')`
- **Selected implementation:** **[Whole-Intent Rule Runner](SPECS.md#structure-checkrule-script):** One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-the-structure-rules-violation-detection):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: structures each holding one injected departure from a rule, sound structures, outdated exceptions, and a structure of hundreds of parts timed. Pass rule: a case passes when a departure is reported under the right rule and place, a sound structure is passed unreported, an outdated exception is reported, and verification finishes within the time a change allows. Ensures: Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change. Limits: At its first tiers it sees only the kinds of departure someone foresaw and injected, so how often real work departs in ways no rule names is not seen. It does not see whether a rule deserves to exist. Whether a report tells its reader what to do next is seen only when people are asked.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-the-structure-rules-check-dependability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: a structure of hundreds of parts, verified on a first run and on a repeated one. Pass rule: the result is the longer of the two times, and the case fails when it exceeds the bound. Ensures: Ensures verifying a structure stays quick enough that it is run on every change. Limits: A sample structure is smaller and simpler than a real one, so verification can take longer in real work. It does not see how often verification is skipped.
    - **[Meter case resources](../../optimization/measurement_harness/resource_metering/README.md):** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.
      - **Parameters:** The seconds verification takes on a structure of hundreds of parts, first run and repeat, with the bound set at the time beyond which people begin to skip verification on a change; model calls and money are not spent.
- Implemented by: [`implementations/python/esoi/structure/structure_check/check.py`](check.py), [`implementations/python/esoi/structure/structure_check/coherence.py`](coherence.py), [`implementations/python/esoi/structure/structure_check/coherence_code_evidence.py`](coherence_code_evidence.py), [`implementations/python/esoi/structure/structure_check/coherence_diagram.py`](coherence_diagram.py), [`implementations/python/esoi/structure/structure_check/coherence_paragraph.py`](coherence_paragraph.py), [`implementations/python/esoi/structure/structure_check/coherence_specs.py`](coherence_specs.py), [`implementations/python/esoi/structure/structure_check/correcting_steps.py`](correcting_steps.py), [`implementations/python/esoi/structure/structure_check/hygiene.py`](hygiene.py) and 272 more

### Top implementations of Check the structure rules

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (76 of 76 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-check-the-structure-rules-violation-detection)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Whole-Intent Rule Runner](SPECS.md#structure-checkrule-script)** | `structure-check:rule-script` | One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../intent_registry/README.md), [Map parts to purposes](../ownership_map/README.md), [Follow the specification template](../intent_registry/template_sync/README.md), [Assess how a structure divides work](../structure_quality/README.md), [Display specifications readably](../../understanding/readable_specs/README.md), [Correct specifications in place](../../understanding/specification_correction/README.md), [Review intents with their results](../../understanding/review_tracker/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Select implementations by context](../../runtime/implementation_selection/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Rules inside Tools Already in Use](SPECS.md#structure-checklinter-plugins)** | `structure-check:linter-plugins` | Each rule is written as a plugin of a checking tool that those who contribute already run, so departures appear where they already look: beside the line as it is written, and in the verification they already have. | no code yet |  | none |
| **[Rules in Prose](SPECS.md#structure-checkprose-rules)** | `structure-check:prose-rules` | The rules are written in a document, and those who contribute are expected to read and follow them, and a reviewer who knows the rules verifies every one of them on each change, by reading. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-check-the-structure-rules-violation-detection):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 76 of 76 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-check-the-structure-rules-check-dependability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 76 of 76 cases)

## Problems

- **[Structure rules decay](SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.

## Ideals

- **[Structural integrity](SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
