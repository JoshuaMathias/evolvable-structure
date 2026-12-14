# Records of runtime

**ESOI Inside Other People's Running Code**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### runtime

<!-- esoi-base: name=905a0244 vision_statement=8ba2c87b implements=677e08c5 opportunities=cf27a1ee description=1fa86a32 advantages=668d0a1e disadvantages=ae1732ad artifacts=bae05a0e solution_coherence=6c5f97cf -->

**Name**: ESOI Inside Other People's Running Code

**Vision statement**: Projects continuously use the best implementations without having to change what depends on them.

**Implements**: [esoi-runtime](../RECORDS.md#esoi-runtime) (Runtime)

**Opportunities**: The Python package can become a runtime dependency inside other people's production code, not only a tool run on a repository: selection at run time, graceful declarations of alternatives (decorators, for example) and embedding without forking. That is a creative space beyond selecting an implementation from a table in one repository.

**Description**: The flow calls the one-line entry of each part of Runtime in turn and gathers what each reports; the parts are typed needs, so each one can be replaced without changing the flow.

**Advantages**: One call shows how a solution is chosen, assembled and checked by a consumer, and each part can be measured and replaced on its own.

**Disadvantages**: A specification of the order only: it adds no behaviour of its own, so its value is the clarity of the hierarchy.

**Artifacts**:
- [implementations/python/esoi/runtime/flow.py::RuntimeFlow](flow.py)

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
- [ideal-effortless-substitution](../RECORDS.md#ideal-effortless-substitution) (Effortless substitution)
- [ideal-declared-once](../RECORDS.md#ideal-declared-once) (Declared once)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.
