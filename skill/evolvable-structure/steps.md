# The ESOI steps: defining and applying it, in order

Follow these steps in order to turn an intent into evolvable structure, whether it's a project, a product, a course, a
team process or a piece of code. Each step says what to write and which specification type it fills; the specification types and
their questions are in `SKILL.md` ("The five specification templates within an intent", and the "Intent specification" for the container), and the number after a step is the principle it
carries out. The steps are the same for a small task and a large project; size each one to the work. A small change may
need a sentence per step, and a step with nothing new to add is skipped with a stated reason, never silently.

The order goes from why to what to how: purpose, problems, ideals, solutions, metrics, then implementations. Metrics
come before implementations so that "best" is decided before anything is built to win it, and the metric is itself
checked before anyone trusts it.

The steps have made ESOI the root structure of an intent when four statements hold: the intent is specified so that
others can begin to carry it out (each solution's milestones, in order, tell its owner or a delegate what to do next;
in the author's words, "Milestones are how an intent owner or delegate knows what to do next (to carry it out)"),
everything built toward it falls under one of its solutions, each solution has an
authoritative metric and a selected implementation, and those who depend on a solution use that selection.

Steps marked **(human)** are where a conscious intent has to be stated or confirmed. An AI drafts them and asks; it
doesn't settle them alone. An AI can carry out every other step and report it.

Ask at the level of the intent first: what belongs in the work and why, before parameters such as sizes, dates or
budgets, which follow or have a default. Offer inventive restructurings as options, not only cuts.

## The order, as solutions

Each group of steps below is one solution of the ESOI library, specified under "Follow application steps"
(`implementations/python/esoi/ui/the_steps/`) with its own interface, except that writing the problems, the ideals and
the solutions is one solution, Write specifications (`implementations/python/esoi/understanding/specification_writing/`),
with the type as a parameter. The order is the one the solutions' inputs and outputs give: one step's outputs are the
next step's inputs. The step numbers are the author's and are kept, so references to them elsewhere still hold.
Learn ESOI runs wherever a topic is needed and the person lacks it, and is not a step done once. **Per intent**, after Define the intent, the Specify loop runs: each iteration decides what is next to specify, does only that step (Brainstorm specifications for one-liners, Write specifications for full fields of what the owner kept) and takes the owner's feedback on just that output, and the next iteration starts from what the owner said. The metric of each solution is found or created from its measures of success inside the loop (see "Metrics of the solutions"), so that "best" is decided before anything is built to win it. Then, once the owner confirms the whole set, Write the implementations runs for the intent's next milestone across all its solutions; it is not part of the loop. Building, measuring, selecting, improving and retiring are carried out by solutions that already exist (see "Carried out by existing solutions"). Steps marked **(draft and ask)** are the ones for a person: an AI drafts them and asks; the others an AI carries out and reports.

The sequence is: Learn ESOI (whenever a topic is needed) > Define the intent > the Specify loop (decide what is next, Brainstorm or Write that step, the owner's feedback, repeat until the owner confirms the whole set) > Write the implementations.

## Learn ESOI (when a topic is needed)

Solution `learn-esoi`. It has no parameter. Its input is what needs to be learned in this moment, supplied at run time: for example the specification type about to be written, the step the person is on, or a question asked from an information icon. Its output is a short explanation of just that topic, drawn from ESOI's existing explanation text. It runs only when the context-sufficiency judge says the person lacks what the topic needs, so a person who has it is not interrupted. Its metric is that the person then applies that topic correctly. Learn what each kind of item in step 3's
brainstorm is as well (problems, ideals, possible solutions, possible implementations, and the probably-won't-be-done list).

2. **Learn the five specification types.** An intent brings insights on risks, uncertainties and opportunities: risks are
   addressed by the disadvantages of implementations and metrics, uncertainties by metrics, opportunities by solutions.
   Read what each type is, what it is not and what it connects to, so problems aren't
   written as tasks and solutions aren't written as code (13).

## Per intent

### Define the intent (draft and ask)

Solution `define-intent`. Inputs: the owner's words and the local ESOI index. Outputs: the intent, who it serves and its timeframe.

1. **State the purpose (human).** Name the intent (a specific phrase that distinguishes its topic) and write its vision
   statement in present tense ("The world is ..."): the intent is the container for everything below. In a sentence or two, write what the work is for, whose intent it serves, and the
   farthest point in the future it is meant to serve. Name the next milestone and its date: this is the timeframe
   that decides how much structure pays for itself (2, 1). This is the single top intent: everything else sits in it,
   and a part that needs its own container becomes a sub-intent later (step 11, 2). Before creating a new intent, check whether this project is already in the local ESOI index (8).
4. **Describe who it serves.** For each kind of person (or system) the work is for: why they'd use it, what makes them
   different, how serving them changes the way the work is done, and what may make it hard for them to use.
### Write specifications (draft and ask)

Solution `specification-writing`, with the parameter `specification_type`: problems, ideals or solutions. It is one half of the Specify loop below. Inputs: the intent, what is known and what makes the work hard, the sets of the earlier types and the one-liners the owner kept. Outputs: full specifications for the one-liners the owner kept and only the new ones, with their links, the knowledge linked to them, the open questions, the shared constraints and the won't-do list and, for solutions, what was applied from an existing solution, the split decision and each solution's metric.

**The Specify loop** (part of the composition, `the-steps`). Each iteration:

- **Decide what is next to specify** from the current state: for example one-liners for the problems, one-liners for the ideals, full fields for the kept problems, one-liners for the solutions with the purposes of their measures, full fields for the kept solutions, or a revision the owner asked for. No existing solution does this (Work toward the next milestone directs work to a solution's next milestone, not what to specify next), so the composition does it. The order is not fixed: solutions found can send the work back to the problems, and specifications the owner already wrote are skipped.
- **Do only that step.** Brainstorm specifications (type) gives one-liners: reused, applied and new candidates, and for solutions the one-line purposes of their measures. Write specifications (type) gives full fields for the one-liners the owner kept, and only the new ones, linking them, including the coverage check that every critical problem is opposed by at least one ideal.
- **Owner feedback on just that output.** One solution reused every iteration: Review intents with their results presents the output and Correct specifications in place applies what the owner changes. On one-liners the owner adds, cuts, merges or rewords, including the measure purposes. The next iteration starts from what the owner said.

The loop ends when the owner confirms the whole set. Reuse is on for solutions now and off for problems and ideals until they have reuse; what reuse finds, such as an existing solution's own problems and ideals or a need already met, can send the work back to an earlier type.

#### Decide the set (Brainstorm specifications)

3. **Brainstorm everything in one place.** Before writing any separate specification, list the problems, ideals, possible
   solutions and possible implementations together, plus a "probably won't be done" list that keeps scoped-out ideas
   visible and movable.

#### Problems

5. **Write the problems, from what happened.** Gather the real signals first and let them suggest the set (`principles/problem_context.md`):
   what people said, corrected or asked twice, what failed, what was measured, each with when and where it was seen. Every signal ends in the
   context of a problem or is set aside with a reason, and one that no problem explains is a problem still missing. A problem that is foreseen and not yet
   seen is written with its context left empty, never filled in.
   One Problem specification each: a name (optional), what it is, who has it, its significance (why it
   matters and how large the impact is), its context (the signals, optional), the impediment (why it was not already resolved, optional), the constraints a
   solution has to satisfy (optional) and the current workarounds (optional). Give each specification a short, clear id (13). A problem describes today, so every sentence must be
   true: no sweeping "never", "nobody" or "always" a person who knows the field would call false, and no strawman written
   to make a solution look needed. Say what is missing, for whom, how often and at what cost, in plain words (7, 13).
6. **Gather what is already known, and what already exists.** Collect knowledge about these people and problems, and
   look for existing structure to reuse before building any: earlier work of your own, open-source tools, science,
   data, advice (8). Link each source to the specifications it affects. Search every repo the product's data lives in,
   not only the one you are editing: a Concept AI design that searched only the conceptai repo invented its own
   workspaces, projects and datasets while quest-backend's research endpoints already had all three (Joshua,
   2026-12-12).
7. **Review the problems again** in light of what step 6 found. Merge, split, reword or drop them. Compare them by their context: how many
   separate occasions, from how many sources, how recent. Ask of a problem with no new signal for long whether it was solved.
10. **List the difficulties.** What may make this hard: missing knowledge, approvals needed, dependencies, risks. Each
    one becomes a problem, a piece of knowledge to find, or an open question for a person. A constraint shared by many
    intents (a spending budget, a privacy rule) is specified once, in the intent it belongs to, and applied where it
    matters; it never becomes a milestone of each solution it limits. For example, a daily eval budget across an
    organization is a solution of the organization's spending intent, and a research engine is one of the things it
    applies to.

#### Ideals (draft and ask)

8. **Write the ideals (human).** One Ideal specification per direction of improvement: a name, the principle it asks for, a
   description of what reaching it would be like, and hints of how you would know. Each opposes at least one problem.
   An ideal is the state you want, seen by whoever is affected; absolutes are expected here, since it is the limit case.
   It is never a means: a tool, mechanism, component or role ("use one router", "build a dashboard") is a solution.
9. **Check coverage.** Every critical problem is opposed by at least one ideal. A problem left uncovered gets a new
   ideal, or moves to "probably won't be done" with a reason.

#### Solutions

Where an existing solution fits, Brainstorm specifications has already found and applied it (Consider existing solutions, Find an applicable solution, Identify relevant solutions, and Apply a solution to an intent, `apply-solution`), so only what is marked new is written here.

11. **Write the solutions.** Fill in the intent's main solution, then give a part its own solution only when it has a
    different definition of best that could impact the intent's success. A sub-intent also needs an opportunity that
    does not emerge from its parent, worth its upkeep before the next milestone (SKILL.md, "When to split into
    sub-intents"; step 1); risks and uncertainties alone never justify one. Build on a solution that already serves the
    need. A solution holds alternatives that do the SAME job; arms with different purposes split by purpose. When different implementations are expected to be best for different use cases, specialize the solution for each use case (`principles/documenting.md`, "Specialize when best differs by use case"). Scope its
    role against its siblings. Fill each field as SKILL.md asks, aimed at its core; knowledge carries the person's own principles word for word (Joshua, 2026-10-26). Milestones are ordered priorities, each a value of a metric related to the authoritative one; a condition that
    must keep holding belongs in measures of success, or in its own intent when shared (step 10). Direction is the
    ideals' job (step 8).
    Choose which solutions to have by critical thinking, not impression: before a candidate has runs, rate it on
    `approach-choice` (its effectiveness, the evidence for its kind read in this intent's context; the perspectives
    considered; the skill of what carries it; with reach as a data point) for a forecast that outcomes later test (the ESOI library's Approach choice, a child of `critical-thinking`).
12. **Define the interfaces, and what stays stable.** For each solution, write its interface (parameters, inputs,
    outputs, effects) so implementations can change behind it without breaking what depends on it (3). Decide which
    parts are meant to stay stable and which are meant to change, from the purpose and what is likely to change next:
    this is the structure's niche of changeability (5). Sort every item with `principles/interfaces.md`, which says what is a parameter.

#### Metrics of the solutions

Apply measures is no longer a solution of its own. Inside the solutions pass, Brainstorm specifications breaks each solution's measures of success (in plain words) into potential purpose statements, one for each thing that would show success, covering every part of the approach and every ideal the solution works toward. For each purpose it calls Find an applicable solution with the purpose as the search (a metric is a solution, foundational measures first). A found metric solution is applied with Apply a solution to an intent and its parameters are bound; when none is found, a new metric solution is created from that purpose (Brainstorm specifications, then Write specifications, type solutions) and joins the library. Write specifications then combines the applied measures into the solution's one authoritative metric with equal shares at each level unless a reason is stated, and the foundational measures check that the metric tells a worse implementation from a better one, so the first sentence of step 14 below is not a step of its own. The decisions about when the metric is run and what makes a result expire stay here.

13. **Write the metrics.** Every metric outputs a number, so there are no kinds of metric: a rule
    that holds or does not is a pass rate, combinable with cost and time. A solution with more than one metric names
    one as authoritative. For each solution, one authoritative Metric measuring the distance to its
    ideals: what is recorded and on which cases. Write the cases now (inputs and what a good result looks like),
    including cases where the right result is to do less. The main solution's metric measures the outcome in the real
    world, not only task completion (10). Write down what the metric cannot see (7). Where it costs to run, order its
    cascading conditionals cheapest first, each with the value needed to move on: a stage that costs nothing (a unit
    test, or qualitative questions scored as a number), then one case or an end-to-end run (simulated if needed), then
    more cases, and last the most objective measure. Each later stage includes what is useful from the earlier ones
    without rerunning cases already run. Every stage is the same single number at higher fidelity (patterns_change.md 9). The owner confirms them in the one
    feedback on the whole set, since this is where people steer from (4).

## After the specifications are confirmed

### Write the implementations

Solution `write-implementations`. Inputs: the solution and its metric. Outputs: the planned implementation and at least one alternative, ready to be measured. It is not part of the loop that writes the specifications: it runs after they are confirmed, driven by the intent's next milestone across all of the intent's solutions.

16. **Write the implementations, with alternatives.** For each solution, the implementation you plan plus at least
    one alternative to compare it against. When there's no second idea yet, use a simple one such as "do nothing"
    or "the current way" (7): it competes on the same metric like any other, and wins when the metric says so.

## Carried out by existing solutions

These steps are not solutions of their own. Build is the work of implementing what Write the implementations specified; measure is Measure implementations on real cases; select is Promote the best implementation; improve is Explore alternatives; retire is the retirement that Promote the best implementation and Explore alternatives record.

17. **Build what is needed.** Carry out the implementations worth measuring, behind the interface from step 12, and
    in a way that is useful the next time (11). Not every alternative needs to be built in full before it is measured
    once. Start from the flow, in any medium (code is one case): first write the flow the intent's coherence paragraph
    describes (entry-point calls, handoffs and steps, sections that refer to each other, roles and delegations) with each
    solution's interface defined, then implement what it reaches one level down at a time at every point of the hierarchy in
    scope, and revise interfaces and flow from what implementing teaches (patterns_change.md, flow first).
18. **Measure.** Run every implementation on the same cases, as the run policy from step 14 allows, and record each
    result with the date, the implementation, the version measured and which cases were used. Run a stage of the
    cascade only when its value is worth its cost; a stage not run stays empty (null), never estimated (10). Save every
    run, including one stopped midway. While improving an implementation, work the tier case by case and fix each
    failure as it is noticed (11): cases that never passed first, then cases that have failed, until each has passed
    twice since, then cases not run yet. The tier is passed when every case has passed once, and twice where it had failed. After a substantial change, recheck once the cases that passed
    only once; a case that passed twice isn't run again unless a change bears on it or the implementation is a different one. Run every case past its failures only rarely, for a stated reason, and not before some cases pass
    (`metrics.md` "Working a tier").
19. **Select by the metric, and record it in one place.** The best implementation by the authoritative metric becomes
    the default, ideally used automatically (4): the highest result at the latest stage ever run, unless a rival
    scored higher at an earlier stage and has not reached it yet. Rerun or retire an implementation whose result has
    expired. Record which one is selected and why (it won; it tied and was kept
    for a stated reason; or it lost and is kept until a named decision) in the single source of truth for these
    specifications (3).
20. **Try better alternatives.** Look for implementations that might do better, add them and measure them in the same
    way. The selection changes when a measurement says so, not when someone prefers another. Another alternative is
    most worth trying where its `approach-choice` forecast is uncertain or close to the selected one's.
21. **Check the ideals in the real world.** Is each ideal reached, and how far off is each one, judged by the outcome
    in use rather than by the cases alone (10)? A gap points back to a solution, a metric or a missing ideal.
22. **Retire what isn't useful.** Park losing alternatives with the reason they lost instead of deleting them, so they
    can return. Remove specifications, files and steps nobody uses, and make what is reused most the easiest to find (11, 9).

## Handled by foundational measures, and by dependency

Checking the metric (step 14) and reviewing from other perspectives (step 15) are not steps of their own: applying the foundational measures to a solution's metric and specifications does both. Their guidance is kept here.

14. **Check the metric before trusting it.** A metric is a solution too, with its own best: agreeing with what a
    person would judge. Show it can tell good from bad: a known-good result passes, a known-bad one and a do-nothing
    baseline fail. A metric that relies on a model's judgement is compared with a person's verdicts on a sample.
    Decide when the metric is run, and for any run that costs money, write the estimate, a staged sample (3, then 10,
    then 30 cases) and who approves the spend. Say what makes a result expire, such as an implementation that changed or
    a dataset that aged, and what checks the metric itself (10).
15. **Review from other perspectives (done by applying Measure perspective coverage, with the other foundational measures, and not a step of its own; the guidance below is that measure's).** Read the specifications as the people served, the people who maintain the work, a
    critic looking for risk, and someone a year from now. Add the problems, ideals and cases they would add (6, 7). Read each
    solution's implementation list for purpose and specificity: arms that do different jobs mean a mis-defined solution (11). Check each against its siblings for overlap and for who owns what
    it excludes (11).

### On a change

Routing a change is not a step either; it follows from dependency. What depends on a solution is found from its dependencies: Reuse unchanged outputs keeps what a change did not alter, and Verify dependent systems checks what depends on what changed. Step 23 names where to return, and the dependencies carry the rest; what reuse finds while a set is written returns the work to the set of an earlier type, and the passes repeat until one adds or changes nothing or the owner says it is done.

23. **Loop back to the step a change touches.** The steps don't end; they are run again in part whenever something
    changes (5):
    - a new or changed problem, or a new person served: step 4 or 5
    - what reuse finds while the solutions are written (an existing solution's own problems and ideals, a need already met): the set of the earlier type, steps 5 to 9, then forward again
    - a new direction, priority or milestone: step 8 (and step 1 if the purpose changed)
    - a metric that rewards the wrong thing, or disagrees with people: step 13 or 14 (Brainstorm specifications finds a better metric solution for the purpose), then measure again
    - a part that keeps growing, an implementation that shows a new opportunity, or two uses that want different bests: step 11 (a separate solution or a sub-intent)
    - a new idea for how to do it: step 16
    - the structure itself making the work harder: run these steps on the structure, which is itself a solution
    - a merge, split, adoption, interface change or moved module (a restructuring): it is an alternative structure, so measure it before and after with Structure Quality (`esoi structure-quality --compare <before> <after>`) and keep it only if the balanced number holds or rises, with the reason stated when it does not

When you finish a pass, say in a few lines how the steps were applied and what was skipped and why, so the next pass
starts from there.

## The steps are a solution too

This process is an implementation of a solution, and is improved the same way.

- **Problem.** People who want to apply ESOI have the specification types and the principles but no order to follow. They
  don't know what to do first, build before deciding what "best" means, trust a metric nobody checked, and stop after
  the first build.
- **Ideal: a followable process.** Someone new can follow the steps without asking what comes next, and ends with
  linked specifications, a checked metric and a selection made by it.
- **Metric.** Per trial (a person or an AI applying the steps to a real piece of work): which steps were completed,
  skipped with a reason or skipped silently; how many times they had to ask what to do next; and whether the result
  passes the structure checks with a metric that tells good from bad. Not measured by a recorded run yet.
- **Implementations.** These steps (selected, because they are the only one covering every principle); the 2020 Trello
  checklist they grew from; a one-hour first pass through them; and the specification types and principles with no stated
  order, as the floor.
- **How to improve it.** When a step confuses someone, gets skipped, or is missing, change this file and record the
  trial. The esoi repository records the process as the solution "The ESOI steps" with these specifications.

## Where this came from

The order grew from the "Steps to project completion" checklist on Joshua's 2020 Project Documentation Trello board
(`sources/trello_project_documentation.md`). Kept: purpose first, brainstorming before cards, audience, problems,
knowledge, ideals, coverage, difficulties, solutions, alternatives, improving. Added for ESOI: a timeframe and single top
intent, the separate-solution and sub-intent tests, interfaces and stability, metrics written before implementations
and checked before use, review from other perspectives, a baseline, selection by metric, retirement, the human steps and
the loop-back map. Dropped: deciding what labels mean, which specification ids and links cover.
