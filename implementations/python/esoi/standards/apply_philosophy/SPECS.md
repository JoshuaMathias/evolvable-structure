# Specifications of apply_philosophy

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Standards](../SPECS.md#standards)

## Solutions

### apply-philosophy

<!-- esoi-base: name=e5a9c6b5 approach=97756a1b purpose=081aa56a description=3f8f5509 out_of_scope=2c523186 measures_of_success=25595e77 milestones=2c92d642 parameters=383b8017 inputs=ae4dc42d outputs=7910c44e application_question=a651d3ae problem_ids=9658c47c ideal_ids=ade3d4a6 metric_ids=f2ad580a authoritative_metric_id=f2ad580a milestones_sentence=6c2bc83d -->

> No implementation is selected yet.

**Name:** Apply philosophy

**Approach:** Judge each decision through the interpretive framework, and name the assumptions the judgement rests on.

**Purpose:** Give every decision in the framework a judgement traced to its philosophy.

**Description:** A decision made by the philosophy instead of by habit can be traced, questioned and changed where it rests on an assumption that changes. Many judgements are needed once and then reused, such as the assumption that options share weight equally when nothing distinguishes them; these are derived assumptions, and the caller records one in its own knowledge when it relies on it.

**Out of scope:** Decisions the intent owner has already made.

**Measures of success:** How often its judgements match the philosophy as a diverse panel would eventually come to agree.

**Milestones:**
- thirty-decisions [metric=metric-apply-philosophy@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative decisions, the first being the weighting rules D1 to D7.

**Parameters:** framework (the interpretive framework to apply; ESOI's by default)

**Inputs:**
- decision (the decision being made)
- solution (the solution it's for)

**Outputs:**
- judgement (the derived assumption)
- assumptions_applied (the assumptions it rests on, and how)

**Application question:** What decision needs a judgement?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-others-cannot-adopt](../the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-apply-philosophy](#metric-for-apply-philosophy)

**Authoritative metric id:** [metric-apply-philosophy](#metric-for-apply-philosophy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Metrics

### Metric for Apply philosophy

<!-- esoi-base: cascading_conditionals=750b66bd formula=20e8c6a2 expiration=c0f8b451 solution_ids=9cf2d412 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=74be6fd7 cascading_conditionals_pass=bdac303e cascading_conditionals_when=10b6f63c -->

**Metric id:** metric-apply-philosophy · **Measures:** [apply-philosophy](#apply-philosophy)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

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

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
