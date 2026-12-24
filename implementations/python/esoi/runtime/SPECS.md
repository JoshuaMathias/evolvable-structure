# Specifications of runtime

**ESOI Runtime**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

## Intent

### runtime

<!-- esoi-base: name=03967bc7 vision_statement=8a961aef opportunities=32d8cdbd solution_coherence=97492d9c solution_diagram=6287612b implements=0bff53ea description=962e448c advantages=39b14412 disadvantages=dc6c6a2a artifacts=7b2a756f uses_solution_ids=f9064dec -->

**Name:** ESOI Runtime

**Vision statement:** Systems running ESOI leverage the evolving best across all areas without additional effort.

**Opportunities:** A library that is present while a system runs sees each use as it happens: which implementation served, in what context, and what depended on it. Dependencies could then be learned from operation where no one declared them, alternatives could be compared on the real uses a system meets, and a system could show anyone what it is made of at this moment.

**Solution coherence:** Five solutions build on one another. Select implementations by context serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Select implementations by context reads that default, at the moment of use, from the specifications kept by Hold intent specifications, so a newly selected implementation serves every use with no dependent changing. Assemble systems by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from Hold intent specifications, and obtains the part for each need from Select implementations by context in the context the system states at start. It refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Verify dependent systems lets a system built on another's solutions know that it still depends on them soundly. It reads from Select implementations by context what each of the two systems now selects and holds, and from Assemble systems by interface the choices the dependent system inherits and the reason for each it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Measure implementations on real cases and Compare implementations by metric. Each alternative is measured as it would be served here, so a result describes what dependents receive. Reuse unchanged outputs spares a caller the cost of recomputing an output that would come out the same, such as a derived assumption, and tells whoever recorded the output when it changes. Run a solution flow carries out an intent's solutions in the order its flow states. It calls each through the implementation Select implementations by context gives it, keeps the outputs whose input and code are unchanged through Reuse unchanged outputs, and waits where a person has to decide, so what a flow shows is what was run.

**Solution diagram:** flowchart LR; n0["Reuse unchanged outputs"]; n1["Select implementations by context"]; n2["Hold intent specifications"]; n3["Assemble systems by interface"]; n4["Verify dependent systems"]; n5["Compare implementations by metric"]; n2 -->|"Each solution's default"| n1; n2 -->|"Each part's needs, and the defaults"| n3; n1 -->|"The implementation chosen for each need"| n3; n1 -->|"What each system now selects and holds"| n4; n3 -->|"The choices a system inherits, and the reason for each that differs"| n4; n5 -->|"The rank of a newly selected implementation on the dependent system's own metric"| n4

**Implements:** [operate-esoi](../SPECS.md#operate-esoi) (Operate ESOI)

**Description:** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select.

**Advantages:** Because the library runs inside the program, an improvement takes effect at the next use, wherever the solution is used, with no release or change by those who depend on it. The same tools serve any software system and intent, so one system builds on another's solutions the same way it builds on its own. Because it's an open-source repository, many people can contribute alternatives and benefit from them. Because dependencies are assembled and verified automatically, a missing or mistaken one is evident before it causes harm.

**Disadvantages:** It serves only software, and only programs written in Python; operation of any other kind applies the same principles by hand. A program that uses it can't run without it, so a fault in the library reaches every program built on it. Because the implementation is chosen while the program runs, reading the code doesn't show which one runs; the library has to be asked.

**Artifacts:**
- [implementations/python/esoi/runtime/flow.py::runtime_flow](flow.py) | the entry that calls each tool in turn, run as esoi.run("operate-esoi", "<solution id>")
- [implementations/python/esoi/runtime/](.) | the tools themselves, one folder per solution
- $ esoi select | shows or switches the implementation in use
- $ esoi requirements | lists what the implementations need from their environment
- $ esoi consumer check | verifies a system built on another's solutions
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied

**Uses solution ids:**
- [intent-registry](../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [measurement-harness](../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [leaderboard](../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [evolve-python-code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Definitions:** text` to fill one): Definitions.

## Problems

### prob-swappable-needs-ceremony

<!-- esoi-base: name=375cde8f description=e589e9b0 who_has_it=da1ab261 significance=c64c47ca impediment=7a4ef5e3 constraints=766066da workarounds=16eb75f2 solution_ids=bd7cf2b6 ideal_ids=31cf60cb parent_problem_ids=6b2c3d7d -->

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
- [run-a-solution-flow](run_a_solution_flow/SPECS.md#run-a-solution-flow) (Run a solution flow)

**Ideal ids:**
- [ideal-effortless-substitution](../SPECS.md#ideal-effortless-substitution) (Scaled value)

**Parent problem ids:**
- [prob-switching-means-editing-code](../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.
