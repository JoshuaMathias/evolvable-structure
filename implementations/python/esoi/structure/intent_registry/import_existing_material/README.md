# import_existing_material

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > import_existing_material

Part of [intent_registry](../README.md)

## [Import existing material](README.md) ([`import-existing-material`](SPECS.md#import-existing-material))

**Purpose:** Bring what already exists into an intent as material to specify from, without writing specifications for the owner.

**Approach:** Divide the document by its structure (blank lines, list marks, table rows, headings), split a long paragraph only where a sentence ends, keep each item whole as knowledge on the intent with its source, and write no specification.

**Out of scope:** Proposing problems, ideals or solutions from the material (a model or the owner), and importing code (retrofit).

- **Problems:**
  - **[Existing material retyped](../../SPECS.md#prob-existing-material-retyped):** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.
  - **[Missing root structure](../../../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Understand next focus](../../../optimization/keep_metric_record/README.md), [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Paragraphs as knowledge](SPECS.md#import-existing-materialparagraphs-as-knowledge):** `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the items and the digest; it reads text, Markdown and .docx, and says how to convert anything else; `esoi next INTENT` then shows the material.
- **Metric:** **[Measure application effort](SPECS.md#metric-for-import-existing-material):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: a first set of one-liners from a document the owner has. Later change: one line of the set reworded. Baseline: writing the same lines without the document.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py`](import_material.py)

### Top implementations of Import existing material

| Implementation | Result | In use |
|---|---|---|
| Paragraphs as knowledge (`paragraphs-as-knowledge`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure application effort](SPECS.md#metric-for-import-existing-material)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Retrofit an existing project](README.md) ([`retrofit-an-existing-project`](SPECS.md#retrofit-an-existing-project))

**Purpose:** Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

**Approach:** Write only what is missing: a clean configuration, an empty intent file and one component per top-level folder with its path and no role, and say what the owner and a model must supply.

**Out of scope:** In-depth retrofit: what the code is for and which solution each part serves.

- **Problems:**
  - **[Existing material retyped](../../SPECS.md#prob-existing-material-retyped):** An owner or a project already has documents, folders and files that say what is wanted, and without a way in they are retyped as specifications by hand, so the structure is started late or not at all.
  - **[Missing root structure](../../../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[One component per folder](SPECS.md#retrofit-an-existing-projectone-component-per-folder):** `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles.
- **Metric:** **[Measure application effort](SPECS.md#metric-for-retrofit-an-existing-project):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: a built project, until every file has an owning component and there is a first intent. Later change: a file added afterwards. Baseline: doing the same by hand.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/import_existing_material/import_material.py`](import_material.py)

### Top implementations of Retrofit an existing project

| Implementation | Result | In use |
|---|---|---|
| One component per folder (`one-component-per-folder`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure application effort](SPECS.md#metric-for-retrofit-an-existing-project)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Paragraphs as knowledge](SPECS.md#import-existing-materialparagraphs-as-knowledge)** | `import-existing-material:paragraphs-as-knowledge` | `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the items and the digest; it reads text, Markdown and .docx, and says how to convert anything else; `esoi next INTENT` then shows the material. | [`import_material.py`](import_material.py) | selected | [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |
| **[One component per folder](SPECS.md#retrofit-an-existing-projectone-component-per-folder)** | `retrofit-an-existing-project:one-component-per-folder` | `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles. | [`import_material.py`](import_material.py) | selected | [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |

## Metrics

- **[Measure application effort](SPECS.md#metric-for-import-existing-material):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Measure application effort](SPECS.md#metric-for-retrofit-an-existing-project):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
