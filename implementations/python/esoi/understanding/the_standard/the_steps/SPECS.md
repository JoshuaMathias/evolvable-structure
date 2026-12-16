# Specifications of the_steps

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../SPECS.md#understanding)

## Problems

### prob-no-order-to-follow

<!-- esoi-base: name=5161d148 description=c9577597 who_has_it=56d8e985 significance=97ac054a impediment=702d4c56 constraints=0efc30a7 workarounds=1d47baea solution_ids=3def7e2c ideal_ids=c97a8476 parent_problem_ids=1749fd6d -->

**Name:** No order to follow

**Description:** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

**Who has it:** The people and AI who apply ESOI, newly or under pressure of time.

**Significance:** On one extreme, work stalls on what to do first; on the other extreme, building begins before what is best has been defined, and what is built is measured by whatever it happens to do well.

**Impediment:** The work is a network and not a line, so any order simplifies it. The depth that suits a small task differs from what a large one needs, and the steps most easily omitted are those whose value appears only later.

**Constraints:** Make the next step evident at every point, from the first step to the return after a change. Place what addresses the greatest risks where it can't be passed over. Scale to the size of the work, so a small task stays small. Make evident where a person is needed. Evolve as ESOI evolves.

**Workarounds:** Proceeding in whatever order one's own judgement suggests, checklists, methodologies of project management and design, imitating an earlier project, and asking someone experienced what comes next.

**Solution ids:**
- [the-steps](#the-steps) (Application steps)

**Ideal ids:**
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Parent problem ids:**
- [prob-others-cannot-adopt](../SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-followable-process

<!-- esoi-base: name=618c896c principle=c14eb49e state_description=2dd8b228 hints_of_measurement=8466a404 problem_ids=ec698463 solution_ids=3def7e2c parent_ideal_ids=82e33341 -->

**Name:** Evident next step

**Principle:** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.

**State description:** I enter a tower with no lamp and begin to climb. As my foot leaves each stair, the next one lights, and only that one, so I don't stop to wonder where to step. Some stairs are marked with a hand, and there I wait until someone joins me before going on. On a short errand, three stairs take me where I need to be. On a long one, a window shows me that something outside has changed, and a landing I passed earlier lights again below me. I walk back down to it without hesitation, and from there the stairs light upward as before. At the top I look down the whole stair. I skipped none of it, and can't recall deciding to take any single step.

**Hints of measurement:** The share of steps omitted without a stated reason, and the number of times those applying the framework have to ask what comes next, both decline toward none across work of differing size, while the applications that result are correct.

**Problem ids:**
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Solution ids:**
- [the-steps](#the-steps) (Application steps)

**Parent ideal ids:**
- [ideal-adoptable-structure](../../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

## Solutions

### the-steps

<!-- esoi-base: name=b3ad61ea approach=c98bc988 purpose=c342a2b5 description=bb772742 out_of_scope=22f2d60d measures_of_success=c1949ea3 milestones=13bcffd4 knowledge=c5a65c7d parameters=1805c804 inputs=bb3092c5 outputs=91ab4d96 effects=bcb3568c usage_notes=1fc8347a application_question=53a3aced problem_ids=ec698463 ideal_ids=c97a8476 metric_ids=847a20fa interface_name=ff63a2fe implementations=e6120f8a selected=bdc9407c authoritative_metric_id=847a20fa delegates_to=bab5b2e1 change_driver=59e094f3 milestones_sentence=81ddfc06 -->

> Chosen now: [Complete ordered steps](#the-stepsesoi-steps) (it is the one selected).

**Name:** Application steps

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Purpose:** Guide anyone applying ESOI to their next step.

**Description:** ESOI's parts bring their benefits only when each is applied where it can still shape what follows. One stated order leads from the purpose of the work, to what would be best, to how it is built and measured, so the next step is evident at every point and no one stalls on where to begin. Each step is sized to the work, a sentence for a small change and a full specification for a project, so the order costs less than it returns. The steps where a person's judgement is needed are marked, and all others proceed without waiting. Because the work is a network and not a line, the order also names where to return when something changes. The order is applied to itself: each time it is followed, whatever confused or was omitted improves it.

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

**Measures of success:** The share of an order's steps, including the return after a change, that those applying ESOI complete without help, in applications that are correct.

**Milestones:**
- first-simulated-ais
  - **Sentence:** 5 simulated AIs of Steps followed, applying ESOI to work of differing size, complete a greater share of the steps without help, with a correct application resulting, than with the best available baseline order.
- tier-passes-do [metric=metric-steps-followed@tier-4]
  - **Sentence:** Tier 4 passes: all 30 do the same.
- final-tier-people [metric=metric-steps-followed@tier-final]
  - **Sentence:** The final tier: all of 5 people do the same on work of their own, and each step one of them omitted or asked about has improved the order and been re-evaluated with the same person where available.

**Knowledge:**
- A short list of the steps most easily omitted prevents failures that expertise alone does not, so the steps that address the greatest risks are stated and not left to memory. *(evidence; Haynes et al., A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population, 2009; Gawande, The Checklist Manifesto, 2009)* <!-- k-the-steps-1 -->
- The order grew from a checklist the author used to document projects, which showed that a stated order is followed and that steps for verifying a metric, other perspectives and retirement were missing. *(evidence; The author's project documentation checklist of 2020, kept among the sources of the skill)* <!-- k-the-steps-2 -->
- Work that begins from its purpose keeps later choices of what and how accountable to that purpose, so the order runs from the purpose of the work, to what would be best, to how it is built. *(perspective; Sinek, Start with Why, 2009)* <!-- k-the-steps-3 -->

**Parameters:** The size of the work, which sets the depth of each step.

**Inputs:** An intent, or a change to one

**Outputs:** The next step, until the intent is specified, built, measured and its best implementation selected

**Effects:** None beyond the specifications written by following it.

**Usage notes:** Follow the order from its first step on new work, and from the step it names on a change. The steps are their author's text: they change at their source and reach others with the rest of the guidance.

**Application question:** What intent or change are you starting, and how large is the work?

**Problem ids:**
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Ideal ids:**
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Metric ids:**
- [metric-steps-followed](#metric-for-application-steps)

**Interface name:** TheSteps

**Implementations:**
- [esoi-steps](#the-stepsesoi-steps) (Complete ordered steps)
- [board-checklist](#the-stepsboard-checklist) (Project documentation checklist)

**Selected:** [esoi-steps](#the-stepsesoi-steps) (Complete ordered steps)

**Authoritative metric id:** [metric-steps-followed](#metric-for-application-steps)

**Delegates to:**
- [the-standard](../SPECS.md#the-standard) (Framework guidance)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-steps-followed

<!-- esoi-base: name=05b06ef4 approach=4af5c722 purpose=6d2e1104 description=b5a1dbe6 measures_of_success=90d92c97 milestones=86ddb8fa limitations=6d8a4f8f application_question=14318865 milestones_sentence=a22e5a29 -->

> No implementation is selected yet.

**Name:** Steps followed

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Description:** An order of steps helps only when whoever follows it knows the next step at every point and arrives at a correct application without help. Each person applies the standard through the order, with one change made partway, and the steps they complete without asking what comes next and without silently omitting one are counted, so an order that is short because it leaves out what the person needs does not look as good as one that carries them through.

**Measures of success:** The average share of steps completed over trials above that of the best available baseline order, and a second reader of the record counting the same steps completed.

**Milestones:**
- coverage-checked
  - **Sentence:** Every step of the order is either completed in a recorded trial or listed as not yet reached, and what counts as a silent omission is written so that two readers count the same ones.
- one-trial-followed
  - **Sentence:** One person applies the standard through the order with a change made partway, and the share of steps completed is recorded, zero if the application is not correct.
- thirty-trials-followed
  - **Sentence:** Thirty trials are followed in the same way and the average share is above that of the best available baseline order.
- people-confirm
  - **Sentence:** Five people who applied the standard say that the steps counted as completed are the steps they completed.

**Limitations:** A step completed is not a step done well: the quality of what each step produced is seen only in whether the whole application is correct. A simulated trial hesitates and omits differently from a person. An order with fewer steps has less to omit, which the metric could reward wrongly on work where a correct application comes easily. A correct application is judged by the form of what was specified and by one check of its metric, which is less than the intent owner judging it.

**Application question:** Which order of steps is followed, and which change is made partway?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### the-steps:esoi-steps

<!-- esoi-base: name=aa9b9033 description=b2c06faf advantages=c7b95f6c disadvantages=a7b59785 artifacts=d8490d02 solution_id=3def7e2c uses_solution_ids=d1dcadf0 -->

**Name:** Complete ordered steps

**Description:** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice.

**Advantages:** Because every principle has a step, nothing the framework asks for depends on memory, and what is best is defined before anything is built. Because each step is sized to the work, one order serves a small change and a large project. Because the first pass ends in a measured choice, a newcomer experiences the whole loop before investing in any part of it.

**Disadvantages:** Its length asks more reading than a small task appears to deserve, so it depends on the reader sizing each step instead of skipping it. More steps mean more places where the order can fall out of step with the framework as it evolves.

**Artifacts:**
- [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](interface.py)
- [skill/evolvable-structure/steps.md](../../../../../../skill/evolvable-structure/steps.md) | the steps, as their author states them
- [docs/how-to/apply-by-hand.md](../../../../../../docs/how-to/apply-by-hand.md) | the first pass of about an hour

**Solution id:** [the-steps](#the-steps) (Application steps)

**Uses solution ids:**
- [skill-distribution](../skill_distribution/SPECS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### the-steps:board-checklist

<!-- esoi-base: name=72e7dbba description=94d94f2a advantages=0a0d75d0 disadvantages=b167df36 solution_id=3def7e2c baseline=d824a183 -->

**Name:** Project documentation checklist

**Description:** A checklist of eighteen short items kept beside the work it documents, from purpose, audience and problems through knowledge and ideals to implementations, better alternatives and continued improvement.

**Advantages:** Because it's short and sits beside the work, it is consulted while working and completed in one sitting.

**Disadvantages:** It has no item for verifying that a metric tells good from bad before trusting it, for other perspectives, for a baseline, for a recorded selection, or for retiring what no longer serves. Its items weigh the same, so it doesn't say which may be brief for a small task.

**Solution id:** [the-steps](#the-steps) (Application steps)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Application steps

<!-- esoi-base: purpose=eb4a4c12 cascading_conditionals=d798e2e6 expiration=f3dd7954 solution_ids=3def7e2c measuring_solution_ids=07820649 parent_metric_ids=51b8749b cascading_conditionals_instruction=e84b9e72 cascading_conditionals_rating=a8799cf2 cascading_conditionals_pass=225f40f9 cascading_conditionals_when=9b4b6df6 -->

**Metric id:** metric-steps-followed · **Measures:** [the-steps](#the-steps)

> **Formula:** The average share of an order's steps that those applying ESOI complete without asking what comes next and without omitting one silently, over all trials evaluated.

**Formula:**

> **Measured by:**
>
> - **Steps followed** ([measure-steps-followed](#measure-steps-followed)): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Purpose:** The average share of an order's steps that those applying ESOI complete without asking what comes next and without omitting one silently, over all trials evaluated. Each trial includes one change made partway, and the step to return to counts among the steps; a trial whose application is not correct counts as zero.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let anyone applying ESOI know their next step at every point, and arrive at a correct application without help, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- coverage [sample=full | real=no | gate=all-pass | tier=2 | by=either]
  - **Instruction:** A review with no cost that every principle of the framework is carried out by at least one step, that the steps needing a person are marked, that defining what is best comes before building, and that a step to return to is named for each kind of change.
  - **Pass:** All four hold.
  - **When:** After the idea tier passes, and whenever the order or the principles change.
- one-trial [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI follows the order on one real piece of work, with one change to the intent introduced partway, noting each step as completed, omitted with a reason, omitted silently or asked about; the same is done with the best available baseline order.
  - **Rating:** An application is correct when ESOI's check of the form of specifications passes on what was specified, and the authoritative metric specified for the work rates a deliberately worse implementation lower than a better one.
  - **Pass:** The value is above the baseline's.
  - **When:** After the coverage tier passes.
- thirty-trials [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated AIs do the same on work of differing kind and size, stopping at the first failure, so the first five passing is reached on the way.
  - **Pass:** All are above their baseline.
  - **When:** After one trial passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people follow the order on work of their own; each step one of them omitted or asked about improves the order and is re-evaluated with the same person where available.
  - **When:** After thirty trials pass.

**Expiration:** Results expire when the steps or their order change; a tier's result otherwise stands.

**Solution ids:**
- [the-steps](#the-steps) (Application steps)

**Measuring solution ids:**
- [measure-steps-followed](#measure-steps-followed) (Steps followed)

**Parent metric ids:**
- [metric-docs-and-templates](../SPECS.md#metric-for-framework-guidance)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Run policy ids.
