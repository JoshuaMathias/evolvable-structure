# Specifications of roll_back_a_change

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-change-cannot-be-undone

<!-- esoi-base: name=bde01d73 description=3a3cd39e who_has_it=0f7321c2 significance=c7994851 impediment=2fb2587d constraints=e6400dd7 workarounds=ada14376 solution_ids=ee900e9a ideal_ids=357834a0 -->

**Name:** Change cannot be undone

**Description:** A change to a specification that turns out wrong cannot be put back by anyone except by reading the history of the files, so people avoid changing or lose what was right.

**Who has it:** Intent owners and the AIs that write specifications for them.

**Significance:** Fear of a change that cannot be undone slows the structure, and a change that cannot be undone without guessing is undone wrongly.

**Impediment:** The only complete history is the version control of the files, which is not read by every person and says nothing about whose words each text was.

**Constraints:** Put back only what a person changed over earlier text, and say so; never rewrite history through the tool; the rollback is itself recorded.

**Workarounds:** Reading git history by hand and retyping the earlier text.

**Solution ids:**
- [roll-back-a-change](#roll-back-a-change) (Roll back a change)

**Ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### roll-back-a-change

<!-- esoi-base: name=c8bbba3c approach=56b72dd5 purpose=897aa430 description=2f69e814 out_of_scope=6ae9361e measures_of_success=cab93bf5 milestones=cb7fecc9 parameters=903ea500 inputs=93ad6287 outputs=f58a5adf effects=5d80b1d7 problem_ids=9e320e59 ideal_ids=357834a0 metric_ids=2c3587a8 implementations=e0a38a68 authoritative_metric_id=2c3587a8 milestones_sentence=fc9aad68 -->

> Chosen now: [Recorded corrections history](#roll-back-a-changecorrections-history) (it is the one selected).

**Name:** Roll back a change

**Approach:** Step one change back through the recorded corrections of the field, refuse when the text changed since, and record who rolled back and why; where nothing is recorded give the git commands to read the earlier text.

**Purpose:** Put a specification back to what it said before a person's change, with why recorded.

**Description:** A change that turns out wrong should be undone without guessing what it said before. The repository keeps each person's change over earlier text as a before and after pair; the rollback steps one change back through those, refuses when the field has changed since the last recorded change, writes the earlier text as a correction of its own, and records why. An answer an AI applied has no recorded history here, so only git instructions are printed, and never run.

**Out of scope:** Undoing a selection or a link (they have no recorded history here), and any git write.

**Measures of success:** The share of rollbacks that restore exactly the earlier text, and the share refused because the text had changed.

**Milestones:**
- one-step-back
  - **Sentence:** One step back.
- history-stepped
  - **Sentence:** History stepped.

**Parameters:** None.

**Inputs:** id, field, why, by (who rolls it back)

**Outputs:**
- restored (the earlier text)
- record (who and why)

**Effects:** Writes the earlier text through the same row writer as `esoi specs set`, and records why as knowledge on the intent.

**Problem ids:**
- [prob-change-cannot-be-undone](#prob-change-cannot-be-undone) (Change cannot be undone)

**Ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-roll-back-a-change](#metric-for-roll-back-a-change)

**Implementations:**
- [corrections-history](#roll-back-a-changecorrections-history) (Recorded corrections history)

**Authoritative metric id:** [metric-roll-back-a-change](#metric-for-roll-back-a-change)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### roll-back-a-change:corrections-history

<!-- esoi-base: name=57460150 description=cb8a2dd7 advantages=f599820c disadvantages=97ab3b9e artifacts=3d761fd2 solution_id=ee900e9a uses_solution_ids=b4c2e16c -->

**Name:** Recorded corrections history

**Description:** `esoi rollback ID [--field F] [--by person] [--force] --why TEXT [--apply]` reads corrections.csv, steps further back on each use, and prints git commands (never run) where nothing is recorded.

**Advantages:** It needs no history store of its own and stays within what a person changed.

**Disadvantages:** Only a person's changes are recorded, so it cannot undo an AI's change or a link.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/roll_back_a_change/rollback.py](rollback.py)

**Solution id:** [roll-back-a-change](#roll-back-a-change) (Roll back a change)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Roll back a change

<!-- esoi-base: purpose=4dca2eaf cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=ee900e9a measuring_solution_ids=f9028ead parameters=3959a15d cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-roll-back-a-change · **Measures:** [roll-back-a-change](#roll-back-a-change)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of rollbacks whose restored text equals the text before the change they undo.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [roll-back-a-change](#roll-back-a-change) (Roll back a change)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the restored text equals the text before the change it undoes. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
