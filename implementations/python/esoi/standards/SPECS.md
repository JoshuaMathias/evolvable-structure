# Specifications of standards

**ESOI Standards**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

## Intent

### standards

<!-- esoi-base: name=8499a69f vision_statement=fa8ec2c4 opportunities=bb5cb2de solution_coherence=f9ebc837 solution_diagram=f2cc3e3f definitions=84bdf97b implements=ce7fcfb0 description=07385d35 advantages=c7d0fbad disadvantages=9324103d artifacts=8633fefe uses_solution_ids=1acec18c -->

**Name:** ESOI Standards

**Vision statement:** ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.

**Opportunities:** The author's philosophy and assumptions, held in the author's own words, could be interpreted into a framework that any AI applies to decisions the author never wrote about, and could be examined, compared with other philosophies and revised as the author's thinking develops. Each judgement derived from them could be traced to the assumption it rests on, and changed where that assumption changes.

**Solution coherence:** The framework is sufficient for AI to embody its philosophy when the philosophy is interpreted into how judgements are made, and each decision is judged that way and traced to what it rests on. Interpret philosophy turns the author's philosophy and assumptions, held here in the author's words, into an interpretive framework. Apply philosophy judges each decision by an interpretive framework and names the assumptions the judgement rests on, so a caller can keep the judgement as its own derived assumption. Instruct as the author holds the root instruction in the author's words only. Convey framework guidance takes that root instruction from Instruct as the author, and teaches anyone to carry out the author's instructions without the author.

**Solution diagram:** flowchart LR; n0["Interpret philosophy"]; n1["Apply philosophy"]; n2["Convey framework guidance"]; n3["Instruct as the author"]; n3 -->|"The root instruction, in the author's words"| n2

**Definitions [human]:**
- Evolvable: Changeable towards a different purpose while retaining benefits from the past.
- Structure: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- Evolvable Structure: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- Adaptable: Changeable to handle different situations or contexts in the moment.
- Intent: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

**Implements:** [design-framework](../SPECS.md#design-framework) (Design the framework)

**Description:** The root philosophy, the assumptions that follow from it and the instruction of the framework, kept as the author's words, with the solutions that interpret the philosophy and apply it to decisions. Following the current state of ESOI principles, AI extrapolates as much as possible based on what the author provides and does so with the highest quality reasonably possible according to metrics. Framework guidance teaches the instruction to everyone who applies the framework.

**Advantages:** Every judgement in the framework can be traced to one place, the author's own words, so AI acts from the author's meaning and not from habit. The philosophy is interpreted once and applied wherever a decision needs it, and a judgement that rests on an assumption changes where the assumption changes.

**Disadvantages:** It is one person's philosophy in that person's words, so readers of a different background may need those words translated, and a judgement derived from it is only as sound as the interpretation of the philosophy. Changes to the author's own words are only proposed to the author, so they wait for the author.

**Artifacts:**
- [implementations/python/esoi/standards/flow.py::StandardsFlow](flow.py) | the entry that calls each part in turn, run as esoi.run("design-framework", ".")
- [implementations/python/esoi/standards/the_standard/](the_standard) | Framework guidance, the standard document and the documentation folder

**Uses solution ids:**
- [implementation-selection](../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [skill-distribution](../structure/skill_distribution/SPECS.md#skill-distribution) (Distribute guidance)
- [evolve-philosophy](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) (Evolve a philosophy)

## Problems

None yet.

## Ideals

None yet.

## Solutions

None yet.

> **Solutions of this intent at a glance** (generated)
>
> - [apply-philosophy](apply_philosophy/SPECS.md#apply-philosophy): Judge each decision through the interpretive framework, and name the assumptions the judgement rests on. Chosen now: [Model Judge with the Framework in Its Prompt](apply_philosophy/SPECS.md#apply-philosophymodel-judge) (it is the one selected).
> - [instruct-as-author](instruct_as_author/SPECS.md#instruct-as-author): Write the root instruction in the author's words only, and derive all other instruction from it. Chosen now: [The Author's SKILL.md](instruct_as_author/SPECS.md#instruct-as-authorauthors-skill-file) (it is the one selected).
> - [interpret-philosophy](interpret_philosophy/SPECS.md#interpret-philosophy): Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements. Chosen now: [Judged Merge of a Person's Layer](interpret_philosophy/SPECS.md#interpret-philosophyjudged-merge) (it is the one selected).
> - [the-standard](the_standard/SPECS.md#the-standard): Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask. Chosen now: [Documentation by Reader Need](the_standard/SPECS.md#the-standarddocumentation-folder) (it is the one selected).
