# Specifications of the_standard

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-others-cannot-adopt

<!-- esoi-base: name=3de9ae05 description=dee1fb2d who_has_it=15326c25 significance=ecd66c8d impediment=ab9625c3 constraints=5ee0ebea workarounds=20fee076 solution_ids=bab5b2e1 ideal_ids=82e33341 parent_problem_ids=db1e4c34 -->

**Name:** Framework bound to its author

**Description:** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.

**Who has it:** ESOI's author, and the people and AI who would apply ESOI to intents of their own.

**Significance:** On one extreme, ESOI reaches only as far as its author's attention, and each new person or AI waits to be taught; on the other extreme, it is applied from a partial reading, and what is built carries its name without its benefits.

**Impediment:** Whoever knows a framework well underestimates what a newcomer needs to be told, and guidance general enough for any intent is hard to recognize in a particular one.

**Constraints:** Suffice alone, with no access to the author. Serve people and AI from the same source. Require only the reading relevant to the step at hand. Remain true to the author's words as ESOI evolves.

**Workarounds:** Teaching in person, articles and talks, worked examples, and imitating an earlier application.

**Solution ids:**
- [the-standard](#the-standard) (Framework guidance)

**Ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Parent problem ids:**
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### the-standard

<!-- esoi-base: name=0e706d88 approach=77bf960c purpose=25b10d76 description=9a99cd99 out_of_scope=02e0fcb1 measures_of_success=46ad6373 milestones=ddb546ba knowledge=5cc02610 tags=ec591713 parameters=3a15878d inputs=7d209e24 outputs=375f51ab effects=4c5804bb usage_notes=e5bad964 application_question=6cb80fac problem_ids=1749fd6d ideal_ids=a351a697 metric_ids=531bb23e interface_name=07c8ba83 implementations=b5d7a2d4 selected=a6d135ff authoritative_metric_id=51b8749b delegates_to=b3b286ae change_driver=59e094f3 ideal_ids_limitations=1a602929 metric_ids_limitations=32c0c11a milestones_sentence=d3a7055f -->

> Chosen now: [Documentation by reader need](#the-standarddocumentation-folder) (it is the one selected).

**Name:** Framework guidance

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Purpose:** Enable anyone to apply ESOI without its author.

**Description:** ESOI spreads only as far as it can be applied without its author. The author's own words are the one source of what ESOI says, so guidance stays true to them as the author refines them. A person and an AI learn from the same guidance. Wherever a newcomer had to ask, the guidance improves, so a question is asked once.

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

**Measures of success:** The correctness with which newcomers apply ESOI from the guidance alone, for the attention they spend.

**Milestones:**
- first-simulated-ai
  - **Sentence:** 5 simulated AI newcomers of Guidance sufficiency, each given only the guidance, apply ESOI to an intent closer to how its author would, for the attention spent, than newcomers given the best available baseline guidance.
- tier-passes-do [metric=metric-docs-and-templates@tier-4]
  - **Sentence:** Tier 4 passes: all 30 do the same.
- final-tier-people [metric=metric-docs-and-templates@tier-final]
  - **Sentence:** The final tier: all of 5 people new to ESOI do the same with an intent of their own, and each question one of them had to ask has improved the guidance and been re-evaluated with the same person where available.

**Knowledge:**
- A reader comes to documentation with one of four needs, to learn, to complete a task, to understand or to look something up, and is served best when each is met by its own kind of page, so one form for every reader costs each of them reading they did not need. *(perspective; Procida, Diataxis: A systematic approach to technical documentation)* <!-- k-the-standard-1 -->
- The author's own words are the authority on ESOI and supersede anything written about them, so guidance is generated from them where it can be and yields to them wherever it restates. *(assumption; Chosen by the author; the Purpose section of the skill)* <!-- k-the-standard-2 -->
- Learners given the least instruction they need to begin a real task succeed sooner than those given a comprehensive manual, so guidance lets a newcomer begin by hand before reading everything. *(evidence; Carroll, The Nurnberg Funnel: Designing Minimalist Instruction for Practical Computer Skill, 1990)* <!-- k-the-standard-3 -->
- About five people trying a thing reveal most of the obstacles everyone will meet, so guidance is tried by five newcomers before it is tried by many. *(evidence; Nielsen and Landauer, A Mathematical Model of the Finding of Usability Problems, 1993)* <!-- k-the-standard-4 -->

**Tags:** [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** The intent a newcomer would apply ESOI to, and whether the newcomer is a person or an AI.

**Inputs:** The author's words on ESOI, and a newcomer with an intent

**Outputs:** The steps and explanations the newcomer reads to apply ESOI to their intent alone.

**Effects:** The guidance itself changes wherever a newcomer had to ask.

**Usage notes:** Use when beginning to apply ESOI, and return whenever a step is unclear. A question the guidance did not answer is worth reporting, since it improves the guidance.

**Application question:** What intent do you want to apply ESOI to, and will a person or an AI do it?

**Problem ids:**
- [prob-others-cannot-adopt](#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)
  - **Limitations:** Whether what a newcomer learned under one intent carries to their next is outside the measurement, which observes a first application.
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-docs-and-templates](#metric-for-framework-guidance)
- [metric-adoption-effort](../../SPECS.md#metric-for-framework-application)
  - **Limitations:** It measures the whole path of establishing ESOI as the root structure of an intent, of which guidance is one part, so it can't compare forms of guidance alone.

**Interface name:** TheStandard

**Implementations:**
- [standard-document](#the-standardstandard-document) (Single reference document)
- [worked-example-repository](#the-standardworked-example-repository) (Worked example alone)
- [documentation-folder](#the-standarddocumentation-folder) (Documentation by reader need)
- [guided-questionnaire](#the-standardguided-questionnaire) (Guided questions)

**Selected:** [documentation-folder](#the-standarddocumentation-folder) (Documentation by reader need)

**Authoritative metric id:** [metric-docs-and-templates](#metric-for-framework-guidance)

**Delegates to:**
- [structure-check](../../structure/structure_check/SPECS.md#structure-check) (Structure check)
- [esoi-for-ai](../esoi_for_ai/SPECS.md#esoi-for-ai) (ESOI applied to AI behaviour)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-docs-and-templates

<!-- esoi-base: name=3fb9ae65 approach=9dc32cca purpose=a999127f description=595c7f7b measures_of_success=c091719c milestones=458d1368 limitations=619c1e40 application_question=cec6ea28 milestones_sentence=ccb3b35c -->

> No implementation is selected yet.

**Name:** Guidance sufficiency

**Approach:** Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention.

**Purpose:** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Description:** Guidance is worth what a newcomer can do with it alone, and each question a newcomer has to ask is attention the author would have spared them. A newcomer applies the standard from its guidance without help, the application is rated by how closely it matches how its author would apply it, and the rating is divided by the attention spent, so guidance that is accurate only for those who already know it does not look as good as guidance that works for a stranger.

**Measures of success:** The average rating divided by attention over newcomers, above that of newcomers given the best available baseline guidance, and a second rater giving the same rating on a sample of applications.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a close match with the author's application, and as attention spent, is written so that two raters give the same figures for one recorded newcomer.
- one-newcomer-followed
  - **Sentence:** One newcomer applies the standard from its guidance alone, the application is rated, and the rating is divided by the attention spent.
- thirty-newcomers-followed
  - **Sentence:** Thirty newcomers do the same and the average is above that of the best available baseline guidance.
- people-confirm
  - **Sentence:** Five people who are newcomers to ESOI say that the attention counted is the attention they spent.

**Limitations:** A simulated newcomer misreads and asks differently from a person. Each rating is the judgement of ESOI's author or of a delegate, so the metric inherits what they notice. Whether an application goes on to benefit its intent is not seen.

**Application question:** What does the newcomer set out to apply, and from which guidance alone?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### the-standard:standard-document

<!-- esoi-base: name=58573e48 description=78f6504e advantages=39a69c7b disadvantages=e4c09f79 artifacts=d007d61c solution_id=bab5b2e1 -->

**Name:** Single reference document

**Description:** Guidance is one document that holds everything a newcomer needs: each definition, each principle and the specification template of each type of specification, generated from the author's words whenever they change, and read from start to end before beginning.

**Advantages:** Because it's one document, a newcomer knows when they have read everything, and an AI can be given it whole. Because it's generated from the author's words, it can't drift from them.

**Disadvantages:** One document serves every reader the same, so a reader with one question reads past everything else, and it lengthens as ESOI grows. It holds what ESOI is, and leaves the order of the work and the reasons behind it for the reader to infer.

**Artifacts:**
- [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](interface.py)
- [docs/reference/templates/repository-standard.md](../../../../../docs/reference/templates/repository-standard.md) | the document

**Solution id:** [the-standard](#the-standard) (Framework guidance)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

### the-standard:documentation-folder

<!-- esoi-base: name=fae8f171 description=8aa3263f advantages=a314e4ea disadvantages=7bf23774 artifacts=51b48cfe solution_id=bab5b2e1 uses_solution_ids=1a47eac7 -->

**Name:** Documentation by reader need

**Description:** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps.

**Advantages:** Because each page answers one need, a reader opens only what the moment requires, and one page can be improved without touching the rest. Because the reference is generated, it stays true to the author's words. Because a newcomer begins from a worked example, their first specification is changed from one that works, not invented.

**Disadvantages:** A newcomer has to choose where to begin and can't tell when they have read enough. Pages written by hand restate the author's ideas, and can drift from the author's words unless each is reviewed when those words change.

**Artifacts:**
- [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](interface.py)
- [docs/](../../../../../docs) | the pages, in their four kinds
- [docs/reference/templates/](../../../../../docs/reference/templates) | the reference generated from the author's words
- $ esoi init | writes a small worked example into a new project as a starting point
- $ esoi docs check | verifies that every page sits in its kind and every link resolves
- $ esoi docs wiki | writes the pages for reading outside the repository

**Solution id:** [the-standard](#the-standard) (Framework guidance)

**Uses solution ids:**
- [the-steps](the_steps/SPECS.md#the-steps) (Application steps)
- [skill-distribution](skill_distribution/SPECS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### the-standard:guided-questionnaire

<!-- esoi-base: name=1d012d35 description=413d1e17 advantages=d4be4bb7 disadvantages=3b8ba45d solution_id=bab5b2e1 -->

**Name:** Guided questions

**Description:** Guidance is given as questions: the prompt of each field of the specification templates is asked of a newcomer one at a time, in order, and the specifications are written from the answers.

**Advantages:** Because nothing has to be read first, a newcomer begins at once, and no required field is passed over.

**Disadvantages:** Answers are given without the understanding that comes from reading why each field exists, so they risk being shallow. It needs something to ask the questions, a tool or an AI, before anything else is in place.

**Solution id:** [the-standard](#the-standard) (Framework guidance)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids, Baseline.

## Baselines

### the-standard:worked-example-repository

<!-- esoi-base: name=fa3677e6 description=149fa3d3 advantages=b18ad36d disadvantages=bc6e5c42 solution_id=bab5b2e1 baseline=d824a183 -->

**Name:** Worked example alone

**Description:** Guidance is a small, complete application of ESOI to a simple intent, read and copied in place of explanation: every type of specification filled in, connected and measured.

**Advantages:** Because every part of the framework is seen applied, a newcomer imitates instead of interpreting, and can begin from a copy.

**Disadvantages:** Readers copy the example's particulars along with its form, and one example teaches little about intents unlike it. It has to be kept true as the framework changes.

**Solution id:** [the-standard](#the-standard) (Framework guidance)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Framework guidance

<!-- esoi-base: purpose=ed7c5169 cascading_conditionals=4071ebc4 expiration=64123734 solution_ids=bab5b2e1 measuring_solution_ids=16dec712 command=140bedbf parent_metric_ids=954550da cascading_conditionals_instruction=79495ede cascading_conditionals_rating=c51d56e7 cascading_conditionals_pass=0f9182f2 cascading_conditionals_when=20c7fe64 -->

**Metric id:** metric-docs-and-templates · **Measures:** [the-standard](#the-standard)

> **Formula:** The average rating of how closely each newcomer's application of ESOI matches how its author would apply it, divided by the normalized attention the newcomer spent, over all newcomers evaluated; a...

**Formula:**

> **Measured by:**
>
> - **Guidance sufficiency** ([measure-docs-and-templates](#measure-docs-and-templates)): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Purpose:** The average rating of how closely each newcomer's application of ESOI matches how its author would apply it, divided by the normalized attention the newcomer spent, over all newcomers evaluated; a question a newcomer had to ask counts as attention.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a newcomer apply ESOI as its author would from the guidance alone, with as little of their attention as possible, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that everything the guidance quotes from the author's words equals what those words say now, and that every reference within the guidance leads where it says.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and whenever the guidance changes.
- one-newcomer [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI newcomer, given only the guidance, applies ESOI to one intent, and the application is rated; the same is done with the best available baseline guidance.
  - **Rating:** How closely the newcomer's application matches how ESOI's author would apply ESOI to the same intent, as a level whose number is the value: Full (1): The author would change nothing. Sound (0.75): The author would change only what is unlikely to affect the outcome. Partial (0.5): The author corrects something likely to affect the outcome. Slight (0.25): The author corrects most of it. Absent (0): The application works against the framework. An AI rates from the author's perspective where the author does not, and the author's rating overrides it. Attention is what the newcomer read and each question they had to ask, normalized against that of the newcomer given the best available baseline guidance for the same intent.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-newcomers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated AI newcomers do the same with intents of differing kind and size, stopping at the first failure, so the first five passing is reached on the way.
  - **Pass:** All are above their baseline.
  - **When:** After one newcomer passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people new to ESOI apply it to an intent of their own from the guidance alone; each question one of them had to ask improves the guidance and is re-evaluated with the same person where available.
  - **When:** After thirty newcomers pass.

**Expiration:** Results expire when the guidance changes what a newcomer reads to begin; a tier's result otherwise stands.

**Solution ids:**
- [the-standard](#the-standard) (Framework guidance)

**Measuring solution ids:**
- [measure-docs-and-templates](#measure-docs-and-templates) (Guidance sufficiency)

**Command:** none

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-framework-application)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Run policy ids.
