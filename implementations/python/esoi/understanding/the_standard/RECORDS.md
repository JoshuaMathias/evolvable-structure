# Records of the_standard

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-others-cannot-adopt

<!-- esoi-base: name=3de9ae05 description=1a31a92b who_has_it=3b62ec46 significance=aaa4fa5a impediment=ab9625c3 constraints=aef52080 workarounds=20fee076 solution_ids=bab5b2e1 ideal_ids=82e33341 parent_problem_ids=db1e4c34 -->

**Name**: Framework bound to its author

**Description**: A framework is applied as intended only by those its author has taught, because what is written about it does not suffice alone.

**Who has it**: The framework's author, and the people and AI who would apply it to intents of their own.

**Significance**: On one extreme, the framework reaches only as far as its author's attention, and each new person or AI waits to be taught; on the other extreme, it is applied from a partial reading, and what is built carries the framework's name without its benefits.

**Impediment**: Whoever knows a framework well underestimates what a newcomer needs to be told, and guidance general enough for any intent is hard to recognize in a particular one.

**Constraints**: Suffice alone, with no access to the author. Serve people and AI from the same source. Require only the reading relevant to the step at hand. Remain true to the author's words as the framework evolves. Allow a beginning by hand, before anything is installed.

**Workarounds**: Teaching in person, articles and talks, worked examples, and imitating an earlier application.

**Solution ids**:
- [the-standard](#the-standard) (Framework guidance)

**Ideal ids**:
- [ideal-adoptable-structure](../../RECORDS.md#ideal-adoptable-structure) (Ready foundation)

**Parent problem ids**:
- [prob-structure-reinvented](../../RECORDS.md#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### the-standard

<!-- esoi-base: name=0e706d88 description=28d2e461 purpose=25b10d76 approach=96d5f5ae application_question=c05a094a out_of_scope=00300c13 measures_of_success=46ad6373 milestones=5455b646 knowledge=226d9cf1 tags=ec591713 parameters=f88af4b8 inputs=403bf132 outputs=5d4037ba effects=dd06d5e0 usage_notes=29f2fc1d problem_ids=1749fd6d ideal_ids=a351a697 metric_ids=531bb23e interface_name=07c8ba83 implementations=b5d7a2d4 selected=7d8cc6d5 authoritative_metric_id=51b8749b delegates_to=b3b286ae change_driver=59e094f3 ideal_ids_limitations=1a602929 metric_ids_limitations=32c0c11a -->

> Chosen now: [Single reference document](#the-standardstandard-document) (it is the one selected).

**Name**: Framework guidance

**Description**: A framework spreads only as far as it can be applied without its author. The author's own words are the one source: definitions, principles and the prompt of each field are quoted from them and never restated, so guidance stays true as the author refines it. Around that source, guidance is organized by what a reader needs at the moment: explanation for why, steps for how, and specification templates to fill in. A person and an AI learn from the same guidance, and either can begin by hand before anything is installed. Guidance is held to the standard it teaches: it is specified, measured by whether those who hold only the guidance apply the framework as its author would, and improved wherever one of them had to ask.

**Purpose**: Enable anyone to apply ESOI without its author.

**Approach**: Provide the author's own words as one source, organized by what a reader needs at each step of application, and improve it wherever a reader had to ask.

**Application question**: What would a newcomer read to apply ESOI to their intent alone?

**Out of scope**: What the framework says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

**Measures of success**: The correctness with which newcomers apply ESOI from the guidance alone, for the attention they spend.

**Milestones**:
1. All of 5 simulated AI newcomers given only the guidance apply ESOI to an intent closer to how its author would, for the attention spent, than newcomers given the best available baseline guidance.
2. All of 30 diverse simulated AI newcomers do the same.
3. All of 5 people new to ESOI do the same with an intent of their own, and each question one of them had to ask has improved the guidance and been re-evaluated with the same person where available.

**Knowledge**:
- A reader comes to documentation with one of four needs, to learn, to complete a task, to understand or to look something up, and is served best when each is met by its own kind of page, so guidance is organized by those needs. *(perspective; Procida, Diataxis: A systematic approach to technical documentation)* <!-- k-the-standard-1 -->
- The author's own words are the authority on the framework and supersede anything written about them, so guidance quotes them and restates nothing in other words. *(assumption; Chosen by the author; the Purpose section of the skill)* <!-- k-the-standard-2 -->
- Learners given the least instruction they need to begin a real task succeed sooner than those given a comprehensive manual, so guidance lets a newcomer begin by hand before reading everything. *(evidence; Carroll, The Nurnberg Funnel: Designing Minimalist Instruction for Practical Computer Skill, 1990)* <!-- k-the-standard-3 -->
- About five people trying a thing reveal most of the obstacles everyone will meet, so guidance is tried by five newcomers before it is tried by many. *(evidence; Nielsen and Landauer, A Mathematical Model of the Finding of Usability Problems, 1993)* <!-- k-the-standard-4 -->

**Tags**: [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: The project folder.

**Inputs**: The author's words on the framework, and a newcomer with an intent

**Outputs**: A newcomer able to apply ESOI alone

**Effects**: Reading changes nothing. `esoi init` writes a small worked example into a new project, and `esoi docs wiki` writes pages generated from the documentation.

**Usage notes**: Read an explanation for why, then follow a how-to guide with a specification template beside it. `esoi docs check` verifies that every page sits in its category and every link resolves.

**Problem ids**:
- [prob-others-cannot-adopt](#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids**:
- [ideal-adoptable-structure](../../RECORDS.md#ideal-adoptable-structure) (Ready foundation)
  - **Limitations**: Whether what a newcomer learned under one intent carries to their next is outside the measurement, which observes a first application.
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

**Metric ids**:
- [metric-docs-and-templates](#metric-docs-and-templates) (Guidance sufficiency)
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)
  - **Limitations**: It measures the whole path of establishing ESOI as the root structure of an intent, of which guidance is one part, so it can't compare forms of guidance alone.

**Interface name**: TheStandard

**Implementations**:
- [standard-document](#the-standardstandard-document) (Single reference document)
- [worked-example-repository](#the-standardworked-example-repository) (Worked example)
- [documentation-folder](#the-standarddocumentation-folder) (Documentation by reader need)
- [guided-questionnaire](#the-standardguided-questionnaire) (Guided questions)

**Selected**: [standard-document](#the-standardstandard-document) (Single reference document)

**Authoritative metric id**: [metric-docs-and-templates](#metric-docs-and-templates) (Guidance sufficiency)

**Delegates to**:
- [structure-check](../../structure/structure_check/RECORDS.md#structure-check) (Structure check)
- [esoi-for-ai](../esoi_for_ai/RECORDS.md#esoi-for-ai) (ESOI applied to AI behaviour)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### the-standard:standard-document

<!-- esoi-base: solution_id=bab5b2e1 name=58573e48 description=2f0740fc advantages=39a69c7b disadvantages=4a7e66c3 artifacts=e5184733 uses_solution_ids=1a47eac7 -->

**Solution id**: [the-standard](#the-standard) (Framework guidance)

**Name**: Single reference document

**Description**: Guidance is one document that carries what a newcomer needs: the definition and the specification template of each type, quoted from the author's words and regenerated whenever they change, read from start to end before beginning.

**Advantages**: Because it's one document, a newcomer knows when they have read everything, and an AI can be given it whole. Because it's generated from the author's words, it can't drift from them.

**Disadvantages**: One document serves every reader the same, so a reader with one question reads past everything else, and it lengthens as the framework grows. It says what a specification is more than how to proceed or why.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](interface.py)

**Uses solution ids**:
- [the-steps](the_steps/RECORDS.md#the-steps) (Application steps)
- [skill-distribution](skill_distribution/RECORDS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### the-standard:worked-example-repository

<!-- esoi-base: solution_id=bab5b2e1 name=4c272744 description=5749c72c advantages=b18ad36d disadvantages=bc6e5c42 artifacts=55649200 -->

**Solution id**: [the-standard](#the-standard) (Framework guidance)

**Name**: Worked example

**Description**: Guidance is a small, complete application of ESOI to a simple intent, which a newcomer reads and copies in place of explanation: every type of specification filled in, connected and measured.

**Advantages**: Because every part of the framework is seen applied, a newcomer imitates instead of interpreting, and can begin from a copy.

**Disadvantages**: Readers copy the example's particulars along with its form, and one example teaches little about intents unlike it. It has to be kept true as the framework changes.

**Artifacts**:
- $ esoi init | writes a small worked example into a new project as a starting point

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-standard:documentation-folder

<!-- esoi-base: solution_id=bab5b2e1 name=fae8f171 description=84c03329 advantages=e0cd4755 disadvantages=e0ab26c8 artifacts=466ffad8 -->

**Solution id**: [the-standard](#the-standard) (Framework guidance)

**Name**: Documentation by reader need

**Description**: Guidance is kept as many short pages in four categories by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up, with the specification templates generated from the author's words among the reference.

**Advantages**: Because each page answers one need, a reader opens only what the moment requires, and one page can be improved without touching the rest. Because the templates are generated, they stay true to the author's words.

**Disadvantages**: A newcomer has to choose where to begin and can't tell when they have read enough. Pages written by hand restate the author's ideas, and can drift from his words unless each is reviewed when those words change.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-standard:guided-questionnaire

<!-- esoi-base: solution_id=bab5b2e1 name=1d012d35 description=413d1e17 advantages=d4be4bb7 disadvantages=c0f1a331 -->

**Solution id**: [the-standard](#the-standard) (Framework guidance)

**Name**: Guided questions

**Description**: Guidance is given as questions: the prompt of each field of the specification templates is asked of a newcomer one at a time, in order, and the specifications are written from the answers.

**Advantages**: Because nothing has to be read first, a newcomer begins at once, and no required field is passed over.

**Disadvantages**: Answers are given without the understanding that comes from reading why each field exists, so they tend to be shallow. It needs something to ask the questions, a tool or an AI, before anything else is in place.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-docs-and-templates

<!-- esoi-base: name=3fb9ae65 purpose=a999127f record=ed7c5169 limitations=551fd71a cascading_conditionals=4071ebc4 solution_ids=bab5b2e1 command=140bedbf parent_metric_ids=954550da cascading_conditionals_instruction=6e50f1ab cascading_conditionals_rating=e1e7c31e cascading_conditionals_pass=565f988d cascading_conditionals_when=20c7fe64 expiration=64123734 -->

**Name**: Guidance sufficiency

**Purpose**: Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Record**: The average rating of how closely each newcomer's application of ESOI matches how its author would apply it, divided by the normalized attention the newcomer spent, over all newcomers evaluated; a question a newcomer had to ask counts as attention.

**Limitations**: A simulated newcomer misreads and asks differently from a person. Each rating is the judgement of the author or of a delegate, so the metric inherits what they notice. Whether an application goes on to benefit its intent is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that every page of guidance sits in its category, every link between pages resolves, and everything quoted from the author's words equals what those words say now.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and whenever the guidance changes.
- one-newcomer [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI newcomer, given only the guidance, applies ESOI to one intent, and the application is rated; the same is done with the best available baseline guidance.
  - **Rating**: On the specification quality scale, how closely the newcomer's application matches how the framework's author would apply ESOI to the same intent. Full: The author would change nothing. Sound: The author would change only what is unlikely to affect the outcome. Partial: The author corrects something likely to affect the outcome. Slight: The author corrects most of it. Absent: The application works against the framework. An AI rates from the author's perspective where the author does not, and the author's rating overrides it.
  - **Pass**: The value is above the baseline's.
  - **When**: After the form tier passes.
- thirty-newcomers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AI newcomers do the same with intents of differing kind and size, stopping at the first failure, so the first five passing is reached on the way.
  - **Pass**: All are above their baseline.
  - **When**: After one newcomer passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people new to ESOI apply it to an intent of their own from the guidance alone; each question one of them had to ask improves the guidance and is re-evaluated with the same person where available.
  - **When**: After thirty newcomers pass.

**Solution ids**:
- [the-standard](#the-standard) (Framework guidance)

**Command**: none

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)

**Expiration**: Results expire when the guidance changes what a newcomer reads to begin; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Run policy ids**: text` to fill one): Run policy ids.
