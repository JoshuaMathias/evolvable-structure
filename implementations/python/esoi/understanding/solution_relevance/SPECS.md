# Specifications of solution_relevance

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-relevant-solutions-not-named

<!-- esoi-base: name=d91db111 description=7692c7c5 who_has_it=f747ced3 significance=5b03f7d6 impediment=9a9769fb constraints=f9d42f8a workarounds=01498f8d solution_ids=db3c2b7c ideal_ids=b05b800b parent_problem_ids=5ad31ec5 -->

**Name:** Relevant solutions unknown

**Description:** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.

**Who has it:** Those who decide where a matter is taken up, and the owners of the solutions it concerns.

**Significance:** On one extreme, a solution the matter concerns is left out, so what it knows is absent and its owner learns of the matter after the fact; on the other extreme, every solution is consulted on every matter, and the cost of judging grows with the size of the intent instead of the matter.

**Impediment:** A matter arrives in its own words, not in those of any specification, and it may reach a solution only through a problem that solution addresses or a metric that measures it. The answer is seldom one solution.

**Constraints:** Identify every solution a matter concerns, counting an omitted solution as costlier than an extra one. Keep those identified few enough that each can be judged on its own. Cost little enough to apply to every matter.

**Workarounds:** Reading an overview of everything, asking whoever knows the system, and directing a matter by its kind instead of by what it concerns.

**Solution ids:**
- [solution-relevance](#solution-relevance) (Identify relevant solutions)
- [solution-placement](../solution_placement/SPECS.md#solution-placement) (Place a new solution)

**Ideal ids:**
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (Relevant awareness)

**Parent problem ids:**
- [prob-intent-specs-not-found-for-new-input](../spec_search/SPECS.md#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-no-solution-skipped

<!-- esoi-base: name=8f4ff6b5 principle=cf6bd664 state_description=d314dd8e hints_of_measurement=634cbb0d problem_ids=477ee40b solution_ids=db3c2b7c parent_ideal_ids=66e0fcc4 -->

**Name:** Relevant awareness

**Principle:** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.

**State description:** I stand at the edge of a wide pasture at dusk and call once, in my own words, naming no animal. Among a hundred grazing, three heads lift: the two I had in mind, and one at the far fence I hadn't thought of, which turns out to be the one that is limping. All the others go on grazing and don't lose a mouthful. I walk out to the three and tend to each. On the way back I pass the rest of the herd, and none of them has turned toward the gate.

**Hints of measurement:** The share of matters for which every solution concerned is brought to awareness approaches one, while the share of solutions brought to awareness that the matter did not concern declines, at a cost small enough to apply to every matter.

**Problem ids:**
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (Relevant solutions unknown)
- [prob-existing-solution-unused](../../SPECS.md#prob-existing-solution-unused) (Existing solution unused)

**Solution ids:**
- [solution-relevance](#solution-relevance) (Identify relevant solutions)
- [solution-placement](../solution_placement/SPECS.md#solution-placement) (Place a new solution)

**Parent ideal ids:**
- [ideal-right-spec-at-the-right-time](../spec_search/SPECS.md#ideal-right-spec-at-the-right-time) (Focused attention)

## Solutions

### solution-relevance

<!-- esoi-base: name=f875fff6 approach=e5218609 purpose=d67e8734 description=8d4a6018 out_of_scope=e4671e26 measures_of_success=85fe4677 milestones=04407aa6 knowledge=f1d9fbbc parameters=c7b8834a inputs=0c80b12b outputs=b384175a effects=903ea500 usage_notes=b966bbc0 application_question=dbbbaa78 problem_ids=477ee40b ideal_ids=d485be77 metric_ids=e8207d39 interface_name=74e97341 implementations=b3f2fef7 selected=43e55c70 authoritative_metric_id=0b22358e ideal_ids_limitations=6d9028b3 milestones_sentence=b3c37dc1 -->

> Chosen now: [Word Matches Weighted by Connections](#solution-relevanceindex_with_links) (it is the one selected and it leads the metric, 53 of 86 cases).

**Name:** Identify relevant solutions

**Approach:** Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each.

**Purpose:** Identify every solution a matter concerns.

**Description:** What an intent has already learned about a matter can be brought to it only once it is known which solutions the matter concerns. A matter arrives in its own words and may resemble a problem, an ideal or a metric more than any solution, so it is compared with everything the intent specifies and answered with the solutions it concerns and the level above each. Omitting a solution costs what that solution knows, while an extra one costs only the attention to judge it, so completeness is valued above economy, at a cost low enough to apply to every matter. Each solution is returned with what brought it, so a person can see why it was identified.

**Out of scope:** What each solution then makes of the matter. It's also not a search for a specification to read.

**Measures of success:** The completeness with which the solutions a matter concerns are identified, with few that it does not concern, for the cost spent.

**Milestones:**
- esoi-s-own [met=2026-11-08]
  - **Sentence:** On ESOI's own cases, the selected implementation has the highest balanced score on Relevance completeness among those compared, above matching by words alone, the best available baseline.
- those-cases-solution
  - **Sentence:** On those cases, every solution a matter concerns is identified in at least 9 of 10, with at least a quarter of the solutions identified being ones the matter concerns.
- same-holds-cases
  - **Sentence:** The same holds on cases drawn from 3 intents other than ESOI's own.

**Knowledge:**
- An intent's history labels itself: a change concerned the solutions whose implementations it altered, so cases are drawn from history with no one labelling them. *(assumption; Chosen for this solution's metric)* <!-- k-solution-relevance-1 -->
- Where omitting a relevant item costs more than including an irrelevant one, effectiveness is measured with recall weighted above precision by a factor fixed in advance. *(theory; The F-measure: van Rijsbergen, Information Retrieval, 1979)* <!-- k-solution-relevance-2 -->
- Two people rarely choose the same words for the same thing, so matching by shared words misses matters stated in a person's own terms, and that is where reading for meaning earns its cost. *(evidence; Furnas, Landauer, Gomez and Dumais, The Vocabulary Problem in Human-System Communication, 1987)* <!-- k-solution-relevance-3 -->
- Reading for meaning identified every solution concerned in more cases than matching by words (64 of 86 against 53), at a cost that put its balanced score below the selected implementation's (0.503 against 0.629); so completeness is next sought without a model call for every matter. *(evidence; This library's recorded results for the relevance cases, 2026-11-08, reviewed 2026-12-11)* <!-- k-solution-relevance-4 -->
- An implementation that returned every solution would be complete on every case, yet its F-score is 0.14 where the selected implementation's is 0.49; so implementations are compared by the balanced score, never by the count of cases on which every solution concerned was returned. *(evidence; Measured on this metric's 106 cases as they stood on 2026-12-14, with a stand-in that returns every solution)* <!-- k-solution-relevance-5 -->

**Parameters:** result_count (How many solutions are returned before the level above each is added)

**Inputs:** matter (A matter in its own words), specifications (The intent's specifications)

**Outputs:** ranked_solutions (Solutions best first, each with a score and the specifications that brought it)

**Effects:** None.

**Usage notes:** Use when a matter arrives, before any solution is judged on it.

**Application question:** What matter do you want matched to your solutions, and to how many of them?

**Problem ids:**
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (Relevant solutions unknown)
- [prob-existing-solution-unused](../../SPECS.md#prob-existing-solution-unused) (Existing solution unused)

**Ideal ids:**
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (Relevant awareness)
  - **Limitations:** A matter that concerns something no specification yet describes is outside the measurement, since every case names solutions that exist.
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)
  - **Limitations:** Whether a solution identified is then leveraged is outside the measurement, which sees only whether it was identified.

**Metric ids:**
- [metric-solution-relevance](#metric-for-identify-relevant-solutions)
- [metric-solution-consideration-fit](../solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit)

**Interface name:** relevant_solutions

**Implementations:**
- [index_with_links](#solution-relevanceindex_with_links) (Word Matches Weighted by Connections)
- [lexical_index](#solution-relevancelexical_index) (Word Matches Alone)
- [model_classifier](#solution-relevancemodel_classifier) (AI Reading of Every Solution)
- [lexical_then_model](#solution-relevancelexical_then_model) (Word Matches, then an AI)

**Selected:** [index_with_links](#solution-relevanceindex_with_links) (Word Matches Weighted by Connections)

**Authoritative metric id:** [metric-solution-relevance](#metric-for-identify-relevant-solutions)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-relevance:index_with_links

<!-- esoi-base: name=e454d56f description=1efe847d advantages=19e15d02 disadvantages=6122937f artifacts=4f8ac68d solution_id=6b704032 uses_solution_ids=d96dea04 -->

**Name:** Word Matches Weighted by Connections

**Description:** A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out.

**Advantages:** Because connections add weight, a solution that a matter approaches through its problem, ideal or metric ranks above one that merely shares a word. Because it calls no AI, it costs nothing and gives the same answer every time.

**Disadvantages:** A matter that shares no word with any specification finds no solution. Connections can lift a neighbouring solution the matter did not concern.

**Artifacts:**
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Solution id:** [solution-relevance](#solution-relevance) (Identify relevant solutions)

**Uses solution ids:**
- [spec-search](../spec_search/SPECS.md#spec-search) (Search specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### solution-relevance:lexical_index

<!-- esoi-base: name=40a6615a description=4902fd96 advantages=677f23f2 disadvantages=a82f93c9 artifacts=4f8ac68d solution_id=6b704032 uses_solution_ids=d96dea04 -->

**Name:** Word Matches Alone

**Description:** A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts once toward the solutions that specification names; scores are summed per solution, and a solution scoring under a quarter of the best is left out.

**Advantages:** It's the simplest to build and to explain, costs nothing and gives the same answer every time.

**Disadvantages:** A solution gains nothing from being approached through several of its specifications, so one that merely shares a word can outrank it, and a matter in other words finds no solution.

**Artifacts:**
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Solution id:** [solution-relevance](#solution-relevance) (Identify relevant solutions)

**Uses solution ids:**
- [spec-search](../spec_search/SPECS.md#spec-search) (Search specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### solution-relevance:model_classifier

<!-- esoi-base: name=01878809 description=213633bd advantages=b395308d disadvantages=72c71f94 artifacts=16142b95 solution_id=6b704032 uses_solution_ids=d96dea04 -->

**Name:** AI Reading of Every Solution

**Description:** An AI of the fast tier reads the matter beside a one-line summary of every solution, taken from the index of specifications that search keeps, and names the solutions it concerns.

**Advantages:** Because it reads meaning, it reaches a matter stated in a person's own words that shares none with any specification.

**Disadvantages:** Every matter costs a model call, and the summaries of a large intent make a long reading, so cost grows with the intent. Its answer can vary between occasions.

**Artifacts:**
- [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../../evaluation/components/solution_relevance/impls/model_classifier.py)

**Solution id:** [solution-relevance](#solution-relevance) (Identify relevant solutions)

**Uses solution ids:**
- [spec-search](../spec_search/SPECS.md#spec-search) (Search specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### solution-relevance:lexical_then_model

<!-- esoi-base: name=ff86dcfc description=d4658df8 advantages=7f0069d4 disadvantages=2f9f7508 artifacts=f97e19f3 solution_id=6b704032 uses_solution_ids=d96dea04 -->

**Name:** Word Matches, then an AI

**Description:** Word matching proposes a wider list of candidate solutions, and an AI of the fast tier chooses among those candidates only.

**Advantages:** Because the AI reads only candidates, its reading stays short however large the intent, and its judgement removes candidates that matched by words alone.

**Disadvantages:** A solution that word matching missed can't be recovered, so it inherits that omission while still costing a model call for every matter.

**Artifacts:**
- [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py)

**Solution id:** [solution-relevance](#solution-relevance) (Identify relevant solutions)

**Uses solution ids:**
- [spec-search](../spec_search/SPECS.md#spec-search) (Search specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Identify relevant solutions

<!-- esoi-base: purpose=7b305eff cascading_conditionals=c102641e expiration=7dabd088 solution_ids=6b704032 measuring_solution_ids=cd4c6f6b parameters=03539337 command=e03daa36 parent_metric_ids=19500e18 run_policy_ids=a8083038 cascading_conditionals_instruction=1c3eaa43 cascading_conditionals_pass=9c868d07 cascading_conditionals_when=35c27cb4 -->

**Metric id:** metric-solution-relevance · **Measures:** [solution-relevance](#solution-relevance)

> **Formula:** The balanced score of an implementation over all cases: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any imp...

**Formula:**

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The balanced score of an implementation over all cases: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15).

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would identify every solution a matter concerns, with few that it does not concern, at a cost every matter can bear, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- free [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** A check with no model call: every implementation that calls no AI classifies every case, those drawn from history and those labelled by hand.
  - **Pass:** No other implementation scored on the same cases has a higher balanced score.
  - **When:** After the idea tier passes, and whenever the cases or the way relevance is decided change.
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** An implementation that calls an AI classifies one case from end to end.
  - **Pass:** No other implementation has a higher balanced score on the case.
  - **When:** After the free tier passes, once a person has approved a budget for the model calls.
- sample [sample=sample:10 | real=yes | gate=competitive]
  - **Instruction:** The same implementation classifies ten cases, reusing the one already run.
  - **Pass:** No other implementation has a higher balanced score on the ten cases.
  - **When:** After the one case passes.
- whole [sample=full | real=yes | gate=competitive]
  - **Instruction:** The same implementation classifies every case drawn from ESOI's own history and labelled by hand.
  - **Pass:** No other implementation has a higher balanced score on all cases.
  - **When:** After the ten cases pass, within the approved budget.
- other-intents [sample=sample:90 | real=yes | tier=final]
  - **Instruction:** Every implementation still standing classifies cases drawn in the same way from three intents other than ESOI's own, thirty from each.
  - **When:** After all of ESOI's own cases pass, once three other intents have a history to draw cases from.

**Expiration:** Results expire when the cases or the way relevance is decided change; a tier's result otherwise stands.

**Solution ids:**
- [solution-relevance](#solution-relevance) (Identify relevant solutions)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: matters, drawn from requests and from summaries of changes in history, each with the solutions it concerns. Pass rule: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. Limits: A case drawn from history takes the summary of a change as the matter, which is shorter and more technical than a person's request, and a change that altered something for an unrelated reason labels a solution it did not concern. The cases labelled by hand are few. The cost of an implementation that calls an AI is an estimate.
- **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** The matters and the solutions each concerns, labelled by hand and from history before any implementation is scored; an implementation that learns is scored only on matters it did not learn from.

**Command:** esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model

**Parent metric ids:**
- [metric-spec-search](../spec_search/SPECS.md#metric-for-search-specifications)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Measures metric ids.
