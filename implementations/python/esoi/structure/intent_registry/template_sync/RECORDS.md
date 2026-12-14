# Records of template_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../../RECORDS.md#structure)

## Problems

### prob-template-copies-drift

<!-- esoi-base: name=882b9874 description=f56f044d who_has_it=58071496 significance=cd5e8966 impediment=0b6d089f constraints=61d37a00 workarounds=ed796619 solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=0b42a250 -->

**Name**: Template copies drift

**Description**: The form of a specification is refined by its author, while every copy of that form held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.

**Who has it**: The author of the specification templates, and all who write or read specifications through a copy of them.

**Significance**: On one extreme, specifications are written and verified to an old idea of intent, and the author's refinements reach the work late or not at all; on the other extreme, each copy is refined on its own until one framework has become several.

**Impediment**: A template is written for people to read, and each tool that needs it restates it in the tool's own terms.

**Constraints**: Keep the author's wording as the only definition of each field. Bring a refinement to everything that follows the templates without restating it. Tolerate the templates changing shape, and report what could not be followed.

**Workarounds**: Copying the template by hand, a separate definition kept in step with it, and announcing each change.

**Solution ids**:
- [template-sync](#template-sync) (Template sync)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids**:
- [prob-work-does-not-last](../../../RECORDS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-records-lag-template-renames

<!-- esoi-base: name=d424e36a description=bf79a03d who_has_it=24c28dfd significance=ed19e624 impediment=e277baa8 constraints=a4ae9990 workarounds=f4f47de7 solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=0b42a250 -->

**Name**: Specifications stranded by a change of form

**Description**: When the form of a specification changes, the specifications already written to the old form no longer fit it, and each must be brought across.

**Who has it**: Intent owners whose specifications were written before the change, and those who maintain them.

**Significance**: On one extreme, existing specifications are left in the old form and read as incomplete or wrong; on the other extreme, they are moved by hand, and a meaning is lost or misplaced on the way. The cost is paid again in every intent that follows the form.

**Impediment**: The change is made by the templates' author, far from the specifications it affects, and how the old form maps to the new is known only if someone states it.

**Constraints**: Preserve every word already written. State each change of form once, so that every intent applies the same one. Leave what is new empty for its owner to fill. Make no further change when applied again.

**Workarounds**: Finding and replacing in each intent, a conversion written once for each change, and leaving old specifications as they are.

**Solution ids**:
- [template-sync](#template-sync) (Template sync)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids**:
- [prob-work-does-not-last](../../../RECORDS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-living-template

<!-- esoi-base: name=03094228 principle=29fb7cbf state_description=8b7895a7 hints_of_measurement=0174a861 problem_ids=f96a4606 solution_ids=289155a5 parent_ideal_ids=357834a0 -->

**Name**: Living template

**Principle**: The form of specification evolves with its author's understanding, and a refinement to the form is realized when everything written in the form follows it. What was already written keeps its meaning through every change of form.

**State description**: One evening I redraw a single letter of an alphabet I designed, because its old shape was often misread. I change it in one place, on the master sheet on my desk. In the morning I walk through town, and the new stroke is on the bakery sign, on the street names and in the newspaper under my arm. I open a book printed years ago and find the letter redrawn there too, with every word still saying what it said. On one old poster a symbol has been left untouched, with a small note asking me what it should become. I answer in the margin and walk on.

**Hints of measurement**: The time between a refinement to the form and everything written in the form following it declines toward none, and so does the effort each intent spends to follow a change, while the meaning lost from existing specifications through a change of form stays at none.

**Problem ids**:
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-records-lag-template-renames](#prob-records-lag-template-renames) (Specifications stranded by a change of form)

**Solution ids**:
- [template-sync](#template-sync) (Template sync)

**Parent ideal ids**:
- [ideal-lasting-progress](../../../RECORDS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### template-sync

<!-- esoi-base: name=a89c7e80 description=27fd91f5 purpose=83043923 approach=80125bd2 application_question=47d81ddd out_of_scope=b49702eb measures_of_success=e8989319 milestones=1fcdc658 knowledge=35cc7c71 tags=7f0bd032 parameters=41aad042 inputs=11a73950 outputs=378d5f3a effects=b3ca6b7b usage_notes=7737be6f problem_ids=f96a4606 ideal_ids=04ee9e23 metric_ids=287cc078 interface_name=2780d2ff implementations=b23311d4 selected=6d1f6316 authoritative_metric_id=287cc078 delegates_to=140bedbf change_driver=f0371d4d -->

> Chosen now: [Template parser](#template-synctemplate-parser) (it is the one selected). The metric's leader is `live_parser`.

**Name**: Template sync

**Description**: A framework's form of specification has one author and one definition. Each field of each specification template is defined once, in its author's own words, and everything that reads, writes or verifies specifications takes its fields from that definition without restating them. When the author refines the templates, the refinement is seen at once, what existing specifications now lack is named, and specifications already written are brought to the new form with every word kept. The form can therefore keep evolving with its author's understanding without any intent that follows it being left behind.

**Purpose**: Keep every specification true to its author's templates as they evolve.

**Approach**: Derive the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the new form with their words intact.

**Application question**: How will your specifications follow the templates when their author refines them?

**Out of scope**: Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.

**Measures of success**: The share of an author's refinements to the templates that reach every specification that follows them, with no meaning lost and no effort from the intents that follow.

**Milestones**:
1. Every kind of refinement foreseen (a reworded prompt, an added field, a renamed field, a missing section, a changed layout) reaches the specifications of a sample intent with every existing word kept and what is newly unanswered named. [met: 2026-12-07]
2. The next 5 real refinements by the templates' author reach every specification of 3 intents that follow them, with less effort from those intents than following the same refinements by hand.
3. All of 5 humans who maintain an intent find that a year of the author's refinements reached their specifications without loss, and any loss found has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- A definition kept in one place and derived everywhere else cannot drift from itself, where a copy kept by hand does. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-template-sync-1 -->
- A change of form is carried to what already exists safely when each change is stated once as a repeatable step. *(perspective; Evolutionary database design: Ambler and Sadalage, Refactoring Databases, 2006)* <!-- k-template-sync-2 -->
- A change of form stated once as data (which field became which, and which is new) makes every later change one more statement and not new work. *(evidence; the 2026-12-07 rename of the Problem template's fields, applied by one command)* <!-- k-template-sync-3 -->
- The author's templates are the authority: they are quoted and followed, never restated in other words. *(assumption; Chosen by the author; the skill's statement that its main file supersedes instructions written by AI)* <!-- k-template-sync-4 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters**: Where the author's templates are found.

**Inputs**: The author's specification templates.

**Outputs**: The list of fields for each type of specification, as every tool reads it.

**Effects**: Fails the check when the list of fields no longer matches the author's templates.

**Usage notes**: Run `esoi template sync` after the author refines the templates and `esoi fields rename --apply` when a field was renamed or added. Where the author's text cannot be read, specifications are verified against the list last read from it.

**Problem ids**:
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-records-lag-template-renames](#prob-records-lag-template-renames) (Specifications stranded by a change of form)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Metric ids**:
- [metric-template-agreement](#metric-template-agreement) (Template agreement)

**Interface name**: TemplateSyncing

**Implementations**:
- [template-parser](#template-synctemplate-parser) (Template parser)
- [hand-kept-field-list](#template-synchand-kept-field-list) (Hand-kept field list)

**Selected**: [template-parser](#template-synctemplate-parser) (Template parser)

**Authoritative metric id**: [metric-template-agreement](#metric-template-agreement) (Template agreement)

**Delegates to**:
- none

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### template-sync:template-parser

<!-- esoi-base: solution_id=289155a5 name=ae2b902f description=4a521dba advantages=19e5e85d disadvantages=c176ee77 artifacts=2029dbdd -->

**Solution id**: [template-sync](#template-sync) (Template sync)

**Name**: Template parser

**Description**: The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification to the new form with each word kept, new fields empty, and nothing changed when it runs again.

**Advantages**: Because the fields are read from the author's own text, the author refines the templates in the place they already write, and no second definition exists to drift. Because a change of form is stated once as data, every intent applies the same change and none converts by hand.

**Disadvantages**: It depends on the author's text keeping a shape a parser can read, so a change in how the templates are laid out can be misread as a change of fields. A reworded field can be mistaken for a new one. Where the author's text cannot be reached, tools follow the last list read from it.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](interface.py) | the entry that reads the templates and reports a stale list
- $ esoi template sync | reads the fields from the author's templates
- $ esoi template check | reports a list of fields that no longer matches them
- $ esoi fields rename | carries existing specifications to the new form
- [docs/reference/templates/](../../../../../../docs/reference/templates) | the templates as read from the author's text

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### template-sync:hand-kept-field-list

<!-- esoi-base: solution_id=289155a5 name=b419e339 description=0df2a264 advantages=24c65146 disadvantages=33743d5c -->

**Solution id**: [template-sync](#template-sync) (Template sync)

**Name**: Hand-kept field list

**Description**: Each tool that reads or verifies specifications keeps its own list of the templates' fields, and a person updates each list, and each existing specification, when the author refines the templates.

**Advantages**: Because nothing reads the author's text, the templates can take any shape and live anywhere. Each tool can adapt the fields to its own needs.

**Disadvantages**: Every list is a second definition that drifts from the author's wording unless someone remembers to update it. The effort of following a refinement is paid by hand in every tool and every intent, so refinements are followed late or avoided.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-template-agreement

<!-- esoi-base: name=18f4a37e purpose=793bd1c1 record=b282d313 limitations=79589d56 cascading_conditionals=ded6c160 expiration=f0261d15 solution_ids=289155a5 command=39f3e0d9 parent_metric_ids=cdbe161c run_policy_ids=a8083038 cascading_conditionals_instruction=70068e6b cascading_conditionals_pass=f8a7636d cascading_conditionals_when=275b2a3a -->

**Name**: Template agreement

**Purpose**: Ensures every specification follows its author's templates as they are now, and that nothing already written is lost when they change.

**Record**: The share of refinements to the templates after which the fields in use equal the author's, what is newly unanswered is named, and every existing word is kept, over all refinements evaluated.

**Limitations**: The refinements evaluated first are those foreseen, so a change of a kind no one imagined is not seen until it happens. It sees that a field follows the templates, not that what is written in it answers the field's prompt.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that sample templates, each refined in one foreseen way (a reworded prompt, a new field, a missing section, a changed layout), are read to the right fields, and that a list of fields which differs from its source is reported as stale.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-refinement [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: One real refinement by the templates' author is followed in one intent, and the intent's specifications are compared before and after.
  - **Pass**: The fields equal the author's and no existing word is lost.
  - **When**: After the cases tier passes, at the author's next refinement.
- five-refinements [sample=sample:15 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction**: Five real refinements are each followed in three intents, fifteen cases in all, and each is also followed by hand, stopping at the first failure.
  - **Pass**: All pass, each with less effort from the intent than following by hand.
  - **When**: After one refinement passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who maintain an intent indicate whether a year of the author's refinements reached their specifications without loss or effort; any loss found is addressed and re-evaluated with the same person where available.
  - **When**: After five refinements pass.

**Expiration**: Results expire when the shape in which the author writes the templates changes; a tier's result otherwise stands.

**Solution ids**:
- [template-sync](#template-sync) (Template sync)

**Command**: esoi run sync_the_template --impl live_parser

**Parent metric ids**:
- [metric-check-dependability](../../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-review-coverage](../../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
