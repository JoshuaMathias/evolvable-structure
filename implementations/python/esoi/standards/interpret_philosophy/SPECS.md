# Specifications of interpret_philosophy

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Standards](../SPECS.md#standards)

## Solutions

### interpret-philosophy

<!-- esoi-base: name=6fc70c44 approach=03cb4b82 purpose=277129b9 description=c5fd3bfa out_of_scope=dc1916d1 measures_of_success=16e08d90 milestones=f902e29d limitations=309f0afb knowledge=75e53218 parameters=917bf3a9 inputs=0e23c2e9 outputs=ec5e95c9 usage_notes=def7aa87 application_question=e86faed4 problem_ids=9658c47c ideal_ids=ade3d4a6 metric_ids=de43a1b2 interface_name=10b126d2 implementations=e489bcf5 selected=29416795 authoritative_metric_id=de43a1b2 milestones_sentence=1a9bc668 -->

> Chosen now: [Judged Merge of a Person's Layer](#interpret-philosophyjudged-merge) (it is the one selected).

**Name:** Interpret philosophy

**Approach:** Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements.

**Purpose:** Let anyone judge as a philosophy would, without its holder.

**Description:** A philosophy names a position, and an interpretive framework says how that position judges (Creswell & Poth, 2018). The philosophy and its assumptions are inputs, in their holder's words, in four kinds: ontological (what is real), epistemological (what counts as knowledge), axiological (what is worth doing or being) and methodological (how a question is answered). For each kind, the framework states what is taken as given and how a judgement follows from it. ESOI's first interpretive framework is pragmatism with the author's assumptions, below.

**Out of scope:** Choosing which philosophy to hold.

**Measures of success:** How often the judgments of the interpretive framework match the philosophy as a diverse panel would eventually come to agree.

**Milestones:**
- thirty-judgements [metric=metric-interpret-philosophy@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative judgements.

**Limitations:** Whether a person's assumption contradicts the author's is a model's judgement, so a borderline case can go either way; the framework lists which of the author's assumptions were replaced and by what so a person can correct it. A philosophy a person states of their own is carried beside the author's and not merged.

**Knowledge:**
- The author's framework is the default layer and is kept as data beside this solution's code (author_framework.json): the philosophy, what each kind asks and how a judgement follows from it, and eight assumptions in four kinds, each with its id, text, kind and source. Interpret philosophy reads it; nothing cites an assumption by hand. More specific assumptions are judgements of Apply philosophy, held downstream by the solutions that use them. *(assumption; person:the author, esoi_feedback.txt, 2026-12-17: Philosophy, Ontological, Epistemological, Axiological and Methodological assumptions, and the note on more specific assumptions)* [perspective: the author, as ESOI's author] <!-- k-interpret-philosophy-1 -->
- A philosophy's assumptions come in four kinds, ontological, epistemological, axiological and methodological, and an interpretive framework says how the position judges. *(theory; Creswell and Poth, Qualitative Inquiry and Research Design, 4th edition, 2018)* [perspective: qualitative research methodology] <!-- k-interpret-philosophy-2 -->
- The interpretive framework is the foundation everything downstream depends on, so work in a project starts from its assumptions, and the framework helps both users of ESOI and the users of an application built on it start from their own assumptions and use them for everything else. *(lesson; person:the author, 2026-12-18 (said once))* <!-- k-interpret-philosophy-3 -->

**Parameters:** holder (whose philosophy it is; the author by default)

**Inputs:**
- philosophy (in its holder's words; the author's by default)
- assumptions (its ontological, epistemological, axiological and methodological assumptions, each with an id, text, kind and source; the author's by default)
- person_layer (optional: a person's or project's assumptions in the same shape)

**Outputs:** interpretive_framework (the philosophy, what each kind asks and how a judgement follows from it, the merged assumptions, which of the author's a person's replaced, and a fingerprint that changes when any assumption does)

**Usage notes:** The framework is set in one place: the layer the caller passes, else the project's `[philosophy] assumptions` file in esoi.toml, else the author's. Every call the runtime serves carries the result (esoi.runtime.implementation_selection.call_context); judges read it from there.

**Application question:** Whose words say what good judgement is here?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-others-cannot-adopt](../the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-interpret-philosophy](#metric-for-interpret-philosophy)

**Interface name:** InterpretPhilosophy

**Implementations:**
- [author-layer](#interpret-philosophyauthor-layer) (Author's Layer Alone)
- [judged-merge](#interpret-philosophyjudged-merge) (Judged Merge of a Person's Layer)

**Selected:** [judged-merge](#interpret-philosophyjudged-merge) (Judged Merge of a Person's Layer)

**Authoritative metric id:** [metric-interpret-philosophy](#metric-for-interpret-philosophy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### interpret-philosophy:author-layer

<!-- esoi-base: name=eec89c85 description=061ebd5e advantages=a61199f4 disadvantages=9635ccb8 artifacts=112f76ba solution_id=696997e1 -->

**Name:** Author's Layer Alone

**Description:** The framework is the author's philosophy and assumptions as recorded data (author_framework.json), with what each kind asks and how a judgement follows from it. It takes no person's layer: with none, nothing can contradict the author's assumptions, so it returns them whole and calls no model. A caller may pass its own philosophy and assumptions in place of the author's.

**Advantages:** It costs nothing and gives the same framework every time, so it is the default when no person or project has stated assumptions.

**Disadvantages:** It cannot take a person's layer, because deciding whether a person's assumption contradicts the author's is a judgement, not a lookup.

**Artifacts:**
- [implementations/python/esoi/standards/interpret_philosophy/interface.py::AuthorLayer](interface.py)
- [implementations/python/esoi/standards/interpret_philosophy/framework.py](framework.py)
- [implementations/python/esoi/standards/interpret_philosophy/author_framework.json](author_framework.json)

**Solution id:** [interpret-philosophy](#interpret-philosophy) (Interpret philosophy)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### interpret-philosophy:judged-merge

<!-- esoi-base: name=d74b4f2b description=2a7bf062 advantages=6592f69d disadvantages=5c44fed9 artifacts=e6868380 solution_id=696997e1 uses_solution_ids=738c7da7 -->

**Name:** Judged Merge of a Person's Layer

**Description:** A person's or project's assumptions are laid over the author's. One call to claude-sonnet-5-5 (a foundational judgement: a layer is merged once, kept, and every judgement after it depends on it, so the model is a parameter in the cache key and not the cheapest tier) reads both lists and names which of the author's assumptions each of the person's contradicts. The author's assumption is kept wherever the person states nothing for it, and is dropped only where the person's contradicts it; every assumption of the person's is added with its source. With no layer it returns the author's framework without a call. The decision is kept under the base framework, the layer and the model, so the same layer is judged once.

**Advantages:** A person answers a few prompts and still gets a whole framework, since everything they leave unstated keeps the author's assumption. A contradiction is found by meaning, not by matching words.

**Disadvantages:** A model judges the contradictions (a miss gives a person the wrong weights, so the live test runs the merge repeatedly), so a borderline case can go either way; the merged framework lists which author assumptions were replaced and by what so a person can correct it. It needs a model command.

**Artifacts:**
- [implementations/python/esoi/standards/interpret_philosophy/interface.py::JudgedMerge](interface.py)
- [implementations/python/esoi/standards/interpret_philosophy/model_call.py](model_call.py)
- [implementations/python/esoi/standards/interpret_philosophy/framework.py](framework.py)

**Solution id:** [interpret-philosophy](#interpret-philosophy) (Interpret philosophy)

**Uses solution ids:**
- [reuse-outputs](../../runtime/reuse_outputs/SPECS.md#reuse-outputs) (Reuse unchanged outputs)
- [evolve-philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) (Evolve a philosophy)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Interpret philosophy

<!-- esoi-base: cascading_conditionals=750b66bd formula=20e8c6a2 expiration=c0f8b451 solution_ids=696997e1 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=74be6fd7 cascading_conditionals_pass=bdac303e cascading_conditionals_when=10b6f63c parameters=acf27c8e -->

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

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** What do others decide for you, and when have they decided it the way you would?
  - **Answer:** Delegated decisions: the judgements made from an interpreted philosophy. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
