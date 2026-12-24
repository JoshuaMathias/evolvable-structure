# Specifications of import_existing_material

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Solutions

### import-existing-material

<!-- esoi-base: name=731ae7fd approach=9102681d purpose=31bb4503 description=83e81c97 out_of_scope=35efb41f measures_of_success=f4e9df29 milestones=34e2e9ad parameters=903ea500 inputs=d5e82ac2 outputs=583c4550 effects=588f34b6 problem_ids=85ff9960 ideal_ids=82e33341 metric_ids=81dcf83a implementations=6312ebba authoritative_metric_id=81dcf83a milestones_sentence=abab0063 -->

> Chosen now: [Paragraphs as knowledge](#import-existing-materialparagraphs-as-knowledge) (it is the one selected).

**Name:** Import existing material

**Approach:** Divide the document by its structure (blank lines, list marks, table rows, headings), split a long paragraph only where a sentence ends, keep each item whole as knowledge on the intent with its source, and write no specification.

**Purpose:** Bring what already exists into an intent as material to specify from, without writing specifications for the owner.

**Description:** An owner often has a document that already says what they want. Importing keeps every word of it as knowledge attached to the intent: each paragraph, list item and table row is one item with the file, a digest, its number and the headings it stands under, so the Specify loop can read them when it proposes the first one-liners. It reads nothing for meaning, writes no specification, never overwrites held text, and refuses what it can't read as text.

**Out of scope:** Proposing problems, ideals or solutions from the material (a model or the owner), and importing code (retrofit).

**Measures of success:** The share of imported paragraphs that the owner keeps as useful material, and nothing overwritten.

**Milestones:**
- paragraphs-with-source
  - **Sentence:** Paragraphs with source.
- material-used
  - **Sentence:** Material used.

**Parameters:** None.

**Inputs:**
- intent
- source

**Outputs:** material (knowledge with its source on the intent)

**Effects:** Writes knowledge items on the intent; nothing else.

**Problem ids:**
- [prob-existing-material-retyped](../../SPECS.md#prob-existing-material-retyped) (Existing material retyped)
- [prob-structure-reinvented](../../../SPECS.md#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-adoptable-structure](../../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-import-existing-material](#metric-for-import-existing-material)

**Implementations:**
- [paragraphs-as-knowledge](#import-existing-materialparagraphs-as-knowledge) (Paragraphs as knowledge)

**Authoritative metric id:** [metric-import-existing-material](#metric-for-import-existing-material)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### retrofit-an-existing-project

<!-- esoi-base: name=bc2cd0d6 approach=aa458c68 purpose=0a7b3424 description=53777011 out_of_scope=de0ae63c measures_of_success=1a7c30ee milestones=a2ca2ac8 parameters=903ea500 inputs=4b934cad outputs=aa6d43ce effects=6cba7665 problem_ids=85ff9960 ideal_ids=82e33341 metric_ids=9e264fb7 implementations=e6322d89 authoritative_metric_id=9e264fb7 milestones_sentence=29de742d -->

> Chosen now: [One component per folder](#retrofit-an-existing-projectone-component-per-folder) (it is the one selected).

**Name:** Retrofit an existing project

**Approach:** Write only what is missing: a clean configuration, an empty intent file and one component per top-level folder with its path and no role, and say what the owner and a model must supply.

**Purpose:** Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

**Description:** A project already built has files and folders but no intent or components. The retrofit gives every top-level folder a component row with its path and leaves the role empty, because what a folder is for is the owner's to say; it never overwrites an existing file or row, and records the source. Which solution each part serves, in depth, is for a model or the owner.

**Out of scope:** In-depth retrofit: what the code is for and which solution each part serves.

**Measures of success:** The share of folders given a component and the share of roles the owner later fills.

**Milestones:**
- components-from-folders
  - **Sentence:** Components from folders.
- roles-filled
  - **Sentence:** Roles filled.

**Parameters:** None.

**Inputs:**
- path
- intent

**Outputs:**
- components (one per top-level folder)
- configuration (clean, no example)

**Effects:** Writes esoi.toml, esoi/intent.csv (header only) and components.csv rows where missing, and a source item as knowledge when an intent is named.

**Problem ids:**
- [prob-existing-material-retyped](../../SPECS.md#prob-existing-material-retyped) (Existing material retyped)
- [prob-structure-reinvented](../../../SPECS.md#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-adoptable-structure](../../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-retrofit-an-existing-project](#metric-for-retrofit-an-existing-project)

**Implementations:**
- [one-component-per-folder](#retrofit-an-existing-projectone-component-per-folder) (One component per folder)

**Authoritative metric id:** [metric-retrofit-an-existing-project](#metric-for-retrofit-an-existing-project)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### import-existing-material:paragraphs-as-knowledge

<!-- esoi-base: name=db11e1a3 description=623a9465 advantages=1e17554f disadvantages=6f0ca848 artifacts=9d07c482 solution_id=f7f41436 uses_solution_ids=b4c2e16c -->

**Name:** Paragraphs as knowledge

**Description:** `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the items and the digest; it reads text, Markdown and .docx, and says how to convert anything else; `esoi next INTENT` then shows the material.

**Advantages:** It needs no reading of the words and keeps the owner's own text with its source.

**Disadvantages:** Paragraphs are the document's, not ESOI's understanding: what they mean is for a model or the owner.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py](import_material.py)

**Solution id:** [import-existing-material](#import-existing-material) (Import existing material)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### retrofit-an-existing-project:one-component-per-folder

<!-- esoi-base: name=e43f582b description=36cf67cc advantages=30406bf3 disadvantages=ba2bddad artifacts=9d07c482 solution_id=94955012 uses_solution_ids=b4c2e16c -->

**Name:** One component per folder

**Description:** `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles.

**Advantages:** It makes `esoi check` quiet about ownership at once and invents nothing.

**Disadvantages:** The roles are empty until the owner writes them, which `esoi check` reports (S2), and the grouping is by top-level folder only.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py](import_material.py)

**Solution id:** [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Import existing material

<!-- esoi-base: purpose=4cac1d7b cascading_conditionals=4c72a453 formula=731bf5b1 expiration=fd3abcb9 solution_ids=f7f41436 measuring_solution_ids=8e9649c6 parameters=c1eabcc3 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-import-existing-material · **Measures:** [import-existing-material](#import-existing-material)

**Formula:** [(measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The time and attention an owner spends from a document to a first set of one-liners, against writing them without it.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [import-existing-material](#import-existing-material) (Import existing material)

**Measuring solution ids:**
- [measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

**Parameters:**

- **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort))
  - **Question:** What would you try it on first, and what might you change about that later?
  - **Answer:** Followed intent: a first set of one-liners from a document the owner has. Later change: one line of the set reworded. Baseline: writing the same lines without the document.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.

### Metric for Retrofit an existing project

<!-- esoi-base: purpose=d4d18e9d cascading_conditionals=4c72a453 formula=731bf5b1 expiration=fd3abcb9 solution_ids=94955012 measuring_solution_ids=8e9649c6 parameters=e26d3dc4 cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-retrofit-an-existing-project · **Measures:** [retrofit-an-existing-project](#retrofit-an-existing-project)

**Formula:** [(measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The time and attention from a built project to every file having an owning component and a first intent.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [retrofit-an-existing-project](#retrofit-an-existing-project) (Retrofit an existing project)

**Measuring solution ids:**
- [measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

**Parameters:**

- **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort))
  - **Question:** What would you try it on first, and what might you change about that later?
  - **Answer:** Followed intent: a built project, until every file has an owning component and there is a first intent. Later change: a file added afterwards. Baseline: doing the same by hand.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
