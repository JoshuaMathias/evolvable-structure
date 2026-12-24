# Specifications of template_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-template-copies-drift

<!-- esoi-base: name=882b9874 description=e7a9c98c who_has_it=58071496 significance=cd5e8966 impediment=fe295f8c constraints=61d37a00 workarounds=ae38b0ae solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=0b42a250 -->

**Name:** Template copies drift

**Description:** The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.

**Who has it:** The author of the specification templates, and all who write or read specifications through a copy of them.

**Significance:** On one extreme, specifications are written and verified to an old idea of intent, and the author's refinements reach the work late or not at all; on the other extreme, each copy is refined on its own until one framework has become several.

**Impediment:** A template is written once for people to read, and each person or tool that needs it keeps a version in the shape their own work requires.

**Constraints:** Keep the author's wording as the only definition of each field. Bring a refinement to everything that follows the templates without restating it. Tolerate the templates changing shape, and report what could not be followed.

**Workarounds:** Copying the templates by hand, a list of fields kept by hand in each tool that needs one, and announcing each change.

**Solution ids:**
- [template-sync](#template-sync) (Follow the specification template)

**Ideal ids:**
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids:**
- [prob-work-does-not-last](../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-specs-lag-template-renames

<!-- esoi-base: name=4468e4bc description=f0d2820e who_has_it=24c28dfd significance=959360cc impediment=f7327a33 constraints=b58c96ca workarounds=f4f47de7 solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=0b42a250 -->

**Name:** Specifications stranded by a changed template

**Description:** When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.

**Who has it:** Intent owners whose specifications were written before the change, and those who maintain them.

**Significance:** On one extreme, existing specifications are left as they were and read as incomplete or wrong; on the other extreme, they are moved by hand, and a meaning is lost or misplaced on the way. The cost is paid again in every intent that follows the templates.

**Impediment:** The change is made by the templates' author, far from the specifications it affects, and how the earlier template maps to the new one is known only if someone states it.

**Constraints:** Preserve every word already written. State each change to a template once, so that every intent carries its specifications across in the same way. Leave a new field empty for the intent owner to fill.

**Workarounds:** Finding and replacing in each intent, a conversion written once for each change, and leaving old specifications as they are.

**Solution ids:**
- [template-sync](#template-sync) (Follow the specification template)

**Ideal ids:**
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids:**
- [prob-work-does-not-last](../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-living-template

<!-- esoi-base: name=03094228 principle=fbe25c63 state_description=309a018d hints_of_measurement=726f80c3 problem_ids=4a24bb52 solution_ids=289155a5 parent_ideal_ids=357834a0 -->

**Name:** Living template

**Principle:** The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

**State description:** One evening I redraw a single letter of an alphabet I designed, because its old shape was often misread. I change it in one place, on the master sheet on my desk. In the morning I walk through town, and the new stroke is on the bakery sign, on the street names and in the newspaper under my arm. I open a book printed years ago and find the letter redrawn there too, with every word still saying what it said. Last night I also added a new mark, and in the baker's window her sign shows a space left open for it. She is chalking it in as I pass.

**Hints of measurement:** The time between a refinement to the templates and everything written to them following it declines toward none, and so does the effort each intent spends to follow a change, while the meaning lost from existing specifications through a change stays at none.

**Problem ids:**
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-specs-lag-template-renames](#prob-specs-lag-template-renames) (Specifications stranded by a changed template)

**Solution ids:**
- [template-sync](#template-sync) (Follow the specification template)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### template-sync

<!-- esoi-base: name=ca2e1da1 approach=141d8767 purpose=88b0691a description=d223f165 out_of_scope=b49702eb measures_of_success=a0c31c05 milestones=bc6406b0 knowledge=35cc7c71 tags=7f0bd032 parameters=d02833fa inputs=0bc0b1af outputs=7864ab9d effects=46ddb2fc usage_notes=fe93db4d application_question=4c3ab741 problem_ids=4a24bb52 ideal_ids=04ee9e23 metric_ids=287cc078 interface_name=2780d2ff implementations=6d1f6316 selected=6d1f6316 authoritative_metric_id=287cc078 milestones_sentence=a5d89969 -->

> Chosen now: [Template Parser](#template-synctemplate-parser) (it is the one selected and it leads the metric, 17 of 17 cases).

**Name:** Follow the specification template

**Approach:** Take the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the refined templates with their words intact.

**Purpose:** Keep every specification true to the specification templates as their author refines them.

**Description:** A framework's specification templates have one author and one definition. Each field of each template is defined once, in the author's own words, and everything that reads, writes or verifies specifications takes its fields from that definition without restating them. When the author refines the templates, the refinement is seen at once, what existing specifications now lack is named, and specifications already written are carried to the refined templates with every word kept. The templates can therefore keep evolving with their author's understanding without any intent that follows them being left behind.

**Out of scope:** Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.

**Measures of success:** The share of the author's refinements to the templates that reach every specification that follows them, with no word lost and less effort from each intent than following by hand.

**Milestones:**
- tier-template-agreement [metric=metric-template-agreement@tier-2 | met=2026-11-06]
  - **Sentence:** Tier 2 of Template agreement passes: sample templates refined in every way foreseen (a reworded prompt, an added field, a missing section, a changed layout) are each read to the right fields, and a list of fields that differs from the templates is reported as stale.
- tier-also-carries [metric=metric-template-agreement@tier-2 | met=2026-12-14]
  - **Sentence:** Tier 2 also carries a sample intent's existing specifications across a renamed field and an added field, with every word kept.
- tier-passes-real [metric=metric-template-agreement@tier-3]
  - **Sentence:** Tier 3 passes: 1 real refinement by the templates' author reaches every specification of 1 intent with the fields equal to the author's and no existing word lost.
- tier-passes-real-2 [metric=metric-template-agreement@tier-4]
  - **Sentence:** Tier 4 passes: 5 real refinements reach every specification of 3 intents, each with less effort from the intent than following the same refinement by hand.
- final-tier-humans [metric=metric-template-agreement@tier-final]
  - **Sentence:** The final tier: all of 5 humans who maintain an intent find that a year of the author's refinements reached their specifications without loss, and any loss found has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- A definition kept in one place and derived everywhere else cannot drift from itself, where a copy kept by hand does. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-template-sync-1 -->
- A change of form is carried to what already exists safely when each change is stated once as a repeatable step. *(perspective; Evolutionary database design: Ambler and Sadalage, Refactoring Databases, 2006)* <!-- k-template-sync-2 -->
- A change of form stated once as data (which field became which, and which is new) makes every later change one more statement and not new work. *(evidence; the 2026-12-07 rename of the Problem template's fields, applied by one command)* <!-- k-template-sync-3 -->
- The author's templates are the authority: they are quoted and followed, never restated in other words. *(assumption; Chosen by the author; the skill's statement that its main file supersedes instructions written by AI)* <!-- k-template-sync-4 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** template_location (Where the author's templates are found)

**Inputs:** templates (The author's specification templates)

**Outputs:** field_lists (The list of fields for each type of specification), mismatch_report (A report where that list no longer matches the author's templates)

**Effects:** carries_specifications (Specifications written to an earlier form of the templates are carried to the current form, with every word kept)

**Usage notes:** Follow the author's templates after each refinement, before specifications are written or verified against them.

**Application question:** Where are the specification templates you follow?

**Problem ids:**
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-specs-lag-template-renames](#prob-specs-lag-template-renames) (Specifications stranded by a changed template)

**Ideal ids:**
- [ideal-living-template](#ideal-living-template) (Living template)

**Metric ids:**
- [metric-template-agreement](#metric-for-follow-the-specification-template)

**Interface name:** TemplateSyncing

**Implementations:**
- [template-parser](#template-synctemplate-parser) (Template Parser)

**Selected:** [template-parser](#template-synctemplate-parser) (Template Parser)

**Authoritative metric id:** [metric-template-agreement](#metric-for-follow-the-specification-template)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### template-sync:template-parser

<!-- esoi-base: name=15546bf3 description=05ad3ef8 advantages=183d3230 disadvantages=c176ee77 artifacts=18aa4766 solution_id=289155a5 uses_solution_ids=623144ea -->

**Name:** Template Parser

**Description:** The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification across with each word kept, new fields empty, and nothing changed when it runs again.

**Advantages:** Because the fields are read from the author's own text, the author refines the templates in the place they already write, and no second definition exists to drift. Because a change to a template is stated once as data, every intent applies the same change and none converts by hand.

**Disadvantages:** It depends on the author's text keeping a shape a parser can read, so a change in how the templates are laid out can be misread as a change of fields. A reworded field can be mistaken for a new one. Where the author's text cannot be reached, tools follow the last list read from it.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](interface.py) | the entry that reads the templates and reports a stale list
- $ esoi template sync | reads the fields from the author's templates
- $ esoi template check | reports a list of fields that no longer matches them
- $ esoi fields rename | carries existing specifications across a renamed or added field
- [docs/reference/templates/](../../../../../../docs/reference/templates) | the templates as read from the author's text
- $ esoi run sync_the_template --impl live_parser | measures this implementation on its solution's metric

**Solution id:** [template-sync](#template-sync) (Follow the specification template)

**Uses solution ids:**
- [evolve-data-model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Follow the specification template

<!-- esoi-base: purpose=4ee262a5 cascading_conditionals=ded6c160 formula=0099c5fa expiration=f0261d15 solution_ids=289155a5 measuring_solution_ids=554efb0d parameters=f689bfb8 command=39f3e0d9 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=826077fc cascading_conditionals_pass=b4dd3374 cascading_conditionals_when=275b2a3a -->

**Metric id:** metric-template-agreement · **Measures:** [template-sync](#template-sync)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of refinements to the templates after which the fields in use equal the author's and every existing word is kept, over all refinements evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep every specification true to the specification templates as their author has them now, with nothing already written lost when they change, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which sample templates, each refined in one foreseen way (a reworded prompt, a new field, a missing section, a changed layout), are read, and a list of fields is compared with templates it does and does not match.
  - **Pass:** Every template is read to the right fields, and only the list that differs is reported as stale.
  - **When:** After the idea tier passes.
- one-refinement [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** One real refinement by the templates' author is followed in one intent, and the intent's specifications are compared before and after.
  - **Pass:** The fields equal the author's and no existing word is lost.
  - **When:** After the cases tier passes, at the author's next refinement.
- five-refinements [sample=sample:15 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction:** Five real refinements are each followed in three intents, fifteen cases in all, and each is also followed by hand as the baseline, stopping at the first failure.
  - **Pass:** All pass, each with less effort from the intent than following by hand.
  - **When:** After one refinement passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people who maintain an intent indicate whether a year of the author's refinements reached their specifications without loss and with less effort than by hand; any loss found is addressed and re-evaluated with the same person where available.
  - **When:** After five refinements pass.

**Expiration:** Results expire when the shape in which the author writes the templates changes; a tier's result otherwise stands.

**Solution ids:**
- [template-sync](#template-sync) (Follow the specification template)

**Measuring solution ids:**
- [measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: refinements to the specification templates, each applied to specifications that hold written words. Pass rule: a refinement passes when the fields in use equal the author's afterwards and every existing word is kept. Ensures: Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change. Limits: The refinements evaluated first are those foreseen, so a change of a kind no one imagined is not seen until it happens. The cases tier reads sample templates only, so words kept in existing specifications are observed in constructed specifications from the cases tier on, and in real ones first at the one-refinement tier. It sees that a field follows the templates, not that what is written in it answers the field's prompt.

**Command:** esoi run sync_the_template --impl live_parser

**Parent metric ids:**
- [metric-evolvability](../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
