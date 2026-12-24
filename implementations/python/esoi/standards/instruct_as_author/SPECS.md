# Specifications of instruct_as_author

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Standards](../SPECS.md#standards)

## Solutions

### instruct-as-author

<!-- esoi-base: name=11fbbe17 approach=0b4a2863 purpose=d1c225e7 description=649fdcce measures_of_success=6ad95df3 milestones=31d3e0b4 knowledge=1b9405fe parameters=0f8baf17 inputs=8bbbc80a outputs=387f1a30 application_question=1b3708e3 problem_ids=9658c47c ideal_ids=ade3d4a6 metric_ids=b0020f3b implementations=c08af839 selected=c08af839 authoritative_metric_id=b0020f3b milestones_sentence=2d995f6e -->

> Chosen now: [The Author's SKILL.md](#instruct-as-authorauthors-skill-file) (it is the one selected).

**Name:** Instruct as the author

**Approach:** Write the root instruction in the author's words only, and derive all other instruction from it.

**Purpose:** Give everyone who applies the framework the author's own direction, which no other instruction overrides.

**Description:** AI writes and improves all other instruction (principle files, guides, copies in projects) and records lessons as knowledge. For SKILL.md itself, AI only proposes exact wording for the author to accept.

**Measures of success:** How often AI decides as the author would when acting from the instructions alone.

**Milestones:**
- decides-as-author [metric=metric-instruct-as-author@tier-4]
  - **Sentence:** Tier 4 of Intent fidelity on 30 representative decisions an AI makes from the instructions alone, judged against what the author would decide.

**Knowledge:**
- When the top vision statement or another statement the author has refined is revised, the author's refined statements are kept, wording says value where the author chose it, and proposed text is written as the author would write it. *(lesson; person:the author, 2026-12-16 (said once))* <!-- k-instruct-as-author-1 -->

**Parameters:** reader (who applies the instruction: AI by default, or a person)

**Inputs:** author_words (what the author has written or said)

**Outputs:** instruction (SKILL.md)

**Application question:** Who will be following the instructions?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-others-cannot-adopt](../the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Metric ids:**
- [metric-instruct-as-author](#metric-for-instruct-as-the-author)

**Implementations:**
- [authors-skill-file](#instruct-as-authorauthors-skill-file) (The Author's SKILL.md)

**Selected:** [authors-skill-file](#instruct-as-authorauthors-skill-file) (The Author's SKILL.md)

**Authoritative metric id:** [metric-instruct-as-author](#metric-for-instruct-as-the-author)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Tags, Effects, Usage notes, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### instruct-as-author:authors-skill-file

<!-- esoi-base: name=c8cfa866 description=d73d2080 advantages=be4dea3e disadvantages=6692bcc4 artifacts=7673e4f9 solution_id=bcc1d563 uses_solution_ids=053ff53f -->

**Name:** The Author's SKILL.md

**Description:** One file, SKILL.md of the author's skill folder, written by the author alone and superseding every AI-written instruction. Every other instruction file (principle files, guides, the public copy in this library, copies in projects) is written or improved by AI from it, and AI proposes changes to SKILL.md as exact wording for the author to accept.

**Advantages:** The author's words reach every AI unchanged, so no paraphrase can drift from them, and a person can read all of the root instruction in one place.

**Disadvantages:** Only the author can change it, so a correction waits for the author, and one file has to carry everything that no other instruction may override.

**Artifacts [human]:**
- The skill folder's SKILL.md (the author's file)
- skill/evolvable-structure/SKILL.md (the public copy `esoi skill sync` writes)

**Solution id:** [instruct-as-author](#instruct-as-author) (Instruct as the author)

**Uses solution ids:**
- [evolve-documentation](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation) (Evolve documentation)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Metrics

### Metric for Instruct as the author

<!-- esoi-base: cascading_conditionals=750b66bd formula=20e8c6a2 expiration=3fddad79 solution_ids=bcc1d563 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=0d11bedb cascading_conditionals_pass=55c16940 cascading_conditionals_when=10b6f63c parameters=9670695c -->

**Metric id:** metric-instruct-as-author · **Measures:** [instruct-as-author](#instruct-as-author)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the author's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that the copies of SKILL.md agree with the author's file and that every other instruction file names SKILL.md as its source.
  - **Pass:** Every copy agrees and every instruction file names its source.
  - **When:** After the idea tier passes.
- one-case [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** An AI acting from the instructions alone decides one case, and the judge rates the decision against what the author would decide.
  - **Pass:** The decision matches what the author would decide.
  - **When:** After the form tier passes.
- thirty-cases [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty representative decisions are made and rated in the same way, stopping at the first failure.
  - **Pass:** At least 90 percent match.
  - **When:** After one case passes.

**Expiration:** Results expire when SKILL.md changes; a tier's result otherwise stands.

**Solution ids:**
- [instruct-as-author](#instruct-as-author) (Instruct as the author)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** What do others decide for you, and when have they decided it the way you would?
  - **Answer:** Delegated decisions: what an AI or a person decides from the instructions alone. Same decision: the decision the author would make. Perspective: the author.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
