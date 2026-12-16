# Specifications of alternative_exploration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../SPECS.md#optimization)

## Problems

### prob-alternatives-unconsidered

<!-- esoi-base: name=a05e1175 description=a7676c31 who_has_it=4c8e61e3 significance=71324aab impediment=da1b19f2 constraints=8f1cd6f3 workarounds=0acafa98 solution_ids=5ac77110 ideal_ids=161e6357 parent_problem_ids=aae851f8 -->

**Name:** Narrow exploration

**Description:** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

**Who has it:** Intent owners, and those who depend on their solutions.

**Significance:** On one extreme, optimization converges on the best of a few similar alternatives, and every later measurement refines a choice that was not the best available; on the other extreme, exploration without direction delays the decision and spends effort on alternatives that could not serve the solution's purpose.

**Impediment:** A contributor proposes from their own experience, and what lies outside it doesn't come to mind however carefully the known alternatives are compared.

**Constraints:** Draw alternatives from perspectives, fields and methods beyond those of the solution's contributors. Balance exploration against decision, so that an improvement already known is not delayed by it. Admit every alternative found to comparison on the solution's own metric, beginning with its least costly tier.

**Workarounds:** Contributors proposing what comes to mind, brainstorming, asking for a second opinion, reading what others have published, and trying whatever is newest.

**Solution ids:**
- [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### alternative-exploration

<!-- esoi-base: name=883439c9 approach=c61ffd3b purpose=aa0dfffc description=a2f57682 out_of_scope=e056fcd2 measures_of_success=8a960405 milestones=6616269a knowledge=1880c82d parameters=f3817021 inputs=6b4b5ac9 outputs=43a080a1 effects=54b89046 usage_notes=914c74ab application_question=daf50465 problem_ids=15ff88ec ideal_ids=161e6357 metric_ids=50d2e734 implementations=eba57543 selected=fad6827e parent_problem_ids=aae851f8 authoritative_metric_id=50d2e734 delegates_to=6cb60697 milestones_sentence=8d96f6b5 -->

> Chosen now: [Perspectives taken in turn](#alternative-explorationperspectives-in-turn) (it is the one selected).

**Name:** Alternative exploration

**Approach:** Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs.

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

**Description:** A solution can only be as good as the best alternative anyone thought to compare. Alternatives are sought systematically from a diversity of consideration and perspective: other fields, other methods, what others have already built, and the views of those who would choose differently. Each alternative found is specified as an idea and rated before anything is built, so considering widely costs little and only the promising are built and measured. Exploration is balanced against decision: an improvement already known is made first, and seeking continues only while another alternative is likely to gain more than delaying the decision costs.

**Out of scope:** Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.

**Measures of success:** The alternatives that exploration yields beyond those a solution's contributors had considered, and that pass the first tier of the solution's metric, for the effort spent exploring.

**Milestones:**
- check-no-cost
  - **Sentence:** A check with no cost finds that each alternative proposed is specified as an idea of its solution, with the perspective or source it came from, and was not already among the solution's implementations.
- simulated-ai-contributors
  - **Sentence:** For all of 7 simulated AI contributors, each exploring a different solution, the yield is above that of the best available baseline, the same contributors proposing what comes to mind.
- same-holds
  - **Sentence:** The same holds for all of 30.
- human-intent-owners
  - **Sentence:** For all of 3 human intent owners exploring a solution of their own, the yield is above the baseline's, counting only alternatives that were built, measured and determined best.

**Knowledge:**
- We don't know which perspective is best for a particular purpose, and perspectives are implementations, so alternatives are sought from many perspectives and compared by metric. *(assumption; Chosen by the author; principle 7 in the skill)* <!-- k-alternative-exploration-1 -->

**Parameters:** The perspectives to draw from, and the likely gain from a further alternative below which exploration stops.

**Inputs:** A solution's specification, its implementations and what is known of their results.

**Outputs:** Alternatives specified as ideas, each with the perspective it came from, ready to be rated on the solution's metric.

**Effects:** Adds each alternative found to the solution's specification as an idea.

**Usage notes:** `esoi admit SOLUTION NAME --why TEXT` registers an alternative as an idea of its solution, whichever way it was found.

**Application question:** What do you want more alternatives for, and whose points of view should they come from?

**Problem ids:**
- [prob-alternatives-unconsidered](#prob-alternatives-unconsidered) (Narrow exploration)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

**Metric ids:**
- [metric-exploration-yield](#metric-for-alternative-exploration)

**Implementations:**
- [perspectives-in-turn](#alternative-explorationperspectives-in-turn) (Perspectives taken in turn)
- [prior-work-search](#alternative-explorationprior-work-search) (Search of what others have built)

**Selected:** [perspectives-in-turn](#alternative-explorationperspectives-in-turn) (Perspectives taken in turn)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id:** [metric-exploration-yield](#metric-for-alternative-exploration)

**Delegates to:**
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [public-evidence](../when_metrics_are_run/public_evidence/SPECS.md#public-evidence) (Public evidence)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Interface name, Parent ideal ids, Governs metric ids, Change driver.

### measure-exploration-yield

<!-- esoi-base: name=5cf5ad3c approach=e2d7fb3d purpose=1fee3a04 description=d3610400 measures_of_success=e5e82f81 milestones=9d75cc5d limitations=d3b209ca application_question=9f726247 milestones_sentence=167d5e28 -->

> No implementation is selected yet.

**Name:** Exploration yield

**Approach:** Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring.

**Purpose:** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Description:** A solution improves by alternatives its contributors had not thought of, and exploring costs effort, so exploring is worth what it brings per unit of effort. The alternatives proposed that were not already implementations and that pass the first tier of the solution's metric are counted and divided by the effort spent finding them, so an explorer is judged by what passes a test and not by how many ideas were proposed.

**Measures of success:** The number of new alternatives passing the first tier per unit of effort, and the share of them that go on to pass the tiers beyond it.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a new alternative and as effort spent is written so that two counters give the same figures for one recorded exploration.
- one-solution-explored
  - **Sentence:** One solution is explored, and its new alternatives that pass the first tier are counted against the effort spent.
- thirty-solutions-explored
  - **Sentence:** Thirty solutions are explored and the yield per unit of effort is above that of the explorers' usual ways.
- owners-confirm
  - **Sentence:** Three owners say that the alternatives counted were ones they had not considered.

**Limitations:** It counts alternatives that pass a first tier, not those that prove best once built, so it can reward many plausible ideas over the one that matters. It can't see an alternative that no source of exploration reached. Effort is the explorer's own estimate, so an explorer who underestimates it raises the value.

**Application question:** Which sources explore the solution, and how is the effort spent counted?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### alternative-exploration:perspectives-in-turn

<!-- esoi-base: name=a6f24e53 description=49c4664a advantages=24a4c957 disadvantages=0f369bc9 solution_id=5ac77110 -->

**Name:** Perspectives taken in turn

**Description:** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.

**Advantages:** Because each perspective is taken up deliberately, it reaches alternatives that lie outside the experience of the solution's contributors, and because each is rated as an idea, considering many costs little.

**Disadvantages:** The alternatives found are bounded by the perspectives chosen, and choosing them well is itself a judgement. Many of the ideas it yields are implausible, and each still takes a rating to set aside.

**Solution id:** [alternative-exploration](#alternative-exploration) (Alternative exploration)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### alternative-exploration:prior-work-search

<!-- esoi-base: name=18fb53eb description=773f5798 advantages=76518b89 disadvantages=78b1665d solution_id=5ac77110 -->

**Name:** Search of what others have built

**Description:** For the purpose a solution serves, what others have published, built and measured is searched across the fields that meet a like problem, and each distinct way found is specified as an idea with its source.

**Advantages:** Because each alternative already exists somewhere, it arrives with evidence of how it has served others, and building it can start from what is published.

**Disadvantages:** It finds only what someone has already tried and described, so an alternative no one has built is out of its reach. What it finds is worded in the terms of another field, and recognizing a like problem under other words takes judgement.

**Solution id:** [alternative-exploration](#alternative-exploration) (Alternative exploration)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Alternative exploration

<!-- esoi-base: purpose=c586c792 cascading_conditionals=f339bfda expiration=8da02f3d solution_ids=5ac77110 measuring_solution_ids=63ca14df parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=b9be6461 cascading_conditionals_rating=50204f85 cascading_conditionals_pass=17f11b29 cascading_conditionals_when=faeca759 -->

**Metric id:** metric-exploration-yield · **Measures:** [alternative-exploration](#alternative-exploration)

> **Formula:** The number of alternatives proposed that were not already among the solution's implementations and that pass the first tier of the solution's metric, divided by the effort spent exploring.

**Formula:**

> **Measured by:**
>
> - **Exploration yield** ([measure-exploration-yield](#measure-exploration-yield)): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Purpose:** The number of alternatives proposed that were not already among the solution's implementations and that pass the first tier of the solution's metric, divided by the effort spent exploring.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers the default first-tier questions. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A review with no cost that each alternative the implementation proposed is specified as an idea of its solution, with the perspective or source it came from, and was not already among the solution's implementations.
  - **Pass:** All pass.
  - **When:** After the idea tier passes.
- one-solution [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** One simulated AI contributor, an AI acting as a contributor to one solution whose known alternatives are listed beforehand, explores that solution with the implementation and with the best available baseline.
  - **Rating:** An alternative counts when it was not among the solution's implementations beforehand and passes the first tier of the solution's metric. Effort is the explorer's own time and attention, as the explorer estimates it.
  - **Pass:** The value is above the baseline's.
  - **When:** After the form tier passes.
- thirty-solutions [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty diverse simulated AI contributors do the same, each on a different solution, stopping at the first failure, so the first seven passing is reached on the way.
  - **Rating:** An alternative counts when it was not among the solution's implementations beforehand and passes the first tier of the solution's metric. Effort is the explorer's own time and attention, as the explorer estimates it.
  - **Pass:** The value is above the baseline's for all thirty.
  - **When:** After one solution passes.
- three-owners [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction:** Three human intent owners each explore a solution of their own with the implementation and with the best available baseline, then build and measure the most promising alternatives that each yielded.
  - **Rating:** At this tier an alternative counts only when, once built and measured, the solution's metric determines it better than the implementation selected beforehand. Effort is the intent owner's own time and attention.
  - **When:** After thirty solutions pass, when intent owners with solutions of their own are available.

**Expiration:** Results expire when the way of exploring changes; a tier's result otherwise stands.

**Solution ids:**
- [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Measuring solution ids:**
- [measure-exploration-yield](#measure-exploration-yield) (Exploration yield)

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-pragmatic-optimization)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
