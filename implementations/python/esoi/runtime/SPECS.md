# Specifications of runtime

**ESOI Runtime**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

## Intent

### runtime

<!-- esoi-base: name=03967bc7 vision_statement=8a961aef opportunities=32d8cdbd solution_coherence=0549bb5a solution_diagram=9755d5d9 implements=0bff53ea description=962e448c advantages=39b14412 disadvantages=dc6c6a2a artifacts=8e1d349b uses_solution_ids=8a4cf1df -->

**Name:** ESOI Runtime

**Vision statement:** Systems running ESOI leverage the evolving best across all areas without additional effort.

**Opportunities:** A library that is present while a system runs sees each use as it happens: which implementation served, in what context, and what depended on it. Dependencies could then be learned from operation where no one declared them, alternatives could be compared on the real uses a system meets, and a system could show anyone what it is made of at this moment.

**Solution coherence:** Four solutions build on one another. Contextual selection serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Contextual selection reads that default from the specifications that Intent registry holds, at the moment of use, so a newly selected implementation serves every use with no dependent changing. Assembly by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from the specifications in Intent registry, obtains the part for each need from Contextual selection in the context the system states at start, and refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Dependent verification lets a system built on another's solutions know that it still depends on them soundly. It reads from Contextual selection what each of the two systems now selects and holds, and from Assembly by interface the choices the dependent system inherits and the reason for each one it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Real measurement and Cascading comparison. Each alternative is measured as it would be served here, so a result describes what dependents receive. Reuse unchanged outputs spares a caller the cost of recomputing an output that would come out the same, such as a derived assumption, and tells whoever recorded the output when it changes. A contribution made once to a solution thereby reaches every use, every assembled system and every dependent system, and the owner of each can see which implementation serves it and why.

**Solution diagram:** flowchart LR; CS["Select implementations by context"]; AB["Assemble systems by interface"]; DV["Verify dependent systems"]; RO["Reuse unchanged outputs"]; IR["Hold intent specifications"]; RM["Measure implementations on real cases"]; CC["Compare implementations by metric"]; IR -->|"Each solution's default"| CS; IR -->|"Each part's needs, and the defaults"| AB; CS -->|"The implementation chosen for each need"| AB; CS -->|"What each system now selects and holds"| DV; AB -->|"The choices a system inherits, and the reason for each that differs"| DV; RM -->|"The dependent system's results on its own metric"| DV; CC -->|"The rank of a newly selected implementation among those results"| DV

**Implements:** [operate-esoi](../SPECS.md#operate-esoi) (Operate ESOI)

**Description:** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select.

**Advantages:** Because the library runs inside the program, an improvement takes effect at the next use, wherever the solution is used, with no release or change by those who depend on it. The same tools serve any software system and intent, so one system builds on another's solutions the same way it builds on its own. Because it's an open-source repository, many people can contribute alternatives and benefit from them. Because dependencies are assembled and verified automatically, a missing or mistaken one is evident before it causes harm.

**Disadvantages:** It serves only software, and only programs written in Python; operation of any other kind applies the same principles by hand. A program that uses it can't run without it, so a fault in the library reaches every program built on it. Because the implementation is chosen while the program runs, reading the code doesn't show which one runs; the library has to be asked.

**Artifacts:**
- [implementations/python/esoi/runtime/flow.py::RuntimeFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("operate-esoi", "<solution id>")
- [implementations/python/esoi/runtime/](.) | the tools themselves, one folder per solution
- $ esoi select | shows or switches the implementation in use
- $ esoi requirements | lists what the implementations need from their environment
- $ esoi consumer check | verifies a system built on another's solutions
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied

**Uses solution ids:**
- [intent-registry](../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [measurement-harness](../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [leaderboard](../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)

## Problems

### prob-swappable-needs-ceremony

<!-- esoi-base: name=375cde8f description=e589e9b0 who_has_it=da1ab261 significance=c64c47ca impediment=7a4ef5e3 constraints=766066da workarounds=16eb75f2 solution_ids=e5780f1a ideal_ids=31cf60cb parent_problem_ids=6b2c3d7d -->

**Name:** Replaceability mistimed

**Description:** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.

**Who has it:** Those who build what others depend on, and those who would later contribute a better alternative.

**Significance:** On one extreme, parts are fixed and every improvement requires changing all that depends on them; on the other extreme, everything is made replaceable in advance, and the effort and added complexity exceed what any alternative ever returns.

**Impediment:** The benefit of replaceability arrives only when an alternative appears, while its cost is paid at once by someone focused on the one way in front of them.

**Constraints:** Make a part replaceable for less effort than changing all that depends on it would later cost. Leave those who depend on the part unchanged. Keep a part that has one implementation as simple to understand as if it were fixed.

**Workarounds:** Abstractions added in anticipation, options in configuration, plugins, and rewriting once an alternative is finally needed.

**Solution ids:**
- [implementation-selection](implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [assemble-by-name](assemble_by_name/SPECS.md#assemble-by-name) (Assemble systems by interface)

**Ideal ids:**
- [ideal-effortless-substitution](../SPECS.md#ideal-effortless-substitution) (Scaled value)

**Parent problem ids:**
- [prob-switching-means-editing-code](../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.
