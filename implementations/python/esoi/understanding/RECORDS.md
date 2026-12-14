# Records of understanding

**ESOI library's understanding tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### understanding

<!-- esoi-base: name=559d6147 vision_statement=da405c29 implements=34704295 opportunities=50a9fa59 description=03e5b483 advantages=b80b6da2 disadvantages=1fc6fd1c artifacts=3492502e solution_coherence=3119ab82 -->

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

**Solution coherence**: Understanding is how ESOI reaches the people and agents who apply it. The Standard teaches anyone how a solution is shaped and how a project adopts it, with templates to fill in by hand, and for the order of the work it relies on The ESOI Steps. The Standard also ships the author's skill through Skill Distribution, which publishes a complete public copy that cannot leak or go stale. ESOI Applied to AI Behaviour gives an agent the principles as standing instructions and measures, case by case, whether its replies act on them, asking the ESOI Behaviour Judge to grade what a pattern cannot settle. When a reader needs one part of a project, three parts help. Readable Records gives every intent folder a page made from its records. Spec Search finds the records and standards a request concerns. The Local ESOI Index says which projects apply ESOI and where to look first in each. When a matter concerns several solutions, Solution Consideration forms one prompt per solution and per parent level from the records each connects to, so every solution gets its own consideration. Solution Consideration asks Solution Relevance which solutions a matter concerns, and Solution Relevance ranks them with the records Spec Search finds. The Review Tracker puts the whole intent network and its latest results in front of a reviewer and carries the reviewer's edits back to the records, so people steer by metrics without reading the code. Remote Copy Sync keeps an intent's records in step, both ways, with a copy that people edit in another system, so a person corrects a record where they already work. Specification Writing rates each record against its owner's intent before work proceeds from it, on the one scale every record type shares, recorded through the Implementation Leaderboard.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.
