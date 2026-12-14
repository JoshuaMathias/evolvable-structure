# Records of library_adoption

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Problems

### prob-copied-library-solutions

<!-- esoi-base: name=f3db7ceb description=0caf54db who_has_it=a351188a significance=d0450c4e impediment=f8063a4b workarounds=14a07294 solution_ids=98c14fb8 ideal_ids=2389dc40 parent_problem_ids=4013cee1 -->

**Name**: Copies of a library's solutions in an application

**Description**: An application that needs jobs a shared library already defines tends to copy the library's solution records into its own. The copies carry their own vision, problems and ideals, so one job is described in two places in different words, the application's structure grows by every copy (one application of this kind held about seventy-four solution records, many restating its hub's), and a change in the library does not reach the copies.

**Who has it**: Teams that build an application on a shared library of solutions, and the people and agents who read the application's records to learn what is its own.

**Significance**: A reader cannot tell which solutions the application defined and which it borrowed, the application's own metrics, customization and code are buried among the copies, and the copies drift from the library until the two disagree.

**Impediment**: Whether two records describe the same job is a judgment about meaning, an application's own need can look like a library solution at first, and a solution that proves general belongs back in the library.

**Workarounds**: Copying the library's records and editing them; keeping a note of which solutions came from the library.

**Solution ids**:
- [library-adoption](#library-adoption) (Library Adoption)

**Ideal ids**:
- [ideal-own-records-only](#ideal-own-records-only) (An application's records say only what is its own)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-own-records-only

<!-- esoi-base: name=6097e983 principle=02826ce3 state_description=72a00cee hints_of_measurement=ada77ed6 problem_ids=913c27cd solution_ids=98c14fb8 parent_ideal_ids=ade3d4a6 -->

**Name**: An application's records say only what is its own

**Principle**: An application's records describe what only the application has, and a reader sees at once which jobs it borrows from a library and which it defines.

**State description**: A job a library defines has one definition, the library's, and the application's records point to it. The application's own records hold its own needs in full, with their metrics, customization and code. A solution that proves general lives in the library from then on, and the application points to it.

**Hints of measurement**: Share of an application's solution records that restate a library solution; share of references that resolve; whether a reader can name, for each solution, whether it is adopted, specialized or the application's own.

**Problem ids**:
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Copies of a library's solutions in an application)

**Solution ids**:
- [library-adoption](#library-adoption) (Library Adoption)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### library-adoption

<!-- esoi-base: name=648437f4 description=4559c914 purpose=4a1457dd approach=97e71fed out_of_scope=9886c876 measures_of_success=59c8d59f milestones=435134b8 knowledge=9e9d93b5 tags=36d4cf09 parameters=ae19006b inputs=4070582d outputs=5f497f65 effects=95c6b076 usage_notes=df2ecbdf problem_ids=913c27cd ideal_ids=2389dc40 metric_ids=aabbaefd interface_name=56dbb8dd implementations=04295720 selected=d249c750 parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 delegates_to=2e4ba5fb change_driver=5e2cbcb1 -->

> Chosen now: [Reference column](#library-adoptionreference-column) (it is the one selected).

**Name**: Library Adoption

**Description**: An application that needs a job a library already defines refers to the library's solution instead of copying its records, so each job is defined once. The application's records hold three kinds of solution: adopted ones that are only a reference, specialized ones that add what needs the application's data, and its own, which carry its own metrics, customization and code.

**Purpose**: Let a repository refer to a solution that another library's records define, and tell the adopted, the specialized and its own solutions apart, so no job is described twice.

**Approach**: A row of solutions.csv names the library solution it adopts or specializes as @library/solution_id; the library's repository is named in the configuration; the checks resolve each reference and inform of restated jobs; the generated page links an adopted solution to the library's page.

**Out of scope**: Reading and writing the records themselves (Intent Registry); running the rules (Structure Check); drawing the pages (Readable Records); reusing the library's measured results, which is a metric building on its foundation (Consumer Check); deciding that two jobs are the same, which a person does.

**Measures of success**: A reader can name, for each solution of an adopting repository, whether it is adopted, specialized or its own, and no adopted solution restates the library. Standing conditions: every reference resolves to a solution of a readable library.

**Milestones**: 1. Resolution: every reference in the fixtures resolves or is reported with its next action, and all adoption cases pass.

**Knowledge**:
- The records standard and its cross-project reference form @project/solution. *(best guess; the solution's knowledge field of library-adoption, migrated 2026-11-08)* <!-- k-library-adoption-1 -->
- the practice of depending on a published interface instead of vendoring its source. *(best guess; the solution's knowledge field of library-adoption, migrated 2026-11-08)* <!-- k-library-adoption-2 -->

**Tags**: [{"tag": "adoption", "risk_ids": ["prob-copied-library-solutions"]}]

**Parameters**: The library names and repositories under [adopts] in the configuration.

**Inputs**: The solutions.csv rows with an adopts or specializes cell, and the library's records.

**Outputs**: The references that do not resolve, and for each adopted solution the library's own description and page.

**Effects**: None beyond reading the library's records.

**Usage notes**: `esoi.run("library-adoption", ".")` lists the references that do not resolve; the steps are in docs/how-to/adopt-a-solution-from-a-library.md.

**Problem ids**:
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Copies of a library's solutions in an application)

**Ideal ids**:
- [ideal-own-records-only](#ideal-own-records-only) (An application's records say only what is its own)

**Metric ids**:
- [metric-adoption-clarity](#metric-adoption-clarity) (Adoption clarity)

**Interface name**: LibraryAdopting

**Implementations**:
- [reference-column](#library-adoptionreference-column) (Reference column)
- [copied-records](#library-adoptioncopied-records) (Copied records)

**Selected**: [reference-column](#library-adoptionreference-column) (Reference column)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

**Delegates to**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure Check)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Records)
- [consumer-check](../../runtime/consumer_check/RECORDS.md#consumer-check) (Consumer Check)

**Change driver**: the way people write their records

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Governs metric ids, Authoritative metric id.

## Implementations

### library-adoption:reference-column

<!-- esoi-base: solution_id=98c14fb8 name=9d608268 description=8ab21e6c advantages=748971e0 disadvantages=a28deb81 artifacts=add5dd05 uses_solution_ids=841740c4 -->

**Solution id**: [library-adoption](#library-adoption) (Library Adoption)

**Name**: Reference column

**Description**: Two technical columns of solutions.csv, adopts and specializes, hold @library/solution_id, and the configuration's [adopts.<library>] names the library's repository; the registry keeps adopted rows apart, and the rule S53 resolves them.

**Advantages**: One column on the records every repository already has, the same reference form as uses_solution_ids, and every reader of the registry sees only the repository's own solutions. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: The library's repository must be reachable where the check runs.

**Artifacts**:
- [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](interface.py)

**Uses solution ids**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent Registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### library-adoption:copied-records

<!-- esoi-base: solution_id=98c14fb8 name=3967fcd9 description=bc63f222 advantages=a3e6c295 disadvantages=d066dd5f -->

**Solution id**: [library-adoption](#library-adoption) (Library Adoption)

**Name**: Copied records

**Description**: The application copies the library's solution records and edits them, with a note of where each came from.

**Advantages**: Nothing to resolve and the application reads without the library.

**Disadvantages**: The copies restate the library's job and drift from it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-adoption-clarity

<!-- esoi-base: name=cdeae860 purpose=a8475bce record=fd024368 limitations=806d133d solution_ids=98c14fb8 parent_metric_ids=6d4135ee -->

**Name**: Adoption clarity

**Purpose**: Whether a reader can tell, for each solution of an adopting repository, if it is adopted, specialized or its own, and whether no adopted solution restates its library.

**Record**: Cases passed out of cases run on small fixture repositories: one per kind of record and one per finding of rule S53.

**Limitations**: Fixtures cover the cases foreseen, not an application's real judgment of what is the same job.

**Solution ids**:
- [library-adoption](#library-adoption) (Library Adoption)

**Parent metric ids**:
- [metric-navigable-records](../intent_registry/RECORDS.md#metric-navigable-records) (Navigable records)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Command, Run policy ids.
