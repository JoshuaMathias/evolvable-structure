# Records of solution_consideration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-solution-skipped-in-a-broad-pass

<!-- esoi-base: name=00a422f8 description=1b9da902 who_has_it=911233fb significance=c798c9b7 impediment=1e6f3903 constraints=390bb2a9 workarounds=48ca201c solution_ids=f0784809 ideal_ids=a874d6ad parent_problem_ids=4013cee1 -->

**Name**: Broad consideration

**Description**: A matter that concerns several solutions is judged in one broad consideration, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.

**Who has it**: Intent owners, and the people and AI who judge a change, a proposal or a finding on their behalf.

**Significance**: On one extreme, what was already measured is measured again, and an alternative that already lost is adopted on its reputation; on the other extreme, everything known is read for every matter, and attention is exhausted before judgement begins.

**Impediment**: What a solution has learned accumulates across its specifications, results and knowledge, and whoever judges a matter sees the matter and not what surrounds it. Everything known about every solution exceeds what one consideration can hold, so something has to choose.

**Constraints**: Give each solution a matter concerns its own consideration, and each level of a hierarchy its own as a distinct scope. Bring what decides the judgement first, within the attention available, and say what was left out. Form each consideration from the specifications themselves, without writing by hand for each solution. Offer knowledge by its bearing on the situation, and leave out what is contradicted or expired.

**Workarounds**: One broad review of everything, reading a solution's summary, asking whoever knows its history, and notes prepared by hand for the few solutions considered most often.

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution consideration)

**Ideal ids**:
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Informed judgement)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-each-solution-considered

<!-- esoi-base: name=6e662c96 principle=33330cf1 state_description=32d64b33 hints_of_measurement=19af9042 problem_ids=099e2742 solution_ids=f0784809 parent_ideal_ids=66e0fcc4 -->

**Name**: Informed judgement

**Principle**: Each solution is an area that deserves its own depth of focus, and what it has specified, measured and learned is the expertise that makes that depth possible. Each level of a hierarchy is a distinct scope, with value of its own in how its parts combine.

**State description**: I come to an old grove with a question about one dry year. I don't look across the canopy, where every tree is green. I go to the three trees that stood in that year's path, and at each a core has already been drawn and lies on a cloth: the ring that answers my question marked first, a season I had forgotten; the rings around it after, fewer and fewer, until the cloth ends. A tag says how much of the core stayed in the tree. No tree answers for another. When I have read all three, I climb the ridge, where the grove shows as one shape, and I see what the three rings mean together. From the canopy I would have seen only green.

**Hints of measurement**: The share of judgements that agree with what a solution's own specifications, results and knowledge support rises, most of all where the deciding fact is held nowhere else, while the attention spent on what did not bear on the judgement declines.

**Problem ids**:
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (Broad consideration)
- [prob-solution-misused](../../RECORDS.md#prob-solution-misused) (Solution misused)

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution consideration)

**Parent ideal ids**:
- [ideal-right-spec-at-the-right-time](../spec_search/RECORDS.md#ideal-right-spec-at-the-right-time) (Focused attention)

## Solutions

### solution-consideration

<!-- esoi-base: name=e7820e85 description=201351ec purpose=7f95bd4a approach=4eeecab1 application_question=aa465759 out_of_scope=ed1210e0 measures_of_success=04fd0a38 milestones=7aa4eabc knowledge=b02821b0 parameters=f095a553 inputs=91faa917 outputs=cf5b36ab effects=a0f30427 usage_notes=b2448737 problem_ids=099e2742 ideal_ids=a874d6ad metric_ids=0a12fff7 interface_name=ef988755 implementations=16239721 selected=0f08a6b8 authoritative_metric_id=0a12fff7 delegates_to=2af780c9 change_driver=59e094f3 ideal_ids_limitations=0d6cbae9 -->

> Chosen now: [Network by tiers](#solution-considerationnetwork_tiered) (it leads the metric, 22 of 22 cases).

**Name**: Solution consideration

**Description**: A judgement is only as good as what informs it, and what best informs a judgement about a solution is what that solution already knows. Each solution a matter concerns receives its own consideration, formed from the network of specifications connected to it: its definition and what it intentionally avoids, its measured results and current selection, what has been found and queued against it, and its neighbours at the depth each connection warrants. What decides the judgement comes first, and what does not fit the attention available is named, not silently dropped. A parent is considered as its own scope, on how its children combine. Knowledge is offered by its bearing on the situation, with what is contradicted or expired left out. Nothing is written by hand for any solution, so a consideration is as current as the specifications it draws from, and every solution has one.

**Purpose**: Inform every judgement about a solution with what that solution has already learned.

**Approach**: Form each consideration from the network of specifications connected to a solution, placing what decides the judgement first within the attention available, with one consideration per solution and per level of the hierarchy.

**Application question**: What informs a judgement about one of your solutions?

**Out of scope**: The judgement itself; this solution prepares what informs it, and whoever considers decides. It's also not the choice of which solutions a matter concerns.

**Measures of success**: The share of judgements that reach the verdict a solution's own specifications, results and knowledge support.

**Milestones**:
1. On every one of 22 cases whose deciding fact is held only in the network of specifications, the consideration holds that fact within its budget, where the solution's specification alone does so on 1. [met: 2026-11-08]
2. On 6 real cases judged by an AI of the fast tier, the supported verdict is reached more often from the consideration than from the solution's specification alone (5 against 2). [met: 2026-11-08]
3. On 10 cases drawn from intents other than ESOI's own, the same holds, and knowledge offered by its bearing on the situation yields more supported verdicts than offering all of it or none.
4. All of 5 people who judge matters across many solutions indicate that a consideration brought them a deciding fact they would otherwise have missed.

**Knowledge**:
- Each solution is an area that deserves its own depth of focus, and each level of a hierarchy is a different scope with value of its own, such as how its children combine. *(assumption; Chosen by the author; pattern 16 in the skill's principles, Each solution gets its own consideration)* <!-- k-solution-consideration-1 -->
- One broad review rated an outside alternative strongest by its reputation when the solution's own results already showed it had lost, a fact held only in those results; so what a solution has measured is placed in front of whoever judges for it. *(evidence; The occasion that motivated this solution, reproduced as the first cases of its metric)* <!-- k-solution-consideration-2 -->
- An AI uses what is placed at the start of a long context more reliably than what is placed in its middle, so what decides a judgement is placed first. *(evidence; Liu et al., Lost in the Middle: How Language Models Use Long Contexts, 2023)* <!-- k-solution-consideration-3 -->
- Showing what is most needed first and deferring the rest keeps attention on what matters, so a consideration is filled in order of closeness and what is cut is named. *(perspective; Progressive disclosure: Nielsen, Nielsen Norman Group, 2006)* <!-- k-solution-consideration-4 -->
- Given a solution's specification alone, the deciding fact was present in 1 of 22 cases, against 22 of 22 for the consideration formed from the network; so a solution's specification alone does not suffice to judge for it. *(evidence; result:solution_consideration/definition_only@2026-11-08)* <!-- k-solution-consideration-5 -->

**Parameters**: The size budget, the matter to consider, further files of findings that a project declares, and whether to judge which results describe older code.

**Inputs**: A solution, the matter to consider, and the project's specifications, recorded results and declared findings

**Outputs**: The consideration as text, its sections in order, what the budget left out, the parent and children, and the knowledge items offered beside it

**Effects**: Reads specifications, results and history; writes nothing and calls no model.

**Usage notes**: `esoi spec prompt SOLUTION` prints one consideration. `esoi consider TEXT` returns one for each solution the text concerns and for each parent level, for a caller to judge each in a pass of its own. Knowledge items are kept with `esoi knowledge`.

**Problem ids**:
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (Broad consideration)
- [prob-solution-misused](../../RECORDS.md#prob-solution-misused) (Solution misused)

**Ideal ids**:
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Informed judgement)
  - **Limitations**: Attention spent on what did not bear on a judgement is seen only as the size of a consideration, which the balanced score counts.

**Metric ids**:
- [metric-solution-consideration](#metric-solution-consideration) (Consideration soundness)

**Interface name**: consider_solution

**Implementations**:
- [network_tiered](#solution-considerationnetwork_tiered) (Network by tiers)
- [definition_only](#solution-considerationdefinition_only) (Specification alone)
- [all_knowledge](#solution-considerationall_knowledge) (All knowledge included)
- [no_knowledge](#solution-considerationno_knowledge) (No knowledge included)

**Selected**: [network_tiered](#solution-considerationnetwork_tiered) (Network by tiers)

**Authoritative metric id**: [metric-solution-consideration](#metric-solution-consideration) (Consideration soundness)

**Delegates to**:
- [solution-relevance](../solution_relevance/RECORDS.md#solution-relevance) (Solution relevance)
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-consideration:network_tiered

<!-- esoi-base: solution_id=f0784809 name=fe35439a description=20aa8836 advantages=dffc5920 disadvantages=36a3afdb artifacts=d0f62e98 uses_solution_ids=6b704032 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution consideration)

**Name**: Network by tiers

**Description**: A consideration is assembled from the network of specifications in tiers of closeness: first the solution's definition, its recorded results and current selection; then its metric, problems, ideals, queued findings and implementations; then its parent in brief, its children and dependencies by purpose and interface, and its dependents by what they rely on. A solution with children adds how they combine. The tiers fill a size budget in order, what is cut is named, and knowledge items are offered beside the consideration for the situation to choose from.

**Advantages**: Because it follows connections that already exist, nothing is written per solution, and every solution has a consideration that is current. Because tiers fill in order of closeness, what decides a judgement is read first and survives when space is short.

**Disadvantages**: It reaches only what is connected: a finding kept in prose, or connected to no solution, is not seen. Closeness in the network stands in for bearing on the matter, so a distant fact that decides this matter can be cut.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_consideration/fan_out.py](fan_out.py)

**Uses solution ids**:
- [solution-relevance](../solution_relevance/RECORDS.md#solution-relevance) (Solution relevance)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-consideration:definition_only

<!-- esoi-base: solution_id=f0784809 name=6c6a40a5 description=5032ded3 advantages=b5fa2ef6 disadvantages=fc683d12 artifacts=b135430d -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution consideration)

**Name**: Specification alone

**Description**: The solution's own specification and nothing connected to it, cut to the budget.

**Advantages**: Because it's the smallest consideration, it costs the least attention and is available for any solution.

**Disadvantages**: It holds no result, finding, parent or child, so a judgement that depends on what the solution has measured or learned is made without it.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../../evaluation/components/solution_consideration/impls/definition_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### solution-consideration:all_knowledge

<!-- esoi-base: solution_id=f0784809 name=351d1c1c description=173f4ab8 advantages=5b54ad2c disadvantages=d73221f5 artifacts=72ca1541 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution consideration)

**Name**: All knowledge included

**Description**: The consideration formed from the network, with every knowledge item of the solution written into it and those no longer active labelled.

**Advantages**: Because nothing is chosen, no knowledge item the solution holds can be missed by a mistaken choice.

**Disadvantages**: Items with no bearing on the matter compete for attention with those that decide it, and contradicted or expired items sit beside current ones. It grows with everything the solution learns.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../../evaluation/components/solution_consideration/impls/all_knowledge.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### solution-consideration:no_knowledge

<!-- esoi-base: solution_id=f0784809 name=c106af2e description=d8cf0424 advantages=fbabaf51 disadvantages=5e34fcf5 artifacts=40ef3f94 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution consideration)

**Name**: No knowledge included

**Description**: The consideration formed from the network, with no knowledge item of the solution.

**Advantages**: Because knowledge is left out, the consideration is the same for every matter and the smallest of those formed from the network.

**Disadvantages**: An assumption, a lesson or a person's own words that the judgement depends on is absent.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../../evaluation/components/solution_consideration/impls/no_knowledge.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-solution-consideration

<!-- esoi-base: name=aaadcba1 purpose=a43b843b record=a9348f26 limitations=e6114ce8 cascading_conditionals=a0f15fc3 solution_ids=f0784809 command=82ee0dd7 parent_metric_ids=19500e18 run_policy_ids=a8083038 cascading_conditionals_instruction=bb4a5cc2 cascading_conditionals_pass=bb68a6ee cascading_conditionals_when=d6bf4ab6 expiration=581a6547 -->

**Name**: Consideration soundness

**Purpose**: Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.

**Record**: The balanced score of an implementation over all cases: the share of cases in which the consideration holds the facts the supported verdict depends on and leaves out what the case says to leave out, balanced with its cost, time and size by weights fixed before any implementation was scored.

**Limitations**: At the tier with no cost it sees whether the deciding fact is present, not whether a reader uses it. Most cases are constructed after one real occasion or drawn from ESOI's own specifications, so other intents may differ. The cases on knowledge are few and were written alongside the selection they test.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- free [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: For each case a consideration is formed, from a constructed project or from ESOI's own specifications, and checked for the facts it has to hold and those it has to leave out; no model is called.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and whenever the way a consideration is formed changes.
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: An AI of the fast tier judges a case given the consideration and given the solution's specification alone, and its verdict is compared with the one the specifications support; on the cases on knowledge, it is given the knowledge chosen for the situation, all of it, and none.
  - **Pass**: The supported verdict is reached from the consideration, and no comparable implementation scores strictly better.
  - **When**: Once a person has approved the model calls.
- sample [sample=sample:10 | real=yes | gate=competitive]
  - **Instruction**: Ten cases whose deciding fact is held only in the network, drawn from intents other than ESOI's own, are judged in the same way.
  - **Pass**: The supported verdict is reached more often from the consideration than from the specification alone, and no comparable implementation scores strictly better.
  - **When**: After one case passes, within an approved budget.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who judge matters across many solutions use considerations in their own work and indicate whether one brought them a deciding fact they would otherwise have missed.
  - **When**: After the ten cases pass.

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution consideration)

**Command**: esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl record_alone_model

**Parent metric ids**:
- [metric-spec-search](../spec_search/RECORDS.md#metric-spec-search) (Search relevance)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the way a consideration is formed changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-solution-consideration-fit

<!-- esoi-base: name=6b7f9806 purpose=90df3a7b record=e592d15a limitations=30191e14 cascading_conditionals=2f544929 solution_ids=f0784809 parent_metric_ids=d7e91467 measures_metric_ids=0a12fff7 cascading_conditionals_instruction=2dd4f917 cascading_conditionals_when=71cb5a39 expiration=dc7d225a -->

**Name**: Fit of consideration soundness

**Purpose**: Ensures the metric Consideration soundness measures what its solution exists to achieve, as the intent owner judges it.

**Record**: The intent owner's rating of the metric: the weighted average of one defined level per question of validity (whether it covers what the solution is for, whether it resists being satisfied without the solution improving, and whether its cases represent real use).

**Limitations**: It is one judgement at one time, and judges the metric's design without running it on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution consideration)

**Parent metric ids**:
- [metric-specification-quality](../specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-solution-consideration](#metric-solution-consideration) (Consideration soundness)

**Expiration**: A rating expires when the language of the metric it rates is changed.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
