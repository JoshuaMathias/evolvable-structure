# Specifications of lifecycle

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-decision-not-owners

<!-- esoi-base: name=fd4aad2a description=5e00b3dc who_has_it=8c648299 significance=a7488952 impediment=dceee5d1 constraints=04a49388 workarounds=0fae1089 solution_ids=aed2698d ideal_ids=a7913531 -->

**Name:** Decision not the owner's

**Description:** The metric picks the implementation that runs, and the owner who knows something it does not has no way to choose another that is kept and explained, so the decision is not theirs.

**Who has it:** Owners of a solution whose metric selects an implementation, and those who rely on what runs.

**Significance:** If the owner cannot overrule the metric, either the owner stops trusting the metric or the metric is bypassed in code and nobody can see why; each costs the structure its use as the one place where choices are made.

**Impediment:** A metric measures only what its cases hold, so the owner's reasons (a risk, a cost, a context the cases miss) cannot always be expressed as a better score.

**Constraints:** Apply to any solution with a selected implementation. Cost nothing when the owner agrees with the metric. Never hide that the metric disagrees.

**Workarounds:** Editing the selected value by hand in the specifications with no reason kept, or changing the code to default to another implementation.

**Solution ids:**
- [override-a-selection](#override-a-selection) (Override a selection)

**Ideal ids:**
- [ideal-review-by-metric](../../../SPECS.md#ideal-review-by-metric) (Optimized human value)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

### prob-obsolete-specification-steers

<!-- esoi-base: name=fe26c6e0 description=f15792eb who_has_it=dfb72841 significance=cf7b8120 impediment=348f7edf constraints=b0ded7db workarounds=91ad310e solution_ids=d439854e ideal_ids=6170bc12 -->

**Name:** Obsolete specification keeps steering

**Description:** A specification no one wants any more stays in the structure, so it keeps being found, offered as a focus and chosen as an answer, and steers work toward what was dropped.

**Who has it:** Intent owners, and anyone or any AI that reads the specifications to decide what to do.

**Significance:** Work follows what is found: an obsolete specification costs attention at each use, and a duplicate splits effort and results between two names for one thing.

**Impediment:** Deleting loses the reason and the links that pointed at it; leaving it hides nothing, so a way is needed that removes it from use and keeps the record.

**Constraints:** Keep the history and the reason. Point every link to what replaces it. Add no field to the specification template for it.

**Workarounds:** Deleting rows by hand, or leaving a note in the text that it is obsolete.

**Solution ids:**
- [retire-a-specification](#retire-a-specification) (Retire a specification)

**Ideal ids:**
- [ideal-declared-once](../../../SPECS.md#ideal-declared-once) (Leveraged structure)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### retire-a-specification

<!-- esoi-base: name=45f12618 approach=c4080b30 purpose=3184a994 description=fd626c1b out_of_scope=cae449a4 measures_of_success=b98ce69f milestones=ff7c0f02 parameters=903ea500 inputs=55e08ea7 outputs=478930ca effects=a65bcbca problem_ids=93bfc067 ideal_ids=6170bc12 metric_ids=c77fce21 implementations=348adbb7 authoritative_metric_id=c77fce21 milestones_sentence=7f2559c7 -->

> Chosen now: [Archive with Repointed Links](#retire-a-specificationarchive-and-repoint) (it is the one selected).

**Name:** Retire a specification

**Approach:** Mark it archived with the date and the reason, and for a merge point every link to it at the specification that takes its place.

**Purpose:** Let a specification that is no longer wanted, or is a duplicate, leave use without losing why.

**Description:** Specifications that are no longer wanted or duplicate another stay in the way: they are offered as candidates and counted. Retiring marks one archived with the date and the reason and deletes nothing; merging does that and repoints every link to it at the target, so nothing is left linked to what is gone. A parent intent that still holds intents is not retired until they are moved.

**Out of scope:** Deciding that two specifications are duplicates (the owner's, or the finder's).

**Measures of success:** The share of retired specifications with a recorded reason and no link left to them (for a merge), and the share of merges the owner confirms as right.

**Milestones:**
- retire-with-reason
  - **Sentence:** Retire with reason.
- merge-without-dangling-links
  - **Sentence:** Merge without dangling links.

**Parameters:** None.

**Inputs:**
- id
- into
- why

**Outputs:**
- archived (a date and the reason)
- links (repointed to the target for a merge)

**Effects:** Writes `archived` on the specification and repoints the links of the others; records why as knowledge on the specification's intent or the target.

**Problem ids:**
- [prob-obsolete-specification-steers](#prob-obsolete-specification-steers) (Obsolete specification keeps steering)
- [prob-duplicate-solution](../../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids:**
- [ideal-declared-once](../../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-retire-a-specification](#metric-for-retire-a-specification)

**Implementations:**
- [archive-and-repoint](#retire-a-specificationarchive-and-repoint) (Archive with Repointed Links)

**Authoritative metric id:** [metric-retire-a-specification](#metric-for-retire-a-specification)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### override-a-selection

<!-- esoi-base: name=c014a8c1 approach=67a648aa purpose=1d6cb505 description=9474ec35 out_of_scope=301a0202 measures_of_success=39780fbe milestones=29f9d0c8 parameters=903ea500 inputs=a091a274 outputs=19ffb222 effects=a9bfa0db usage_notes=d365b1cd problem_ids=90919047 ideal_ids=a7913531 metric_ids=4f2e3148 implementations=fee7b371 authoritative_metric_id=4f2e3148 milestones_sentence=707a9597 -->

> Chosen now: [Owner choice](#override-a-selectionowner-choice) (it is the one selected).

**Name:** Override a selection

**Approach:** Write the owner's choice as the selected implementation, record who chose and why, and say how to stop the metric switching it back.

**Purpose:** Let the owner choose an implementation the metric did not select, and keep the choice and why.

**Description:** The metric chooses the implementation, and the owner sometimes knows something it cannot see. The override is a person's alone: it writes the selected implementation, records who and why as knowledge on the intent, and says that the metric still shows another ahead and that `promotion = proposal` keeps the choice. An AI never overrides.

**Out of scope:** Deciding whether the owner is right (the metric and the owner's reasons are the judges).

**Measures of success:** The share of overrides with a recorded reason, and how often the owner's choice is later confirmed or reversed by the metric.

**Milestones:**
- owner-choice-recorded
  - **Sentence:** Owner choice recorded.
- override-confirmed-by-results
  - **Sentence:** Override confirmed by results.

**Parameters:** None.

**Inputs:**
- solution
- implementation
- why

**Outputs:**
- selected (the chosen implementation)
- record (who chose, and why)

**Effects:** Writes `selected` on the solution and a perspective item as knowledge on its intent.

**Usage notes:** Deciding the next action from a metric result is this solution's decide step: when a solution has two or more implementations and no recorded choice, `esoi next SOLUTION` ends with a decide line naming the selection (the metric's leader when there are results), the recommended default (keep the leader, or measure first when nothing is recorded) and the exact commands: `esoi override SOLUTION --implementation NAME --why TEXT --apply` to choose another, `esoi run COMPONENT --impl NAME --record` to measure one more. If the selected implementation just failed, the decide line gives way to the recover act. An override may name an implementation the specifications or the leaderboard list but no code runs yet: that selection is a pending build, not a contradiction. `esoi next` returns the act to write the code, and `esoi new implementation SOLUTION NAME --apply` scaffolds it; `esoi run COMPONENT` refuses to run another implementation silently (--fallback runs the declared one).

**Problem ids:**
- [prob-decision-not-owners](#prob-decision-not-owners) (Decision not the owner's)

**Ideal ids:**
- [ideal-review-by-metric](../../../SPECS.md#ideal-review-by-metric) (Optimized human value)

**Metric ids:**
- [metric-override-a-selection](#metric-for-override-a-selection)

**Implementations:**
- [owner-choice](#override-a-selectionowner-choice) (Owner choice)

**Authoritative metric id:** [metric-override-a-selection](#metric-for-override-a-selection)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### retire-a-specification:archive-and-repoint

<!-- esoi-base: name=13760ce4 description=aca1aa64 advantages=ad357e01 disadvantages=15d72402 artifacts=5ab4a2de solution_id=d439854e uses_solution_ids=b4c2e16c -->

**Name:** Archive with Repointed Links

**Description:** `esoi retire ID --why TEXT [--into TARGET] [--apply]` is a dry run first and prints each link it would repoint; a retired intent is no longer offered by `esoi focus` or counted as having no parent.

**Advantages:** Nothing is deleted, so a retirement can be read back, and a merge leaves no dangling link.

**Disadvantages:** Duplicates are found by the owner or `esoi find`, not here, and a merge repoints links only, not the text of the target.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/lifecycle/lifecycle.py](lifecycle.py)

**Solution id:** [retire-a-specification](#retire-a-specification) (Retire a specification)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### override-a-selection:owner-choice

<!-- esoi-base: name=f8eede54 description=492f8316 advantages=4c606878 disadvantages=30b9bf60 artifacts=5ab4a2de solution_id=aed2698d uses_solution_ids=b4c2e16c -->

**Name:** Owner choice

**Description:** `esoi override SOLUTION --implementation NAME --why TEXT [--apply]` is a dry run first, a person only, and prints the command that keeps the choice from being promoted over.

**Advantages:** It makes an override visible and costs the owner one sentence of why.

**Disadvantages:** It cannot stop a later automatic promotion unless the owner sets `promotion = proposal`, which it tells them to do.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/lifecycle/lifecycle.py](lifecycle.py)

**Solution id:** [override-a-selection](#override-a-selection) (Override a selection)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Retire a specification

<!-- esoi-base: purpose=ef4b15e7 cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=d439854e measuring_solution_ids=f9028ead parameters=01c973e6 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-retire-a-specification · **Measures:** [retire-a-specification](#retire-a-specification)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of retired or merged specifications that have a reason and nothing left linked to them.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [retire-a-specification](#retire-a-specification) (Retire a specification)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the retired or merged specification has a reason and nothing is left linked to it. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.

### Metric for Override a selection

<!-- esoi-base: purpose=1cd9387d cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=aed2698d measuring_solution_ids=f9028ead parameters=45c4fdee cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-override-a-selection · **Measures:** [override-a-selection](#override-a-selection)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of overrides that name who chose, what, and why, so the choice can be reproduced and reviewed.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [override-a-selection](#override-a-selection) (Override a selection)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the override names who chose, what and why. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
