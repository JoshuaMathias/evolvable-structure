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

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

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

<!-- esoi-base: name=c63d1bcd approach=dfe1aa2f purpose=28dacbfe description=e615f338 out_of_scope=76a1378d measures_of_success=23fb8ebd milestones=825a13ad limitations=1ae91b70 knowledge=902301dc parameters=9ce9b6ac inputs=9c0fd831 outputs=0d6f8aff effects=67cd9cad usage_notes=43b18836 application_question=b4669532 problem_ids=29c0f4cd ideal_ids=ba150141 metric_ids=782b00aa implementations=9f001192 selected=77035474 authoritative_metric_id=782b00aa milestones_sentence=688f2e19 -->

> Chosen now: [Propose From the Intent's Context and the Available Solutions](#brainstorm-specificationspropose-from-context) (it is the one selected).

**Name:** Brainstorm specifications

**Approach:** Read the question that the specification type exists to answer from the template data, propose candidate specifications of that type freely and widely from the intent's context and the solutions already available, and leave deciding which belong to the owner or to Write specifications.

**Purpose:** Put in front of whoever decides a set of specifications every candidate worth considering, including those they had not named.

**Description:** A set of problems, ideals or solutions decided from what its owner can name at the time omits what the owner has not thought of. Proposing widely from the intent's context and the solutions already available, and leaving the choice to the owner or to Write specifications, brings in what would otherwise be missed. Its definition of best differs from deciding the set: it rewards coverage and surprise, fewer misses of what matters, and not correctness, since a wrong candidate costs a glance and a missed one costs a part of the intent.

**Out of scope:** Deciding which candidates belong, writing them in full, linking them and judging whether they are true; a candidate is a proposal.

**Measures of success:** How often the final set includes something the brainstorm proposed that the owner had not named, and the share of candidates accepted.

**Milestones:**
- set-extended-one [metric=metric-brainstorm-specifications@tier-3]
  - **Sentence:** One intent's final set includes a candidate that the brainstorm proposed and its owner had not named.
- set-extended-thirty [metric=metric-brainstorm-specifications@tier-4]
  - **Sentence:** Thirty sets do the same, with a share of candidates accepted that is above the baseline's.

**Limitations:** A candidate can only draw on the intent's context and the solutions available, so what neither holds is not proposed.

**Knowledge:**
- Generating candidates is its own solution, not a step of deciding the set, because its definition of best differs: it rewards coverage and surprise, fewer misses of what matters, and not correctness. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, decided by ESOI principles (the sub-intent test).)* <!-- k-brainstorm-specifications-1 -->
- The specification type is a parameter, set when the solution is placed in the structure. The question the type exists to answer is looked up from the template data by the parameter value and is part of how the solution works, so it is not an input and is never restated. *(assumption; person:Joshua Mathias, 2026-12-18, in chat.)* <!-- k-brainstorm-specifications-2 -->
- Before writing any separate specification, list the problems, ideals, possible solutions and possible implementations together, plus a "probably won't be done" list that keeps scoped-out ideas visible and movable. *(assumption; The author's steps (steps.md), step 3 (brainstorming everything in one place); free-form brainstorming is part of deciding the set and is carried out by this solution.)* <!-- k-brainstorm-specifications-3 -->

**Parameters:** specification_type (problems, ideals, solutions or implementations: set when the solution is placed in the structure; the question that type exists to answer is looked up from the template data by it, so it is not an input)

**Inputs:** intent_context (the intent's vision, its background and what is already specified), available_solutions (the solutions already available, each with its purpose, problems and ideals)

**Outputs:** candidates (candidate specifications of the type, each with a name, one sentence and what in the context it draws on)

**Effects:** writes_nothing (candidates are proposals and change no specification)

**Usage notes:** Call it at the start of deciding the set of a type, and again when reuse finds something that may change the set.

**Application question:** What might belong in this set that has not been named yet?

**Problem ids:**
- [prob-set-decided-from-what-was-named](#prob-set-decided-from-what-was-named) (Set decided from what was named)

**Ideal ids:**
- [ideal-nothing-that-matters-missed](#ideal-nothing-that-matters-missed) (Nothing that matters missed)

**Metric ids:**
- [metric-brainstorm-specifications](#metric-for-brainstorm-specifications)

**Implementations:**
- [propose-from-context](#brainstorm-specificationspropose-from-context) (Propose From the Intent's Context and the Available Solutions)
- [decide-among-what-was-named](#brainstorm-specificationsdecide-among-what-was-named) (Decide Among What Was Named)

**Selected:** [propose-from-context](#brainstorm-specificationspropose-from-context) (Propose From the Intent's Context and the Available Solutions)

**Authoritative metric id:** [metric-brainstorm-specifications](#metric-for-brainstorm-specifications)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### brainstorm-specifications:propose-from-context

<!-- esoi-base: name=94f369f4 description=e5bab885 advantages=5556d117 disadvantages=b6aed488 artifacts=d116312a solution_id=79552eed uses_solution_ids=289155a5 -->

**Name:** Propose From the Intent's Context and the Available Solutions

**Description:** The question the type exists to answer is read from the template data by the parameter. The AI reads the intent's vision, its background and what is already specified, and the solutions already available, and proposes many candidate specifications of the type, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, and the choice is left to the owner or to Write specifications.

**Advantages:** Because it proposes from the context, it brings in what the owner had not thought of. Because each candidate is short and says what it draws on, discarding one costs a glance.

**Disadvantages:** It can bury the few that matter among many that do not, and it can only draw on what the context and the available solutions hold.

**Artifacts:**
- in words: the AI reads the question the type exists to answer from the template data by the type, then proposes the candidates

**Solution id:** [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Uses solution ids:**
- [template-sync](../../structure/intent_registry/template_sync/SPECS.md#template-sync) (Follow the specification template)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### brainstorm-specifications:decide-among-what-was-named

<!-- esoi-base: name=4928af4b description=5077b624 advantages=a750cc20 disadvantages=a82405fb solution_id=79552eed baseline=107dc261 -->

**Name:** Decide Among What Was Named

**Description:** No candidates are generated: the set is decided among what the owner or writer has named.

**Advantages:** It costs nothing and adds no list to read.

**Disadvantages:** What the owner had not thought of stays missing.

**Solution id:** [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Baseline:** 2026-12-18: the baseline of doing nothing, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Brainstorm specifications

<!-- esoi-base: cascading_conditionals=0ec03531 formula=2b312392 solution_ids=79552eed measuring_solution_ids=9b5eb1fc run_policy_ids=a8083038 cascading_conditionals_instruction=33e2e44b cascading_conditionals_pass=6baa81e9 cascading_conditionals_when=c37bc371 parameters=8bd04f86 -->

**Metric id:** metric-brainstorm-specifications · **Measures:** [brainstorm-specifications](#brainstorm-specifications)

**Formula:** [(measure-exploration-yield, 0.5), (measure-success-share, 0.5)]

> **Measured by:**
>
> - **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield)): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would propose candidates the owner had not named without burying the ones that matter.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Every candidate has a name, one sentence and what it draws on, and none is a task where the type is a state; this costs no model call.
  - **Pass:** Every candidate is formed as asked.
  - **When:** After the idea stage passes.
- one-set [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One set is decided with the candidates in front of the owner, and the final set is compared with what the owner had named.
  - **Pass:** At least one accepted candidate was not named by the owner.
  - **When:** After the form stage passes.
- thirty-sets [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty sets are decided the same way.
  - **Pass:** The score is above the baseline's.
  - **When:** After the one-set stage passes.

**Solution ids:**
- [brainstorm-specifications](#brainstorm-specifications) (Brainstorm specifications)

**Measuring solution ids:**
- [measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield) (Measure exploration yield)
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield))
  - **Question:** Which sources explore the solution, and how is the effort spent counted?
  - **Answer:** Alternatives: the candidates proposed for one set. Considered before: what the owner had named. Counted: a candidate that is in the final set and had not been named.
- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a candidate that the owner or Write specifications accepts into the set. Tries: the candidates proposed.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
