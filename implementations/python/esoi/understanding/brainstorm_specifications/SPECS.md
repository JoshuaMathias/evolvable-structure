# Specifications of brainstorm_specifications

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-set-decided-from-what-was-named

<!-- esoi-base: name=20559e1d description=1fcf8826 who_has_it=19d12a81 significance=c0d4f171 impediment=7c6b8989 constraints=be4a1439 workarounds=c9592d00 solution_ids=79552eed ideal_ids=ba150141 -->

**Name:** Set decided from what was named

**Description:** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.

**Who has it:** Intent owners, and the AIs and people who write specifications for them.

**Significance:** A problem left out is not opposed, an ideal left out sets no direction and a solution left out is not weighed, so the intent is carried out for the part that was named, and what was missed is found when something built from the set falls short.

**Impediment:** Brainstorming happens in one head or in a free list that ends when the ideas feel enough. What the intent already says and the solutions already available could suggest more, and neither is read for that.

**Constraints:** Propose widely, so that an unusual candidate is still listed. Keep each candidate cheap to read and discard. Let the type decide what a candidate is, so a problem is a state and not a task.

**Workarounds:** A free list written by the owner, asking a colleague, and looking at similar intents.

**Solution ids:**
- [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Ideal ids:**
- [ideal-nothing-that-matters-missed](#ideal-nothing-that-matters-missed) (Nothing that matters missed)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-nothing-that-matters-missed

<!-- esoi-base: name=f5a5c873 principle=427f1b77 state_description=167902c1 hints_of_measurement=b07cf0ff problem_ids=29c0f4cd solution_ids=79552eed -->

**Name:** Nothing that matters missed

**Principle:** A set is decided among everything worth considering, including what its owner had not thought of.

**State description:** I sit down to decide what belongs in the set and a long list is already on the table. Some entries I would have written myself. A few I would not have thought of, and one of them changes what I decide. Most I put aside in a moment, and none of them cost me more than a glance. When the set is done I do not wonder what I forgot, and later no part of the intent turns out to have been left off.

**Hints of measurement:** The share of final sets that include a candidate the owner had not named rises, the share of candidates accepted stays above nothing, and the specifications added to a set after something built from it falls short decline.

**Problem ids:**
- [prob-set-decided-from-what-was-named](#prob-set-decided-from-what-was-named) (Set decided from what was named)

**Solution ids:**
- [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### brainstorm-specifications

<!-- esoi-base: name=c63d1bcd approach=5de201a1 purpose=ff35af23 description=96632c8c out_of_scope=ed8cb6c4 measures_of_success=625a0ac8 milestones=825a13ad limitations=b2b8e7da knowledge=a812e86c parameters=9ce9b6ac inputs=1cdcb7f9 outputs=fb89960c effects=6f9286ec usage_notes=7e212173 application_question=4ad5ee15 problem_ids=29c0f4cd ideal_ids=ba150141 metric_ids=782b00aa interface_name=482ae816 implementations=9f001192 selected=77035474 authoritative_metric_id=782b00aa milestones_sentence=688f2e19 -->

> Chosen now: [Proposals for What a Search Leaves Uncovered](#brainstorm-specificationspropose-from-context) (it is the one selected).

**Name:** Brainstorm specifications

**Approach:** Find what already exists, apply what fits, and propose new candidates only for the rest. (1) Find the existing specifications of the type that could apply: for solutions with Find an applicable solution, foundational and library ones first; for problems or ideals, reusable ones from the library, if any. (2) For solutions only, apply each found candidate with Apply a solution to an intent, which answers its application question with a certainty, binds its parameters and applies its measures, and marks the candidate applies, does not apply, or applies but needs a new one. For each solution, also break its measures of success into potential purpose statements, one for each thing that would show success, covering every part of its approach and every ideal it works toward; find a metric solution for each purpose with Find an applicable solution (a metric is a solution, foundational measures first), apply it, or, when none is found, propose a new metric solution starting from that purpose. (3) Propose new candidates freely and widely for what is still uncovered, using the question the type exists to answer, read from the template data by the type.

**Purpose:** Put in front of whoever decides a set of specifications every candidate worth considering, reused where one exists and new where none does, including those they had not named.

**Description:** A set of problems, ideals or solutions decided from what its owner can name at the time omits what the owner has not thought of, and rebuilds what already exists. Finding the specifications of the type that could already apply, applying the ones that fit, and only then proposing new candidates for what is still uncovered, brings in both what exists and what would otherwise be missed. The choice is left to the owner or to Write specifications. Its definition of best differs from deciding the set: it rewards coverage and surprise, fewer misses of what matters, and not correctness, since a wrong candidate costs a glance and a missed one costs a part of the intent.

**Out of scope:** Deciding which candidates belong, writing the new ones in full, linking them and judging whether they are true; a candidate is a proposal.

**Measures of success:** How often the final set includes something the brainstorm proposed that the owner had not named, how much of the set is reused and not rebuilt, how many of each solution's measures of success are covered by an applied or proposed metric solution, the share of the perspectives that bear on the set that contributed or were named as missing, and the share of candidates accepted.

**Milestones:**
- set-extended-one [metric=metric-brainstorm-specifications@tier-3]
  - **Sentence:** One intent's final set includes a candidate that the brainstorm proposed and its owner had not named.
- set-extended-thirty [metric=metric-brainstorm-specifications@tier-4]
  - **Sentence:** Thirty sets do the same, with a share of candidates accepted that is above the baseline's.

**Limitations:** A candidate can only draw on the intent's context, the specifications that exist and the solutions available, so what none of them holds is not proposed.

**Knowledge:**
- Generating candidates is its own solution, not a step of deciding the set, because its definition of best differs: it rewards coverage and surprise, fewer misses of what matters, and not correctness. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, decided by ESOI principles (the sub-intent test).)* <!-- k-brainstorm-specifications-1 -->
- The specification type is a parameter, set when the solution is placed in the structure. The question the type exists to answer is looked up from the template data by the parameter value and is part of how the solution works, so it is not an input and is never restated. *(assumption; person:Joshua Mathias, 2026-12-18, in chat.)* <!-- k-brainstorm-specifications-2 -->
- Before writing any separate specification, list the problems, ideals, possible solutions and possible implementations together, plus a "probably won't be done" list that keeps scoped-out ideas visible and movable. *(assumption; The author's steps (steps.md), step 3 (brainstorming everything in one place); free-form brainstorming is part of deciding the set and is carried out by this solution.)* <!-- k-brainstorm-specifications-3 -->
- Brainstorm specifications contains finding and applying what exists, in this order: find the existing specifications of the type that could apply (for solutions Find an applicable solution, foundational and library first), apply each found solution candidate with Apply a solution to an intent (application question, answer with certainty, parameters bound, measures applied, giving applies, does not apply, or applies but needs a new one), and generate new candidates only for what is still uncovered. Each candidate is marked reused or new, and Write specifications writes only the new ones. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, decided by ESOI principles.)* <!-- k-brainstorm-specifications-4 -->
- Metrics are found or created from purposes: the solution's measures of success, in plain words, are broken into potential purpose statements, one for each thing that would show success, covering every part of the approach and every ideal the solution works toward. Each purpose is searched with Find an applicable solution, since a metric is a solution and foundational measures come first; a found one is applied with Apply a solution to an intent and its parameters bound, and when none is found a new metric solution is created from the purpose, which then joins the library. *(assumption; person:Joshua Mathias, 2026-12-18, in chat (folding Apply measures into Brainstorm specifications).)* <!-- k-brainstorm-specifications-5 -->
- Applying measures is a step for the owner: the metric is applications of foundational measuring solutions with this solution's values and cases. The owner gives feedback on the one-liners this solution outputs, including the purposes of the measures, at the end of an iteration of the Specify loop, before anything is written in full, and not as a separate confirmation of the metrics. *(assumption; person:Joshua Mathias, 2026-12-18, in chat (the steps for applying ESOI list only what the owner confirms).)* <!-- k-brainstorm-specifications-6 -->

**Parameters:** specification_type (problems, ideals, solutions or implementations: set when the solution is placed in the structure; the question that type exists to answer is looked up from the template data by it, so it is not an input)

**Inputs:** intent_context (the intent's vision, its background, what is already specified and, for problems, the gathered signals that no problem explains yet), available_solutions (the solutions already available, each with its purpose, problems and ideals)

**Outputs:** candidates (candidate specifications of the type as one-liners only, each with a name and one sentence, what it draws on, and marked reused, applied or new; for solutions also the one-line purpose of each measure of success), which the owner reviews before anything is written in full

**Effects:** writes_nothing (candidates are proposals, and an applied candidate is the result of Apply a solution to an intent, which Write specifications keeps)

**Usage notes:** Call it at the start of deciding the set of a type, and again when reuse finds something that may change the set. To converge a large set of suggestions to the set to keep, run the converge flow of the understanding intent (`esoi run-flow understanding --apply`; copy its flow.json into the project's intent): trace each suggestion to the problem it answers (cut those that answer none), group by purpose, apply the definition-of-best test (the same best merges, a different best separates), apply the three-part extend-before-adding test to each survivor (a distinct purpose, competing alternatives, lasting), lay the survivors against the intent's solution-coherence paragraph (a gap is a missing link, a surplus is unreached), run perspective coverage, and settle ties in favour of the person's own words in the source material over AI suggestions. Each judgment is asked of the model arm (ESOI_ASK_MODEL) or paused for a person, who answers with `esoi run-flow INTENT --answer STEP=ANSWER --apply`. The owner gives feedback on the one-liners (add, cut, merge, reword, including measure purposes) before Write specifications writes full fields for what the owner kept and only for the new ones. A solution's one-liner in the set is its application answer in the owner's words, so the same solution can serve several lines. Ask of the set each time: what might belong in it, which of it already exists, and what has not been named yet?

**Application question:** What do you need ideas for?

**Problem ids:**
- [prob-set-decided-from-what-was-named](#prob-set-decided-from-what-was-named) (Set decided from what was named)

**Ideal ids:**
- [ideal-nothing-that-matters-missed](#ideal-nothing-that-matters-missed) (Nothing that matters missed)

**Metric ids:**
- [metric-brainstorm-specifications](#metric-for-brainstorm-specifications)

**Interface name:** BrainstormSpecifications

**Implementations:**
- [propose-from-context](#brainstorm-specificationspropose-from-context) (Proposals for What a Search Leaves Uncovered)
- [decide-among-what-was-named](#brainstorm-specificationsdecide-among-what-was-named) (Choice among What Was Named)

**Selected:** [propose-from-context](#brainstorm-specificationspropose-from-context) (Proposals for What a Search Leaves Uncovered)

**Authoritative metric id:** [metric-brainstorm-specifications](#metric-for-brainstorm-specifications)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### brainstorm-specifications:propose-from-context

<!-- esoi-base: name=14f934f4 description=6875d8fe advantages=ee018ad8 disadvantages=2cf47092 artifacts=a38b92cc solution_id=79552eed uses_solution_ids=231152b6 -->

**Name:** Proposals for What a Search Leaves Uncovered

**Description:** First, the existing specifications of the type that could apply are found: for solutions with Find an applicable solution, foundational and library solutions first, and for problems or ideals the reusable ones from the library, if any. For solutions only, each found candidate is then applied with Apply a solution to an intent and marked applies, does not apply, or applies but needs a new one. Each solution's measures of success are broken into purpose statements, and a metric solution is found for each purpose with Find an applicable solution and applied, or a new one is proposed from the purpose. Last, from the question the type exists to answer, read from the template data by the parameter, and the intent's vision, background, what is already specified and, for problems, the signals from Ground problems in context that no problem explains yet, many new candidates are proposed, only for what is still uncovered, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, marked reused or new, and the choice is left to the owner or to Write specifications. All of this can be worked out by anyone from what is given; one step has a required operator, the intent's owner (human): choosing what to keep, cut, change or add. For solutions, `esoi apply --to INTENT` with the drafted lines hands over what may already do each, and with `--drafts` keeps the set as a draft, each line marked applied or new.

**Advantages:** Because existing specifications are found and applied first, structure is reused and not rebuilt. Because new candidates are proposed only for what is uncovered, the list stays short, and each says what it draws on.

**Disadvantages:** It can bury the few new candidates that matter among many, it depends on how well the existing solutions are specified, and it can only draw on what the context, the library and the available solutions hold.

**Artifacts:**
- [implementations/python/esoi/understanding/brainstorm_specifications/interface.py::TemplateQuestion](interface.py) | reads the question of the type from the template data
- [implementations/python/esoi/structure/library_adoption/apply_to_intent.py](../../structure/library_adoption/apply_to_intent.py) | what exists for each drafted line (`candidates_for`), and the whole set as a draft (`apply_set`)
- in words: the AI finds and applies what exists, then proposes the candidates for what is uncovered

**Solution id:** [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Uses solution ids:**
- [template-sync](../../structure/intent_registry/template_sync/SPECS.md#template-sync) (Follow the specification template)
- [find-applicable-solution](../find_applicable_solution/SPECS.md#find-applicable-solution) (Find an applicable solution)
- [apply-solution](../apply_solution/SPECS.md#apply-solution) (Apply a solution to an intent)
- [ground-problems-in-context](../problem_context/SPECS.md#ground-problems-in-context) (Ground problems in context)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### brainstorm-specifications:decide-among-what-was-named

<!-- esoi-base: name=f1075cb6 description=5077b624 advantages=a750cc20 disadvantages=a82405fb solution_id=79552eed baseline=107dc261 -->

**Name:** Choice among What Was Named

**Description:** No candidates are generated: the set is decided among what the owner or writer has named.

**Advantages:** It costs nothing and adds no list to read.

**Disadvantages:** What the owner had not thought of stays missing.

**Solution id:** [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Baseline:** 2026-12-18: the baseline of doing nothing, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Brainstorm specifications

<!-- esoi-base: cascading_conditionals=aa35d463 formula=c5ba76b1 solution_ids=79552eed measuring_solution_ids=a563807c run_policy_ids=a8083038 cascading_conditionals_instruction=ea6b03e1 cascading_conditionals_pass=364c505f cascading_conditionals_when=fc4556ba parameters=4ee7ecc5 -->

**Metric id:** metric-brainstorm-specifications · **Measures:** [brainstorm-specifications](#brainstorm-specifications)

**Formula:** [(measure-exploration-yield, 0.25), (measure-perspective-coverage, 0.25), (measure-intent-owner-value-efficiency, 0.25), (measure-success-share, 0.25)]

> **Measured by:**
>
> - **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield)): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
> - **Measure perspective coverage** ([measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage)): Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
> - **Measure intent owner value efficiency** ([measure-intent-owner-value-efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency)): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would propose candidates the owner had not named without burying the ones that matter.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- yield [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Measure exploration yield on the candidates proposed for the sets already decided by the owner, counting those in the final set that had not been named; this needs no new run of the owner's time and no model call beyond the brainstorm.
  - **Pass:** At least one accepted candidate was not named by the owner.
  - **When:** After the idea stage passes.
- perspectives [sample=full | real=no | gate=all-pass | tier=3]
  - **Instruction:** Measure perspective coverage on the sets already decided: the perspectives that bear on each set are listed and the share that contributed to the candidates or were named as missing is shown; this needs no model call beyond the brainstorm.
  - **Pass:** Every perspective listed either contributed or was named as missing.
  - **When:** After the yield stage passes.
- one-set [sample=sample:1 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** One set is decided with the candidates in front of the owner, each marked reused or new, and the final set is compared with what the owner had named; the share accepted is Measure the share of tries that turned out right.
  - **Pass:** Every case passes.
  - **When:** After the perspectives stage passes.
- value-efficiency [sample=sample:30 | real=yes | gate=all-pass | tier=5]
  - **Instruction:** Thirty sets are decided the same way, and Intent owner value efficiency compares the owner's attention spent against how much of the intent the final sets fulfil, with and without the brainstorm.
  - **Pass:** The score is above the baseline's.
  - **When:** After the one-set stage passes.

**Solution ids:**
- [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Measuring solution ids:**
- [measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield) (Measure exploration yield)
- [measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage) (Measure perspective coverage)
- [measure-intent-owner-value-efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency) (Measure intent owner value efficiency)
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield))
  - **Question:** Where do new ideas for this come from?
  - **Answer:** Alternatives: the candidates proposed for one set. Considered before: what the owner had named. Counted: a candidate that is in the final set and had not been named.
- **Measure perspective coverage** ([measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage))
  - **Question:** What do you want to be sure about, and whose points of view matter for it?
  - **Answer:** Subject: the set of candidates. Perspectives: those that bear on the set, from the framework's judgement of what counts as known. Counted: a perspective that contributed a candidate or was named as missing.
- **Measure intent owner value efficiency** ([measure-intent-owner-value-efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency))
  - **Question:** What do you spend on this, and how do you tell you're getting closer?
  - **Answer:** Owner: the intent owner. Contribution: the owner's time spent deciding the set. Fulfilment: how much of the intent the final set covers, rated by the owner.
- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a candidate that the owner or Write specifications accepts into the set. Tries: the candidates proposed.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
