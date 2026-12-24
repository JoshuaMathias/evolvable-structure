# Specifications of readable_specs

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-specs-unreadable-at-a-glance

<!-- esoi-base: name=e8052eb8 description=887819f8 who_has_it=45253abb significance=3e431e10 impediment=7b33d415 constraints=6c183a11 workarounds=95796be1 solution_ids=67269c86 ideal_ids=a138da57 parent_problem_ids=4013cee1 -->

**Name:** Specifications unreadable at a glance

**Description:** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.

**Who has it:** Intent owners, and those who come to an intent for the first time or review it.

**Significance:** On one extreme, the specification goes unread, so its faults last and work proceeds without it; on the other extreme, a summary written beside it reads easily and drifts from what is specified, and its readers are confidently misled.

**Impediment:** The form that keeps a specification exact, complete and connected differs from the order in which a reader comes to understand, and any second account kept for readers must change whenever the specification does.

**Constraints:** Say only what the specifications say, at all times. Give first what a reader needs first, and keep the whole available to one who reads on. Leave untouched whatever a person has written about the intent beside its specifications. Stay current without a person's effort.

**Workarounds:** Summaries written by hand, diagrams drawn apart from the specification, walkthroughs by those who know the intent, and reading everything.

**Solution ids:**
- [readable-specs](#readable-specs) (Display specifications readably)

**Ideal ids:**
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-glanceable-intent

<!-- esoi-base: name=64a929d7 principle=46cd7811 state_description=638402d8 hints_of_measurement=cd7abba5 problem_ids=cf013b23 solution_ids=67269c86 parent_ideal_ids=ade3d4a6 -->

**Name:** Glanceable intent

**Principle:** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.

**State description:** I step into the entrance hall of a large building I've never visited. On the wall facing the door is a single plan: the name of the place, one line saying what it is for, and a drawing of its wings with the passages between them. Within a breath I know where I am and which wing I want. Each wing on the plan is a door I can walk through, and inside I find the same kind of plan for that wing. Once, doubting the plan, I walk a corridor to check it, and the room is where the plan said. Returning, I notice the plan was never painted on the wall. It is a window, and I have been looking at the building itself.

**Hints of measurement:** The share of first-time readers who can say what an intent is, how its solutions fit together and where to go next after a glance approaches one, while differences between what is displayed and what is specified stay at none.

**Problem ids:**
- [prob-specs-unreadable-at-a-glance](#prob-specs-unreadable-at-a-glance) (Specifications unreadable at a glance)

**Solution ids:**
- [readable-specs](#readable-specs) (Display specifications readably)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### readable-specs

<!-- esoi-base: name=7f9386af approach=988d0dcd purpose=9c54bf6b description=7f090174 out_of_scope=7655b95d measures_of_success=8019a33d milestones=36ce09ed knowledge=3801c693 parameters=903ea500 inputs=41c40b0d outputs=2a7d337a effects=311cff84 usage_notes=ed760ffd application_question=8530b0dc problem_ids=cf013b23 ideal_ids=a138da57 metric_ids=4b757344 interface_name=47582fe0 implementations=035ba075 selected=d4c78d5b authoritative_metric_id=b174f121 milestones_sentence=24a8342d -->

> Chosen now: [At a Glance, Full Specification below](#readable-specsat_a_glance) (it is the one selected and the metric determines it best, 2 of 4 cases).

**Name:** Display specifications readably

**Approach:** Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications.

**Purpose:** Display an intent specification for people to understand at a glance.

**Description:** A specification serves understanding only when people read it. Every intent is displayed as pages generated from its specifications, so a page can't say anything the specifications don't. A reader sees first what an intent is, how its solutions fit together and where to go next, and each connection between specifications is a link, so understanding proceeds from a glance to whatever depth the task needs. A page that no longer matches its specifications is reported.

**Out of scope:** Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not where a specification is corrected, nor a person's own account of the intent, which is kept apart from the generated pages and left as written.

**Measures of success:** The rate at which first-time readers understand an intent from its page at a glance, with every page saying only what is specified.

**Milestones:**
- case-page-fidelity [met=2026-10-26]
  - **Sentence:** Every case of Page fidelity passes: each generated page says what its specifications say, and a page made to differ is reported.
- offline-tier-understanding [metric=metric-readme-glanceability@tier-2]
  - **Sentence:** The offline tier of Understanding at a glance passes: the selected page shows what a reader needs at first sight for every intent measured, and no other layout does so for more.
- tier-passes-simulated [metric=metric-readme-glanceability@tier-4]
  - **Sentence:** Tier 4 passes: for all of 5 simulated first-time readers, each shown a different intent, what the intent is, how its solutions fit together and where to go next are answered correctly more often from the selected page than from the best available baseline.
- final-tier-people [metric=metric-readme-glanceability@tier-final]
  - **Sentence:** The final tier: all of 3 people, each reading three intents that are not their own, indicate the same.

**Knowledge:**
- A view generated from its source can't drift from it, where one kept by hand does, so pages are generated and never written by hand. *(perspective; One authoritative representation of every piece of knowledge: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-readable-specs-1 -->
- Readers scan and decide within the first screen whether to read on, so a page gives first what matters most. *(evidence; Nielsen, How Users Read on the Web, 1997)* <!-- k-readable-specs-2 -->
- An intent's vision statement, solution coherence and solution diagram say what it is and how its solutions fit together, so a page opens with them. *(assumption; Chosen by the author; the Intent template in the skill)* <!-- k-readable-specs-3 -->
- A diagram shows short labels. A long field description, or any text a reader would have to ask which field it came from, does not belong in a diagram. *(lesson; person:the author, 2026-12-16 (said once))* <!-- k-readable-specs-4 -->
- A page heading that stands for a record names it in words a reader recognizes, such as Metric for followed by the solution's name, and never repeats the solution's own heading or shows a raw id. *(lesson; person:the author, 2026-12-16 and 2026-12-18 (said twice))* <!-- k-readable-specs-5 -->

**Parameters:** None.

**Inputs:** specifications (The specifications of one intent)

**Outputs:** intent_page (A page of each intent that opens with what a reader needs first), readable_fields (Every field of a specification as text a person can read, with lists as lists and connections as links)

**Effects:** writes_pages (Writes the pages when they are generated)

**Usage notes:** Generate the pages again after specifications change. A generated page is never edited by hand.

**Application question:** What intent do you want to read as a page?

**Problem ids:**
- [prob-specs-unreadable-at-a-glance](#prob-specs-unreadable-at-a-glance) (Specifications unreadable at a glance)

**Ideal ids:**
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)

**Metric ids:**
- [metric-readme-glanceability](#metric-for-display-specifications-readably-readme-glanceability)
- [metric-readme-fidelity](#metric-for-display-specifications-readably-readme-fidelity)

**Interface name:** ReadableSpecs

**Implementations:**
- [full_page](#readable-specsfull_page) (Whole Specification in Order)
- [at_a_glance](#readable-specsat_a_glance) (At a Glance, Full Specification below)
- [links_page](#readable-specslinks_page) (Compact Page of Links)

**Selected:** [at_a_glance](#readable-specsat_a_glance) (At a Glance, Full Specification below)

**Authoritative metric id:** [metric-readme-glanceability](#metric-for-display-specifications-readably-readme-glanceability)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### readable-specs:full_page

<!-- esoi-base: name=e383ae2e description=dba2413e advantages=2d9d9e9a disadvantages=5c97b3f2 artifacts=ef3b078f solution_id=67269c86 -->

**Name:** Whole Specification in Order

**Description:** A page wherever an intent's specifications are kept states what the intent is and, in one paragraph, how its solutions fit together, and then gives every problem, ideal, solution, implementation and metric in full, one type after another.

**Advantages:** Nothing is left out and nothing is summarized, so the page can't mislead by omission, and it is the simplest to generate.

**Disadvantages:** A reader meets the whole specification before learning how to move within it. There's no diagram, and nothing shows where to go next.

**Artifacts:**
- [implementations/python/esoi/understanding/readable_specs/interface.py::FullPageReadme](interface.py)

**Solution id:** [readable-specs](#readable-specs) (Display specifications readably)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### readable-specs:at_a_glance

<!-- esoi-base: name=f1258ac3 description=7e37e65b advantages=994a68d8 disadvantages=1117a925 artifacts=e6c594fc solution_id=67269c86 uses_solution_ids=06474cab -->

**Name:** At a Glance, Full Specification below

**Description:** The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full.

**Advantages:** A reader learns what the intent is, how it fits together and where to go next at first sight, and loses nothing by reading on. Because the summary is generated with the rest, it stays current without anyone's effort.

**Disadvantages:** The page is longer, since its summary repeats what is below it, and a long paragraph of solution coherence pushes the diagram out of first sight.

**Artifacts:**
- [implementations/python/esoi/understanding/readable_specs/interface.py::AtAGlanceReadme](interface.py)

**Solution id:** [readable-specs](#readable-specs) (Display specifications readably)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### readable-specs:links_page

<!-- esoi-base: name=8c83bf97 description=b1ff293b advantages=a32e9723 disadvantages=da2ad99e artifacts=26c01643 solution_id=67269c86 -->

**Name:** Compact Page of Links

**Description:** The page holds the intent's name, its vision statement and links: to each sub-intent, the parent intent, the top of the repository and each file of specifications with its count.

**Advantages:** It's short to read and to review, and little in it can go out of date.

**Disadvantages:** A reader must open other files to learn how the solutions fit together or which to use.

**Artifacts:**
- [implementations/python/esoi/understanding/readable_specs/interface.py::LinksPageReadme](interface.py)

**Solution id:** [readable-specs](#readable-specs) (Display specifications readably)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Display specifications readably (readme-fidelity)

<!-- esoi-base: purpose=f1684551 cascading_conditionals=44430ddd formula=0099c5fa solution_ids=67269c86 measuring_solution_ids=554efb0d parameters=034c7773 command=608424bf parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_instruction=c0aa9f1c -->

**Metric id:** metric-readme-fidelity · **Measures:** [readable-specs](#readable-specs)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of cases passed: a case passes when a page equals what its specifications generate, or when a page made to differ is reported.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep every page equal to what its specifications generate, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which pages generated from specifications, and pages made to differ from them, are compared with what the specifications generate now.

**Solution ids:**
- [readable-specs](#readable-specs) (Display specifications readably)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: pages generated from specifications, and pages made to differ from what their specifications generate. Pass rule: a case passes when a page equals what its specifications generate, or a page made to differ is reported. Ensures: Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. Limits: It sees that a page matches its specifications, not that either is right or readable.

**Command:** esoi run readable_specs --impl live_readme

**Parent metric ids:**
- [metric-check-dependability](../../structure/structure_check/SPECS.md#metric-for-check-the-structure-rules-check-dependability)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration.

### Metric for Display specifications readably (readme-glanceability)

<!-- esoi-base: purpose=2bfbf87c cascading_conditionals=9b0e1a89 formula=0099c5fa expiration=7c69d389 solution_ids=67269c86 measuring_solution_ids=554efb0d parameters=8cd8c379 command=088e264f parent_metric_ids=14f44a54 run_policy_ids=a8083038 cascading_conditionals_instruction=9ff54e42 cascading_conditionals_rating=4003109a cascading_conditionals_pass=dbccbaa4 cascading_conditionals_when=064524ee -->

**Metric id:** metric-readme-glanceability · **Measures:** [readable-specs](#readable-specs)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The average, over all intents evaluated, of how much of what an intent is, how its solutions fit together and where to go next a first-time reader gains from its page at first sight.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a person who opens an intent understand at a glance what it is, how its solutions fit together and where to go next, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** With no reader, the generated page of each intent is checked: what the intent is, how its solutions fit together and their diagram appear before a reader scrolls; each solution names its selected implementation and how to use it; every link leads where it says, to the sub-intents and the parent among them; and the page equals what its specifications generate now.
  - **Rating:** An intent counts as one when every check passes and as zero otherwise.
  - **Pass:** No other layout has a higher value.
  - **When:** After the idea tier passes, and when a layout changes.
- one-reader [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** One simulated first-time reader is shown, in each layout, what the page of one intent shows at first sight, and is asked what the intent is, how its solutions fit together and where to go next.
  - **Rating:** The intent owner rates each of the three answers as what they would have said (1), partly so (0.5) or not so (0); an intent counts as the average of its three answers.
  - **Pass:** The value is above every other layout's.
  - **When:** After the offline tier passes.
- five-readers [sample=sample:5 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Five simulated first-time readers of differing background do the same, each on a different intent.
  - **Pass:** The value is above every other layout's.
  - **When:** After one reader passes.
- human [sample=sample:9 | real=yes | tier=final | by=human]
  - **Instruction:** Three people each open three intents that are not their own in each layout, side by side, answer the same questions and name the layout they would open first.
  - **When:** After five readers pass.

**Expiration:** Results expire when a page's layout or the specification templates change; a tier's result otherwise stands.

**Solution ids:**
- [readable-specs](#readable-specs) (Display specifications readably)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: intents' pages as a first-time reader meets them at first sight, judged first by the properties of a clear page and then by simulated and real readers. Pass rule: the result is how much of what an intent is, how its solutions fit together and where to go next a reader gains; implementations compete and the best is kept. Ensures: Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next. Limits: Without a reader, it checks properties that a clear page has, which can't say whether a person finds the page clear. A simulated reader reads differently from a person. What a reader sees at first sight depends on where and how they read, which a count of lines only approximates.

**Command:** esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page

**Parent metric ids:**
- [metric-intent-fidelity](../../SPECS.md#metric-for-communicate-intent-intent-fidelity)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
