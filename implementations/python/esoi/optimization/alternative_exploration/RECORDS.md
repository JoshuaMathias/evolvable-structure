# Records of alternative_exploration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-alternatives-unconsidered

<!-- esoi-base: name=a05e1175 description=a7676c31 who_has_it=c8bff340 significance=ea83b151 impediment=da1b19f2 constraints=f7079f3b workarounds=c59e02bc solution_ids=5ac77110 ideal_ids=8c793225 parent_problem_ids=aae851f8 -->

**Name**: Narrow exploration

**Description**: The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

**Who has it**: Intent owners, and those who depend on a solution whose better alternative went unproposed.

**Significance**: On one extreme, optimization converges on the best of a few similar alternatives, and every later measurement refines a choice that was not the best available; on the other extreme, exploration without direction spends effort on alternatives that could not serve the intention at hand.

**Impediment**: A contributor proposes from their own experience, and what lies outside it doesn't come to mind however carefully the known alternatives are compared.

**Constraints**: Draw alternatives from perspectives, fields and methods beyond those of the solution's contributors. Weigh exploration against the intention at hand, so that an improvement already known is not delayed by it. Admit every alternative found to comparison on the solution's own metric, beginning with its least costly tier.

**Workarounds**: Brainstorming, asking for a second opinion, reading what others have published, and trying whatever is newest.

**Solution ids**:
- [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Ideal ids**:
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### alternative-exploration

<!-- esoi-base: name=883439c9 description=2d88d897 purpose=aa0dfffc approach=2966b52f application_question=75b41e76 out_of_scope=32980467 measures_of_success=bc68c898 milestones=de53c167 knowledge=1880c82d parameters=228c73b7 inputs=6b4b5ac9 outputs=43a080a1 effects=54b89046 usage_notes=3d4c1a1b problem_ids=15ff88ec ideal_ids=8c793225 metric_ids=50d2e734 implementations=d4adb473 selected=b0b94e5c parent_problem_ids=aae851f8 authoritative_metric_id=50d2e734 delegates_to=6cb60697 -->

> Chosen now: [Alternatives proposed by contributors](#alternative-explorationcontributors-propose) (it is the one selected).

**Name**: Alternative exploration

**Description**: A solution can only be as good as the best alternative anyone thought to compare. Alternatives are sought systematically from a diversity of consideration and perspective: other fields, other methods, what others have already built, and the views of those who would choose differently. Each alternative found is specified as an idea and rated before anything is built, so considering widely costs little and only the promising are built and measured. How far to explore is weighed against the intention at hand, and an improvement already known is made before more alternatives are sought.

**Purpose**: Widen the alternatives compared for a solution beyond what its contributors already know.

**Approach**: Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and explore only as far as the intention at hand justifies.

**Application question**: Where do the alternatives you compare come from?

**Out of scope**: Comparing the alternatives or determining which is best; this solution widens what is compared. It's also not exploration for its own sake, beyond what the intention at hand justifies.

**Measures of success**: The rate at which exploration yields alternatives its solution's contributors had not considered and that prove worth comparing, for the effort spent exploring.

**Milestones**:
1. For all of 7 simulated AIs, each exploring a different solution, at least one alternative its contributors had not listed passes the first tier of that solution's metric, where the best available baseline of unguided brainstorming yields none for some.
2. For all of 30 diverse solutions, exploration yields such an alternative for less effort than the baseline.
3. In all of 3 real solutions, an explored alternative is built, measured and determined best, as its intent owner confirms.

**Knowledge**:
- We don't know which perspective is best for a particular purpose, and perspectives are implementations, so alternatives are sought from many perspectives and compared by metric. *(assumption; Chosen by the author; principle 7 in the skill)* <!-- k-alternative-exploration-1 -->

**Parameters**: The perspectives to draw from, and how much exploration the intention at hand justifies.

**Inputs**: A solution's specification, its implementations and what is known of their results.

**Outputs**: Alternatives specified as ideas, each with the perspective it came from, ready to be rated on the solution's metric.

**Effects**: Adds each alternative found to the solution's specification as an idea.

**Usage notes**: Systematic exploration is not built yet. `esoi admit SOLUTION NAME --why TEXT` registers an alternative a contributor found as an idea of its solution.

**Problem ids**:
- [prob-alternatives-unconsidered](#prob-alternatives-unconsidered) (Narrow exploration)

**Ideal ids**:
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids**:
- [metric-exploration-yield](#metric-exploration-yield) (Exploration yield)

**Implementations**:
- [contributors-propose](#alternative-explorationcontributors-propose) (Alternatives proposed by contributors)
- [perspectives-in-turn](#alternative-explorationperspectives-in-turn) (Perspectives taken in turn)

**Selected**: [contributors-propose](#alternative-explorationcontributors-propose) (Alternatives proposed by contributors)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id**: [metric-exploration-yield](#metric-exploration-yield) (Exploration yield)

**Delegates to**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [public-evidence](../when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Public evidence)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Interface name, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### alternative-exploration:contributors-propose

<!-- esoi-base: solution_id=5ac77110 name=180e256a description=4c30ca6a advantages=e450c8d9 disadvantages=761736a0 artifacts=c696ea0f uses_solution_ids=841740c4 -->

**Solution id**: [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Name**: Alternatives proposed by contributors

**Description**: Whoever works on a solution proposes the alternatives that come to mind or that they come across, and each is registered as an idea of its solution with the reason it was proposed.

**Advantages**: Because alternatives come from those who know the solution, each is plausible for its purpose, and proposing one takes no effort beyond stating it.

**Disadvantages**: What is proposed is bounded by what the contributors already know, so alternatives from other fields and perspectives are not reached. Nothing prompts exploration, so it happens only when someone thinks of it.

**Artifacts**:
- $ esoi admit SOLUTION NAME --why TEXT | registers an alternative a contributor found as an idea of its solution

**Uses solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### alternative-exploration:perspectives-in-turn

<!-- esoi-base: solution_id=5ac77110 name=a6f24e53 description=fdd9f540 advantages=67309edb disadvantages=0f369bc9 -->

**Solution id**: [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Name**: Perspectives taken in turn

**Description**: A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently, what others have already built) is taken up one at a time, and from each an alternative is proposed and specified as an idea. Every idea is rated on the first tier of the solution's metric, and exploration stops when the intention at hand no longer justifies it.

**Advantages**: Because each perspective is taken up deliberately, alternatives arrive that no contributor would have proposed, and because each is rated as an idea, considering many costs little.

**Disadvantages**: The alternatives found are bounded by the perspectives chosen, and choosing them well is itself a judgement. Many of the ideas it yields are implausible, and each still takes a rating to set aside.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-exploration-yield

<!-- esoi-base: name=5cf5ad3c purpose=317f1a01 record=c586c792 limitations=189c3281 cascading_conditionals=22ef860b expiration=8da02f3d solution_ids=5ac77110 parent_metric_ids=31632b05 cascading_conditionals_instruction=36a1c593 cascading_conditionals_pass=870a5229 cascading_conditionals_when=4f472fa4 -->

**Name**: Exploration yield

**Purpose**: Ensures exploration brings a solution alternatives that its contributors would not have considered and that prove worth comparing, for an effort the intention at hand justifies.

**Record**: The number of alternatives proposed that were not already among the solution's implementations and that pass the first tier of the solution's metric, divided by the effort spent exploring.

**Limitations**: It counts alternatives that pass a first tier, not those that prove best once built, so it can reward many plausible ideas over the one that matters. It can't see an alternative that no source of exploration reached.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers the default first-tier questions. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- one-solution [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: One simulated AI explores one solution whose contributors' alternatives are listed beforehand, once with the implementation and once with the best available baseline, and the yield of each is recorded.
  - **Pass**: The yield is above the baseline's.
  - **When**: After the idea tier passes.
- thirty-solutions [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction**: Thirty diverse simulated AIs do the same, each on a different solution.
  - **Pass**: The yield is above the baseline's for all thirty.
- three-owners [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction**: Three intent owners each explore a solution of their own with the implementation, build and measure what it yields, and say whether an alternative they had not considered was determined best.
  - **When**: When intent owners with solutions of their own are available.

**Expiration**: Results expire when the way of exploring changes; a tier's result otherwise stands.

**Solution ids**:
- [alternative-exploration](#alternative-exploration) (Alternative exploration)

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
