# Specifications of interpret_philosophy

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Standards](../SPECS.md#standards)

## Solutions

### interpret-philosophy

<!-- esoi-base: name=6fc70c44 approach=03cb4b82 purpose=277129b9 description=c5fd3bfa out_of_scope=dc1916d1 measures_of_success=16e08d90 milestones=f902e29d knowledge=c5d9b34f parameters=917bf3a9 inputs=2a9d2867 outputs=cc15a17c application_question=4ebe8c90 problem_ids=9658c47c ideal_ids=ade3d4a6 metric_ids=de43a1b2 authoritative_metric_id=de43a1b2 milestones_sentence=1a9bc668 -->

> No implementation is selected yet.

**Name:** Interpret philosophy

**Approach:** Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements.

**Purpose:** Let anyone judge as a philosophy would, without its holder.

**Description:** A philosophy names a position, and an interpretive framework says how that position judges (Creswell & Poth, 2018). The philosophy and its assumptions are inputs, in their holder's words, in four kinds: ontological (what is real), epistemological (what counts as knowledge), axiological (what is worth doing or being) and methodological (how a question is answered). For each kind, the framework states what is taken as given and how a judgement follows from it. ESOI's first interpretive framework is pragmatism with the author's assumptions, below.

**Out of scope:** Choosing which philosophy to hold.

**Measures of success:** How often the judgments of the interpretive framework match the philosophy as a diverse panel would eventually come to agree.

**Milestones:**
- thirty-judgements [metric=metric-interpret-philosophy@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative judgements.

**Knowledge:**
- Pragmatism. An idea's meaning and worth are in the difference it makes in practice (Peirce, James, Dewey). *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Philosophy: "Pragmatism. An idea's meaning and worth are in the difference it makes in practice (Peirce, James, Dewey).")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-1 -->
- All reality is structure of relative stability; applicable reality depends on the current structures connected to the self in that reality, and connections are also structures. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Ontological: "All reality is structure of relative stability; applicable reality depends on the current structures connected to the self in that reality, and connections are also structures.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-2 -->
- Attention (consciousness) strengthens structure, and every consciousness has a total quantity of attention, of which a percentage is on any particular thing. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Ontological: "Attention (consciousness) strengthens structure, and every consciousness has a total quantity of attention, of which a percentage is on any particular thing.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-3 -->
- Treating known unknowns equally maximizes the likelihood of reaching useful understanding. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Epistemological (truth is useful understanding): "Treating known unknowns equally maximizes the likelihood of reaching useful understanding.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-4 -->
- Diverse coverage of consideration increases the chances of reaching useful understanding. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Epistemological (truth is useful understanding): "Diverse coverage of consideration increases the chances of reaching useful understanding.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-5 -->
- The farthest reasonable future comes first. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Axiological (value is what's worth doing or being): "The farthest reasonable future comes first.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-6 -->
- Communal benefit of individual contributions is ideal. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Axiological (value is what's worth doing or being): "Communal benefit of individual contributions is ideal.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-7 -->
- Individuation enables better contribution. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Axiological (value is what's worth doing or being): "Individuation enables better contribution.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-8 -->
- Numbers can represent any decision. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, Methodological: "Numbers can represent any decision.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-9 -->
- More specific assumptions are judgements of Apply philosophy, held downstream by the solutions that use them. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17, note: "More specific assumptions are judgements of Apply philosophy, held downstream by the solutions that use them.")* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-10 -->
- A philosophy's assumptions come in four kinds, ontological, epistemological, axiological and methodological, and an interpretive framework says how the position judges. *(theory; Creswell and Poth, Qualitative Inquiry and Research Design, 4th edition, 2018)* [perspective: qualitative research methodology] <!-- k-interpret-philosophy-11 -->

**Parameters:** holder (whose philosophy it is; the author by default)

**Inputs:**
- philosophy (in its holder's words)
- assumptions (its ontological, epistemological, axiological and methodological assumptions)

**Outputs:** interpretive_framework (a specification of how judgements are made)

**Application question:** What philosophy should judgements follow?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-others-cannot-adopt](../the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-interpret-philosophy](#metric-for-interpret-philosophy)

**Authoritative metric id:** [metric-interpret-philosophy](#metric-for-interpret-philosophy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Metrics

### Metric for Interpret philosophy

<!-- esoi-base: cascading_conditionals=750b66bd formula=20e8c6a2 expiration=c0f8b451 solution_ids=696997e1 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=74be6fd7 cascading_conditionals_pass=bdac303e cascading_conditionals_when=10b6f63c -->

**Metric id:** metric-interpret-philosophy · **Measures:** [interpret-philosophy](#interpret-philosophy)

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
- [interpret-philosophy](#interpret-philosophy) (Interpret philosophy)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
