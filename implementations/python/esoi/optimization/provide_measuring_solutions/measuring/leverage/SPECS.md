# Specifications of leverage

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measuring Solutions](../SPECS.md#measuring)

## Problems

### prob-urgent-crowds-out-leverage

<!-- esoi-base: name=c6e3038e description=8868a086 who_has_it=377de80d significance=cae7613c impediment=ac10dcb3 constraints=60874eef workarounds=3473f65a solution_ids=298b7add ideal_ids=298a5e95 parent_problem_ids=0b42a250 -->

**Name:** Leverage goes unjudged

**Description:** Nothing judges how much each thing that could be done would change in the long run, so it cannot be weighed against what has a date.

**Who has it:** People and teams deciding what to do next, and every tool that suggests it for them.

**Significance:** On one extreme, a step that would pay off for good is put off year after year while upkeep fills every week; on the other extreme, every small thing waits while one large thing is chased with no near step.

**Impediment:** Urgency has a date and leverage does not, and the thing with the most leverage is often hard and easy to put off.

**Constraints:** Judge the difference a step makes and never how urgent or how old it is. Show why. The person can disagree.

**Workarounds:** Importance and urgency grids filled in by hand, a manual order of goals, and advice to do the hardest thing first.

**Solution ids:**
- [measure-leverage](#measure-leverage) (Measure leverage)

**Ideal ids:**
- [ideal-greatest-difference-first](#ideal-greatest-difference-first) (Greatest difference first)

**Parent problem ids:**
- [prob-work-does-not-last](../../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-greatest-difference-first

<!-- esoi-base: name=3b0bb1d1 principle=75b05d73 state_description=c4367a7d hints_of_measurement=07dd915c problem_ids=e67981af solution_ids=9a9936c9 parent_ideal_ids=357834a0 -->

**Name:** Greatest difference first

**Principle:** What changes the most in the long run deserves a near step before what merely presses.

**State description:** I look at the period ahead and one thing is named, with a plain reason that I recognise as true. Its first step is small and close. The urgent things are still there, and they no longer push this one out. Months later I see what it made easy.

**Hints of measurement:** The person keeps the named step, does it in its period, and says later that it was the one that mattered.

**Problem ids:**
- [prob-urgent-crowds-out-leverage](#prob-urgent-crowds-out-leverage) (Leverage goes unjudged)
- [prob-period-filled-by-urgency](../../../plan_in_periods/SPECS.md#prob-period-filled-by-urgency) (The period fills with what presses)
- [prob-dates-stop-saying-what-is-next](../../../plan_in_periods/SPECS.md#prob-dates-stop-saying-what-is-next) (Dates stop saying what is next)
- [prob-next-ignores-the-time](../../../keep_metric_record/SPECS.md#prob-next-ignores-the-time) (What is next ignores the time)
- [prob-long-period-too-much-to-face](../../../plan_in_periods/SPECS.md#prob-long-period-too-much-to-face) (Too much to face at once)

**Solution ids:**
- [measure-leverage](#measure-leverage) (Measure leverage)
- [choose-highest-leverage](../../../plan_in_periods/SPECS.md#choose-highest-leverage) (Choose the highest leverage step)
- [keep-next-dates-true](../../../plan_in_periods/SPECS.md#keep-next-dates-true) (Keep next dates true)
- [know-scope-for-now](../../../keep_metric_record/SPECS.md#know-scope-for-now) (Know which scope applies now)
- [settle-what-is-next-in-a-period](../../../plan_in_periods/SPECS.md#settle-what-is-next-in-a-period) (Settle what is next in a period)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### measure-leverage

<!-- esoi-base: name=4bc99601 approach=fcd150c5 purpose=5553208a description=bcb726a2 out_of_scope=5397081b measures_of_success=aa8d30f7 milestones=b8d1f716 limitations=a94e364f tags=5c7bc81a inputs=7c3c9ea3 outputs=78c1421a effects=dc937b59 usage_notes=e5204b16 application_question=a66ba080 specializes=130eea87 problem_ids=e47286b7 ideal_ids=298a5e95 metric_ids=68af68d6 interface_name=8d2233b3 implementations=777742a3 selected=777742a3 authoritative_metric_id=68af68d6 milestones_sentence=e7c9776e -->

> Chosen now: [Rating of All Candidates Together](#measure-leveragerate-all-together) (it is the one selected).

> Inherited, and not written here: knowledge, parameters from content-representation.

**Name:** Measure leverage

**Approach:** Rate every candidate against the others on how large, how lasting and how enabling its effect is, and keep urgency out of the rating.

**Purpose:** Ensures the steps with the most lasting effect are seen as such by whoever decides what to do next.

**Description:** Every candidate step in a scope is rated at once, on three questions with every level defined: how much it would change what the person is trying to bring about, whether the benefit keeps arriving after it is done, and how much else it makes possible. The rater gives levels and reasons, and the score and the order are computed from them. Urgency, dates and how long something has waited are left out, so they cannot stand in for worth.

**Out of scope:** Dates and urgency. The order of the work. Whether a step was done well.

**Measures of success:** The step an intent owner would call the highest leverage one is ranked first, a repeated rating gives the same first place, and upkeep is never ranked above a step that pays off for good and matters as much.

**Milestones:**
- one-real-scope
  - **Sentence:** Tier 3: one real period's candidates are rated and the first place has a reason its owner accepts.
- owners-first-choice
  - **Sentence:** Tier 4: on 30 scopes, the first place is the one the owner names in at least eight of ten.

**Limitations:** A rating of a description cannot know what was not written down, and long term effect is a forecast that only time tests.

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Inputs:**
- candidates (the steps in scope, each with what is known of it)
- context (what the person is trying to bring about and what they said matters)

**Outputs:**
- ranked (each candidate with its levels, score and reason, most leverage first)
- step (the next small thing toward each, and in how many days it could be done)

**Effects:** None

**Usage notes:** Give one scope at a time, with every candidate of it, and the person's own words for what matters. The caller supplies the model. Show the reason with the name, and let the person overrule it.

**Application question:** What are you trying to bring about, and what could you do toward it?

**Specializes:** content-representation

**Problem ids:**
- [prob-urgent-crowds-out-leverage](#prob-urgent-crowds-out-leverage) (Leverage goes unjudged)

**Ideal ids:**
- [ideal-greatest-difference-first](#ideal-greatest-difference-first) (Greatest difference first)

**Metric ids:**
- [metric-leverage](#metric-for-measure-leverage)

**Interface name:** LeverageMeasuring

**Implementations:**
- [rate-all-together](#measure-leveragerate-all-together) (Rating of All Candidates Together)

**Selected:** [rate-all-together](#measure-leveragerate-all-together) (Rating of All Candidates Together)

**Authoritative metric id:** [metric-leverage](#metric-for-measure-leverage)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Parameters, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### measure-leverage:rate-all-together

<!-- esoi-base: name=31db0f7e description=863dbb5c advantages=cfcb50fa disadvantages=67af3394 artifacts=5913684d solution_id=298b7add uses_solution_ids=70ea2ec7 -->

**Name:** Rating of All Candidates Together

**Description:** One call to a model with every candidate listed and every level of the three questions defined, so each is judged against the others. The reply also carries each candidate's reason and next small step.

**Advantages:** Candidates are compared on one reading of what matters. One call for a whole scope.

**Disadvantages:** A long list is read less carefully toward its end.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/leverage/interface.py::RateAllTogether](interface.py)
- [implementations/python/esoi/optimization/leaderboard/leverage_scale.py](../../../leaderboard/leverage_scale.py)

**Solution id:** [measure-leverage](#measure-leverage) (Measure leverage)

**Uses solution ids:**
- [rating-scales](../metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [evolve-python-code](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Measure leverage

<!-- esoi-base: purpose=56b734ef cascading_conditionals=079e0387 formula=6d3b68c5 expiration=83f14896 solution_ids=298b7add measuring_solution_ids=06a1716c command=fef0e32b parent_metric_ids=3845908f cascading_conditionals_instruction=d2cc029a cascading_conditionals_pass=07833418 cascading_conditionals_when=52bfe010 parameters=a3309ade -->

**Metric id:** metric-leverage · **Measures:** [measure-leverage](#measure-leverage)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** Ensures the candidate ranked first is the one the intent owner would name as changing the most.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: every level is defined for every question, the order follows the computed score, and a reply that cannot be read is a failed call.
  - **Pass:** Every test passes.
  - **When:** On every change to the scale or the code.
- one-scope [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real scope of one person, rated by a model.
  - **Pass:** The owner accepts the first place and its reason.
  - **When:** After the form tier passes.
- labelled-scopes [sample=full | real=yes | gate=competitive | min-pass-rate=0.8 | tier=4]
  - **Instruction:** Thirty scopes with the step their owner names as highest leverage.
  - **Pass:** The owner's step is ranked first in at least eight of ten scopes.
  - **When:** When a product holds thirty labelled scopes and a change is proposed.
- owner [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** The owner's choices over a season of use.
  - **Pass:** The first place is overruled in fewer than one period in five.
  - **When:** After a season of use.

**Expiration:** Results expire when the wording of the scale, the prompt or the model changes.

**Solution ids:**
- [measure-leverage](#measure-leverage) (Measure leverage)

**Measuring solution ids:**
- [labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_leverage.py

**Parent metric ids:**
- [metric-evolvability](../../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** Labelled cases: a scope's candidates and what matters to its owner. Accepted answer: the candidate ranked first.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Run policy ids.
