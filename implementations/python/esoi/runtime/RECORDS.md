# Records of runtime

**ESOI library's runtime tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### runtime

<!-- esoi-base: name=5e57ea83 vision_statement=8ba2c87b implements=677e08c5 opportunities=549e0e6c description=76009eb1 advantages=adbc054c disadvantages=469d9bb7 artifacts=10e2bfc9 solution_coherence=6c5f97cf -->

**Name**: ESOI library's runtime tools

**Vision statement**: Projects continuously use the best implementations without having to change what depends on them.

**Implements**: [esoi-runtime](../RECORDS.md#esoi-runtime) (Adaptable operation)

**Opportunities**: Operation that adapts to each context could let one solution serve needs its contributors never anticipated, and a web of dependencies that refines itself could extend across systems that were built independently.

**Description**: An open-source Python library that a program uses while it runs, applicable to any software system. A solution's alternative implementations are declared where they are defined, and each call to the solution's interface is served by the implementation currently selected, with the selection adaptable per call, deployment or environment. Whole programs are assembled from solutions by name, in the order of their dependencies, and what each needs from its environment is verified before it runs. A choice that names no known implementation fails at once and lists the valid choices. A system built on the library can verify itself against the library's standard and see how far behind it has fallen.

**Advantages**: Because selection happens inside the running program, an improvement takes effect wherever the solution is used, without any dependent changing. Because alternatives are declared where they are defined, making a part replaceable costs one declaration. Dependencies are assembled and verified automatically, so a missing or mistaken dependency is evident before it causes harm.

**Disadvantages**: It serves only software, and only programs written in Python; operation of any other kind applies the same principles by hand. A program that uses it depends on the library while running, which is a deeper commitment than a tool run beside the code. Selection inside the program makes what runs less evident from reading the code alone.

**Artifacts**:
- [implementations/python/esoi/runtime/flow.py::RuntimeFlow](flow.py) | the entry that calls each tool in turn
- [implementations/python/esoi/runtime/](.) | the tools themselves, one folder per solution
- $ esoi select | shows or switches the implementation in use
- $ esoi requirements | lists what the implementations need from their environment
- $ esoi consumer check | verifies a system built on the library
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied

**Solution coherence**: Runtime carries ESOI into other people's running programs. Implementation Selection serves each call with the declared implementation chosen by a per-call name, an override, the environment, the lock or the recorded default, and refuses an unknown name by listing the valid choices. Assemble Parts by Name builds whole programs from named parts in dependency order, choosing each part through Implementation Selection and checking what each part needs from its environment before it runs. Consumer Check lets a system built on the library show which library solution each of its parts serves and scores those parts with the library's cases, and it reads the pins that Implementation Selection keeps to show how far they trail the library.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### prob-swappable-needs-ceremony

<!-- esoi-base: name=a628ac98 description=b1ba4249 who_has_it=e6fde9ce significance=7fef21c1 impediment=9789faf3 workarounds=a4e0c366 solution_ids=e5780f1a ideal_ids=7d396f80 -->

**Name**: Swappable needs ceremony

**Description**: Making a part swappable takes a port class, a table entry with an import path for every alternative, a wrapper file to measure each one, and edits wherever the choice is made, so many parts are left fixed.

**Who has it**: Developers who want an alternative to be a name in a call, not a refactor.

**Significance**: A part that cannot be swapped cannot be measured against a rival or tuned for a deployment, so whether a better implementation exists stays unknown.

**Impediment**: Alternatives need different configuration and optional dependencies, a typo has to fail loudly, the choice differs by call, test, deployment and environment, and the code may live in packages the project does not own.

**Workarounds**: Dependency-injection containers, plugin entry points, strategy-pattern factories, and in the author's earlier work a decorator that declares a stage once and a call that swaps an implementation by its name.

**Solution ids**:
- [implementation-selection](implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)
- [assemble-by-name](assemble_by_name/RECORDS.md#assemble-by-name) (Assemble Parts by Name)

**Ideal ids**:
- [ideal-effortless-substitution](../RECORDS.md#ideal-effortless-substitution) (Scaled impact)
- [ideal-declared-once](../RECORDS.md#ideal-declared-once) (Leveraged structure)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.
