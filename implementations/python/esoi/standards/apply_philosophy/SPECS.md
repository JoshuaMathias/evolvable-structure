# Specifications of apply_philosophy

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Standards](../SPECS.md#standards)

## Solutions

### apply-philosophy

<!-- esoi-base: name=e5a9c6b5 approach=97756a1b purpose=081aa56a description=95f238f9 out_of_scope=2c523186 measures_of_success=25595e77 milestones=2c92d642 limitations=711df911 knowledge=ecde7dff parameters=383b8017 inputs=ae4dc42d outputs=ebfd72a0 usage_notes=8c5744cf application_question=c0a1de9e problem_ids=9658c47c ideal_ids=ade3d4a6 metric_ids=f2ad580a interface_name=ba9a62bd implementations=953418de selected=953418de authoritative_metric_id=f2ad580a milestones_sentence=6c2bc83d -->

> Chosen now: [Model Judge with the Framework in Its Prompt](#apply-philosophymodel-judge) (it is the one selected).

**Name:** Apply philosophy

**Approach:** Judge each decision through the interpretive framework, and name the assumptions the judgement rests on.

**Purpose:** Give every decision in the framework a judgement traced to its philosophy.

**Description:** A decision made by the philosophy instead of by habit can be traced, questioned and changed where it rests on an assumption that changes. Many judgements are needed once and then reused, such as the assumption that options share weight equally when nothing distinguishes them; these are derived assumptions, and the caller records one in its own knowledge when it relies on it. A judgement can be questioned: the chain from it back to the assumptions applied and the framework is walked, and a mismatch becomes a question to the owner (Joshua, 2026-12-17: "if AI doubts they can review upstream until understanding the reasoning and if it doesn't match they can ask the user if they want to change any assumptions or anything along the upstream application").

**Out of scope:** Decisions the intent owner has already made.

**Measures of success:** How often its judgements match the philosophy as a diverse panel would eventually come to agree.

**Milestones:**
- thirty-decisions [metric=metric-apply-philosophy@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative decisions, the first being the weighting rules D1 to D7.

**Limitations:** A judgement says only what the framework says, and the framework is only as complete as its assumptions: under the author's framework the first judgements of D1 to D7 leave the size of 'matters more' open and do not state that every rating is a likelihood, so those need assumptions added to the framework (the author's to add). The judge is a model, so a judgement is kept until the framework changes, and a borderline decision can differ between runs before it is kept.

**Knowledge:**
- When a decision says one option matters more and does not say by how much, never average over invented sizes, splits or placeholders (Bertrand's paradox: the options are the ones the specification's structure names, never invented ones). The known difference is written into the structure as that option beside the rest, and equal sharing applies at each named node, so with one option and a group of the rest the option gets 0.5 and the rest split the other half equally. Every split is explicit in the formula. An average over all equally likely splits would not even give (n+1)/(2n): the expected largest share is (1 + 1/2 + ... + 1/n)/n. *(lesson; person:Joshua, said twice (2026-12-16: equal options share the value, and a larger difference is split by default by the number of options, with the same rule within each share; and 2026-12-17): "I decide things through explicit structure, shouldn't each half split always be explicit"; corrected three drafts of the judgement D4 (apply-philosophy:D4 in specification_writing/corrections.csv))* [perspective: Joshua, as ESOI's author] <!-- k-apply-philosophy-lesson-1 -->
- A root assumption reaches downstream assumptions only by being applied to something, so a list of applicable assumptions is not enough as an output: the judgement that applies an assumption to a particular thing is what produces the downstream assumption. *(lesson; person:the author, 2026-12-17 (said once))* <!-- k-apply-philosophy-2 -->

**Parameters:** framework (the interpretive framework to apply; ESOI's by default)

**Inputs:**
- decision (the decision being made)
- solution (the solution it's for)

**Outputs:**
- judgement (the derived assumption)
- assumptions_applied (the assumptions it rests on, and how)
- upstream (from the operation `upstream` on a recorded judgement: the chain application, judgement, assumptions applied with their holder, source and interpretations, and the framework's layers and replaced assumptions; and owner_question, the question naming the assumptions and the application the owner could change)

**Usage notes:** Weighing, the tier 1 and specification-writing briefs and metric formula derivation judge through it or carry the framework it reads. The applicability judge calls it as esoi.run("apply-philosophy", {"decision": ..., "solution": ...}) inside the call's framework. When an AI doubts a judgement it reviews upstream until it understands the reasoning: `upstream(record)` returns the chain, deterministically and with no model call. If the reasoning still does not match, it asks the person whether they want to change any assumption or anything along the upstream application, using `owner_question`. ESOI only produces the question; the adopter delivers it.

**Application question:** Whose way of judging things do you trust here?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-others-cannot-adopt](../the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-apply-philosophy](#metric-for-apply-philosophy)

**Interface name:** ApplyPhilosophy

**Implementations:**
- [model-judge](#apply-philosophymodel-judge) (Model Judge with the Framework in Its Prompt)

**Selected:** [model-judge](#apply-philosophymodel-judge) (Model Judge with the Framework in Its Prompt)

**Authoritative metric id:** [metric-apply-philosophy](#metric-for-apply-philosophy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### apply-philosophy:model-judge

<!-- esoi-base: name=a4a310d7 description=4527c011 advantages=e6093d3f disadvantages=ebd391ee artifacts=5e38557d solution_id=9cf2d412 uses_solution_ids=738c7da7 -->

**Name:** Model Judge with the Framework in Its Prompt

**Description:** A cheap pinned model is given the interpretive framework of the call (or one passed in), the solution and the decision, and answers with a judgement and the assumptions it applies, each with how. Assumption ids the framework does not hold are dropped. The judgement is kept under the framework's fingerprint, the decision and the model, so it is not paid for again until an assumption changes. Its upstream operation walks a recorded judgement back through the assumptions applied (with their holders, sources and interpretations) to the framework, and writes the question for the owner, with no model call.

**Advantages:** Any decision can be judged without writing a rule for it, and every judgement names the assumptions it rests on, so a person can see which one to change.

**Disadvantages:** The judgement is a model's reading of the framework, so it can differ between runs before it is kept; a kept judgement is returned until the framework, the model or this implementation changes.

**Artifacts:**
- [implementations/python/esoi/standards/apply_philosophy/interface.py::ModelJudge](interface.py)
- [implementations/python/esoi/standards/apply_philosophy/upstream.py](upstream.py)

**Solution id:** [apply-philosophy](#apply-philosophy) (Apply philosophy)

**Uses solution ids:**
- [reuse-outputs](../../runtime/reuse_outputs/SPECS.md#reuse-outputs) (Reuse unchanged outputs)
- [evolve-philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) (Evolve a philosophy)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Apply philosophy

<!-- esoi-base: limitations=e9bab98a cascading_conditionals=750b66bd formula=20e8c6a2 expiration=c0f8b451 solution_ids=9cf2d412 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=74be6fd7 cascading_conditionals_pass=bdac303e cascading_conditionals_when=10b6f63c parameters=1e596d09 -->

**Metric id:** metric-apply-philosophy · **Measures:** [apply-philosophy](#apply-philosophy)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Limitations:** Recorded fidelity of the model judge against the owner (fidelity.csv beside this solution): on D4 it agreed with the owner in 0 of 3 drafts, each averaging or placing a size the specification never wrote; on D5 and D7 it agreed only after an assumption was added (the owner's perspective counts; metric values are probabilities that the ideal is reached). A judge that needs the answer added to its framework is not yet matching the owner on its own, so the owner's confirmed judgement stands over its draft.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every specification answers each required field of its template and that every connection between specifications resolves.
  - **Pass:** Every specification is complete and connected.
  - **When:** After the idea tier passes.
- one-case [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One case is decided from the specification alone, and the judge rates the decision against what the owner or the panel would settle on.
  - **Pass:** The decision matches what the owner or the panel would settle on.
  - **When:** After the form tier passes.
- thirty-cases [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty representative cases are decided and rated in the same way, stopping at the first failure.
  - **Pass:** All thirty match.
  - **When:** After one case passes.

**Expiration:** Results expire when the interpretive framework or the specification of the solution changes; a tier's result otherwise stands.

**Solution ids:**
- [apply-philosophy](#apply-philosophy) (Apply philosophy)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** What do others decide for you, and when have they decided it the way you would?
  - **Answer:** Delegated decisions: the judgements made by applying a philosophy to a case. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Command, Run policy ids.
