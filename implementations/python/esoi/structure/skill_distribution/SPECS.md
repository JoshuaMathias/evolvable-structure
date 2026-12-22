# Specifications of skill_distribution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Problems

### prob-skill-cannot-be-reached-safely

<!-- esoi-base: name=bd66f8d6 description=52980a3e who_has_it=e58b58e1 significance=d1bd2433 impediment=cdd8218e constraints=c97158bd workarounds=7a2f9241 solution_ids=d1dcadf0 ideal_ids=1ec47c26 parent_problem_ids=1749fd6d -->

**Name:** Guidance unsafe to share

**Description:** Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.

**Who has it:** Authors of guidance, and the people and AI who would apply it.

**Significance:** On one extreme, guidance stays with its author and is not applied, or an old copy teaches what the author no longer says; on the other extreme, something private is published and can't be taken back, and an AI that receives it acts on it as instruction.

**Impediment:** Guidance is refined most where its author works, and that place holds more than what is meant for others. Each act of sharing is a moment at which a copy can fall behind or carry too much.

**Constraints:** Keep one source, where the author already works. Share all that is meant for others and nothing else. Keep every copy equal to what the source says now, and make any difference evident. Require of those who receive it nothing but the guidance itself.

**Workarounds:** Copying by hand when it is remembered, sharing the place where the author works as it is, maintaining a separate public version, and asking the author for the latest.

**Solution ids:**
- [skill-distribution](#skill-distribution) (Distribute guidance)

**Ideal ids:**
- [ideal-installable-skill](#ideal-installable-skill) (Faithful guidance)

**Parent problem ids:**
- [prob-others-cannot-adopt](../../standards/the_standard/SPECS.md#prob-others-cannot-adopt) (Framework bound to its author)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-installable-skill

<!-- esoi-base: name=d3c9314d principle=265c4a68 state_description=132140c0 hints_of_measurement=3be4586d problem_ids=c6cfb0e8 solution_ids=d1dcadf0 parent_ideal_ids=ade3d4a6 -->

**Name:** Faithful guidance

**Principle:** Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.

**State description:** I keep a lamp in the front window of my house, and behind it, with the door closed, the room where I live. Each evening I trim the wick a little differently, as I learn what burns best. Down the road, every traveler's lantern was lit from this flame, and as I trim, I watch their lights steady in the same instant, as far as the bend and beyond it. A stranger passes whom I have never met, and her lantern burns as mine does tonight, not as it burned last winter. She nods at the window and walks on. She has seen the flame, and nothing of the room behind it.

**Hints of measurement:** The share of copies in use that equal what the source would produce now approaches one, occurrences of private content in any copy stay at none, and the effort to receive the guidance declines toward a single step.

**Problem ids:**
- [prob-skill-cannot-be-reached-safely](#prob-skill-cannot-be-reached-safely) (Guidance unsafe to share)

**Solution ids:**
- [skill-distribution](#skill-distribution) (Distribute guidance)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### skill-distribution

<!-- esoi-base: name=f48e8166 approach=d38f6574 purpose=b3af8ac7 description=d37a0800 out_of_scope=40d99e63 measures_of_success=5aa60cef milestones=3240a5a0 knowledge=29e9f93f parameters=9c1b1ff3 inputs=678a1269 outputs=1ec8fa4f effects=af0cbc50 usage_notes=bec97e74 application_question=d573b082 problem_ids=c6cfb0e8 ideal_ids=1ec47c26 metric_ids=5a3d4d4c interface_name=a7ec5b7c implementations=2143a6e7 selected=e6254072 authoritative_metric_id=5a3d4d4c ideal_ids_limitations=5b01a54b milestones_sentence=089e07d8 -->

> Chosen now: [Generated Public Copy](#skill-distributiongenerated-public-copy) (it is the one selected and the metric determines it best, 26 of 26 cases).

**Name:** Distribute guidance

**Approach:** Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive.

**Purpose:** Deliver an author's current guidance, whole and safe, to all who would apply it.

**Description:** Guidance is worth sharing only when what others receive is complete, current and free of what was private. An author keeps writing in the one place where they already work, among whatever else is there, and each shared copy is derived from that source and never edited itself. Because a copy is derived, any difference from the source is evident, so guidance that fell behind is caught before it teaches. What is private is named once, and its presence in a copy is caught before publication, while it can still be taken back. Those who receive the guidance need nothing else: no access to the author, and no knowledge of how the copy was made.

**Out of scope:** What the guidance says; its author decides that. It's also not where a shared copy is hosted, nor who may receive it.

**Measures of success:** The share of situations in which the verification answers correctly before sharing: a sound copy passes, a copy that is stale, incomplete or carries private content is caught, and what is offered is received in one step.

**Milestones:**
- cases-tier-shared [metric=metric-skill-copy-agreement@tier-4 | met=2026-10-26]
  - **Sentence:** The cases tier of Shared copy fidelity passes: every case of a stale copy, of copies that differ from each other and of planted private content is caught, a sound copy passes, and a fresh installation equals the published copy.
- final-tier-authors [metric=metric-skill-copy-agreement@tier-final]
  - **Sentence:** The final tier: all of 3 authors who maintain guidance among private material publish it this way, and no reader of their shared copies finds stale or private content.

**Knowledge:**
- Every piece of knowledge is best kept in one authoritative place from which all other copies derive, so shared copies of guidance are generated and never edited. *(perspective; Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-skill-distribution-1 -->
- What is published can't reliably be taken back, so private content is caught before publication and not after. *(assumption; Chosen for this solution; it is why verification precedes every publication)* <!-- k-skill-distribution-2 -->
- An AI treats every file of its guidance as instruction, so a private fragment in a shared copy is acted on and not merely seen. *(assumption; Chosen for this solution, from how AI reads the guidance it is given)* <!-- k-skill-distribution-3 -->

**Parameters:** source (The source), shared_files (Which of its files are meant for others), private_content (What in them is private)

**Inputs:** author_guidance (An author's guidance), maintenance_location (Where the author maintains it)

**Outputs:** shared_copies (Shared copies equal to what the source produces), installed_copy (An installed copy for whoever receives one)

**Effects:** writes_shared_copies (Writes the shared copies), fails_check (Fails its check on a copy that is stale, differs from another copy, or holds something private), installation_writes (An installation writes the guidance where the person or project receiving it keeps theirs)

**Usage notes:** Generate the shared copies again whenever the source changes, and verify them before every publication. The full verification runs only where the source and the private terms can be read.

**Application question:** Where do you keep your guidance, what of it is for others, and what must stay private?

**Problem ids:**
- [prob-skill-cannot-be-reached-safely](#prob-skill-cannot-be-reached-safely) (Guidance unsafe to share)

**Ideal ids:**
- [ideal-installable-skill](#ideal-installable-skill) (Faithful guidance)
  - **Limitations:** Copies already in someone's hands are outside the measurement, which verifies a copy at the moment it is shared.

**Metric ids:**
- [metric-skill-copy-agreement](#metric-for-distribute-guidance)

**Interface name:** SkillDistributing

**Implementations:**
- [generated-public-copy](#skill-distributiongenerated-public-copy) (Generated Public Copy)
- [hand-copied-folder](#skill-distributionhand-copied-folder) (Copy Made by Hand)

**Selected:** [generated-public-copy](#skill-distributiongenerated-public-copy) (Generated Public Copy)

**Authoritative metric id:** [metric-skill-copy-agreement](#metric-for-distribute-guidance)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### skill-distribution:generated-public-copy

<!-- esoi-base: name=01155a30 description=5e7ab036 advantages=e838952f disadvantages=7c54c022 artifacts=295f59ea solution_id=d1dcadf0 -->

**Name:** Generated Public Copy

**Description:** The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step.

**Advantages:** Because copies are generated, the author maintains one source, and a copy can't be edited apart from it. Because verification precedes publication, drift and private content are caught by a check and not by memory.

**Disadvantages:** The author has to mark what is private and keep the list of private terms, and the verification sees only what that list anticipates. The list is itself private, so only the author can run the full verification.

**Artifacts:**
- [implementations/python/esoi/structure/skill_distribution/interface.py::GeneratedPublicCopy](interface.py)
- $ esoi skill sync | generates the shared copies from the source
- $ esoi skill check | verifies that each copy is current and holds nothing private
- $ esoi skill install | gives the guidance to a person or a project in one step
- $ esoi run sync_the_skill --impl live_skill | measures this implementation on its solution's metric

**Solution id:** [skill-distribution](#skill-distribution) (Distribute guidance)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### skill-distribution:hand-copied-folder

<!-- esoi-base: name=b100ae2a description=f7ee118e advantages=ebc56efc disadvantages=99eae028 solution_id=d1dcadf0 baseline=d824a183 -->

**Name:** Copy Made by Hand

**Description:** The author copies what is meant for others into a public place, leaves out what is private while copying, so the copy itself is never edited afterwards, and rereads the copy against the source before sharing it, each time the guidance changes.

**Advantages:** Because nothing is prepared in advance, it can begin today, and the author's judgement decides each passage as it is copied.

**Disadvantages:** The copy falls behind at the author's next edit, and whether it is current and free of private content rests on the author's attention each time.

**Solution id:** [skill-distribution](#skill-distribution) (Distribute guidance)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Distribute guidance

<!-- esoi-base: purpose=cefa8f54 cascading_conditionals=ea2a24f4 expiration=b85d8404 solution_ids=d1dcadf0 measuring_solution_ids=554efb0d parameters=368bfa52 command=6e8856f8 parent_metric_ids=51b8749b run_policy_ids=a8083038 cascading_conditionals_instruction=17bb0e7d cascading_conditionals_pass=f076262a cascading_conditionals_when=e6e38bc8 -->

**Metric id:** metric-skill-copy-agreement · **Measures:** [skill-distribution](#skill-distribution)

> **Formula:** The share of cases in which the verification answers correctly: a sound copy passes, and a copy that is stale, differs from another copy, or holds planted private content is caught, and a fresh ins...

**Formula:**

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of cases in which the verification answers correctly: a sound copy passes, and a copy that is stale, differs from another copy, or holds planted private content is caught, and a fresh installation equals the published copy.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=4]
  - **Instruction:** Every case is run with no cost: copies that are sound, stale, different from each other or planted with each kind of private content, and installations into a fresh place. The solution is deterministic, so these cases are its coverage of edge cases.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and whenever the way copies are generated or verified changes.
- authors [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction:** Three authors who maintain guidance among private material publish it through the implementation, and readers of their shared copies report anything stale or private they find.
  - **When:** After every case passes, when an author other than the framework's own has guidance to share.

**Expiration:** Results expire when the way copies are generated or verified changes; a tier's result otherwise stands.

**Solution ids:**
- [skill-distribution](#skill-distribution) (Distribute guidance)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: copies of an author's guidance: sound, stale, differing from another copy, holding planted private content, and a fresh installation beside the published copy. Pass rule: a case passes when verification answers correctly: a sound copy passes, a copy that is stale, differs or holds private content is caught, and a fresh installation equals the published copy. Ensures: Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it. Limits: It sees only the kinds of difference and of private content its cases plant, so private content of a kind the author did not name is not seen. A copy already in someone's hands that has since fallen behind is not seen.

**Command:** esoi run sync_the_skill --impl live_skill

**Parent metric ids:**
- [metric-docs-and-templates](../../standards/the_standard/SPECS.md#metric-for-convey-framework-guidance)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
