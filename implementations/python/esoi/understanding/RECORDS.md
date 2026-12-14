# Records of understanding

**ESOI library's understanding tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### understanding

<!-- esoi-base: name=559d6147 vision_statement=da405c29 implements=34704295 opportunities=628a5c5d description=66d33125 advantages=b1cf4ec0 disadvantages=1fc6fd1c artifacts=3492502e uses_solution_ids=385e13d0 solution_coherence=d79672b6 solution_diagram=17181792 -->

**Name**: ESOI library's understanding tools

**Vision statement**: An intent is understood as its owner means it by everyone who carries it out.

**Implements**: [esoi-understanding](../RECORDS.md#esoi-understanding) (Pragmatic understanding)

**Opportunities**: Understanding of an intent could reach each person and AI in the medium in which they learn best. An AI that acts by its owner's principles could carry that understanding into work no person reads. Each correction could teach every later writer, so an intent owner's standard outlasts their attention.

**Description**: An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified.

**Advantages**: The documentation and templates need no installation, so a person can begin by hand and an AI can begin from its instructions alone. The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. Displaying specifications as editable pages, with corrections tracked, makes it efficient for a person to correct what AI wrote and for AI to learn from it.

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
- [template-sync](../structure/intent_registry/template_sync/RECORDS.md#template-sync) (Template following)
- [leaderboard](../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [measurement-harness](../optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

**Solution coherence**: An intent is understood as its owner means it when the framework is taught to people and to AI, and when each specification is written, read, corrected, reviewed and found without losing that meaning; the solutions here follow in that order, each keeping one of these from failing. Framework guidance teaches anyone to apply ESOI without its author. It takes the order of the work from Application steps, and it reaches those who apply it through Guidance distribution, which delivers the author's current guidance whole and safe. Application steps conveys the author's own text, so it reaches its readers through Guidance distribution as well. ESOI applied to AI behaviour gives an AI the principles in the way that measures best. It reads the principles from the copy that Guidance distribution delivers, and its metric takes each verdict that fixed patterns can't settle from ESOI behaviour judge, whose agreement with the author is measured before its verdicts are trusted. Every metric here that runs on cases is run by Real measurement. Specification writing holds every specification to its owner's meaning through rating, rewriting and what the owner's corrections teach. It records each rating on the scale that Cascading comparison keeps for a metric's first tier, fills the templates that Template following keeps in step with the author's words, shows a writer the owner's confirmed example of a field in the form that Readable specifications gives it, and draws its lessons from the guidance that Guidance distribution delivers. Readable specifications displays an intent so a person understands it at a glance. Specification correction lets the owner change a field where they read it. It shows each field in the form that Readable specifications gives it, and writes each change through the one writer of Intent registry, which retains what a person replaced; Specification writing brings those corrections to whoever writes next, so a correction is made once. Remote copy sync carries a change made in another system back to the source of truth. Review tracker puts the whole intent and its latest results before its owner in one place. As an intent grows, Specification search brings each reader only the specifications that bear on the task. It begins from the few that Word ranking proposes, at no cost, by the words a task shares with them. Solution relevance names every solution a matter concerns. It ranks them from what Specification search finds. Solution consideration informs a judgement about each solution with what that solution has already learned. It learns from Solution relevance which solutions the matter concerns. Intent orientation points whoever begins work to where each intent is specified. Each solution declares its interface and its alternatives through Contextual selection, so a better implementation takes the place of the selected one without change to what depends on it. A correction thereby returns both to the specification and to every later writing, and the owner's meaning is carried further each time it is corrected.

**Solution diagram**: flowchart LR; FG["Framework guidance"]; AS["Application steps"]; GD["Guidance distribution"]; AI["ESOI applied to AI behaviour"]; BJ["ESOI behaviour judge"]; SW["Specification writing"]; RS["Readable specifications"]; SC["Specification correction"]; RC["Remote copy sync"]; RT["Review tracker"]; SS["Specification search"]; WR["Word ranking"]; SR["Solution relevance"]; SN["Solution consideration"]; LI["Intent orientation"]; AS -->|"The next step to take"| FG; GD -->|"The author's current guidance, whole and safe"| FG; GD -->|"The copy in which the author's steps reach their readers"| AS; GD -->|"The principles as their author now states them"| AI; BJ -->|"A verdict on whether work acts by the principles"| AI; GD -->|"The lessons drawn from the owner's corrections"| SW; RS -->|"The owner's confirmed example of each field, as it is shown"| SW; RS -->|"The form in which each field is shown"| SC; SS -->|"The specifications that bear on a matter"| SR; SR -->|"The solutions a matter concerns"| SN; WR -->|"The few specifications a task's words point to"| SS
