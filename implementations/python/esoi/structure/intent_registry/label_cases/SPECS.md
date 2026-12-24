# Specifications of label_cases

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-labels-unverified

<!-- esoi-base: name=49577691 description=5a66993b who_has_it=e515221f significance=e049af2f impediment=1f1181f5 constraints=2dc0f20e workarounds=b246c91f solution_ids=356b4bbe ideal_ids=a7913531 -->

**Name:** Labels unverified

**Description:** The cases a metric scores are labelled once, often by the same AI that is measured, and nobody has looked at whether the labels are right, so the number it gives may measure the labels' mistakes.

**Who has it:** Owners of a metric, and everyone who trusts its number to choose an implementation.

**Significance:** A metric with wrong labels selects the wrong implementation with confidence, and the error is invisible because the number looks precise.

**Impediment:** Looking at every label costs a person's time, and a label is a judgment, so the person who looks may disagree with another.

**Constraints:** Show each label with the case, record each correction with who made it, and rerun only what the correction changes.

**Workarounds:** Trusting the first labels, or relabelling in the cases file with no record.

**Solution ids:**
- [label-cases](#label-cases) (Label cases)

**Ideal ids:**
- [ideal-review-by-metric](../../../SPECS.md#ideal-review-by-metric) (Optimized human value)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### label-cases

<!-- esoi-base: name=7ae87c69 approach=18a96b6c purpose=719259f9 description=15f9b0ea out_of_scope=92189d65 measures_of_success=d6089f49 milestones=18b71ead parameters=903ea500 inputs=6822474f outputs=c403c413 effects=00c6d413 usage_notes=f799d6e7 problem_ids=8735c2d4 ideal_ids=a7913531 metric_ids=c82cb4bb implementations=af6aa6bb authoritative_metric_id=c82cb4bb milestones_sentence=a51d6b33 -->

> Chosen now: [Review sheet and corrections](#label-casesreview-sheet-and-corrections) (it is the one selected).

**Name:** Label cases

**Approach:** Show each case's label and whether a person has looked at it, and record a person's correction or confirmation with where their words are.

**Purpose:** Let the people who know say what is right in a metric's cases, apart from the labels written first.

**Description:** A metric is only as good as its labelled cases, and the first labels may be an AI's. The review sheet shows each case with its label and whether a person has looked; a person's correction or confirmation is kept in the component's `case_corrections.csv` with who, where their words are and when, apart from the first labels, and counts when the cases load, so earlier results are stale and rerun.

**Out of scope:** Deciding what is right (the person's), and measuring an implementation against labels (Check answers against labels).

**Measures of success:** The share of cases a person has looked at, and how often a person's label differs from the first.

**Milestones:**
- review-sheet
  - **Sentence:** Review sheet.
- corrections-counted
  - **Sentence:** Corrections counted.

**Parameters:** None.

**Inputs:** component, case, field, value, why (where the person's words are), by (who says it)

**Outputs:**
- sheet (each case, its label, whether a person looked)
- correction (a recorded person's label)

**Effects:** Writes a row to `case_corrections.csv` of the component; nothing else.

**Usage notes:** What the person is asked for each case: is its label right?

**Problem ids:**
- [prob-labels-unverified](#prob-labels-unverified) (Labels unverified)

**Ideal ids:**
- [ideal-review-by-metric](../../../SPECS.md#ideal-review-by-metric) (Optimized human value)

**Metric ids:**
- [metric-label-cases](#metric-for-label-cases)

**Implementations:**
- [review-sheet-and-corrections](#label-casesreview-sheet-and-corrections) (Review sheet and corrections)

**Authoritative metric id:** [metric-label-cases](#metric-for-label-cases)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### label-cases:review-sheet-and-corrections

<!-- esoi-base: name=7b7863d3 description=433a6871 advantages=f42bb546 disadvantages=56bab9e3 artifacts=93518b2c solution_id=356b4bbe uses_solution_ids=623144ea -->

**Name:** Review sheet and corrections

**Description:** `esoi labels COMPONENT` prints the sheet, and `--correct CASE --field F --value V --why WHERE --by NAME [--apply]` or `--confirm CASE` records a person's judgement; a rerun uses it.

**Advantages:** It uses the existing corrections record, so the metric loads people's labels with no new format.

**Disadvantages:** It does not ask anyone to label: choosing which cases need a person is the owner's or a model's.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/label_cases/labels.py](labels.py)

**Solution id:** [label-cases](#label-cases) (Label cases)

**Uses solution ids:**
- [evolve-data-model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Label cases

<!-- esoi-base: purpose=0c3fe62b cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=356b4bbe measuring_solution_ids=f9028ead parameters=04352b43 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-label-cases · **Measures:** [label-cases](#label-cases)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of a metric's cases that a person has looked at, and how many of those they changed.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [label-cases](#label-cases) (Label cases)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a person has looked at the case; how many of those they changed is shown beside it. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
