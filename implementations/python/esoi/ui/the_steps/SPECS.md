# Specifications of the_steps

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../SPECS.md#ui)

## Problems

### prob-no-order-to-follow

<!-- esoi-base: name=5161d148 description=c9577597 who_has_it=56d8e985 significance=97ac054a impediment=702d4c56 constraints=0efc30a7 workarounds=1d47baea solution_ids=477f4e0c ideal_ids=c97a8476 parent_problem_ids=1749fd6d -->

**Name:** No order to follow

**Description:** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

**Who has it:** The people and AI who apply ESOI, newly or under pressure of time.

**Significance:** On one extreme, work stalls on what to do first; on the other extreme, building begins before what is best has been defined, and what is built is measured by whatever it happens to do well.

**Impediment:** The work is a network and not a line, so any order simplifies it. The depth that suits a small task differs from what a large one needs, and the steps most easily omitted are those whose value appears only later.

**Constraints:** Make the next step evident at every point, from the first step to the return after a change. Place what addresses the greatest risks where it can't be passed over. Scale to the size of the work, so a small task stays small. Make evident where a person is needed. Evolve as ESOI evolves.

**Workarounds:** Proceeding in whatever order one's own judgement suggests, checklists, methodologies of project management and design, imitating an earlier project, and asking someone experienced what comes next.

**Solution ids:**
- [the-steps](#the-steps) (Follow application steps)
- [start-where-owner-is](../start_where_owner_is/SPECS.md#start-where-owner-is) (Start where the owner is)
- [specify-integrated-self](../start_where_owner_is/SPECS.md#specify-integrated-self) (Specify an integrated self)

**Ideal ids:**
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Parent problem ids:**
- [prob-others-cannot-adopt](../../standards/the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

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
- [the-steps](#the-steps) (Follow application steps)

**Parent ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

## Solutions

### the-steps

<!-- esoi-base: name=55b86b06 approach=c98bc988 purpose=c342a2b5 description=bb772742 out_of_scope=22f2d60d measures_of_success=c1949ea3 milestones=13bcffd4 knowledge=e00c0c64 parameters=7ebc3661 inputs=90664407 outputs=d6cb1b5b effects=93708b94 usage_notes=a849414b application_question=8de3f25f problem_ids=ec698463 ideal_ids=c97a8476 metric_ids=847a20fa interface_name=ff63a2fe implementations=e3c582ba selected=bdc9407c authoritative_metric_id=847a20fa milestones_sentence=81ddfc06 -->

> Chosen now: [Complete Ordered Steps](#the-stepsesoi-steps) (it is the one selected).

**Name:** Follow application steps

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
- The steps are composed of solutions: Learn ESOI when a topic is needed and the person lacks it; per intent Define the intent (draft and ask) and the Specify loop, in which each iteration decides what is next to specify, does only that step (Brainstorm specifications for one-liners, Write specifications for full fields of what the owner kept) and takes the owner's feedback on just that output, until the owner confirms the whole set; with the metrics found or created from each solution's measures of success inside Brainstorm specifications and combined by Write specifications, the owner's feedback at the end of every iteration, and then Write the implementations for the intent's next milestone, not part of the specification loop, with the order derived from each solution's inputs and outputs. Building, measuring, selecting, improving and retiring are covered by Measure implementations on real cases, Promote the best implementation and Explore alternatives. Not made steps, by decision: a separate coverage step, a separate difficulties step, checking the metric (which belongs to the foundational measures), reviewing from other perspectives (done by applying Measure perspective coverage and the other foundational measures) and routing a change (which follows from dependency, with Reuse unchanged outputs and Verify dependent systems). *(assumption; person:Joshua Mathias, 2026-12-18, in chat, confirmed the list; the same day he decided to fold writing the problems, ideals and solutions into Write specifications.)* <!-- k-the-steps-4 -->

**Parameters:** work_size (The size of the work, which sets the depth of each step)

**Inputs:** intent_or_change (An intent, or a change to one)

**Outputs:** next_step (The next step, until the intent is specified, built, measured and its best implementation selected)

**Effects:** writes_specifications_only (None beyond the specifications written by following it)

**Usage notes:** Learn ESOI whenever a topic is needed and the context-sufficiency judge says the person lacks it, and for each intent Define the intent and then run the Specify loop, in which each iteration decides what is next to specify from the current state (one-liners for the problems, one-liners for the ideals, full fields for the kept problems, one-liners for the solutions with the purposes of their measures, full fields for the kept solutions, or a revision the owner asked for), does only that step, and then takes the owner's feedback on just that output, so the next iteration starts from what the owner said; the loop ends when the owner confirms the whole set, the order is not fixed (solutions found can send it back to the problems) and specifications the owner already wrote are skipped. Once the specifications are confirmed, Write the implementations for the intent's next milestone across all its solutions, which is not part of the loop that writes the specifications: each step's outputs are the next step's inputs, and each solution's metric is written, from the metric solutions found or created for its measures of success, before the implementations so that best is decided before anything is built to win it. Building, measuring, selecting, improving and retiring are carried out by measuring implementations on real cases, promoting the best implementation and exploring alternatives. On a change, what depends on a solution is found from its dependencies: unchanged outputs are reused and dependent systems are verified, so a change returns to the step whose outputs it alters and no further, and what reuse finds while specifying can return the work to an earlier type. Define the intent and the ideals of Write specifications are for the owner: an AI drafts them and asks, and the owner's feedback at the end of every iteration is one reused solution (Review intents with their results presents the output, and Correct specifications in place applies what the owner changes). The steps are their author's text and change at their source.

**Application question:** How big is this piece of work, and how carefully should it be done?

**Problem ids:**
- [prob-no-order-to-follow](#prob-no-order-to-follow) (No order to follow)

**Ideal ids:**
- [ideal-followable-process](#ideal-followable-process) (Evident next step)

**Metric ids:**
- [metric-steps-followed](#metric-for-follow-application-steps)

**Interface name:** TheSteps

**Implementations:**
- [esoi-steps](#the-stepsesoi-steps) (Complete Ordered Steps)
- [board-checklist](#the-stepsboard-checklist) (Project Documentation Checklist)
- [ahohs-solution-calls](#the-stepsahohs-solution-calls) (Every Operation as a Solution Call (AI Hub of Hubs Structure))

**Selected:** [esoi-steps](#the-stepsesoi-steps) (Complete Ordered Steps)

**Authoritative metric id:** [metric-steps-followed](#metric-for-follow-application-steps)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### the-steps:esoi-steps

<!-- esoi-base: name=fc831a51 description=fbcaaed2 advantages=c7b95f6c disadvantages=a7b59785 artifacts=49587713 solution_id=3def7e2c uses_solution_ids=a922c463 -->

**Name:** Complete Ordered Steps

**Description:** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions whose inputs and outputs connect, and the specifying is a loop and not a fixed sequence. Learn ESOI runs when a topic is needed and the context-sufficiency judge says the person lacks it, with that topic as its input and a short explanation of it as its output. For each intent, Define the intent gives the intent that the Specify loop reads. Each iteration of the loop first decides what is next to specify from the current state (no existing solution does this, since Work toward the next milestone directs work to a solution's next milestone and not what to specify next, so the composition does it). It then does only that step: Brainstorm specifications gives one-liners for a type, marking each reused, applied or new, and for solutions the one-line purposes of their measures; or Write specifications gives full fields, only for the one-liners the owner kept and only for the new ones, and links them. Last, the owner gives feedback on just that output, through Review intents with their results and Correct specifications in place. The next iteration starts from what the owner said. What reuse finds, such as an existing solution's own problems and ideals or a need already met, can send the work back to an earlier type, and specifications the owner already wrote are skipped. The loop ends when the owner confirms the whole set. Perspectives enter through the metrics, by applying Measure perspective coverage, and not as a step. For the solutions, Brainstorm specifications also breaks each solution's measures of success into purposes and finds, applies or creates a metric solution for each, and Write specifications combines them into the solution's metric. Write the implementations then runs for the intent's next milestone across all its solutions, reading each solution and its metric; it is not part of the loop that writes the specifications. The steps are the readable form of those solutions.

**Advantages:** Because every principle has a step, nothing the framework asks for depends on memory, and what is best is defined before anything is built. Because each step is sized to the work, one order serves a small change and a large project. Because the first pass ends in a measured choice, a newcomer experiences the whole loop before investing in any part of it.

**Disadvantages:** Its length asks more reading than a small task appears to deserve, so it depends on the reader sizing each step instead of skipping it. More steps mean more places where the order can fall out of step with the framework as it evolves.

**Artifacts:**
- [implementations/python/esoi/ui/the_steps/interface.py::EsoiSteps](interface.py)
- [skill/evolvable-structure/steps.md](../../../../../skill/evolvable-structure/steps.md) | the steps, as their author states them
- [docs/how-to/apply-by-hand.md](../../../../../docs/how-to/apply-by-hand.md) | the first pass of about an hour

**Solution id:** [the-steps](#the-steps) (Follow application steps)

**Uses solution ids:**
- [skill-distribution](../../structure/skill_distribution/SPECS.md#skill-distribution) (Distribute guidance)
- [learn-esoi](learn_esoi/SPECS.md#learn-esoi) (Learn ESOI)
- [define-intent](define_the_intent/SPECS.md#define-intent) (Define the intent)
- [brainstorm-specifications](../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specifications) (Brainstorm specifications)
- [specification-writing](../../understanding/specification_writing/SPECS.md#specification-writing) (Write specifications)
- [review-tracker](../../understanding/review_tracker/SPECS.md#review-tracker) (Review intents with their results)
- [specification-correction](../../understanding/specification_correction/SPECS.md#specification-correction) (Correct specifications in place)
- [write-implementations](write_the_implementations/SPECS.md#write-implementations) (Write the implementations)
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### the-steps:ahohs-solution-calls

<!-- esoi-base: name=ba9ca2b0 description=2a2a4183 advantages=4ec7310c disadvantages=4edc86ae artifacts=288ef95c solution_id=3def7e2c -->

**Name:** Every Operation as a Solution Call (AI Hub of Hubs Structure)

**Description:** Where the AI hub of hubs structure (AHOHS) is installed, every operation an AI performs is a call of a solution through its one front door, run(solution, inputs): reading or editing a file, searching the web, asking a model, delegating work, creating a card. The order of application is the order of those calls, and each next call is found from the solution's application question, so the AI enters only the parameters and inputs the solution's interface lists. What the operation does is the selected implementation's, chosen by the solution's metric. Specification search ranks the solutions that bear on a step with the hub's ranking by the similarity of problems and then ideals, and a step with no solution yet is reported as pending and never made up.

**Advantages:** Because every operation is a solution call, no step can skip the structure: each has an interface, a metric and a selected implementation, and improving an implementation improves every caller. Because the AI enters only parameters and inputs, the same step is the same call for any AI. Because a missing solution is reported as pending, the gap shows where the next solution is needed.

**Disadvantages:** Only an operation that has a solution can be called, and the hub holds solutions for a part of what an AI does, so the rest is pending until a solution is written. Each call adds an interface layer, so a trivial operation costs more than doing it directly. It is a specification only: no measurement of whether AIs complete the steps without help has been run for it.

**Artifacts:**
- ai-hub-of-hubs-structure:hubofhubs/api.py::run | the one front door through which every operation is a solution call

**Solution id:** [the-steps](#the-steps) (Follow application steps)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### the-steps:board-checklist

<!-- esoi-base: name=19b4723a description=94d94f2a advantages=0a0d75d0 disadvantages=b167df36 solution_id=3def7e2c baseline=d824a183 -->

**Name:** Project Documentation Checklist

**Description:** A checklist of eighteen short items kept beside the work it documents, from purpose, audience and problems through knowledge and ideals to implementations, better alternatives and continued improvement.

**Advantages:** Because it's short and sits beside the work, it is consulted while working and completed in one sitting.

**Disadvantages:** It has no item for verifying that a metric tells good from bad before trusting it, for other perspectives, for a baseline, for a recorded selection, or for retiring what no longer serves. Its items weigh the same, so it doesn't say which may be brief for a small task.

**Solution id:** [the-steps](#the-steps) (Follow application steps)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Follow application steps

<!-- esoi-base: purpose=eb4a4c12 cascading_conditionals=d798e2e6 formula=b520127e expiration=f3dd7954 solution_ids=3def7e2c measuring_solution_ids=07820649 parent_metric_ids=51b8749b cascading_conditionals_instruction=e84b9e72 cascading_conditionals_rating=a8799cf2 cascading_conditionals_pass=225f40f9 cascading_conditionals_when=9b4b6df6 -->

**Metric id:** metric-steps-followed · **Measures:** [the-steps](#the-steps)

**Formula:** [(measure-steps-followed, 1)]

> **Measured by:**
>
> - **Measure steps followed** ([measure-steps-followed](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed)): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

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
- [the-steps](#the-steps) (Follow application steps)

**Measuring solution ids:**
- [measure-steps-followed](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed) (Measure steps followed)

**Parent metric ids:**
- [metric-docs-and-templates](../../standards/the_standard/SPECS.md#metric-for-convey-framework-guidance)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Run policy ids.
