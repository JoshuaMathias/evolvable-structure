# Records of solution_relevance

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-relevant-solutions-not-named

<!-- esoi-base: name=3f570b2c description=3ec6ae25 who_has_it=23ce6ff7 significance=1ca43d57 impediment=dc0894ac workarounds=9e82fe04 solution_ids=6b704032 ideal_ids=b05b800b parent_problem_ids=5ad31ec5 -->

**Name**: The solutions a matter concerns are not named

**Description**: A change, an outside candidate, a request or a bug report concerns some of a project's solutions, and no step of the work names which. A pass is then either broad, judging everything from general knowledge, or narrow by guess, and a solution that needed consideration is skipped.

**Who has it**: An agent harness or a hub that fans work out to one pass per solution, and a person triaging a request across a project with many solutions.

**Significance**: A skipped solution is a skipped consideration: its records and its owner do not see the matter in that pass. An extra one costs a pass.

**Impediment**: A request uses its own words, not a record's; the solution it concerns may be reached only through a problem, a metric or an implementation's name; the right answer is several solutions and the parent level, not one record.

**Workarounds**: Reading the README of each intent; the specification index, which ranks records, not solutions; routing a request by kind of answer, which does not say which solutions it concerns.

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution Relevance)

**Ideal ids**:
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (No relevant solution skipped)

**Parent problem ids**:
- [prob-intent-specs-not-found-for-new-input](../spec_search/RECORDS.md#prob-intent-specs-not-found-for-new-input) (Specifications not found for new input)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-no-solution-skipped

<!-- esoi-base: name=dcaa3a8f principle=42fa8bb4 state_description=de367d03 hints_of_measurement=9820f733 problem_ids=477ee40b solution_ids=6b704032 parent_ideal_ids=66e0fcc4 -->

**Name**: No relevant solution skipped

**Principle**: Every solution a matter concerns is named for its own consideration, with few that it does not concern.

**State description**: For any change, candidate or request, the solutions it concerns are listed best first, with the parent level of each, so a caller starts one pass per solution and none is skipped.

**Hints of measurement**: On labelled cases from a repository's history and from hand-written requests, every gold solution is returned (recall) and most returned solutions are gold (precision), at a cost and time a fan-out can pay.

**Problem ids**:
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (The solutions a matter concerns are not named)
- [prob-existing-solution-unused](../../RECORDS.md#prob-existing-solution-unused) (Existing solution left unused)

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution Relevance)

**Parent ideal ids**:
- [ideal-right-spec-at-the-right-time](../spec_search/RECORDS.md#ideal-right-spec-at-the-right-time) (Right specification at the right time)

## Solutions

### solution-relevance

<!-- esoi-base: name=efd362d5 description=15d94cd9 purpose=20d23ade approach=ec8ca03e out_of_scope=7dd64bfe measures_of_success=43da653a milestones=8b143528 knowledge=1328a998 parameters=700bcba3 inputs=76144c01 outputs=0aa6c12f effects=68417e71 usage_notes=605b0f5e problem_ids=477ee40b ideal_ids=b05b800b metric_ids=0b22358e interface_name=74e97341 implementations=b3f2fef7 selected=43e55c70 authoritative_metric_id=0b22358e delegates_to=d96dea04 change_driver=fdf9ba08 -->

> Chosen now: [Index with links](#solution-relevanceindex_with_links) (it leads the metric, 53 of 86 cases).

**Name**: Solution Relevance

**Description**: Names the solutions a change, a candidate or a request concerns, best first, so each gets its own consideration; measured as a multi-label classification where a missed solution costs most.

**Purpose**: Name, for any change, candidate or request, the solutions that need their own consideration, so none is skipped.

**Approach**: Rank the records a text matches, carry each match to the solution it belongs to or links to, keep the solutions that score near the best, and add the parent level after them.

**Out of scope**: Assembling the prompt for each solution (Solution Consideration does that); ranking records rather than solutions (Spec Search does that); deciding what kind of answer a request wants.

**Measures of success**: Every gold solution is returned on most cases, with at least a quarter of the returned solutions gold, at no model cost for the free arms.

**Milestones**:
1. Solution relevance, free stage: recall of the gold solutions on this repository's mined and hand-labelled cases above the lexical baseline at the same precision floor (metric-solution-relevance).
2. A cheap model classifier arm measured on a staged sample with an approved budget.

**Knowledge**:
- A commit's subject and the files it changed are an objective label: the solutions whose implementation files it touched needed consideration. *(best guess; the solution's knowledge field of solution-relevance, migrated 2026-11-08)* <!-- k-solution-relevance-1 -->
- Recall counts most, since a missed solution is a skipped consideration; a precision floor keeps the fan-out affordable. *(best guess; the solution's knowledge field of solution-relevance, migrated 2026-11-08)* <!-- k-solution-relevance-2 -->
- Lexical matching misses requests that share no word with a record, which is where a semantic or model arm earns its cost. *(best guess; the solution's knowledge field of solution-relevance, migrated 2026-11-08)* <!-- k-solution-relevance-3 -->

**Parameters**: limit (how many solutions before their parents, default 5); arm (default: the selected one).

**Inputs**: The specification index of a repository and the text of a change, a candidate or a request.

**Outputs**: Solutions best first, each with a score and the records that reached it; the caller adds the parents.

**Effects**: None; it reads only the index it is given.

**Usage notes**: `esoi consider TEXT --list` shows the solutions and their parents; the cases come from any repository's history with esoi.understanding.solution_relevance.relevance_cases.mine and its own hand-labelled cases.

**Problem ids**:
- [prob-relevant-solutions-not-named](#prob-relevant-solutions-not-named) (The solutions a matter concerns are not named)
- [prob-existing-solution-unused](../../RECORDS.md#prob-existing-solution-unused) (Existing solution left unused)

**Ideal ids**:
- [ideal-no-solution-skipped](#ideal-no-solution-skipped) (No relevant solution skipped)

**Metric ids**:
- [metric-solution-relevance](#metric-solution-relevance) (Relevant solutions named, recall first)

**Interface name**: relevant_solutions

**Implementations**:
- [index_with_links](#solution-relevanceindex_with_links) (Index with links)
- [lexical_index](#solution-relevancelexical_index) (Lexical index)
- [model_classifier](#solution-relevancemodel_classifier) (Cheap model over every solution)
- [lexical_then_model](#solution-relevancelexical_then_model) (Lexical candidates, then a cheap model)

**Selected**: [index_with_links](#solution-relevanceindex_with_links) (Index with links)

**Authoritative metric id**: [metric-solution-relevance](#metric-solution-relevance) (Relevant solutions named, recall first)

**Delegates to**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-relevance:index_with_links

<!-- esoi-base: solution_id=6b704032 name=5c1c4440 description=9dce5632 advantages=076ce4de disadvantages=6701e459 artifacts=4f8ac68d uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution Relevance)

**Name**: Index with links

**Description**: The field-weighted lexical hits of the specification index plus the solutions and implementations each hit links to (a linked record scores half of the hit that brought it), summed per solution, keeping those near the best.

**Advantages**: A problem, metric or ideal that matched brings its solution; free, deterministic and fast.

**Disadvantages**: Finds nothing for a text that shares no word with any record; links can bring a neighbour that was not needed.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:lexical_index

<!-- esoi-base: solution_id=6b704032 name=d15737a5 description=21508991 advantages=395c2965 disadvantages=81a3f5c9 artifacts=4f8ac68d uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution Relevance)

**Name**: Lexical index

**Description**: BASELINE: the field-weighted lexical hits of the specification index, each carried to the solution it belongs to.

**Advantages**: The simplest free classifier; shows what following links adds.

**Disadvantages**: A match on a problem or metric reaches its solution only when the record links it directly.

**Artifacts**:
- [implementations/python/esoi/understanding/solution_relevance/relevance.py](relevance.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:model_classifier

<!-- esoi-base: solution_id=6b704032 name=c48669a7 description=dde49b4a advantages=79303c60 disadvantages=bf3b4c4b artifacts=16142b95 uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution Relevance)

**Name**: Cheap model over every solution

**Description**: PAID: a cheap model reads every solution's one-line summary and the matter, and names the solutions it concerns (the prompt and the reading of the reply are relevance.classification_prompt and relevance.parse_ids; the caller supplies the model).

**Advantages**: Reaches a request that shares no word with any record (a person's request in their own words).

**Disadvantages**: One model call per matter, and the summaries of a large project make a long prompt.

**Artifacts**:
- [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../../evaluation/components/solution_relevance/impls/model_classifier.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### solution-relevance:lexical_then_model

<!-- esoi-base: solution_id=6b704032 name=5ec5e08c description=40308312 advantages=f40273ce disadvantages=344b232d artifacts=f97e19f3 uses_solution_ids=d96dea04 -->

**Solution id**: [solution-relevance](#solution-relevance) (Solution Relevance)

**Name**: Lexical candidates, then a cheap model

**Description**: PAID: the lexical arm's wider candidate list, then a cheap model chooses among those candidates only.

**Advantages**: A short prompt; precision from the model's judgement.

**Disadvantages**: Cannot recover a solution the lexical candidates missed.

**Artifacts**:
- [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py)

**Uses solution ids**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-solution-relevance

<!-- esoi-base: name=7c24c1c4 purpose=987632ff record=4c68eaa6 limitations=714535e3 cascading_conditionals=81875c8a solution_ids=6b704032 command=e03daa36 parent_metric_ids=47b1aee9 run_policy_ids=a8083038 cascading_conditionals_when=ef4870bd -->

**Name**: Relevant solutions named, recall first

**Purpose**: Measures whether, for a change, a candidate or a request, every solution that needed its own consideration is named, and how few that did not, at what cost: on cases mined from a repository's history (a commit's subject in, the solutions whose code it changed out) and hand-labelled cases for requests, outside candidates and bug reports, with a held-out share.

**Record**: Per arm, the mean F2 score of the cases (each case's F-score with recall weighing four times precision, fixed before any arm was scored with it) as the accuracy of the balanced score with [balance.solution_relevance] (accuracy 0.7, cost 0.15, time 0.15); a case passes when every gold solution is returned; mean recall, mean precision and the cases that missed a solution are in the details.

**Limitations**: A commit subject is shorter and more technical than a request; a commit that changed a file for an unrelated reason labels a solution that did not need consideration; the hand-labelled cases are few. The model arms are priced by an estimate of four characters a token.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive]
  - **When**: the free arms classify every mined and hand-labelled case of this repository: seconds
- one [sample=sample:1 | real=yes | gate=competitive]
  - **When**: a cheap model arm and an approved budget: one case end to end
- sample [sample=sample:10 | real=yes | gate=competitive]
  - **When**: the model arm passed its one case: ten cases
- whole [sample=full | real=yes]
  - **When**: the model arm leads on the sample, within the approved budget

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution Relevance)

**Command**: esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model

**Parent metric ids**:
- [metric-spec-index-recall](../spec_search/RECORDS.md#metric-spec-index-recall) (Specification recall at k)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-solution-relevance-fit

<!-- esoi-base: name=e6ba50cd purpose=5e9d9663 record=d2932c71 limitations=4cc998de cascading_conditionals=2f544929 solution_ids=6b704032 parent_metric_ids=d7e91467 measures_metric_ids=0b22358e cascading_conditionals_when=ba47fc56 -->

**Name**: Whether metric-solution-relevance fits its solution

**Purpose**: The intent owner's judgement of whether metric-solution-relevance measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.

**Record**: The intent owner's tier 1 rating of the metric on the metric-fit scale: one defined level and a reason per validity question (coverage, resistance to gaming, representative cases), the score computed from them (esoi.record_tier_one with role=owner; the AI acting as owner, a person able to override).

**Limitations**: One person's judgement at one time; it does not test the metric on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Solution ids**:
- [solution-relevance](#solution-relevance) (Solution Relevance)

**Parent metric ids**:
- [metric-specification-quality](../specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-solution-relevance](#metric-solution-relevance) (Relevant solutions named, recall first)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
