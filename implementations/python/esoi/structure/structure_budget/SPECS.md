# Specifications of structure_budget

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../SPECS.md#structure)

## Problems

### prob-structure-costs-more-than-it-returns

<!-- esoi-base: name=0a3c0fc0 description=636f7a57 who_has_it=8bd60a63 significance=bd72156a impediment=13f9878d constraints=ef080287 workarounds=a7e154de solution_ids=4df95d9c ideal_ids=7c87f20e parent_problem_ids=db1e4c34 -->

**Name:** Structure costs more than it returns

**Description:** Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.

**Who has it:** Contributors to an intent, and the intent owner who weighs what its structure is worth.

**Significance:** On one extreme, structure grows until it is bypassed, satisfied in appearance only, or abandoned, and all its benefit is lost; on the other extreme, structure is kept so thin that each contribution starts over and what was learned is not retained.

**Impediment:** The return of structure arrives later and is spread across many, while its cost is paid now by whoever makes a change.

**Constraints:** Keep the cost of structure in proportion to the size and stakes of a change. Weigh each element of structure by what it returns within the timeframe currently prioritized. Remove what no longer returns its cost.

**Workarounds:** Keeping conventions light, making structure optional, and granting exceptions case by case.

**Solution ids:**
- [structure-budget](#structure-budget) (Structure weighing)

**Ideal ids:**
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)

**Parent problem ids:**
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### prob-rules-unjustified

<!-- esoi-base: name=bda3263b description=8bf4b3d0 who_has_it=f4ea18c9 significance=4cba7d46 impediment=87f5a4ee constraints=953e4284 workarounds=b2ea4ab4 solution_ids=4df95d9c ideal_ids=34264c19 parent_problem_ids=887459ad -->

**Name:** Rules unjustified

**Description:** A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.

**Who has it:** Those who decide whether to keep, change or remove a rule, and all who must satisfy it meanwhile.

**Significance:** On one extreme, rules only accumulate, and each one that no longer prevents a mistake is pure cost on every change; on the other extreme, a rule whose reason is forgotten is removed or waived, and the mistake it prevented returns.

**Impediment:** The reason for a rule lives with whoever wrote it, and what a rule prevents is, by its own success, not seen.

**Constraints:** State with every rule the mistake it prevents. Keep evidence of what each rule still prevents. Show whoever decides which rules no longer prevent a mistake.

**Workarounds:** Comments beside a rule, asking its author, and periodic review of all rules.

**Solution ids:**
- [structure-budget](#structure-budget) (Structure weighing)

**Ideal ids:**
- [ideal-rules-earn-their-place](#ideal-rules-earn-their-place) (Justified rules)

**Parent problem ids:**
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-proportionate-structure

<!-- esoi-base: name=da048c5d principle=385c49f3 state_description=3b3ed60b hints_of_measurement=48afdfc4 problem_ids=887459ad solution_ids=4df95d9c parent_ideal_ids=82e33341 -->

**Name:** Proportionate structure

**Principle:** Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.

**State description:** I walk around a building that is being raised. Scaffolding stands only against the wall where masons are working today; yesterday's wall is bare and finished. A mason hands up a single brick, and nobody stops to sign for it. At the corner, where an arch will carry the whole upper floor, the timber frame is thick, and three people check it before the keystone goes in. I ask the foreman about a brace leaning unused by the gate. He says it held the arch last month, and has it carried away while we talk. When I leave, I notice I have been looking at the building the whole time, not the scaffolding.

**Hints of measurement:** The resources that structure adds to a change stay proportionate to the size and stakes of the change and below what the structure returns, while the share of structure that is bypassed or satisfied in appearance only declines toward none.

**Problem ids:**
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

**Solution ids:**
- [structure-budget](#structure-budget) (Structure weighing)

**Parent ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

### ideal-rules-earn-their-place

<!-- esoi-base: name=b0d467b4 principle=1138f2c1 state_description=383d561d hints_of_measurement=e7ace8d0 problem_ids=e224bda9 solution_ids=4df95d9c parent_ideal_ids=7c87f20e -->

**Name:** Justified rules

**Principle:** A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.

**State description:** I drive a coast road where every sign makes sense to me. Below each one a small plate tells what happened here: the bend where a truck went over, the crossing where the fog gathers. I slow down. Around the next headland I pass a bare post. The narrow tunnel it warned of was widened years ago, and someone took the sign down. There are few signs on this road, and I read every one of them.

**Hints of measurement:** The share of rules that state the mistake they prevent approaches one, and the time a rule remains in force after its mistake can no longer happen declines toward none, while mistakes that return after a rule is removed stay at none.

**Problem ids:**
- [prob-rules-unjustified](#prob-rules-unjustified) (Rules unjustified)

**Solution ids:**
- [structure-budget](#structure-budget) (Structure weighing)

**Parent ideal ids:**
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)

## Solutions

### structure-budget

<!-- esoi-base: name=c592e751 approach=f5d8ef84 purpose=e37f5baf description=61ced4ab out_of_scope=3c0dee40 measures_of_success=9362e9a1 milestones=0955471e knowledge=38aa1982 parameters=903ea500 inputs=0c4b1a00 outputs=0a0a8b0c effects=903ea500 application_question=dc7451b9 problem_ids=2846c229 ideal_ids=1c76de9e metric_ids=2714b0ba interface_name=9fcbbb79 implementations=3af3e5bd selected=7d26866f authoritative_metric_id=2714b0ba delegates_to=a5ee610b change_driver=f0371d4d milestones_sentence=936e34fa -->

> Chosen now: [Written weighing rule](#structure-budgetwritten-weighing-rule) (it is the one selected).

**Name:** Structure weighing

**Approach:** Admit each element of structure with the mistake or opportunity that justifies it, weigh what the structure costs each change against what it prevents or opens up, and remove what no longer returns its cost.

**Purpose:** Keep a structure worth more than it costs those who contribute to it.

**Description:** Structure is an implementation of a solution, with advantages and disadvantages like any other, and it is applied only where its advantages outweigh its disadvantages for the purpose at hand. Each element of structure (a rule, a specification, a sub-intent) is admitted with the mistake it prevents or the opportunity it opens, weighed against what it costs every change within the timeframe currently prioritized. What it prevents or opens is kept as evidence, so an element that has stopped returning its cost is seen and removed. A structure therefore grows where it pays and shrinks where it does not, and those who contribute experience it as help and not as a toll.

**Out of scope:** The worth of what a structure holds; only the structure's own cost and return are weighed. It's also not a ceiling: where more structure returns its cost, more is admitted.

**Measures of success:** The value a structure returns to an intent for the resources it adds to each change.

**Milestones [human]:**
- tier-structure-return [metric=metric-structure-cost-against-catches@tier-2]
  - **Sentence:** Tier 2 of Structure return for cost passes: every rule of 1 intent's structure states the mistake that justifies it, and the rules and exceptions the structure carries are counted.
- element-structure-reported
  - **Sentence:** Each element of a structure is reported with whether it returns its cost, in place of a count of rules and exceptions alone.
- tier-passes-over [metric=metric-structure-cost-against-catches@tier-3]
  - **Sentence:** Tier 3 passes: over 30 consecutive changes to 1 intent, what the structure prevented is worth more than what it added, as the intent's owner estimates.
- tier-passes-same [metric=metric-structure-cost-against-catches@tier-4]
  - **Sentence:** Tier 4 passes: the same holds in each of 3 diverse intents.
- final-tier-humans [metric=metric-structure-cost-against-catches@tier-final]
  - **Sentence:** The final tier: all of 7 humans who contribute to an intent indicate that its structure returns more than it costs them, and any element one of them found not worth its cost has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- Rules and process beyond what a project's risk warrants cost more than they return, so the amount of structure is balanced against the risk at hand. *(theory; Boehm and Turner, Balancing Agility and Discipline, 2003)* <!-- k-structure-budget-1 -->
- A rule whose reason is unknown should not be removed until the reason is found, so the reason is kept with the rule. *(perspective; Chesterton's fence: Chesterton, The Thing, 1929)* <!-- k-structure-budget-2 -->
- A warning that fires often without consequence is soon ignored, so rules that prevent no mistake weaken the ones that do. *(evidence; Alert fatigue: Ancker et al., Effects of Workload, Work Complexity, and Repeated Alerts on Alert Fatigue in a Clinical Decision Support System, 2017)* <!-- k-structure-budget-3 -->
- Structural solutions are applied only where the disadvantages of the particular structure don't outweigh the advantages for its purpose and niche. *(assumption; Chosen by the author; principle 9 in the skill)* <!-- k-structure-budget-4 -->

**Parameters:** None.

**Inputs:** The elements of a structure, what each costs a change, and the mistakes each has prevented.

**Outputs:** For each element, whether it returns its cost, and the elements that no longer do.

**Effects:** None.

**Application question:** What elements of your structure do you want weighed, and what has each cost and prevented?

**Problem ids:**
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)
- [prob-rules-unjustified](#prob-rules-unjustified) (Rules unjustified)

**Ideal ids:**
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)
- [ideal-rules-earn-their-place](#ideal-rules-earn-their-place) (Justified rules)

**Metric ids:**
- [metric-structure-cost-against-catches](#metric-for-structure-weighing)

**Interface name:** StructureBudgeting

**Implementations:**
- [written-weighing-rule](#structure-budgetwritten-weighing-rule) (Written weighing rule)
- [measured-cost-and-catches](#structure-budgetmeasured-cost-and-catches) (Measured cost and prevention)

**Selected:** [written-weighing-rule](#structure-budgetwritten-weighing-rule) (Written weighing rule)

**Authoritative metric id:** [metric-structure-cost-against-catches](#metric-for-structure-weighing)

**Delegates to:**
- [structure-check](../structure_check/SPECS.md#structure-check) (Structure check)

**Change driver:** the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-structure-cost-against-catches

<!-- esoi-base: name=78af7e29 approach=95ccc17e purpose=dd6210ab description=095a1ec5 measures_of_success=3928d6ec milestones=e8651f6b limitations=f3048974 application_question=297b672c milestones_sentence=257a2395 -->

> No implementation is selected yet.

**Name:** Structure return for cost

**Approach:** Set the owner's estimate of what prevented mistakes would have cost and what opened opportunities are worth against what the structure added to the changes made over the same period, in one unit of resources.

**Purpose:** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

**Description:** A structure that costs more than it returns will be dropped, yet what it returns, the mistakes it prevented and the opportunities it opened, is seldom counted against what it cost on each change. The owner's estimate of what those mistakes would have cost and what the opportunities were worth is set against what the structure added to the changes made over the same period, in one unit of resources, so a structure is kept for what it returns and not for how much it checks.

**Measures of success:** The average ratio of return to cost over intents above 1, and an owner who reads the mistakes prevented agreeing that each would have happened.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a mistake prevented, an opportunity opened and a cost added is written so that two estimators give the same figures for one recorded period.
- one-intent-estimated
  - **Sentence:** One intent's owner estimates the return of its structure and what it added to its changes over one period, and the ratio is recorded.
- three-intents-estimated
  - **Sentence:** Three intents are estimated in the same way and the average ratio is above 1.
- people-confirm
  - **Sentence:** Seven people say, from the kept record, that the mistakes counted as prevented would have happened and the costs counted were spent.

**Limitations:** What a prevented mistake would have cost is an estimate, so the metric inherits the judgement of whoever estimates it. A mistake that a rule deterred from being attempted is not seen. Returns of structure other than prevented mistakes, such as understanding, are not counted.

**Application question:** Which period and which changes are counted, and in which unit of resources are the return and the cost stated?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### structure-budget:written-weighing-rule

<!-- esoi-base: name=ee2a5862 description=6681191c advantages=fd663111 disadvantages=061dbd34 artifacts=6aebb3bf solution_id=4df95d9c uses_solution_ids=a5ee610b -->

**Name:** Written weighing rule

**Description:** A written rule of judgement, applied by whoever proposes an element of structure: before a rule, a specification or a sub-intent is added, its cost to build and to keep is weighed against what it would prevent or open up before the next highest priority milestone, and it is weighed again at each milestone. A count of the rules and exceptions the structure carries, and how that count has moved, informs the judgement.

**Advantages:** Because it is a judgement in words, it applies to any intent, technical or not, and costs nothing to begin. Because a person or an AI weighs each case, it accounts for value that no measurement captures.

**Disadvantages:** It depends on being remembered and applied honestly, at the moment when adding structure feels most justified. What the structure costs and prevents is estimated, never observed, so an element that stopped paying can stay unnoticed.

**Artifacts:**
- [implementations/python/esoi/structure/structure_budget/interface.py::WrittenWeighingRule](interface.py) | the entry that counts the rules and exceptions a structure carries
- The explanation page when-to-create-a-sub-intent | the written rule of weighing
- The explanation page extend-before-adding-a-solution | the test a new solution must pass

**Solution id:** [structure-budget](#structure-budget) (Structure weighing)

**Uses solution ids:**
- [structure-check](../structure_check/SPECS.md#structure-check) (Structure check)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### structure-budget:measured-cost-and-catches

<!-- esoi-base: name=c2000625 description=2b6d6797 advantages=0f34fd7c disadvantages=1cc778c5 solution_id=4df95d9c -->

**Name:** Measured cost and prevention

**Description:** What the structure adds to each change, in time and in work, is noted as changes are made, together with each mistake an element of structure prevented. Elements that prevented no mistake over a chosen period are proposed for removal, with the evidence, to the intent owner.

**Advantages:** Because cost and prevention are observed and not estimated, the decision to keep or remove an element rests on evidence, and an element that stopped paying cannot stay unnoticed. Because proposals arrive unasked, pruning does not wait for someone to remember it.

**Disadvantages:** It needs a history of what was prevented before it can say anything, and keeping that history itself adds to every change. A rule that deters a mistake from being attempted prevents it invisibly and would look idle. It measures what is countable, which is not all that structure returns.

**Solution id:** [structure-budget](#structure-budget) (Structure weighing)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Structure weighing

<!-- esoi-base: purpose=c99b9d20 cascading_conditionals=2f788a5b expiration=e30ca70f solution_ids=4df95d9c measuring_solution_ids=aea2e8aa parent_metric_ids=3845908f cascading_conditionals_instruction=da0b4a5f cascading_conditionals_pass=07a95f78 cascading_conditionals_when=cf21df2a -->

**Metric id:** metric-structure-cost-against-catches · **Measures:** [structure-budget](#structure-budget)

> **Formula:** The intent owner's estimate of what the mistakes a structure prevented would have cost and what the opportunities it opened were worth, divided by what the structure added to the changes made over...

**Formula:**

> **Measured by:**
>
> - **Structure return for cost** ([measure-structure-cost-against-catches](#measure-structure-cost-against-catches)): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

**Purpose:** The intent owner's estimate of what the mistakes a structure prevented would have cost and what the opportunities it opened were worth, divided by what the structure added to the changes made over the same period, both in the same unit of resources, averaged over all intents evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would make a structure return more to those who contribute to an intent than it costs them on each change, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every rule of the structure states the mistake that justifies it, and that the rules and exceptions the structure carries are counted.
  - **Pass:** All pass.
  - **When:** After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** Over thirty consecutive changes to one intent, what its structure added to each change and each mistake it prevented are noted, and the intent owner estimates what each prevented mistake would have cost.
  - **Pass:** The value is above one: the structure returned more than it cost.
  - **When:** After the form tier passes.
- three-intents [sample=sample:3 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction:** The same is done over thirty changes in each of three diverse intents, stopping at the first failure.
  - **Pass:** All are above one.
  - **When:** After one intent passes.
- seven-people [sample=sample:7 | real=yes | tier=final | by=human]
  - **Instruction:** Seven people who contribute to an intent indicate whether its structure returns more than it costs them; any element one of them found not worth its cost is addressed and re-evaluated with the same person where available.
  - **When:** After three intents pass.

**Expiration:** Results expire when elements are added to or removed from the structure measured; a tier's result otherwise stands.

**Solution ids:**
- [structure-budget](#structure-budget) (Structure weighing)

**Measuring solution ids:**
- [measure-structure-cost-against-catches](#measure-structure-cost-against-catches) (Structure return for cost)

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-evolvable-structure)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Run policy ids.
