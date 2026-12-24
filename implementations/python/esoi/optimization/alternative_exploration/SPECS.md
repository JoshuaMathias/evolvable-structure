# Specifications of alternative_exploration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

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
- [alternative-exploration](#alternative-exploration) (Explore alternatives)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Solutions

### alternative-exploration

<!-- esoi-base: name=40ce0302 approach=c61ffd3b purpose=aa0dfffc description=a2f57682 out_of_scope=e056fcd2 measures_of_success=8a960405 milestones=6616269a limitations=c0c2fb05 knowledge=1880c82d parameters=1d94cb5e inputs=f9f968d9 outputs=7af073d1 effects=d2467104 usage_notes=914c74ab application_question=22757305 specializes=79552eed problem_ids=15ff88ec ideal_ids=161e6357 metric_ids=50d2e734 implementations=eba57543 selected=fad6827e parent_problem_ids=aae851f8 authoritative_metric_id=50d2e734 milestones_sentence=8d96f6b5 -->

> Chosen now: [Perspectives Taken in Turn](#alternative-explorationperspectives-in-turn) (it is the one selected).

**Name:** Explore alternatives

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

**Limitations:** It finds what the perspectives and sources taken lead to, so an alternative that none of them would think of is not found, and how much one more would gain is itself a judgement.

**Knowledge:**
- We don't know which perspective is best for a particular purpose, and perspectives are implementations, so alternatives are sought from many perspectives and compared by metric. *(assumption; Chosen by the author; principle 7 in the skill)* <!-- k-alternative-exploration-1 -->

**Parameters:** perspectives (The perspectives to draw from), stopping_gain (The likely gain from a further alternative below which exploration stops; optional, otherwise judged by whoever explores), specification_type (what is proposed; implementations by default)

**Inputs:** solution_specification (A solution's specification), implementations (Its implementations), known_results (What is known of their results)

**Outputs:** alternative_ideas (Alternatives specified as ideas, each with the perspective it came from, ready to be rated on the solution's metric)

**Effects:** adds_ideas (Adds each alternative found to the solution's specification as an idea)

**Usage notes:** `esoi admit SOLUTION NAME --why TEXT` registers an alternative as an idea of its solution, whichever way it was found.

**Application question:** Whose points of view do you want ideas from?

**Specializes:** brainstorm-specifications

**Problem ids:**
- [prob-alternatives-unconsidered](#prob-alternatives-unconsidered) (Narrow exploration)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

**Metric ids:**
- [metric-exploration-yield](#metric-for-explore-alternatives)

**Implementations:**
- [perspectives-in-turn](#alternative-explorationperspectives-in-turn) (Perspectives Taken in Turn)
- [prior-work-search](#alternative-explorationprior-work-search) (Search of What Others Have Built)

**Selected:** [perspectives-in-turn](#alternative-explorationperspectives-in-turn) (Perspectives Taken in Turn)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id:** [metric-exploration-yield](#metric-for-explore-alternatives)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Parent ideal ids, Governs metric ids.

## Implementations

### alternative-exploration:perspectives-in-turn

<!-- esoi-base: name=3331a547 description=49c4664a advantages=24a4c957 disadvantages=0f369bc9 solution_id=5ac77110 uses_solution_ids=5048992d -->

**Name:** Perspectives Taken in Turn

**Description:** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.

**Advantages:** Because each perspective is taken up deliberately, it reaches alternatives that lie outside the experience of the solution's contributors, and because each is rated as an idea, considering many costs little.

**Disadvantages:** The alternatives found are bounded by the perspectives chosen, and choosing them well is itself a judgement. Many of the ideas it yields are implausible, and each still takes a rating to set aside.

**Solution id:** [alternative-exploration](#alternative-exploration) (Explore alternatives)

**Uses solution ids:**
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### alternative-exploration:prior-work-search

<!-- esoi-base: name=434a2ae3 description=773f5798 advantages=76518b89 disadvantages=78b1665d solution_id=5ac77110 -->

**Name:** Search of What Others Have Built

**Description:** For the purpose a solution serves, what others have published, built and measured is searched across the fields that meet a like problem, and each distinct way found is specified as an idea with its source.

**Advantages:** Because each alternative already exists somewhere, it arrives with evidence of how it has served others, and building it can start from what is published.

**Disadvantages:** It finds only what someone has already tried and described, so an alternative no one has built is out of its reach. What it finds is worded in the terms of another field, and recognizing a like problem under other words takes judgement.

**Solution id:** [alternative-exploration](#alternative-exploration) (Explore alternatives)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Explore alternatives

<!-- esoi-base: purpose=c586c792 cascading_conditionals=f339bfda formula=01626067 expiration=8da02f3d solution_ids=5ac77110 measuring_solution_ids=63ca14df parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=b9be6461 cascading_conditionals_rating=50204f85 cascading_conditionals_pass=17f11b29 cascading_conditionals_when=faeca759 -->

**Metric id:** metric-exploration-yield · **Measures:** [alternative-exploration](#alternative-exploration)

**Formula:** [(measure-exploration-yield, 1)]

> **Measured by:**
>
> - **Measure exploration yield** ([measure-exploration-yield](../provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield)): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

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
- [alternative-exploration](#alternative-exploration) (Explore alternatives)

**Measuring solution ids:**
- [measure-exploration-yield](../provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield) (Measure exploration yield)

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
