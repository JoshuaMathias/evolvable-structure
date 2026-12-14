# Records of the_steps

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../RECORDS.md#understanding)

## Problems

### prob-no-order-to-follow

<!-- esoi-base: name=5161d148 description=41e988c0 who_has_it=a90119f8 significance=3ea7baa1 impediment=702d4c56 constraints=c80decac workarounds=06d8df60 solution_ids=3def7e2c ideal_ids=c97a8476 parent_problem_ids=1749fd6d -->

**Name**: No order to follow

**Description**: Those who apply a framework know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

**Who has it**: The people and AI who apply the framework, newly or under pressure of time.

**Significance**: On one extreme, work stalls on what to do first; on the other extreme, building begins before what is best has been defined, and what is built is measured by whatever it happens to do well. A framework applied in part is taken to have been applied.

**Impediment**: The work is a network and not a line, so any order simplifies it. The depth that suits a small task differs from what a large one needs, and the steps most easily omitted are those whose value appears only later.

**Constraints**: Lead from why to what to how, defining what is best before building. Scale to the size of the work, so a small task stays small. Make evident where a person is needed. Say where to return when something changes. Evolve as the framework evolves.

**Workarounds**: Checklists, methodologies of project management and design, imitating an earlier project, and asking someone experienced what comes next.

**Solution ids**:
- [the-steps](#the-steps) (Application steps)

**Ideal ids**:
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Parent problem ids**:
- [prob-others-cannot-adopt](../RECORDS.md#prob-others-cannot-adopt) (Framework bound to its author)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-followable-process

<!-- esoi-base: name=618c896c principle=b44d174b state_description=2dd8b228 hints_of_measurement=8466a404 problem_ids=ec698463 solution_ids=3def7e2c parent_ideal_ids=82e33341 -->

**Name**: Evident next step

**Principle**: The order in which work is done shapes what it can become: what is best is defined before anything is built, and measurement continues after. An order serves when the next step is evident at every point, including the point to return to when something changes.

**State description**: I enter a tower with no lamp and begin to climb. As my foot leaves each stair, the next one lights, and only that one, so I don't stop to wonder where to step. Some stairs are marked with a hand, and there I wait until someone joins me before going on. On a short errand, three stairs take me where I need to be. On a long one, a window shows me that something outside has changed, and a landing I passed earlier lights again below me. I walk back down to it without hesitation, and from there the stairs light upward as before. At the top I look down the whole stair. I skipped none of it, and can't recall deciding to take any single step.

**Hints of measurement**: The share of steps omitted without a stated reason, and the number of times those applying the framework have to ask what comes next, both decline toward none across work of differing size, while the applications that result are correct.

**Problem ids**:
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Solution ids**:
- [the-steps](#the-steps) (Application steps)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../../RECORDS.md#ideal-adoptable-structure) (Ready foundation)

## Solutions

### the-steps

<!-- esoi-base: name=b3ad61ea description=eaa1bcba purpose=c342a2b5 approach=47f78843 application_question=26ecff43 out_of_scope=22f2d60d measures_of_success=569e5cef milestones=3bbf104e knowledge=4bbfbd9e parameters=1805c804 inputs=bb3092c5 outputs=91ab4d96 effects=bcb3568c usage_notes=48baf695 problem_ids=ec698463 ideal_ids=c97a8476 metric_ids=847a20fa interface_name=ff63a2fe implementations=edac2746 selected=bdc9407c authoritative_metric_id=847a20fa delegates_to=01dc111a change_driver=59e094f3 -->

> Chosen now: [Complete ordered steps](#the-stepsesoi-steps) (it is the one selected).

**Name**: Application steps

**Description**: A framework's parts bring its benefits only when applied in an order that defines what is best before anything is built and keeps measuring after. One stated order leads from why to what to how, so that the next step is evident at every point and no one stalls on where to begin. Each step is sized to the work, a sentence for a small change and a full specification for a project, so the order costs less than it returns. The steps where a person's judgement is needed are marked, and all others proceed without waiting. Because the work is a network and not a line, the order also names where to return when something changes. The order is applied to itself: each time it is followed, whatever confused or was omitted improves it.

**Purpose**: Guide anyone applying ESOI to their next step.

**Approach**: State one order from why to what to how, sized to the work, that marks where a person is needed and names where to return when something changes.

**Application question**: In what order will you apply ESOI to your work?

**Out of scope**: What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

**Measures of success**: The share of an order's steps that those applying ESOI complete without help, where a correct application results.

**Milestones**:
1. All of 5 simulated AIs applying ESOI to work of differing size complete a greater share of the steps without help, with a correct application resulting, than with the best available baseline order.
2. All of 30 diverse simulated AIs do the same.
3. All of 5 people do the same on work of their own, and each step one of them omitted or asked about has improved the order and been re-evaluated with the same person where available.

**Knowledge**:
- A short list of the steps most easily omitted prevents failures that expertise alone does not, so the steps that address the greatest risks are stated and not left to memory. *(evidence; Haynes et al., A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population, 2009; Gawande, The Checklist Manifesto, 2009)* <!-- k-the-steps-1 -->
- The order grew from a checklist the author used to document projects, which showed that a stated order is followed and that steps for verifying a metric, other perspectives and retirement were missing. *(evidence; The author's project documentation checklist of 2020, kept among the sources of the skill)* <!-- k-the-steps-2 -->
- Work that begins from its purpose keeps later choices of what and how accountable to that purpose, so the order runs from why to what to how. *(perspective; Sinek, Start with Why, 2009)* <!-- k-the-steps-3 -->

**Parameters**: The size of the work, which sets the depth of each step.

**Inputs**: An intent, or a change to one

**Outputs**: The next step, until the intent is specified, built, measured and its best implementation selected

**Effects**: None beyond the specifications written by following it.

**Usage notes**: The steps are the file steps.md of the author's skill, and the guide to applying ESOI by hand is a short first pass through them. They are the author's text: they change in his skill and reach others through guidance distribution.

**Problem ids**:
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Ideal ids**:
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Metric ids**:
- [metric-steps-followed](#metric-steps-followed) (Steps followed)

**Interface name**: TheSteps

**Implementations**:
- [esoi-steps](#the-stepsesoi-steps) (Complete ordered steps)
- [board-checklist](#the-stepsboard-checklist) (Project documentation checklist)
- [one-hour-pass](#the-stepsone-hour-pass) (One-hour first pass)
- [no-stated-order](#the-stepsno-stated-order) (No stated order)

**Selected**: [esoi-steps](#the-stepsesoi-steps) (Complete ordered steps)

**Authoritative metric id**: [metric-steps-followed](#metric-steps-followed) (Steps followed)

**Delegates to**:
- [the-standard](../RECORDS.md#the-standard) (Framework guidance)
- [skill-distribution](../skill_distribution/RECORDS.md#skill-distribution) (Guidance distribution)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### the-steps:esoi-steps

<!-- esoi-base: solution_id=3def7e2c name=aa9b9033 description=f043711e advantages=e5df30b4 disadvantages=a7b59785 artifacts=66fd167e -->

**Solution id**: [the-steps](#the-steps) (Application steps)

**Name**: Complete ordered steps

**Description**: Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves.

**Advantages**: Because every principle has a step, nothing the framework asks for depends on memory, and what is best is defined before anything is built. Because each step is sized to the work, one order serves a small change and a large project.

**Disadvantages**: Its length asks more reading than a small task appears to deserve, so it depends on the reader sizing each step instead of skipping it. More steps mean more places where the order can fall out of step with the framework as it evolves.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-steps:board-checklist

<!-- esoi-base: solution_id=3def7e2c name=72e7dbba description=94d94f2a advantages=0a0d75d0 disadvantages=b167df36 -->

**Solution id**: [the-steps](#the-steps) (Application steps)

**Name**: Project documentation checklist

**Description**: A checklist of eighteen short items kept beside the work it documents, from purpose, audience and problems through knowledge and ideals to implementations, better alternatives and continued improvement.

**Advantages**: Because it's short and sits beside the work, it is consulted while working and completed in one sitting.

**Disadvantages**: It has no item for verifying that a metric tells good from bad before trusting it, for other perspectives, for a baseline, for a recorded selection, or for retiring what no longer serves. Its items weigh the same, so it doesn't say which may be brief for a small task.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### the-steps:one-hour-pass

<!-- esoi-base: solution_id=3def7e2c name=2cdd50f7 description=6b404a66 advantages=c9981f20 disadvantages=bdd6c7a1 artifacts=feffa19e -->

**Solution id**: [the-steps](#the-steps) (Application steps)

**Name**: One-hour first pass

**Description**: A first pass through the framework in about an hour: the overall network of an intent, one solution specified in detail, a small metric, one recorded choice, then the habits that continue from there.

**Advantages**: Because it ends in a measured choice within the hour, a newcomer experiences the whole loop before investing in any part of it.

**Disadvantages**: It passes over the earliest steps briefly and leaves out review from other perspectives, so what it omits is learned later or not at all. It gives no order for returning when something changes.

**Artifacts**:
- The guide to applying ESOI by hand, among the how-to guides of the documentation | the pass itself

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-steps:no-stated-order

<!-- esoi-base: solution_id=3def7e2c name=75e5404b description=6e21626d advantages=4390d4c2 disadvantages=b889bea3 -->

**Solution id**: [the-steps](#the-steps) (Application steps)

**Name**: No stated order

**Description**: The framework's definitions and principles are given, and each person or AI applies them in the order their own judgement suggests.

**Advantages**: Because no order is imposed, those with experience proceed in the way that suits the work, and there is no order to maintain.

**Disadvantages**: A newcomer can't tell what comes first, and under pressure the steps whose value appears only later are the ones omitted. What was omitted is not evident afterwards.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-steps-followed

<!-- esoi-base: name=05b06ef4 purpose=6d2e1104 record=f204f247 limitations=9df92c54 cascading_conditionals=d798e2e6 solution_ids=3def7e2c parent_metric_ids=51b8749b cascading_conditionals_instruction=f8863855 cascading_conditionals_rating=df3ce0b0 cascading_conditionals_pass=f57668a8 cascading_conditionals_when=9b4b6df6 expiration=f3dd7954 -->

**Name**: Steps followed

**Purpose**: Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Record**: The average share of an order's steps that those applying ESOI complete without asking what comes next and without omitting one silently, over all trials evaluated; a trial whose application is not correct counts as zero.

**Limitations**: A step completed is not a step done well: the quality of what each step produced is seen only in whether the whole application is correct. A simulated trial hesitates and omits differently from a person. An order with fewer steps has less to omit, which the metric could reward wrongly on work where a correct application comes easily.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- coverage [sample=full | real=no | gate=all-pass | tier=2 | by=either]
  - **Instruction**: A review with no cost that every principle of the framework is carried out by at least one step, that the steps needing a person are marked, and that defining what is best comes before building.
  - **Pass**: All three hold.
  - **When**: After the idea tier passes, and whenever the order or the principles change.
- one-trial [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI follows the order on one real piece of work, noting each step as completed, omitted with a reason, omitted silently or asked about; the same is done with the best available baseline order.
  - **Rating**: An application is correct when it passes the check of form and its authoritative metric has been shown to tell a good implementation from a poor one.
  - **Pass**: The value is above the baseline's.
  - **When**: After the coverage tier passes.
- thirty-trials [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AIs do the same on work of differing kind and size, stopping at the first failure, so the first five passing is reached on the way.
  - **Pass**: All are above their baseline.
  - **When**: After one trial passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people follow the order on work of their own; each step one of them omitted or asked about improves the order and is re-evaluated with the same person where available.
  - **When**: After thirty trials pass.

**Solution ids**:
- [the-steps](#the-steps) (Application steps)

**Parent metric ids**:
- [metric-docs-and-templates](../RECORDS.md#metric-docs-and-templates) (Guidance sufficiency)

**Expiration**: Results expire when the steps or their order change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
