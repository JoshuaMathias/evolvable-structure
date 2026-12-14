# Records of solution_consideration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-solution-skipped-in-a-broad-pass

<!-- esoi-base: name=dddb662e description=6194d28b who_has_it=0199bbf3 significance=794a7278 impediment=87416bd9 workarounds=51178e3e solution_ids=f0784809 ideal_ids=a874d6ad parent_problem_ids=4013cee1 -->

**Name**: A solution's own records skipped in a broad pass

**Description**: One pass of AI judges a change, a candidate or a finding across many solutions from general knowledge, and the records a solution already holds (a measured result that lost, a finding, its Knowledge) are not in front of it. A candidate whose arm was already measured and lost is rated strongest by reputation.

**Who has it**: An agent or a person triaging outside tools, reviewing a change or choosing arms across a project with many solutions, and the owner who acts on that triage.

**Significance**: Each solution is an area that deserves its own depth of focus; its records are the durable memory and expertise that make that depth possible. A pass that skips them repeats measurements, adopts what already lost and drops what a solution learned.

**Impediment**: The records that decide a verdict sit across files (the solution's row, the results log, findings, evidence, the parent's coherence), and a prompt written by hand per solution goes stale and is written for few of them. A whole project does not fit one prompt, so what goes in has to be chosen by the network's own edges.

**Workarounds**: One broad prompt over the whole project; reading a solution's README page; the specification index, which finds records but does not assemble them into a pass; prompts written by hand for a few solutions.

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution Consideration)

**Ideal ids**:
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Each solution considered on its own records)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-each-solution-considered

<!-- esoi-base: name=d3c7a30c principle=39de9e33 state_description=ed059366 hints_of_measurement=c0f4f371 problem_ids=099e2742 solution_ids=f0784809 parent_ideal_ids=66e0fcc4 -->

**Name**: Each solution considered on its own records

**Principle**: Every solution a matter concerns receives its own consideration, against its own records, and no level of the hierarchy is skipped.

**State description**: A pass of AI that judges a change for a solution starts from that solution's definition, its recorded results, its selection, the findings queued against it and its connected solutions at the right depth. A parent is judged as its own scope, on how its children combine. Nothing is written per solution: the network forms the prompt.

**Hints of measurement**: On cases whose deciding record is held only in the network (a lost result, a finding), the prompt holds it within its budget, and a pass given the prompt reaches the verdict the records support where a pass given the solution's record alone does not.

**Problem ids**:
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (A solution's own records skipped in a broad pass)
- [prob-solution-misused](../../RECORDS.md#prob-solution-misused) (Solution used where it does not fit)

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution Consideration)

**Parent ideal ids**:
- [ideal-right-spec-at-the-right-time](../spec_search/RECORDS.md#ideal-right-spec-at-the-right-time) (Right specification at the right time)

## Solutions

### solution-consideration

<!-- esoi-base: name=1d3dc8bd description=6f4ba19c purpose=3832f5be approach=ec9f23a7 out_of_scope=d3bde00f measures_of_success=15a756aa milestones=a92f5e1b knowledge=56c62e29 parameters=78594931 inputs=12bb9d81 outputs=73286feb effects=46ac632c usage_notes=d701c423 problem_ids=099e2742 ideal_ids=a874d6ad metric_ids=0a12fff7 interface_name=ef988755 implementations=16239721 selected=0f08a6b8 authoritative_metric_id=0a12fff7 delegates_to=2af780c9 change_driver=59e094f3 -->

> Chosen now: [Network by tiers](#solution-considerationnetwork_tiered) (it leads the metric, 22 of 22 cases).

**Name**: Solution Consideration

**Description**: Forms, for any solution, the prompt a pass of AI reads to judge a matter against that solution's own records, from the network of records connected to it, so a solution's memory is never skipped and nothing is written per solution.

**Purpose**: Give each relevant solution its own consideration, with a prompt formed from the records it connects to, for any pass of AI that judges work against it.

**Approach**: Gather the records connected to a solution, weight each by the kind of edge that connects it, fill a size budget with the closest and most decision-relevant records first, and offer its knowledge items for the situation to choose from.

**Out of scope**: Calling a model or judging the matter, which the caller does with one pass per prompt; deciding which solutions a text concerns (Solution Relevance does that); finding records for a request (Spec Search does that).

**Measures of success**: A pass given the prompt reaches the verdict the records support on cases where the deciding record is held only in the network; every relevant record of the solution fits the budget before any connected one.

**Milestones**:
1. Solution consideration, free stage: every case passes for the network arm and the definition_only baseline misses the cases whose deciding record is held only in the network (metric-solution-consideration).
2. One real case: a cheap model given the generated prompt reaches the verdict the records support where the same model given the solution's record alone does not.

**Knowledge**:
- Each solution is an area that deserves its own depth of focus, and each level of a hierarchy is a different scope with its own value, such as the structure of the combination of its children (the author's pattern 16, Each solution gets its own consideration). *(best guess; the solution's knowledge field of solution-consideration, migrated 2026-11-08)* <!-- k-solution-consideration-1 -->
- The case that motivated it: a single pass triaging many outside repositories rated a graph tool strongest while its arm had already lost clearly on the solution's own cases, a loss held only in the results log and a finding. *(best guess; the solution's knowledge field of solution-consideration, migrated 2026-11-08)* <!-- k-solution-consideration-2 -->
- Progressive disclosure by tiers, as the specification index reads records. *(best guess; the solution's knowledge field of solution-consideration, migrated 2026-11-08)* <!-- k-solution-consideration-3 -->
- Edges differ in what they carry: a parent gives the scope above, children and dependencies an interface, dependents what they rely on. *(best guess; the solution's knowledge field of solution-consideration, migrated 2026-11-08)* <!-- k-solution-consideration-4 -->

**Parameters**: budget (characters, from [consider] budget, else 24000); task, the matter to consider; extra record files ([[consider.records]] in the configuration, or --with on the command line); whether to judge which results describe older code.

**Inputs**: A repository's records, its results log, its public evidence and declared finding files; a solution id; the matter to consider.

**Outputs**: The prompt text, and as data its sections by tier, what the budget cut, the parent and children, and a digest of the text.

**Effects**: Reads the records, the results log and git history to tell which results describe older code; writes nothing.

**Usage notes**: `esoi spec prompt SOLUTION` prints one prompt; `esoi consider TEXT` returns one per relevant solution and per parent level as JSON for a caller to run one pass each. Declare finding and candidate files in [[consider.records]], which rule S60 then checks. See docs/how-to/give-each-solution-its-own-consideration.md. Knowledge items live in knowledge.csv beside problems.csv (`esoi knowledge add|list|migrate|cards`); `--knowledge candidates` (the default) returns them beside the prompt for the caller's retrieval or card store, `ranked` writes them in, rule S61 keeps them sourced and current.

**Problem ids**:
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (A solution's own records skipped in a broad pass)
- [prob-solution-misused](../../RECORDS.md#prob-solution-misused) (Solution used where it does not fit)

**Ideal ids**:
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Each solution considered on its own records)

**Metric ids**:
- [metric-solution-consideration](#metric-solution-consideration) (Deciding records reach the pass)

**Interface name**: consider_solution

**Implementations**:
- [network_tiered](#solution-considerationnetwork_tiered) (Network by tiers)
- [definition_only](#solution-considerationdefinition_only) (The solution's record alone)
- [all_knowledge](#solution-considerationall_knowledge) (Every knowledge item written in)
- [no_knowledge](#solution-considerationno_knowledge) (No knowledge)

**Selected**: [network_tiered](#solution-considerationnetwork_tiered) (Network by tiers)

**Authoritative metric id**: [metric-solution-consideration](#metric-solution-consideration) (Deciding records reach the pass)

**Delegates to**:
- [solution-relevance](../solution_relevance/RECORDS.md#solution-relevance) (Solution Relevance)
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-consideration:network_tiered

<!-- esoi-base: solution_id=f0784809 name=fe35439a description=c89fb46a advantages=bd1ebd72 disadvantages=c74c6684 artifacts=d0f62e98 uses_solution_ids=6b704032 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution Consideration)

**Name**: Network by tiers

**Description**: The solution's definition, recorded results and selection first; then its metric and cascade, problems, ideals, queued findings, public evidence and implementations; then its parent briefly, its children and dependencies by purpose, interface and selected arm, and its dependents by what they rely on. A solution with children adds how they combine. Sections fill a budget in tier order and a cut is named. Knowledge items are offered beside the prompt as candidates; without a retriever of the caller's own, the reference retriever (knowledge.select) picks those the situation bears on.

**Advantages**: Nothing is written per solution; the deciding records (a lost result, a finding) are read first; the budget keeps the closest records when space is short. Selected because: it passes every free case, including those the definition_only baseline misses.

**Disadvantages**: A record that is linked by no column (a finding with no solution or candidate column, a note in prose) is not reached; reading staleness costs a git call per arm.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_consideration/fan_out.py](fan_out.py)

**Uses solution ids**:
- [solution-relevance](../solution_relevance/RECORDS.md#solution-relevance) (Solution Relevance)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-consideration:definition_only

<!-- esoi-base: solution_id=f0784809 name=fcde5008 description=21f1ad70 advantages=8e802653 disadvantages=fc83e517 artifacts=b135430d -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution Consideration)

**Name**: The solution's record alone

**Description**: BASELINE: the solution's own row and nothing connected to it, cut to the budget. It is what a pass reads when no network forms its prompt.

**Advantages**: The smallest prompt; free and instant.

**Disadvantages**: Holds none of the results, findings, parent or children, so it misses every verdict that depends on them.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../../evaluation/components/solution_consideration/impls/definition_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### solution-consideration:all_knowledge

<!-- esoi-base: solution_id=f0784809 name=278e2a4e description=a60fcc36 advantages=349c8835 disadvantages=4207a772 artifacts=72ca1541 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution Consideration)

**Name**: Every knowledge item written in

**Description**: BASELINE: the same prompt with every knowledge item of the solution written into it in the no-retriever order, inactive ones labelled.

**Advantages**: Nothing the solution knows is left out.

**Disadvantages**: Hands a pass items that do not bear on the situation, and contradicted or expired ones beside current ones.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../../evaluation/components/solution_consideration/impls/all_knowledge.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### solution-consideration:no_knowledge

<!-- esoi-base: solution_id=f0784809 name=09f1e9e0 description=d475b4f3 advantages=3270bac8 disadvantages=5d961bbc artifacts=40ef3f94 -->

**Solution id**: [solution-consideration](#solution-consideration) (Solution Consideration)

**Name**: No knowledge

**Description**: BASELINE: the same prompt with no knowledge item at all.

**Advantages**: The smallest stable prompt.

**Disadvantages**: Misses the assumption, lesson or person's words a verdict depends on.

**Artifacts**:
- [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../../evaluation/components/solution_consideration/impls/no_knowledge.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-solution-consideration

<!-- esoi-base: name=be1c4226 purpose=ae9cc83b record=46ac8c9f limitations=29e9c339 cascading_conditionals=5707f687 solution_ids=f0784809 command=82ee0dd7 parent_metric_ids=19500e18 run_policy_ids=a8083038 cascading_conditionals_when=3649ffbb -->

**Name**: Deciding records reach the pass

**Purpose**: Measures whether a pass of AI that considers one solution is given the records its verdict depends on, the ones held only in the network (a recorded result, a finding, the parent, the children's coherence, a dependency's interface) included, within a size budget, closest first; and, at the paid stages, whether such a pass reaches the verdict the records support where a pass without them does not. Knowledge cases ask whether the items a situation bears on reach the pass while contradicted, expired and unrelated ones do not.

**Record**: Cases passed out of cases run for each arm on the same cases, one row per run in the results log pinned to the commit and the case hash; the balanced score with [balance.solution_consideration].

**Limitations**: The free stage checks that the deciding record is in the prompt, not that a model uses it; the cases are a synthetic repository shaped like one real incident plus this repository's own records. The knowledge cases are five, on one synthetic solution, and the reference retriever's cut was set while writing them, so they show the mechanism, not a measured edge; held-out knowledge cases from real repositories are the next stage.

**Cascading conditionals**:
- free [sample=full | real=no | gate=all-pass]
  - **When**: the prompt of each case is assembled from the synthetic repository and this repository's records: seconds, no model
- one [sample=sample:1 | real=yes | gate=competitive]
  - **When**: a person approved one model call per arm: a cheap model judges the reputed candidate of the synthetic repository given the network prompt and given the record alone, and passes when only the first cites the measured loss; and on the knowledge cases, a pass given the knowledge the situation chose against one given every item and one given none
- sample [sample=sample:10 | real=yes]
  - **When**: ten network-only cases from real repositories, with an approved budget

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution Consideration)

**Command**: esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl record_alone_model

**Parent metric ids**:
- [metric-spec-search](../spec_search/RECORDS.md#metric-spec-search) (Spec search correctness)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-solution-consideration-fit

<!-- esoi-base: name=85c54e40 purpose=fe56c102 record=d2932c71 limitations=4cc998de cascading_conditionals=2f544929 solution_ids=f0784809 parent_metric_ids=d7e91467 measures_metric_ids=0a12fff7 cascading_conditionals_when=ba47fc56 -->

**Name**: Whether metric-solution-consideration fits its solution

**Purpose**: The intent owner's judgement of whether metric-solution-consideration measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.

**Record**: The intent owner's tier 1 rating of the metric on the metric-fit scale: one defined level and a reason per validity question (coverage, resistance to gaming, representative cases), the score computed from them (esoi.record_tier_one with role=owner; the AI acting as owner, a person able to override).

**Limitations**: One person's judgement at one time; it does not test the metric on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Solution ids**:
- [solution-consideration](#solution-consideration) (Solution Consideration)

**Parent metric ids**:
- [metric-specification-quality](../specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-solution-consideration](#metric-solution-consideration) (Deciding records reach the pass)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
