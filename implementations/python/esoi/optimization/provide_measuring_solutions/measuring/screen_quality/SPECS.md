# Specifications of screen_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measuring Solutions](../SPECS.md#measuring)

## Problems

### prob-screen-passes-and-confuses

<!-- esoi-base: name=a76c7da1 description=edecfe1f who_has_it=97e66cd4 significance=ef2c0f60 impediment=f26b02f0 constraints=e27c0134 workarounds=553f3241 solution_ids=3b218340 ideal_ids=f2b7b9f8 parent_problem_ids=0b42a250 -->

**Name:** A screen that passes and confuses

**Description:** A screen can follow every written rule and pass every script while the person who meets it cannot tell what it is, why it is there or what it wants.

**Who has it:** People who use the product, and the owner who finds the fault after everyone has called it done.

**Significance:** On one extreme, the owner is the only one who sees the fault, and every screen waits for them; on the other extreme, every small flaw stops the work, and people go around the check.

**Impediment:** Whoever made a screen knows what it means, so they cannot see what it leaves unsaid, and a script reads structure and not sense.

**Constraints:** Judge what is drawn and not what the maker says of it. Stop only what would stop, mislead or tire most people.

**Workarounds:** Lists of design rules, scripts that measure sizes and colours, and reviews made from the text of a page.

**Solution ids:**
- [measure-screen-quality](#measure-screen-quality) (Measure screen quality)

**Ideal ids:**
- [ideal-screen-explains-itself](#ideal-screen-explains-itself) (Self-explaining screens)

**Parent problem ids:**
- [prob-work-does-not-last](../../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-screen-explains-itself

<!-- esoi-base: name=abfe4ae2 principle=5582ea71 state_description=1d780d0c hints_of_measurement=53b05c1c problem_ids=429347b5 solution_ids=3b218340 parent_ideal_ids=357834a0 -->

**Name:** Self-explaining screens

**Principle:** A screen is good when the person it is for understands it without the person who made it.

**State description:** I open it for the first time and nothing makes me stop. I see what this is and why it has come to me now. My eye goes to the one thing that matters, each question is one I know how to answer, and the button tells me what it will do. I press it, and what happens is what I expected.

**Hints of measurement:** People seeing a screen for the first time say correctly what it is, what it asks and what comes next, and the owner stops finding faults that others had approved.

**Problem ids:**
- [prob-screen-passes-and-confuses](#prob-screen-passes-and-confuses) (A screen that passes and confuses)

**Solution ids:**
- [measure-screen-quality](#measure-screen-quality) (Measure screen quality)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### measure-screen-quality

<!-- esoi-base: name=ff422059 approach=3433118d purpose=a9549b9f description=b4757b43 out_of_scope=09f4ab6a measures_of_success=0f469937 milestones=1ed25b7f limitations=86160322 knowledge=fd916610 tags=5c7bc81a parameters=790a3e6f inputs=5ee83312 outputs=5ad400de effects=725a1880 usage_notes=5877a28c application_question=f7133550 specializes=585c7005 problem_ids=429347b5 ideal_ids=f2b7b9f8 metric_ids=ad15fd20 interface_name=cdecf307 implementations=c5483b03 selected=69f184b6 authoritative_metric_id=ad15fd20 milestones_sentence=c825439f -->

> Chosen now: [Rating after a First Look](#measure-screen-qualitylook-first-then-rate) (it is the one selected).

**Name:** Measure screen quality

**Approach:** Look at each changed screen as the person who meets it for the first time and then as an expert designer, and let no single weakness hide behind the rest.

**Purpose:** Ensures a screen makes sense to the person who meets it before its owner or anyone else is shown it.

**Description:** Someone who can see looks at pictures of the screen twice in one reading. First as the person it is for, who says what it is, why it is there, what it asks and what the main action does, and lists what they could not explain. Then as an expert designer, who compares that account with what the screen is for. Three questions follow, on the five levels that every content scale has: is it understood, is it well arranged, is it plainly worded. A level that fails needs a fault that would stop, mislead or tire most people, so small flaws are named and do not stop the work. The rating is kept beside what it was a rating of, line by line of what draws, so it stops counting when the screen changes and never when only its logic does.

**Out of scope:** Whether the screen works. Whether the work sits in the right place in a structure. Motion, sound and use over time.

**Measures of success:** Every screen its owner rejected is refused for the reasons the owner gave. Sound screens that many people use are passed. Nobody changes a screen without a rating of what it now is.

**Milestones:**
- poor-refused-sound-passed [metric=metric-screen-quality@tier-4]
  - **Sentence:** Tier 4 passes: every screen its owner rejected is refused, at least nine in ten of the other poor ones are, and at most one in ten sound screens is.
- one-product-guarded
  - **Sentence:** One product refuses a commit that changes a screen without a current passing rating, whoever makes it.
- owners-agree [metric=metric-screen-quality@tier-final]
  - **Sentence:** The final tier: for a month, the owner finds no serious fault in a screen it passed, and overturns fewer than one refusal in ten.

**Limitations:** It sees still pictures, so it misses motion, and it sees only the states someone photographed. A title that is vague while the fields under it are clear is sometimes let through, as is a line repeated under every field. A brief that explains the design hides what the screen leaves out. It is a model reading pictures, not a person using the product.

**Knowledge:**
- A strong model that first says what the person would think the screen is, then rates it, refused every screen the owner had rejected, from pictures and a brief that did not mention the complaint, and named most of the same faults. *(evidence; owner:labelled screens of the first product, 2026-12-22)* <!-- k-screen-quality-1 -->
- While a failing level only needed a fault that could be named, about half of the sound public pages were refused. Asking for a fault that would stop, mislead or tire most people brought that down to a few in a hundred and kept every owner-rejected screen refused. *(evidence; owner:labelled screens of the first product, 2026-12-22)* <!-- k-screen-quality-2 -->
- A second reading of a refusal helps only poor screens: no sound screen changed its result between readings, and a poor one did. *(evidence; owner:labelled screens of the first product, 2026-12-22)* <!-- k-screen-quality-3 -->
- Following a design rule to the letter can cause the fault: a rule to say where each value came from put the same line under every field, and a rule to name the thing first produced a label nobody understood. So the rating is asked beside the rules, and a rule followed is no defence. *(lesson; owner:labelled screens of the first product, 2026-12-22)* <!-- k-screen-quality-4 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:**
- rules (the product's own design rules that apply, if any)
- model (one that can see; name it with the rating)
- draws (what counts as a line that draws, in this project)
- redraws (how many such lines may change in a file no screen covers)

**Inputs:**
- person (who meets the screen and what they already know)
- purpose (what they get done there)
- opened_by (what happened just before it appeared)
- frames (pictures at a phone width and a desktop width)

**Outputs:**
- understood (a level and its reason)
- arranged (a level and its reason)
- worded (a level and its reason)
- passed (whether all three reach Sound)
- says (what a first-time person would think it is)
- mend (what to change first)

**Effects:** reports_only (it reports, and a commit is refused only where a project adds the rated check to a standard)

**Usage notes:** Rate a screen when what it draws has changed, before anyone reports it done. State facts in the brief and never a defence of the design. Apply structure fit to the change beside it, and keep the two apart. The caller supplies the pictures and the model. Say at each use who meets the screen, and what happened just before it appeared.

**Application question:** What design rules apply, what model looks at the screens, and what changed lines mean a screen must be looked at again?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-screen-passes-and-confuses](#prob-screen-passes-and-confuses) (A screen that passes and confuses)

**Ideal ids:**
- [ideal-screen-explains-itself](#ideal-screen-explains-itself) (Self-explaining screens)

**Metric ids:**
- [metric-screen-quality](#metric-for-measure-screen-quality)

**Interface name:** ScreenQualityMeasuring

**Implementations:**
- [look-first-then-rate](#measure-screen-qualitylook-first-then-rate) (Rating after a First Look)
- [rating-only](#measure-screen-qualityrating-only) (Rating Only)

**Selected:** [look-first-then-rate](#measure-screen-qualitylook-first-then-rate) (Rating after a First Look)

**Authoritative metric id:** [metric-screen-quality](#metric-for-measure-screen-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### measure-screen-quality:look-first-then-rate

<!-- esoi-base: name=d3c576d5 description=f08f4eee advantages=c40eb619 disadvantages=0b8ccc52 artifacts=21e0fab9 solution_id=3b218340 uses_solution_ids=791f0d47 -->

**Name:** Rating after a First Look

**Description:** One call to a strong model that can see. It first answers as the person, from the pictures, and lists what it could not explain and what is said more than once. Then it rates the three questions with every level defined, told that small faults are normal and that a failing level needs a fault most people would trip on.

**Advantages:** Its account of the screen shows the maker what the screen says, and its list of what to mend is in order. One call for all pictures.

**Disadvantages:** It needs a strong model. It is lenient with one vague title among clear fields.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/interface.py::LookFirstThenRate](interface.py)
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/records.py](records.py)
- [implementations/python/esoi/optimization/leaderboard/screen_quality_scale.py](../../../leaderboard/screen_quality_scale.py)

**Solution id:** [measure-screen-quality](#measure-screen-quality) (Measure screen quality)

**Uses solution ids:**
- [rating-scales](../metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [evolve-without-breaking-dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### measure-screen-quality:rating-only

<!-- esoi-base: name=71aa088b description=3d2fc3a3 advantages=49ac358b disadvantages=ae2eb612 artifacts=609fb522 solution_id=3b218340 uses_solution_ids=732bf004 -->

**Name:** Rating Only

**Description:** The same three questions and levels with no account of the screen first and no word on what counts as a failing fault.

**Advantages:** A shorter prompt and reply, and on one pass it let no poor screen through.

**Disadvantages:** It refuses about one sound screen in seven, and it gives the maker less to act on.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality/interface.py::rating_only_prompt](interface.py)

**Solution id:** [measure-screen-quality](#measure-screen-quality) (Measure screen quality)

**Uses solution ids:**
- [rating-scales](../metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Measure screen quality

<!-- esoi-base: cascading_conditionals=f131d1e3 formula=6d3b68c5 expiration=01c1c3a7 solution_ids=3b218340 measuring_solution_ids=06a1716c command=0412318c parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=2eb1fb98 cascading_conditionals_rating=52aa9523 cascading_conditionals_pass=bd32e340 cascading_conditionals_when=71ff9e3c parameters=d0f36537 -->

**Metric id:** metric-screen-quality · **Measures:** [measure-screen-quality](#measure-screen-quality)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before it is built, the implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: every level is defined for every question, a reply that cannot be read is a failed call, and only a change of what is drawn asks for a rating.
  - **Pass:** Every test passes.
  - **When:** On every change to the scale or the code.
- one-rejected [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One screen its owner rejected, from its pictures and a brief that does not mention the complaint.
  - **Pass:** It is refused, and the reasons name what the owner named.
  - **When:** After the form tier passes.
- labelled-screens [sample=full | real=yes | gate=competitive | min-pass-rate=0.9 | tier=4]
  - **Instruction:** The adopting product's own set: screens its owner rejected, sound public pages used at scale, and sound pages with one fault planted. A part is chosen after the wording is fixed. The set is private to the product, because it holds pictures of it.
  - **Rating:** A case is right when a poor screen is refused and a sound one passed. The two kinds of error are reported apart, and by where the label came from.
  - **Pass:** Every owner-rejected screen is refused, at least nine in ten of all cases are right, and at most one in ten sound screens is refused.
  - **When:** After the one rejected screen is refused, when the wording, the prompt or the model changes, or a correction adds a case.
- owner [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** For a month, what the owner says of the screens it passed and of those it refused.
  - **Pass:** No serious fault found in a screen it passed, and fewer than one refusal in ten overturned.
  - **When:** After a product has used it for a month.

**Expiration:** Results expire when the wording of the scale, the prompt or the model changes; a tier's result otherwise stands.

**Solution ids:**
- [measure-screen-quality](#measure-screen-quality) (Measure screen quality)

**Measuring solution ids:**
- [labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_screen_quality.py

**Parent metric ids:**
- [metric-evolvability](../../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** Labelled cases: pictures of screens with a brief. Accepted answers: whether the screen passes, and for a planted fault which question finds it. Limits: a public page is called sound because many people use it, not because anyone proved it.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations.
