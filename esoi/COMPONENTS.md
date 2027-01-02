# Components

Generated from `esoi/components.csv` by `esoi check --write-docs`.
Edit the CSV, never this file. The rules are listed by `esoi rules`.

| Component | Handle | Layer | Role | Serves |
|---|---|---|---|---|
| Guides and Explanations | `documentation` | docs | Explanation, guides and non-code templates (the main feature of the repository). | the-standard, the-steps |
| Adopter Testimonials | `examples` | docs | Adopters as short examples and testimonials. | the-standard |
| Specs of This Repository | `structure-registry` | docs | The specs (CSV) and generated pages of every intent: the top intent in esoi/ and each container with the solutions beside their code. | intent-registry |
| Project Files | `project-files` | project | Files at the repository root: readme, configuration, contributing, licence. | the-standard |
| GitHub Wiki Generator | `wiki` | scripts | A thin wrapper that generates this repository's GitHub wiki from docs/ through esoi docs wiki. | the-standard |
| Docs Standard | `docs-standard` | tools | Checking the four-category docs standard and generating a wiki from docs/, so the docs stay the one source. | the-standard |
| Public Skill | `public-skill` | docs | The generated public copy of the author's skill, its plugin manifest and the copy bundled in the package. | skill-distribution, esoi-for-ai, the-steps |
| Specs Core | `specs-core` | core | Loading the configuration and the CSV specs, and checking the intent specs against the template. | intent-registry |
| Template Reader | `template-reader` | core | Reading the intent template from its source and keeping the parsed copy. | template-sync |
| Declarative Case Checks | `expectations` | core | The declarative check that case-driven evaluations share, and the corrections and choices people make to a component's cases, kept apart from the labels as written. | measurement-harness |
| Labelled Answer Checks | `labelled-answer-check-code` | core | Holds each answer against the label of its case, for a component of the harness and for `esoi compare`, which needs no project. | labelled-answer-check |
| Scripted Case Checks | `scripted-check-code` | core | A case states what its output must hold and expect.check runs it with no model. | scripted-check |
| Call Metering | `call-metering` | core | Counting the model calls, tokens and source reads of a run. | resource-metering |
| Balanced Score | `balanced-score` | core | Folding accuracy, cost and time of a metric run into one score with written weights and budgets. | measurement-harness, leaderboard |
| Template Documents | `template-documents` | tools | Generating the non-code templates and excerpts from the template source. | template-sync |
| Rule Interface | `rule-interface` | tools | The rule interface: what a rule group is, what a rule sees, the cache of module facts the rules share, and the reuse of a group's findings while its inputs are unchanged. | structure-check |
| Placement and Layering Rules | `rules-ownership` | tools | The placement and layering rules. | ownership-map, structure-check |
| Registry Rules | `rules-registry` | tools | The rules about the registry's own shape and the selection table. | structure-check, implementation-selection |
| Measurement Rules | `rules-measurement` | tools | The rules about measurement, provenance and discriminating cases. | structure-check, leaderboard |
| Generated File Rules | `rules-generated` | tools | The rules about generated files, the tracker and the specs. | structure-check, review-tracker, template-sync, readable-specs |
| Check Runner | `check-runner` | tools | Running every rule over a repository and reporting problems. | structure-check, readable-specs |
| Run Harness | `harness` | tools | Running one implementation over a component's cases and recording the result. | measurement-harness |
| Solution Diagram Drawer | `diagram` | tools | Drawing each intent's solution diagram (Mermaid) from the solutions' outputs and the implementations' dependencies, and listing the diagrams out of date. | intent-registry, readable-specs |
| Run Guards | `run-guards` | tools | Refusing an esoi run that cannot inform a decision: a perfect arm already caps it, a public result already exists, or the cases that failed last have not been rerun to a pass. | measurement-harness |
| Run Log | `run-log` | tools | Saving every run case by case, even a stopped one, and reading it back to choose which case of a tier runs next and to reuse what is settled on this version. | measurement-harness, leaderboard |
| Model Call Cassette | `cassette` | tools | Recording model calls in a plain JSONL cassette and replaying a call it already holds without calling the model, with replayed usage kept apart from real spend. | measurement-harness |
| Parent Selection Follower | `follow` | tools | Comparing a parent repository's current selections with this repository's lock and overrides and judging each change on this repository's own metric, as advice. | consumer-check |
| Review Tracker Builder | `tracker` | tools | Building the review tracker tabs and syncing them with a sheet. | review-tracker |
| Integration Registry Check | `consumer` | tools | Checking a consuming repository's integration registry. | consumer-check |
| Public Hygiene Scan | `hygiene` | tools | Scanning a public repository for secrets and private data. | structure-check |
| Example Repository Scaffold | `scaffold` | tools | Writing what the init command starts a project with and its working example. | structure-check |
| Terminal Text | `terminal-text` | core | The words of what a command prints: a count with its noun, a line that starts with a capital, and an error. | structure-check |
| Command Line | `command-line` | cli | The esoi command, a thin call into the module that owns each behaviour. | structure-check, measurement-harness, leaderboard, review-tracker, consumer-check, template-sync, specify-from-code, promote-the-winner, implementation-selection |
| Python Tests | `python-tests` | tests | Offline tests that pin each module. | structure-check |
| Structure Check Cases | `eval-check-the-structure` | evaluation | Mutation cases for the whole check. | structure-check |
| File Ownership Cases | `eval-own-every-file` | evaluation | Mutation cases for placement and layering. | ownership-map |
| Intent Record Cases | `eval-record-intent` | evaluation | Mutation cases for the intent specs. | intent-registry |
| Template Sync Cases | `eval-sync-the-template` | evaluation | Cases for reading the template. | template-sync |
| Harness Cases | `eval-measure-implementations` | evaluation | Cases for the harness. | measurement-harness |
| Leaderboard Cases | `eval-rank-implementations` | evaluation | Cases for the leaderboard. | leaderboard |
| Weighing Cases | `eval-weigh-metric-parts` | evaluation | Cases for Weighing: an owner's stated order of parts with the evidence it leaves, and evidence that decides nothing. | weighing-metric-parts |
| Review Tracker Cases | `eval-review-tracker` | evaluation | Cases for the tracker. | review-tracker |
| Consumer Check Cases | `eval-check-a-consumer` | evaluation | Mutation cases for the consumer check. | consumer-check |
| Stale Result Cases | `eval-know-stale-results` | evaluation | Cases for telling a stale result from a current one. | when-metrics-are-run |
| Shared Evaluation Fixtures | `eval-shared` | evaluation | Fixtures shared by the evaluations, the results log and the per-case log. | structure-check, measurement-harness, consumer-check, when-metrics-are-run, esoi-for-ai, esoi-behaviour-judge, specify-from-code, readable-specs, promote-the-winner |
| Python Packaging | `python-project` | project | Packaging, the implementation's readme and its reference documents. | structure-check |
| Skill Distribution | `skill-distribution` | tools | Generating, checking and installing the public copy of the author's skill. | skill-distribution |
| Skill Sync Cases | `eval-sync-the-skill` | evaluation | Cases for the sync, the drift check, leak detection and install. | skill-distribution |
| Intent Tree | `intent-tree` | core | Finding the intent folders of a repository and reading their specs as one tree. | intent-registry |
| Parsed Source | `parsed-source` | core | Parsing each Python file once and walking each tree once per run for every reader of source, and keeping what was worked out from a file's content between runs. | intent-registry |
| Intent Migration | `intent-migration` | tools | Adding and placing intents and changing what is specified without inventing a sub-intent. | intent-registry |
| Intent Rules | `rules-intents` | tools | The rules about intents as containers: the sub-intent link, the opportunity and ids across the tree. | structure-check |
| Local Index | `local-index` | tools | The local ESOI index: projects, their relations and where to look. | local-application-index |
| Local Index Cases | `eval-index-projects` | evaluation | Lookup cases over a small world of projects, the live index and the arms it is compared with. | local-application-index |
| Reply Grader | `behaviour` | tools | Grading an AI agent's reply against a behaviour case: the pattern check, the judge prompt and verdict, and a command provider. | esoi-for-ai, esoi-behaviour-judge |
| Behaviour Cases | `eval-behave-by-esoi` | evaluation | Cases, recorded replies and the arms for whether an agent acts by the principles. | esoi-for-ai |
| Judge Agreement Cases | `eval-judge-esoi-behaviour` | evaluation | Labelled replies and the arms for how far a judge agrees with them. | esoi-behaviour-judge |
| Code Declaration Reader | `declarations` | tools | Reading the declarations in the code, the drift rule S30 and the sync of the specs. | specify-from-code |
| Technology Admission | `admit` | tools | Taking a newly found technology into the structure as an implementation with no arm yet, and recording a justified change to the specification. | specify-from-code, leaderboard |
| New Solution Command | `new-solution` | tools | Creating a whole solution with one command. | specify-from-code |
| README Renderer | `readme-renderer` | tools | The README of each intent folder, generated from its specs. | readable-specs |
| Winner Promotion | `promotion` | tools | Switching the selected implementation to the winner of the solution's own metric, or proposing it. | promote-the-winner |
| Specify from the Code Cases | `eval-specify-from-code` | evaluation | Cases for reading declarations, syncing the specs and creating a solution. | specify-from-code |
| Readable Specs Cases | `eval-readable-specs` | evaluation | Cases for the generated README of an intent folder. | readable-specs |
| Glanceable README Cases | `eval-readme-at-a-glance` | evaluation | Cases for the layouts of the README of an intent folder: one case per intent folder, scored by model-free glance checks. | readable-specs |
| Navigable Specs Cases | `eval-navigable-specs` | evaluation | Cases for the layouts of a repository's specs: one case per solution, scored by model-free navigation checks. | intent-registry |
| Promotion Cases | `eval-promote-the-winner` | evaluation | Cases for promoting the winner of a solution's metric. | promote-the-winner |
| Specification Index | `spec_index` | core | The specification index, and the hook of Find an applicable solution through which the repository's adopted finder finds specifications. | spec-search |
| Cascade Rules | `rules-cascade` | tools | The rules about cascading conditionals: the list can be read (S32) and the selection follows the cascade (S33). | structure-check, leaderboard |
| Hierarchy Rule | `rules-hierarchy` | tools | Rule S35: a child that overrides its parent's default cites a spec of its own as the reason. | structure-check, assemble-by-name |
| Version Stamp | `versioning` | tools | The stamp of the skill and template the library follows, the template version, and recording it in a repository. | template-sync |
| Version Rule | `rules-versioning` | tools | The rule S34: the template version a repository records is the one the library carries. | template-sync, structure-check |
| Metric Record Keeper | `metric-record` | tools | Finding the slice of the specification a piece of work serves, reading its metric before and after with bounded meters, and keeping the rows in a ledger. | keep-metric-record |
| Metric Record Cases | `eval-keep-metric-record` | evaluation | Cases for the slice, milestone, meter reading, result, reconcile and iteration of a piece of work's metric record. | keep-metric-record |
| Circumstance Slicing | `circumstances` | core | Reading the circumstances that slice a run's results by a condition on cases or runs, and the variant names (base@key=value) that arms carry. | leaderboard, implementation-selection |
| Specification Search | `spec_search` | core | The Specification search solution's interface and implementations. | spec-search |
| Specification Search Cases | `eval-spec_search` | evaluation | Cases and scorer for Specification search. | spec-search |
| Public Evidence Cases | `eval-public_evidence` | evaluation | Cases for grading evidence and for ranking candidates on one shared basis. | public-evidence |
| Choice Statistics | `stats` | core | Wilson interval, exact paired McNemar test and Holm correction for choosing by metric. | leaderboard |
| Evidence Table | `evidence-table` | tools | A recorded result as the cells of a table: pass rate with its interval, cost, seconds and public evidence. | leaderboard |
| One-Line Entry | `one-line-entry` | tools | One line for any solution or intent: run(id, input) through the declared interface, and its offline check. | implementation-selection, structure-check, apply-framework |
| Standards Navigation | `standards-navigation` | tools | Showing an author only the standards whose risk tags and paths match the file in hand, checking a commit against them on the lines it adds, and measuring on past commits whether the standards shown for a task were the ones its work needed. | esoi-for-ai |
| Specs Beside the Code | `beside-code-specs` | tools | Specs kept beside the code: where each spec belongs, the moves that put it there or back, and the advisory rule S40. | intent-registry |
| Stale Result Rules | `staleness` | tools | Which changed files make a recorded result stale: the whole repository, the files the arm's component owns, or the files its module imports,  and the attestations that a change to the arm did not move what its result measures. | know-what-a-result-measures |
| Staleness Precision Cases | `eval-staleness-precision` | evaluation | A fixture of commits to a small repository, the hand-written verdict per component and the three rules. | know-what-a-result-measures |
| One-Criterion Rules | `rules-one-criterion` | tools | The advisory rules about a cascade running one criterion: stages that score several components (S41), separate leaderboards for one solution (S42), a selected baseline (S43) and balance weights changed after scoring (S44). | structure-check, leaderboard |
| Metric Foundation | `metric-foundation` | tools | A consumer's metric building on the metric of the library it depends on: reusing the foundation's recorded per-case results when the digests match, running the foundation's own scorer when they do not, composing one number at stated shares, and inheriting its cascade gates. | measurement-harness, leaderboard |
| Source Access | `source-access` | core | Metering, pricing and bounding what a request reads from source systems (records, bytes, calls, scopes, full scans) as cost and as gates a consumer may only tighten. | measurement-harness, leaderboard |
| Foundation Rule | `rules-foundation` | tools | The rule about a metric building on a foundation: a readable declaration, inherited stages that exist, and gates no looser than the foundation's (S47). | structure-check, measurement-harness |
| Wording Rules | `rules-wording` | tools | The advisory rules S51 and S52: a problem says what is true, and an ideal says the state that is wanted, not a solution. | structure-check |
| Selection Table Resolver | `selection` | core | Resolving an implementation of a solution from a selection table. | implementation-selection |
| Selection Cases | `eval-select-an-implementation` | evaluation | Cases for resolving a selection. | implementation-selection |
| Declarations and Cascade | `runtime` | core | Declarations in code and the cascade that picks the implementation a call runs. | implementation-selection |
| Dependency-Ordered Assembler | `assemble` | core | Building the parts of a program by validated name in dependency order, with the cascade that picks each implementation and a frozen result. | assemble-by-name |
| Hierarchical Defaults | `hierarchy` | core | Hierarchical defaults as plain data: the layers of one solution's cascade, conditional entries and the recorded reasons a child differs from its parent. | assemble-by-name |
| Assembly Cases | `eval-assemble-by-name` | evaluation | Cases for assembling by name: hostile names and snapshots, shadowing, cycles, unmet needs, concurrent assembles and the examples in the docs. | assemble-by-name |
| Selection Lock | `lock` | core | Pinning the selected implementations in a lock file, showing what a newer release would change and moving the lock on the consumer's schedule. | assemble-by-name |
| Interface of Framework guidance | `interface-the-standard` | tools | The Protocol declared with @solution for Framework guidance and its selected arm. | the-standard |
| Interface of Application steps | `interface-the-steps` | tools | The Protocol declared with @solution for Application steps and its selected arm. | the-steps |
| Interface of Guidance distribution | `interface-skill-distribution` | tools | The Protocol declared with @solution for Guidance distribution and its selected arm. | skill-distribution |
| Interface of Readable specifications | `interface-readable-specs` | tools | The Protocol declared with @solution for Readable specifications and its selected arm. | readable-specs |
| Interface of Review tracker | `interface-review-tracker` | tools | The Protocol declared with @solution for Review tracker and its selected arm. | review-tracker |
| Interface of Intent orientation | `interface-local-application-index` | tools | The Protocol declared with @solution for Intent orientation and its selected arm. | local-application-index |
| Interface of Intent registry | `interface-intent-registry` | tools | The Protocol declared with @solution for Intent registry and its selected arm. | intent-registry |
| Interface of Template following | `interface-template-sync` | tools | The Protocol declared with @solution for Template following and its selected arm. | template-sync |
| Interface of Fact derivation | `interface-specify-from-code` | tools | The Protocol declared with @solution for Fact derivation and its selected arm. | specify-from-code |
| Interface of Purpose map | `interface-ownership-map` | tools | The Protocol declared with @solution for Purpose map and its selected arm. | ownership-map |
| Interface of Structure check | `interface-structure-check` | tools | The Protocol declared with @solution for Structure check and its selected arm. | structure-check |
| Interface of Structure weighing | `interface-structure-budget` | tools | The Protocol declared with @solution for Structure weighing and its selected arm. | structure-budget |
| Interface of Real measurement | `interface-measurement-harness` | tools | The Protocol declared with @solution for Real measurement and its selected arm. | measurement-harness |
| Interface of Discriminating cases | `interface-discriminating-cases` | tools | The Protocol declared with @solution for Discriminating cases and its selected arm. | discriminating-cases |
| Interface of Measurement policy | `interface-when-metrics-are-run` | tools | The Protocol declared with @solution for Measurement policy and its selected arm. | when-metrics-are-run |
| Interface of Cascading comparison | `interface-leaderboard` | tools | The Protocol declared with @solution for Cascading comparison and its selected arm. | leaderboard |
| Interface of Automatic promotion | `interface-promote-the-winner` | tools | The Protocol declared with @solution for Automatic promotion and its selected arm. | promote-the-winner |
| Interface of Measured improvement | `interface-keep-metric-record` | tools | The Protocol declared with @solution for Measured improvement and its selected arm. | keep-metric-record, understand-next-focus |
| Interface of Contextual selection | `interface-implementation-selection` | tools | The Protocol declared with @solution for Contextual selection and its selected arm. | implementation-selection |
| Interface of Assembly by interface | `interface-assemble-by-name` | tools | The Protocol declared with @solution for Assembly by interface and its selected arm. | assemble-by-name |
| Interface of Dependent verification | `interface-consumer-check` | tools | The Protocol declared with @solution for Dependent verification and its selected arm. | consumer-check |
| Flow of ESOI Standards | `flow-standards` | tools | The interface of Design the framework and its composition arm: the order in which it calls its parts. | design-framework |
| Flow of Pragmatic Understanding | `flow-understanding` | tools | The interface of Pragmatic understanding and its composition arm: the order in which it calls its parts. | communicate-intent |
| Flow of Structure Tools | `flow-structure` | tools | The interface of Evolvable structure and its composition arm: the order in which it calls its parts. | ensure-structure |
| Flow of Pragmatic Optimization | `flow-optimization` | tools | The interface of Pragmatic optimization and its composition arm: the order in which it calls its parts. | optimize-intent |
| Flow of ESOI Runtime | `flow-runtime` | tools | The interface of Adaptable operation and its composition arm: the order in which it calls its parts. | operate-esoi |
| Entry of ESOI User Interface | `flow-root` | tools | The interface of Apply the framework and its two arms: through the other five sub-intents (the ESOI User Interface), or documents only. | apply-framework |
| Package Folders | `package-folders` | core | The empty __init__.py that makes each folder of the four containers a package. | apply-framework |
| Library Adoption Reader | `library-adoption` | tools | Reading the adopts and specializes references of a repository and the library specs they point at, and completing each solution with what it inherits from the one it specializes. | library-adoption |
| Interface of Solution adoption | `interface-library-adoption` | tools | The Protocol declared with @solution for Solution adoption and its selected arm. | library-adoption |
| Adoption Rule | `rules-adoption` | tools | The advisory rule S53: references resolve, an adopted row restates nothing, an own solution does not repeat a library solution, an arm declares the library solution id. | structure-check, library-adoption |
| Adopted Solutions Section | `readme-adopted` | tools | The part of an intent's README about the solutions it applies and that links adopted solutions to the library's page. | readable-specs, library-adoption |
| Already Decided | `already-decided` | tools | What is decided already, why, and what was ruled out, as `esoi find` and every generated page say it. | readable-specs, find-applicable-solution |
| Look Again | `look-again` | tools | The days somebody set to look at something again, once they have come, whichever way they were entered,  `esoi next` and `esoi check` say them first, with the command that answers | solution-consideration, keep-metric-record |
| Definitions Section | `readme-definitions` | tools | The part of an intent's or solution folder's README that lists the terms its specifications use with the intent that defines each. | readable-specs |
| Intent Fields Section | `readme-intent-fields` | tools | The fields of an intent a README shows at its top as bold labelled lines in the template's order. | readable-specs |
| Structure Quality Scorer | `structure-quality` | tools | Reading a project's code and specs, scoring seven dimensions of how well it divides the work, mining co-change from git history, and folding them into one balanced number with the worst offenders named. | structure-quality |
| Interface of Division quality | `interface-structure-quality` | tools | The Protocol declared with @solution for Division quality and its three arms. | structure-quality |
| Structure Quality Rules | `rules-structure-quality` | tools | The advisory rules S54 to S59, one per dimension of Structure Quality: scope, size, coupling, reuse, public surface and behavior preserved. | structure-check, structure-quality |
| Tag Rule | `rules-tags` | tools | The rule S76: what a row of the tag table calls for exists, so a misspelled setting is reported instead of doing nothing. | structure-check, apply-risk-tags |
| Structure Quality Cases | `eval-score-structure-quality` | evaluation | Cases for the structure-quality scorer: small projects of generic incident shapes and clean exemplars, scored by what each arm flags and by comparison with the project cut into tiny files. | structure-quality |
| Solution Consideration | `solution-consideration` | core | The prompt for one solution's own consideration, formed from its network of specs by tier within a budget, the fan-out of one prompt per relevant solution and parent, and the finding files a repository declares. | solution-consideration |
| Solution Relevance | `solution-relevance` | core | Which solutions a change, a candidate or a request concerns, its arms, and the cases and scorer every repository's relevance metric shares. | solution-relevance |
| Consideration Rule | `rules-consideration` | tools | Rule S60: a finding or candidate rated against a solution with recorded results cites them, and is about one solution. Rule S61: a knowledge item is sourced and current. | structure-check, solution-consideration |
| Solution Consideration Cases | `eval-solution-consideration` | evaluation | Cases for the prompt of one solution over a synthetic repository shaped like the motivating incident and this repository's own specs, the network arm and the definition-only baseline. | solution-consideration |
| Solution Relevance Cases | `eval-solution-relevance` | evaluation | Cases mined from this repository's history and written by hand for requests, candidates and bug reports, and the two free arms. | solution-relevance |
| Consideration Verdict Cases | `eval-consideration-verdicts` | evaluation | The paid stage of Solution Consideration: a cheap model judges a matter given the network prompt or the solution's spec alone, on cases whose deciding spec is held only in the network. | solution-consideration |
| Lead Requirement | `lead-requirement` | core | What lead a challenger needs to replace the selected arm, declared by a cascade stage (margin or a Fisher test on pooled counts, for the whole metric or a part, with a tie-break), and the one decision every check and report reads, with what somebody answered to it. | leaderboard |
| Lead Requirements | `peer-floor-code` | core | The lead a challenger needs over the selected arm, and the floor that holds an arm to the best arm of another component. | parent-confirmation |
| Standard Tiers | `standard-tiers` | core | The skill's standard tiers of cascading conditionals (each stage's tier, the quality-gate pass rule, stop-on-failure defaults), tier 1 ratings with the owner's brief and corrections, where metric recursion stops, the archived implementations every reader leaves out, and the read API another program gates work on (passed_tier, tier_allowed, tier_status), and the one standard record of whose judgement it is (AI or human, owner or rater), and rating scales whose construct, object, domain and every level are defined, so no judgement is a bare number. | leaderboard |
| Interface of Specification writing | `interface-specification-writing` | tools | The Protocol declared with @solution for Specification writing and its selected arm. | specification-writing |
| Spec Editing | `spec-editing` | core | Finding one spec by id across the intent tree and writing one row: the one row writer promote and admit share,  it also keeps a person's before and after pair when a person changes AI text, and keeps each row's human_written_fields true (a person's fields listed, an AI write to one refused). | intent-registry |
| Specification Pages | `specs-pages` | tools | Each folder's SPECS.md: every specification as a document with links, edited by a person and written back to the CSV files. | specification-correction |
| Specification Fields as Text | `specification-fields` | tools | How each field of a specification is written as text on a page (lists, links, knowledge items), and the page of worked field examples. | readable-specs |
| Roots Page | `roots-page` | tools | Writing ROOTS.md: what a root is, how it is determined, and each type's creating and applying root with its purpose and a link, from roots.csv and the specifications. | readable-specs |
| Interface of Specification correction | `interface-specification-correction` | tools | The Protocol declared with @solution for Specification correction and its selected arm. | specification-correction |
| Field Merge | `field-merge` | tools | The per-value and per-field three-way merge that the sheet sync, the specification pages and the remote sync share. | review-tracker, remote-copy-sync, specification-correction |
| Remote Sync | `remote-sync` | tools | Keeping one intent's specs in step, both ways, with a remote copy people edit elsewhere through an adapter. | remote-copy-sync |
| Interface of Remote copy sync | `interface-remote-copy-sync` | tools | The Protocol declared with @solution for Remote copy sync and its selected arm. | remote-copy-sync |
| Artifact Rules | `rules-artifacts` | tools | The advisory rule S64: a selected implementation lists its artifacts. | structure-check |
| Structured Milestones | `milestones` | core | A solution's milestones as keyed priorities with the owner's words, metric and tier, met date, end condition and target completion time,  the conversion of prose cells without changing a word,  the milestone id a task in another system carries,  the latest work and artifacts logged toward a milestone, kept beside the specification, not in it. | intent-registry, specification-correction |
| Next Milestone | `next-milestone` | core | The derived view of the next milestone and the next act toward it for a solution, an intent or a milestone id, and the target completion time and met date written from the command line, and the candidates of what is next with their order. | keep-metric-record, understand-next-focus |
| In Danger | `in-danger` | core | What somebody reads first when their words tell of danger to a life, in place of the next question: the words, the signs, the country this computer is in and its checked numbers. | keep-metric-record, understand-next-focus |
| Milestone Rules | `rules-milestones` | tools | The rules about structured milestones: they can be read and name real metrics and tiers (S66),  a logged milestone_work.csv row still names a real, open milestone, and its latest_artifacts resolves (S67). | structure-check |
| Measuring Solutions | `measuring-solutions` | tools | A metric is tied to its solutions: the solution that carries it out holds its name, purpose and limitations (read with a fallback to the metric row,  advisory S68) and `esoi migrate metrics` moves the old columns. | intent-registry |
| Knowledge Template | `knowledge-template` | core | The library-defined prompts of a knowledge item (claim, kind, source, perspective, context, status, expiration), generated into docs/reference/templates/knowledge.md and given to a solution's brief. | solution-consideration |
| Interface of Labelled answer check | `interface-labelled-answer-check` | tools | The Protocol declared with @solution for Check answers against labels and its selected arm. | labelled-answer-check |
| Interface of Scripted check | `interface-scripted-check` | tools | The Protocol declared with @solution for Scripted check and its selected arm. | scripted-check |
| Interface of Resource metering | `interface-resource-metering` | tools | The Protocol declared with @solution for Resource metering and its selected arm. | resource-metering |
| Weighing Methods | `weighing-code` | core | Deciding the weights of a metric's parts from the owner's stated priorities, the ideals each part serves, or recorded results against an outcome, with the source that says how. | weighing-metric-parts |
| Interface of Weighing | `interface-weighing-metric-parts` | tools | The Protocol declared with @solution for Weighing and its three arms. | weighing-metric-parts |
| Interface of Parent confirmation | `interface-parent-confirmation` | tools | The Protocol declared with @solution for Parent confirmation and its selected arm. | parent-confirmation |
| Interface of Second reading | `interface-second-reading` | tools | The Protocol declared with @solution for Second reading and its selected arm. | second-reading |
| Interpretive Framework Data | `interpretive-framework` | core | The author's philosophy and assumptions as data, a person's layer in the same shape, and the merge that keeps the author's wherever the layer is silent. | interpret-philosophy |
| Framework Model Call | `framework-model-call` | tools | The one place the framework's judges call a cheap pinned model, through the library's command provider. | interpret-philosophy, apply-philosophy |
| Interface of Interpret philosophy | `interface-interpret-philosophy` | tools | The Protocol declared with @solution for Interpret philosophy and its two arms. | interpret-philosophy |
| Interface of Apply philosophy | `interface-apply-philosophy` | tools | The Protocol declared with @solution for Apply philosophy, its model judge, and the review upstream of a recorded judgement. | apply-philosophy |
| Kept Outputs | `kept-outputs` | core | Keeping each output under the implementation version, inputs and parameters that produced it, and returning it only while all three are unchanged. | reuse-outputs |
| Interface of Reuse unchanged outputs | `interface-reuse-outputs` | tools | The Protocol declared with @solution for Reuse unchanged outputs and its file store. | reuse-outputs |
| Framework in the Call Context | `framework-context` | tools | The interpretive framework a served call carries: the caller's layer, else the project's, else the author's, resolved once per call. | implementation-selection, interpret-philosophy |
| Applied Solution Record | `applied-solutions` | tools | Apply a solution to an intent: the applied-solution record (origin, version policy, bindings, answer), its origin read through a lookup, the bindings checked, and the code view lines,  a repository's lookup and scopes,  and applying one solution or a whole drafted set, from the application question to the row that is kept (`esoi apply`),  many answers taken at once from what somebody said (`esoi answer`),  and what is handed to whom, when (`esoi next`). | library-adoption, apply-solution |
| Applied Solution Rule | `rules-applied` | tools | Rule S70: an applied solution's origin resolves, its bindings and serves ids are valid, it copies nothing the origin says. | structure-check, library-adoption, apply-solution |
| Interface of Apply a solution to an intent | `interface-apply-solution` | tools | The Protocol declared with @solution for Apply a solution to an intent and its selected arm, which reads each applied row through to its origin with the applied-solution code. | apply-solution |
| Interface of Brainstorm specifications | `interface-brainstorm-specifications` | tools | The Protocol declared with @solution for Brainstorm specifications and its selected arm, which reads the question of a specification type from the template data. | brainstorm-specifications |
| Structure Completeness Walks | `eval-structure-completeness` | evaluation | The scenarios, the brief and submission of a blind agent walk, and its stored trial results. | ensure-structure |
| Flow Runner | `run-a-solution-flow` | core | Runs an intent's flow from data, with a budget and recorded outcomes. | run-a-solution-flow |
| Top List Rules | `rules-top-list` | tools | The advisory rule S73: a solution in an intent's top list is used by an implementation, uses a solution, is implemented by an intent or marked by a person, else it is informed (problem: prob-spec-far-from-code, ideal: ideal-navigable-specs, risk: an unconnected specification is invisible in the diagram and README, so it is built and measured without anyone seeing where it fits). | structure-check |
| Problem Context Reader | `problem-context` | tools | Reads the real signals recorded in a problem's context, orders the problems by separate occasions and shows the gathered signals no problem explains. | ground-problems-in-context |
| Problem Context Rule | `rules-problem-context` | tools | The advisory rule S74: a problem's context holds real signals a reader can trace,  an empty context is never asked about problem by problem. | structure-check, ground-problems-in-context |
| Problem Context Cases | `eval-ground-problems` | evaluation | Cases for reading a set of problems against its signals. | ground-problems-in-context |
| Next Focus Cases | `eval-next-focus` | evaluation | Written situations with the order and the interruptions they should give. | understand-next-focus |
| Attention Perspectives | `eval-attention-where-it-matters` | evaluation | A hundred perspectives, what their judges said of the help, and how both are made again. | understand-next-focus |
| Structure Fit | `structure-fit` | tools | How each principle is applied by a metric, the two questions of the structure-fit scale asked in one call of the caller's model, and the settling of a near tie. | measure-structure-fit |
| Structure Fit Scale | `structure-fit-scale` | core | The wording of the structure-fit scale, kept in one place. | measure-structure-fit, rating-scales |
| Structure Fit Cases | `eval-measure-structure-fit` | evaluation | Mistakes of structure, the changes that mended them and sound changes, each as a brief. | measure-structure-fit |
| Screen Quality | `screen-quality` | tools | The three questions asked of a screen's pictures, and the record that says whether a changed screen has a current passing rating. | measure-screen-quality |
| Screen Quality Scale | `screen-quality-scale` | core | The wording of the screen-quality scale, kept in one place. | measure-screen-quality, rating-scales |
| Change Quality | `change-quality` | tools | Whether a change holds the rules that apply to it, with the measures its tags call for. | measure-change-quality |
| Evolvability | `evolvability` | tools | Which solutions name the approach that keeps them changeable: the approach the implementation of each applies, followed to the root approach, listed by `esoi evolvability` and counted by the check in one information line,  and the approaches that are functions. | provide-evolvable-approaches, library-adoption, evolve-data-model, evolve-python-code |
| Flow Cases | `eval-run-a-solution-flow` | evaluation | Cases for running a flow: done, waiting for a person, a limit, a budget, a failure and changes under way, for flows written as data and as functions. | run-a-solution-flow |
| Cost of Running Cases | `eval-run-with-and-without-esoi` | evaluation | The same program timed as plain functions and as solutions. | implementation-selection |
| Risk Tags | `risk-tags` | tools | Finding which tagged risks a solution or change is exposed to and bringing the rules and settings and measures they call for. | find-risk-tags, apply-risk-tags |
| Finding Tags Cases | `eval-find-risk-tags` | evaluation | Solutions and files with the tags each is exposed to. | find-risk-tags |
| Applying Tags Cases | `eval-apply-risk-tags` | evaluation | Found tags with what has to follow from them. | apply-risk-tags |
| Planning in Periods Cases | `eval-plan-in-periods` | evaluation | Where milestones with the goals planned toward them are collected as cases. | plan-toward-a-milestone-in-periods |
| Reviews by a Hundred Skeptics | `eval-would-they-use-it` | evaluation | The overall metric: with how many people who try ESOI for a task of their own it doesn't fail, with the rule, the rounds so far and how to run the next one. Beside it stands the second number: whether a hundred skeptics would use it. | understand-next-focus |
| Studies of ESOI | `research` | evaluation | Studies that set ESOI beside its alternatives: the protocol written first, what runs it, the reviews and the report. | evolve-without-breaking-dependents |
| Share a Session | `share-a-session` | tools | The two pages of a session with an AI: where the work stands, renewed from the specifications, and the owner's prompt with what they were asked and answered, and which of it needs them now. | share-a-session |
| Pages of a Session | `eval-share-a-session` | evaluation | Whether the pages of a session show what the specifications hold and keep every word a side wrote. | share-a-session |
| Names of the Settings | `setting-names` | core | The names of the settings in esoi.toml, so that a mistyped one is an error, and which tables change nothing because what they name isn't there or wasn't used. | intent-registry |
| Days in the Calendar | `days` | core | Whether a written day exists, asked before any row is saved, so that no command keeps the thirteenth month or 30 February. | intent-registry |
| Tried in Order | `tried-in-order` | core | Says when every try of one way came before every try of another, so that the time or the order may explain the gap. | leaderboard, implementation-selection |
| Way in Use | `way-in-use` | core | The one answer to which way a solution is done now, and whether a person still has to decide between it and the one the results propose. | leaderboard, implementation-selection |
| Leverage | `leverage` | tools | Rates every candidate step of a scope on how much it would change in the long run, and computes the order. | measure-leverage |
| Leverage Scale | `leverage-scale` | core | The wording of the leverage scale, kept in one place. | measure-leverage, rating-scales |
| Highest Leverage Choice | `highest-leverage` | tools | Names the one thing with the most leverage in a period and dates its next small step, for the person to confirm. | choose-highest-leverage |
| Keep Next Dates True | `keep-next-dates` | tools | Chooses which next dates to move and why, holding a person's date unless it passed or puts the wrong thing first. | keep-next-dates-true |
| Scope For Now | `scope-for-now` | core | Says which scope of an actor's intents the present moment belongs to, from their schedule. | know-scope-for-now |
| Theory and Strategy Cases | `theory-and-strategy-cases` | docs | 130 cases, with the answers expected, for the kinds of explanation, the two measures of a theory and a strategy, and the step from one level of a strategy to the next. | explain-a-phenomenon, measure-scientific-utility, measure-fit-with-theory, reach-an-intended-state |
| Perspective Coverage | `perspective-coverage` | tools | Says which kinds of use and of perspective were not heard, which arguments for a better option stand, and whom to hear next. | measure-perspective-coverage |
| Settle A Period | `settle-period` | tools | Settles the focus, the branches and the parts of any period from what is known, and says what is next at every level. | settle-what-is-next-in-a-period |
