# Records of understanding

**ESOI library's understanding tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### understanding

<!-- esoi-base: name=559d6147 vision_statement=da405c29 implements=34704295 opportunities=50a9fa59 description=03e5b483 advantages=b80b6da2 disadvantages=1fc6fd1c artifacts=3492502e uses_solution_ids=385e13d0 solution_coherence=21d2a473 solution_diagram=405a782d -->

**Name**: ESOI library's understanding tools

**Vision statement**: An intent is understood as its owner means it by everyone who carries it out.

**Implements**: [esoi-understanding](../RECORDS.md#esoi-understanding) (Pragmatic understanding)

**Opportunities**: Understanding of an intent could reach people and AI in whatever medium each learns best.

**Description**: An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in the words of ESOI's intent owner, and is also packaged as instructions an AI loads before it works. Each specification template gives every field a prompt for the role it serves. Every specification is displayed as a page that people can read and edit, and search brings a reader only the specifications relevant to the task at hand. Specifications are rated for precision, efficiency and clarity, and an intent owner's corrections are tracked and learned from in later writing.

**Advantages**: The documentation and templates need no installation, so a person can begin by hand and an AI can begin from its instructions alone. Because the tools are an open-source library, the same tools serve any system and intent. Displaying specifications as editable pages, with corrections tracked, makes it efficient for a person to correct what AI wrote and for AI to learn from it.

**Disadvantages**: Its guidance is written in one person's words, so readers of a different background may need those words translated before they understand. Its tools read specifications kept in the library's conventions and layout; specifications kept elsewhere are understood by hand. Rating the quality of a specification relies on judgement, which costs attention or model calls each time.

**Artifacts**:
- [implementations/python/esoi/understanding/flow.py::UnderstandingFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("esoi-understanding", ".")
- [implementations/python/esoi/understanding/](.) | the tools themselves, one folder per solution
- [docs/](../../../../docs) | the documentation, with the specification templates under reference/templates
- [skill/](../../../../skill) | the instructions an AI loads
- $ esoi records show | displays a specification as a document
- $ esoi spec find | finds the specifications a task concerns
- $ esoi tracker build | gathers the specifications and their latest results for review

**Uses solution ids**:
- [intent-registry](../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [template-sync](../structure/intent_registry/template_sync/RECORDS.md#template-sync) (Template sync)
- [leaderboard](../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [measurement-harness](../optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

**Solution coherence**: An intent is understood as its owner means it when it is taught, written, found, read, corrected and reviewed without losing that meaning, and each solution here keeps one of those from failing. Framework guidance teaches anyone to apply ESOI without its author. It relies for the order of the work on Application steps. It reaches those who apply it through Guidance distribution, which delivers the author's current guidance whole and safe. ESOI applied to AI behaviour gives the same principles to an AI and measures whether its work acts by them. It leaves each verdict that a fixed pattern can't settle to the ESOI behaviour judge. Specification writing holds every specification to its owner's meaning through rating, rewriting and what the owner's changes teach. It records each rating on the scale that Cascading comparison keeps for a metric's first tier. Readable specifications displays an intent so a person understands it at a glance. Specification correction lets the owner change a field where they read it. It shows each field in the form that Readable specifications gives it, and writes each change through the one writer of Intent registry. Remote copy sync carries a change made in another system back to the source of truth. Review tracker puts the whole intent and its latest results before its owner in one place. As an intent grows, Specification search brings each reader only the specifications that bear on the task. Solution relevance names every solution a matter concerns. It ranks them from what Specification search finds. Solution consideration informs a judgement about each solution with what that solution has already learned. It learns from Solution relevance which solutions the matter concerns. Local ESOI index orients whoever begins work to where each intent is specified. Together they carry the owner's meaning from the words of one person to the understanding of everyone who carries the intent out, and bring every correction back to the specification.

**Solution diagram**: flowchart LR; FG["Framework guidance"]; AS["Application steps"]; GD["Guidance distribution"]; AI["ESOI applied to AI behaviour"]; BJ["ESOI behaviour judge"]; SW["Specification writing"]; RS["Readable specifications"]; SC["Specification correction"]; RC["Remote copy sync"]; RT["Review tracker"]; SS["Specification search"]; SR["Solution relevance"]; SN["Solution consideration"]; LI["Local ESOI index"]; AS -->|"The next step to take"| FG; GD -->|"The author's current guidance, whole and safe"| FG; BJ -->|"A verdict on whether work acts by the principles"| AI; RS -->|"The form in which each field is shown"| SC; SS -->|"The specifications that bear on a matter"| SR; SR -->|"The solutions a matter concerns"| SN
