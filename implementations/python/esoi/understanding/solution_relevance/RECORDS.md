# Records of solution_relevance

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-relevant-solutions-not-named

<!-- esoi-base: name=d91db111 description=3b4377de who_has_it=9b01cb9f significance=3a7ea1b7 impediment=4b0c04f1 constraints=d73692c6 workarounds=01498f8d solution_ids=6b704032 ideal_ids=b05b800b parent_problem_ids=5ad31ec5 -->

**Name**: Relevant solutions unknown

**Description**: A change, a proposal or a request concerns some of an intent's solutions, and which ones is not known when work on it begins.

**Who has it**: Those who direct a matter to where it is considered, and the owners of the solutions it concerns.

**Significance**: On one extreme, a solution the matter concerns is left out, so what it knows is absent and its owner learns of the matter after the fact; on the other extreme, every solution is consulted on every matter, and the cost of consideration grows with the size of the intent instead of the matter.

**Impediment**: A matter arrives in its own words, not in those of any specification, and it may reach a solution only through a problem that solution addresses or a metric that measures it. The answer is seldom one solution, and includes the levels above those it names.

**Constraints**: Identify every solution a matter concerns, counting an omitted solution as costlier than an extra one. Keep those identified few enough that each can receive its own consideration. Include the parent level of each. Cost little enough to apply to every matter.

**Workarounds**: Reading an overview of everything, asking whoever knows the system, and directing a matter by its kind instead of by what it concerns.

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution relevance)

**Ideal ids**:
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (Relevant awareness)

**Parent problem ids**:
- [prob-intent-specs-not-found-for-new-input](../spec_search/RECORDS.md#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-no-solution-skipped

<!-- esoi-base: name=8f4ff6b5 principle=cf6bd664 state_description=766ff513 hints_of_measurement=634cbb0d problem_ids=477ee40b solution_ids=6b704032 parent_ideal_ids=66e0fcc4 -->

**Name**: Relevant awareness

**Principle**: Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.

**State description**: I stand at the edge of a wide pasture at dusk and call once, in my own words, naming no animal. Among a hundred grazing, three heads lift: the two I had in mind, and one at the far fence I hadn't thought of, which turns out to be the one that is limping. Their mothers lift their heads after them. All the others go on grazing and don't lose a mouthful. I walk out to the three, and each shows me what my call was about. On the way back I pass the rest of the herd, and none of them has turned toward the gate.

**Hints of measurement**: The share of matters for which every solution concerned is brought to awareness approaches one, while the share of solutions brought to awareness that the matter did not concern declines, at a cost small enough to apply to every matter.

**Problem ids**:
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (Relevant solutions unknown)
- [prob-existing-solution-unused](../../RECORDS.md#prob-existing-solution-unused) (Existing solution unused)

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution relevance)

**Parent ideal ids**:
- [ideal-right-spec-at-the-right-time](../spec_search/RECORDS.md#ideal-right-spec-at-the-right-time) (Focused attention)

## Solutions

### solution-relevance

<!-- esoi-base: name=f438db13 description=d863b45e purpose=8a8b5ba8 approach=fd07f154 application_question=38252c31 out_of_scope=5d6ac7dd measures_of_success=85fe4677 milestones=17dee187 knowledge=4c5ff46e parameters=92eda395 inputs=ae6d48fc outputs=fe4c4f53 effects=68417e71 usage_notes=323ad221 problem_ids=477ee40b ideal_ids=b05b800b metric_ids=0b22358e interface_name=74e97341 implementations=b3f2fef7 selected=43e55c70 authoritative_metric_id=0b22358e delegates_to=d96dea04 change_driver=fdf9ba08 ideal_ids_limitations=2adcc57f -->

> Chosen now: [Word matches carried along connections](#solution-relevanceindex_with_links) (it leads the metric, 53 of 86 cases).

**Name**: Solution relevance

**Description**: Each solution can receive its own consideration only once it is known which solutions a matter concerns. A matter arrives in its own words, and is carried from whatever it resembles, be it a problem, an ideal, a metric or an implementation, to the solutions those belong to, with the parent level of each. Omitting a solution costs what that solution knows, while an extra one costs only a consideration, so omission weighs most in how this solution is measured, and cost is held low enough to apply to every matter. The answer is a set of solutions, best first, each with what brought it, so a person can see why a solution was identified.

**Purpose**: Identify every solution a change, proposal or request concerns.

**Approach**: Match a matter to the specifications it resembles, carry each match to the solution it belongs or connects to, and keep those near the best with the parent level of each.

**Application question**: Which of your solutions does this matter concern?

**Out of scope**: What each solution then makes of the matter. It's also not a search for a specification to read, and not a judgement of what kind of answer a request wants.

**Measures of success**: The completeness with which the solutions a matter concerns are identified, with few that it does not concern, for the cost spent.

**Milestones**:
1. On 86 cases drawn from ESOI's own history and from requests labelled by hand, the selected implementation leads the balanced score at no model cost (0.629, against 0.624 for the simplest alternative). [met: 2026-11-08]
2. Implementations that call an AI are measured on 1 case, 10 cases and all 86, and the selection stands on the balanced score (0.629 against 0.503 and 0.458). [met: 2026-11-08]
3. Every solution concerned is identified in at least 9 of 10 cases, where it is 53 of 86 today, with at least a quarter of the solutions identified being ones the matter concerns.
4. The same holds on cases drawn from 3 intents other than ESOI's own.

**Knowledge**:
- A project's history labels itself: a change concerned the solutions whose implementations it altered, so cases are drawn from history with no one labelling them. *(assumption; Chosen for this solution's metric; a change that altered a file for an unrelated reason labels wrongly)* <!-- k-solution-relevance-1 -->
- Where omitting a relevant item costs more than including an irrelevant one, effectiveness is measured with recall weighted above precision by a factor fixed in advance. *(theory; The F-measure: van Rijsbergen, Information Retrieval, 1979)* <!-- k-solution-relevance-2 -->
- Two people rarely choose the same words for the same thing, so matching by shared words misses matters stated in a person's own terms, and that is where reading for meaning earns its cost. *(evidence; Furnas, Landauer, Gomez and Dumais, The Vocabulary Problem in Human-System Communication, 1987)* <!-- k-solution-relevance-3 -->
- The selected implementation and the simplest one identify every solution concerned in the same number of cases (53 of 86), and the selection rests on cost and time (0.6292 against 0.6237), while an implementation that calls an AI identifies more (64 of 86) at a cost that loses; so the weights of the balanced score deserve review before the next decision on this solution. *(evidence; Runs of the implementations that call no model and the recorded balanced scores, reviewed 2026-12-11)* <!-- k-solution-relevance-4 -->
- A case passes when every solution concerned is returned, so an implementation that returned every solution would pass every case; the F-score still counts against it in the balanced score, but the pass itself does not. This is to be verified with such an implementation before the metric next chooses. *(best guess; A blind rating of this metric's fit by a rater that did not see the intent owner's answers, 2026-12-12)* <!-- k-solution-relevance-5 -->

**Parameters**: How many solutions to return before their parents, and which implementation classifies.

**Inputs**: The text of a change, proposal or request, and the index of a project's specifications

**Outputs**: Solutions best first, each with a score and the specifications that brought it

**Effects**: None; it reads only the index it is given.

**Usage notes**: `esoi consider TEXT --list` shows the solutions a text concerns and their parents. Cases for the metric are drawn from any project's own history, beside cases labelled by hand.

**Problem ids**:
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (Relevant solutions unknown)
- [prob-existing-solution-unused](../../RECORDS.md#prob-existing-solution-unused) (Existing solution unused)

**Ideal ids**:
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (Relevant awareness)
  - **Limitations**: A matter that concerns something no specification yet describes is outside the measurement, since every case names solutions that exist.

**Metric ids**:
- [metric-solution-relevance](#metric-solution-relevance) (Relevance completeness)

**Interface name**: relevant_solutions

**Implementations**:
- [index_with_links](#solution-relevanceindex_with_links) (Word matches carried along connections)
- [lexical_index](#solution-relevancelexical_index) (Word matches alone)
- [model_classifier](#solution-relevancemodel_classifier) (AI reads every solution)
- [lexical_then_model](#solution-relevancelexical_then_model) (Word matches, then an AI)

**Selected**: [index_with_links](#solution-relevanceindex_with_links) (Word matches carried along connections)

**Authoritative metric id**: [metric-solution-relevance](#metric-solution-relevance) (Relevance completeness)

**Delegates to**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-relevance:index_with_links

<!-- esoi-base: solution_id=6b704032 name=f59fdfe6 description=415b6238 advantages=585fd39e disadvantages=3b1c4a1a artifacts=4f8ac68d uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution relevance)

**Name**: Word matches carried along connections

**Description**: A matter is matched by its words against every specification, weighting the fields that say most. Each match is carried to the solution it belongs to and, at half weight, to the solutions and implementations it connects to; scores are summed per solution, and those near the best are kept.

**Advantages**: Because matches travel along connections, a matter that resembles a problem, an ideal or a metric reaches the solution behind it. Because it calls no model, it costs nothing and gives the same answer every time.

**Disadvantages**: A matter that shares no word with any specification finds no solution. Connections can bring a neighbouring solution the matter did not concern.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:lexical_index

<!-- esoi-base: solution_id=6b704032 name=7c0d47cd description=727fbfd2 advantages=c0ff6bed disadvantages=ea0aa821 artifacts=4f8ac68d uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution relevance)

**Name**: Word matches alone

**Description**: A matter is matched by its words against every specification, weighting the fields that say most, and each match is carried only to the solution it belongs to.

**Advantages**: Because it's the simplest way to answer at no cost, it shows what any addition contributes.

**Disadvantages**: A match on a problem, an ideal or a metric reaches a solution only where that specification belongs to it directly, and a matter in other words finds no solution.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:model_classifier

<!-- esoi-base: solution_id=6b704032 name=bba7d9fb description=de8d581d advantages=b395308d disadvantages=72c71f94 artifacts=16142b95 uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution relevance)

**Name**: AI reads every solution

**Description**: An AI of the fast tier reads a one-line summary of every solution beside the matter and names the solutions it concerns.

**Advantages**: Because it reads meaning, it reaches a matter stated in a person's own words that shares none with any specification.

**Disadvantages**: Every matter costs a model call, and the summaries of a large intent make a long reading, so cost grows with the intent. Its answer can vary between occasions.

**Artifacts**:
- [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../../evaluation/components/solution_relevance/impls/model_classifier.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:lexical_then_model

<!-- esoi-base: solution_id=6b704032 name=a807d5da description=d4658df8 advantages=7f0069d4 disadvantages=2f9f7508 artifacts=f97e19f3 uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution relevance)

**Name**: Word matches, then an AI

**Description**: Word matching proposes a wider list of candidate solutions, and an AI of the fast tier chooses among those candidates only.

**Advantages**: Because the AI reads only candidates, its reading stays short however large the intent, and its judgement removes candidates that matched by words alone.

**Disadvantages**: A solution that word matching missed can't be recovered, so it inherits that omission while still costing a model call for every matter.

**Artifacts**:
- [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-solution-relevance

<!-- esoi-base: name=d4e06627 purpose=1742630d record=7b305eff limitations=029d9228 cascading_conditionals=746801ed solution_ids=6b704032 command=e03daa36 parent_metric_ids=47b1aee9 run_policy_ids=a8083038 cascading_conditionals_instruction=8edfda73 cascading_conditionals_pass=3338ba5c cascading_conditionals_when=775cc910 expiration=7dabd088 -->

**Name**: Relevance completeness

**Purpose**: Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.

**Record**: The balanced score of an implementation over all cases: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15).

**Limitations**: A case drawn from history takes the summary of a change as the matter, which is shorter and more technical than a person's request, and a change that altered a file for an unrelated reason labels a solution it did not concern. The cases labelled by hand are few. A case passes when every solution concerned is returned, so returning every solution would pass every case, and only the F-score counts against that. The cost of an implementation that calls an AI is an estimate.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- free [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: Every implementation that calls no model classifies every case, those drawn from history and those labelled by hand.
  - **Pass**: No comparable implementation scores strictly better.
  - **When**: After the idea tier passes, and whenever the cases or the way relevance is decided change.
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: An implementation that calls an AI classifies one case from end to end.
  - **Pass**: No comparable implementation scores strictly better on the case.
  - **When**: Once a person has approved a budget for the model calls.
- sample [sample=sample:10 | real=yes | gate=competitive]
  - **Instruction**: The same implementation classifies ten cases, reusing the one already run.
  - **Pass**: No comparable implementation scores strictly better on the ten cases.
  - **When**: After the one case passes.
- whole [sample=full | real=yes | tier=final]
  - **Instruction**: The same implementation classifies every case.
  - **When**: After the ten cases pass, within the approved budget.

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution relevance)

**Command**: esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model

**Parent metric ids**:
- [metric-spec-index-recall](../spec_search/RECORDS.md#metric-spec-index-recall) (Recall by words alone)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the cases or the way relevance is decided change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-solution-relevance-fit

<!-- esoi-base: name=2334bb10 purpose=45afb1ee record=e592d15a limitations=30191e14 cascading_conditionals=2f544929 solution_ids=6b704032 parent_metric_ids=d7e91467 measures_metric_ids=0b22358e cascading_conditionals_instruction=2dd4f917 cascading_conditionals_when=71cb5a39 expiration=dc7d225a -->

**Name**: Fit of relevance completeness

**Purpose**: Ensures the metric Relevance completeness measures what its solution exists to achieve, as the intent owner judges it.

**Record**: The intent owner's rating of the metric: the weighted average of one defined level per question of validity (whether it covers what the solution is for, whether it resists being satisfied without the solution improving, and whether its cases represent real use).

**Limitations**: It is one judgement at one time, and judges the metric's design without running it on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution relevance)

**Parent metric ids**:
- [metric-specification-quality](../specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-solution-relevance](#metric-solution-relevance) (Relevance completeness)

**Expiration**: A rating expires when the language of the metric it rates is changed.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
