# Specifications of word_ranking

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../SPECS.md#understanding)

## Solutions

### word-ranking

<!-- esoi-base: name=66f0e465 approach=a33327ce purpose=54569005 description=8251dbb5 out_of_scope=2720aa1b measures_of_success=484fcbef milestones=c5419914 knowledge=60139df7 parameters=b07b53fa inputs=c2aa71db outputs=d43a975c effects=903ea500 usage_notes=a0223b09 application_question=c218c2d9 problem_ids=5ad31ec5 ideal_ids=66e0fcc4 metric_ids=47b1aee9 interface_name=24801d7c implementations=e4035d44 selected=56b5f859 authoritative_metric_id=47b1aee9 delegates_to=140bedbf change_driver=fdf9ba08 ideal_ids_limitations=2a1449d7 milestones_sentence=f29cdbc3 -->

> Chosen now: [Weighted words](#word-rankingweighted-tfidf) (it is the one selected and it leads the metric, 31 of 35 cases).

**Name:** Word ranking

**Approach:** Rank every specification by the words it shares with the task, propose the few that rank highest, and keep one line of each for scanning.

**Purpose:** Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.

**Description:** Where a task shares words with the specifications that bear on it, comparing words finds them at no cost. Every specification is ranked by the words it shares with a task, so the few most likely to bear on it are proposed at once, identically each time and with no judgement spent. Judgement of meaning, where an intent can afford it, then goes to those few instead of to everything specified, and where none is available the ranking is itself the answer. Reading one line of each specification stays a small fraction of reading them all, so a reader can also scan what was not proposed.

**Out of scope:** Meaning beyond the words: a specification that bears on a task worded differently is not found here. It's also not the decision of what reaches the reader, only of what is proposed.

**Measures of success:** The rate at which every specification a task concerns is among the few proposed, while one line for each specification, all taken together, stays a small fraction of reading them all in full.

**Milestones:**
- tier-candidate-recall [metric=metric-spec-index-recall@tier-2 | met=2026-11-03]
  - **Sentence:** Tier 2 of Candidate recall passes: over labelled tasks on this library's own specifications, the selected implementation passes more than the plain overlap of words, the best available baseline.
- tier-passes-real [metric=metric-spec-index-recall@tier-3]
  - **Sentence:** Tier 3 passes: for one real task on another intent's specifications, worded by someone who doesn't know them, every specification the task shares a word with and concerns is among the few proposed.
- final-tier-across [metric=metric-spec-index-recall@tier-final]
  - **Sentence:** The final tier: across 30 real tasks on 5 diverse intents, the selected implementation passes more than the baseline, and every miss is a task that shares no word with what it concerns.

**Knowledge:**
- A word that is rare across documents identifies a document better than a common one, and a word in a title better than one in the body, so words are weighted by rarity and by the field they appear in. *(theory; Sparck Jones, A Statistical Interpretation of Term Specificity, 1972; Robertson, Zaragoza and Taylor, Simple BM25 Extension to Multiple Weighted Fields, 2004)* <!-- k-spec-search-2 -->

**Parameters:** How many specifications are proposed, and how many of those each one connects to are brought along.

**Inputs:** A task in its own words, and the intent's specifications with the words of each.

**Outputs:** The specifications that share words with the task, best first, each with its score and the words matched.

**Effects:** None.

**Usage notes:** Use for a first narrowing before any judgement of meaning, or alone where none is available.

**Application question:** What task's words should be matched against your specifications, and how many specifications should be proposed?

**Problem ids:**
- [prob-intent-specs-not-found-for-new-input](../SPECS.md#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

**Ideal ids:**
- [ideal-right-spec-at-the-right-time](../SPECS.md#ideal-right-spec-at-the-right-time) (Focused attention)
  - **Limitations:** Only what a task's words can point to is within the measurement; whether nothing that bears on the task is missing depends also on meaning.

**Metric ids:**
- [metric-spec-index-recall](#metric-for-word-ranking)

**Interface name:** rank_by_words

**Implementations:**
- [weighted-tfidf](#word-rankingweighted-tfidf) (Weighted words)
- [term-overlap](#word-rankingterm-overlap) (Plain overlap of words)

**Selected:** [weighted-tfidf](#word-rankingweighted-tfidf) (Weighted words)

**Authoritative metric id:** [metric-spec-index-recall](#metric-for-word-ranking)

**Delegates to:**
- none

**Change driver:** ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### word-ranking:weighted-tfidf

<!-- esoi-base: name=ab152d06 description=f6aa1698 advantages=810c9d71 disadvantages=e7ceb040 artifacts=0a269c31 solution_id=0a1344c5 -->

**Name:** Weighted words

**Description:** A word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. A specification's rank is the sum of what each word it shares with the task counts, with singular and plural forms taken as one word.

**Advantages:** The rare word that identifies a specification outweighs the common words of a long one. Nothing is learned from one intent's use, so it serves any intent as it is.

**Disadvantages:** How much each field counts is chosen, not learned from use, and every specification's words must be counted before a task is ranked.

**Artifacts:**
- [implementations/python/esoi/understanding/spec_search/spec_index.py::weighted_tfidf](../spec_index.py)
- $ esoi spec find TEXT | proposes specifications by weighted words
- $ esoi spec show ID --tier N | reads one specification at the depth asked

**Solution id:** [word-ranking](#word-ranking) (Word ranking)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### word-ranking:term-overlap

<!-- esoi-base: name=aa376435 description=2daa015b advantages=8e4e9241 disadvantages=e80981ee artifacts=81287bc7 solution_id=0a1344c5 -->

**Name:** Plain overlap of words

**Description:** Specifications are ranked by the count of words they share with a task, every word and every field counting the same.

**Advantages:** Nothing is simpler to build or to explain, and nothing needs counting beforehand.

**Disadvantages:** The common words of a long specification outweigh the rare word that identifies a short one.

**Artifacts:**
- [implementations/python/esoi/understanding/spec_search/spec_index.py::term_overlap](../spec_index.py)

**Solution id:** [word-ranking](#word-ranking) (Word ranking)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Word ranking

<!-- esoi-base: purpose=1532b010 cascading_conditionals=bb1a7637 expiration=5b43acb1 solution_ids=0a1344c5 measuring_solution_ids=54af77c5 parameters=dc34d05d command=7c4b6a52 parent_metric_ids=19500e18 run_policy_ids=a8083038 cascading_conditionals_instruction=a37c3eb2 cascading_conditionals_rating=1800223e cascading_conditionals_pass=0f9b01de cascading_conditionals_when=2262e654 -->

**Metric id:** metric-spec-index-recall · **Measures:** [word-ranking](#word-ranking)

> **Formula:** The share of cases passed: a labelled task passes when every specification it concerns is among the first few ranked, and the scan passes when one line for each specification, all taken together, i...

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Reference-set check** ([reference-set-check](../../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check)): Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

**Purpose:** The share of cases passed: a labelled task passes when every specification it concerns is among the first few ranked, and the scan passes when one line for each specification, all taken together, is under a set fraction of the size of every specification in full.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would place the specifications a task concerns among the few proposed, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** A check with no cost: labelled tasks over this library's own specifications are ranked, and one line for each specification is measured against every specification in full. The plain overlap of words is ranked on the same tasks as the best available baseline.
  - **Rating:** A task passes when every specification it concerns is among the first few ranked, and the scan passes when one line for each specification, all taken together, is under a set fraction of every specification in full; the value is the share of cases passed.
  - **Pass:** The value is above the baseline's.
  - **When:** After the idea tier passes, and when the ranking or the labelled tasks change.
- one-task [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real task on another intent's specifications, worded by someone who doesn't know them, is ranked; a simulated AI intent owner who has read every specification labels which the task concerns.
  - **Rating:** The task passes when every specification it concerns and shares a word with is among the first few ranked.
  - **Pass:** The task passes.
  - **When:** After the offline tier passes, once another intent offers a task and its specifications.
- thirty-tasks [sample=sample:30 | real=yes | gate=competitive | tier=final]
  - **Instruction:** Thirty real tasks across five diverse intents are ranked and labelled in the same way, by the selected implementation and by the baseline. Every task is ranked, since ranking costs nothing.
  - **Rating:** As offline, over the thirty tasks.
  - **Pass:** The value is above the baseline's, and every task missed shares no word with what it concerns.
  - **When:** After one task passes, once five intents offer tasks.

**Expiration:** Results expire when the ranking or the labelled tasks change; a tier's result otherwise stands.

**Solution ids:**
- [word-ranking](#word-ranking) (Word ranking)

**Measuring solution ids:**
- [measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)
- [reference-set-check](../../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Reference-set check)

**Parameters:**

- **Real measurement** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: labelled tasks over the library's own specifications, and the scan of one line for each specification. Pass rule: a task passes when every specification it concerns is among the first few ranked, and the scan passes when its lines, all taken together, are under a set fraction of every specification in full. Ensures: Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full. Limits: A task that shares no words with the specification it concerns is expected to be missed. The tasks are labelled over this library's own specifications, so the result may not hold for specifications written in another vocabulary.
- **Reference-set check** ([reference-set-check](../../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check))
  - **Question:** Which items must each case's returned set hold, and which must it never hold?
  - **Answer:** For each task the specifications it concerns, none forbidden, and the cap of the few ranked; the scan's cap is the set fraction of every specification in full.

**Command:** esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap

**Parent metric ids:**
- [metric-spec-search](../SPECS.md#metric-for-specification-search)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
