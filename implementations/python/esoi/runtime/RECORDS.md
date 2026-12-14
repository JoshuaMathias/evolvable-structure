# Records of runtime

**ESOI library's runtime tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### runtime

<!-- esoi-base: name=5e57ea83 vision_statement=582ff6f8 implements=677e08c5 opportunities=376c7cbc description=41d07be6 advantages=767069f0 disadvantages=469d9bb7 artifacts=6d31225c solution_coherence=6c5f97cf -->

**Name**: ESOI library's runtime tools

**Vision statement**: Everything that depends on a solution uses its best implementation without changing.

**Implements**: [esoi-runtime](../RECORDS.md#esoi-runtime) (Adaptable operation)

**Opportunities**: Operation that adapts to each context could let one solution serve needs its contributors never anticipated.

**Description**: An open-source Python library that a program uses while it runs, applicable to any software system. A solution's alternative implementations are declared in the code that defines them, and each call to the solution's interface is served by the implementation currently selected, with the selection adaptable per call, deployment or environment. Whole programs are assembled from solutions by name, in the order of their dependencies, and what each needs from its environment is verified before it runs. A choice that names no known implementation fails at once and lists the valid choices. A system built on the library can verify itself against the library's standard and see how far behind the library's current version it has fallen.

**Advantages**: Because selection happens inside the running program, an improvement takes effect wherever the solution is used, without any dependent changing. Because alternatives are declared in the code that defines them, making a part replaceable costs one declaration. Dependencies are assembled and verified automatically, so a missing or mistaken dependency is evident before it causes harm.

**Disadvantages**: It serves only software, and only programs written in Python; operation of any other kind applies the same principles by hand. A program that uses it depends on the library while running, which is a deeper commitment than a tool run beside the code. Selection inside the program makes what runs less evident from reading the code alone.

**Artifacts**:
- [implementations/python/esoi/runtime/flow.py::RuntimeFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("esoi-runtime", "<solution id>")
- [implementations/python/esoi/runtime/](.) | the tools themselves, one folder per solution
- $ esoi select | shows or switches the implementation in use
- $ esoi requirements | lists what the implementations need from their environment
- $ esoi consumer check | verifies a system built on the library
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied

**Solution coherence**: Runtime carries ESOI into other people's running programs. Implementation Selection serves each call with the declared implementation chosen by a per-call name, an override, the environment, the lock or the recorded default, and refuses an unknown name by listing the valid choices. Assemble Parts by Name builds whole programs from named parts in dependency order, choosing each part through Implementation Selection and checking what each part needs from its environment before it runs. Consumer Check lets a system built on the library show which library solution each of its parts serves and scores those parts with the library's cases, and it reads the pins that Implementation Selection keeps to show how far they trail the library.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### prob-swappable-needs-ceremony

<!-- esoi-base: name=e1524d73 description=f08471ca who_has_it=da1ab261 significance=a6576697 impediment=7a4ef5e3 constraints=46e876a6 workarounds=16eb75f2 solution_ids=e5780f1a ideal_ids=7d396f80 -->

**Name**: Replaceability deferred

**Description**: Making a part of a system replaceable costs effort before any alternative to it exists, so most parts are built fixed to the one way they were first carried out.

**Who has it**: Those who build what others depend on, and those who would later contribute a better alternative.

**Significance**: On one extreme, parts are fixed and every improvement requires changing all that depends on them; on the other extreme, everything is made replaceable in advance and the indirection costs more than any alternative returns. A part that cannot be replaced also cannot be compared with a rival, so whether a better way exists stays unknown.

**Impediment**: The benefit of replaceability arrives only when an alternative appears, while its cost is paid at once by someone focused on the one way in front of them.

**Constraints**: Make a part replaceable for less effort than leaving it fixed would save. Leave those who depend on the part unchanged. Keep a part that has one implementation as simple to understand as if it were fixed.

**Workarounds**: Abstractions added in anticipation, options in configuration, plugins, and rewriting once an alternative is finally needed.

**Solution ids**:
- [implementation-selection](implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [assemble-by-name](assemble_by_name/RECORDS.md#assemble-by-name) (Assembly by interface)

**Ideal ids**:
- [ideal-effortless-substitution](../RECORDS.md#ideal-effortless-substitution) (Scaled impact)
- [ideal-declared-once](../RECORDS.md#ideal-declared-once) (Leveraged structure)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.
