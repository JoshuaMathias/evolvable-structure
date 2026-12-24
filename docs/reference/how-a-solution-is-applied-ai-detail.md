# Detail for AI on how a solution is applied, for checking

This is the detailed companion for AI and for checking. Commands in this page are run as `env PYTHONPATH=<repo> python3 -m esoi ...`, and from outside the repository `spec show` and `spec related` need `--config <repo>` before the subcommand (for example `python3 -m esoi --config <repo> spec show ID --tier 2` (or `spec related ID`)). People start with [How a solution is applied, from start to finish](../explanation/how-a-solution-is-applied-from-start-to-finish.md), which is short; this page keeps the function-level references, the proposals and the verification notes.

This page follows one use of ESOI from the command that asks what to do next to the output being kept or written. Read the diagram first; the sections after it give each step's code, inputs and outputs.

**Status of a step**
- **Exists**: built and callable today.
- **Specified, not built**: written in the specifications or in the author's notes, with no code behind it.
- **Decided, not built**: the design is settled and nothing in the repository's specifications or code carries it yet.
- **Open**: a design decision not yet made.

**Kept** marks an output that is usually kept once first computed, with the key it is kept under. `=` means the key is the solution, implementation version, inputs and parameters. `(built)` means code keeps it today; `(not built)` means it should be kept and nothing does.

**Chain** marks a step whose kept output is the input of a later step, so the design in "Chained outputs and skipping ahead" applies to it.

Paths are under `implementations/python/esoi/`.

## Roles: intent owner, end user and holder

ESOI does not prescribe AI or human. Terms used here:
- The **intent owner** is the one whose intent is served and who holds authority: confirms, overrides, accepts risk. During an absence the stand-in answers the acts (a stand-in need not be an owner, and `esoi away --stand-in` records it), but accepting risk stays with the owner, or with the owner of the parent intent when there is none. It can be a person, an organization, or an AI representative of a person. The owner serves as a perspective that the specifications represent.
- The **holder** is who does the work: an AI, a person, or code (`ai`, `human`, `code`, each optionally `:name`).
- The **actor** is the specifications' current word for the one who applies a solution and performs the work. Proposed: replace it with **end user** (see below); this page keeps "actor" where the specifications still use it.
- A **perspective** is what a metric is applied from, written `kind` or `kind:name` (the list is open). Proposed built-in kinds: `intent-owner` and `end-user`, plus specific ones as `kind:name`.

Why the owner confirms and the one applying a solution proposes (Joshua's reasoning, knowledge `k-understand-next-focus-6` to `-8`): the intent owner serves as a perspective that the specifications represent, since what the owner wants is held in the intent's specifications and a focus is judged against them. The one responsible for improving results on a metric is focused on measurable results. Both involve creativity, but a different type of focus: the owner's is on what is wanted, the other's on what moves a measure.

Expected use with AI: an AI is usually the one who applies a solution and a person usually the intent owner. An AI representative may act as the owner's proxy, but the owner's confirmation still counts. The two may be the same entity.

Where a metric needs a perspective or a holder, it carries them as parameters: `perspective` (`kind` or `kind:name`) and a separate optional `holder` (`ai`, `human`, `code`, optionally `:name`), on the base class `measure-by-perspective`. Its defaults are perspective `automated` and holder `code`; `measure-by-agent-trial` sets `blind-walker` and `ai`; the walk metric inherits; and a tier overrides with `perspective=` or `holder=`. There is no separate solution per perspective: one solution with defaults for the cases where they are useful, and AI versus human stays specifiable through the holder.

Vocabulary proposal for the author (not approved): SKILL.md already says "end user" (whoever chooses values for a solution's parameters and inputs and calls it, usually AIs; metric cases simulate the type of end user the solution is intended for). Replace "actor" for solutions with "end user"; keep "intent owner" (the perspective the specifications represent), "holder" (who does the work) and "perspective" on a metric; drop "beneficiary" (the served party is the owner or the end user, and a third party is a specific perspective).

The specifications `specify-integrated-self`, `start-where-owner-is` and `understand-next-focus` still use AI and person wording and will be reworded after approval.

Delegation: the intent hierarchy helps delegate to people and AIs, because a sub-intent implements a solution of its parent and has its own owner. Delegate by creating a sub-intent (owner or holder elsewhere, result seen through the solution's metric), or by naming a holder on a step. Confirmation stays with the owner of the intent that holds the solution.

## The ESOI solution flow, with code beside each line

A flow written at the level of solutions: `outputs = solution(inputs, parameter=value)`. Marks: **exists**, **specified** (in the specifications or the author's notes), **gap** (no solution carries it). The constructs below are **proposed**; no flow runs from them today.

- **Sequence:** one call after another, each output feeding a later input.
- **`if`**, **`for each`**, **`repeat until`:** run by Run a solution flow, with each condition evaluated by Evaluate a condition (both proposed, drafts below). A condition is a Python expression over names bound before it. A `for each` calls a solution once per element, and the element is that call's input. A `repeat until` names its stopping rule and a maximum.
- **Nesting:** a call can be a flow. A solution's implementation can itself be a flow of other solutions.

An implementation's own conditions and loops are internal to it and never change a solution's interface (its inputs and parameters). The one case where something must change is a condition that needs a value no solution outputs yet: a missing output on a solution, which is additive, and the gap check finds it.

```
next_focus = understand_next_focus(recipient, intent)                  # specified: `understand-next-focus` (implementation `esoi-next`); today `esoi next`: next_milestone.py::run_cli
  has_intent = intents_of(owner)                                  # a read solution: gap as a solution (see "No intent yet"); today `next_milestone.py::resolve` finds no intent and `esoi next` returns the `entry` act
  if not has_intent:
      intent = start_where_owner_is(owner, top_of_mind)             # specified (default_entry: Life Design); implementation product-esoi-integration, none selected; no code here
  specs = specifications_of(intent)                                 # a read solution: gap (not built)
  if specs.is_empty:                                                # no problems, ideals or solutions: the intent has no milestone yet
      step = specify(intent, first_type="problems")                 # specified (Specify loop below); then rejoin: understand_next_focus again
  else:
      milestone = work_toward_next_milestone(intent)                    # exists: keep-metric-record; `esoi next` calls next_milestone.py directly, not its declared entry `readings`
      tier_results = tier_results(milestone)                            # a read solution: gap as a declared solution; today next_milestone.py::act_for_tier reads tiers.py::status_of in code
      if not tier_results.has_results:                                  # a Python condition over bound names
          step = run_next_tier(milestone)                               # exists as task text only; the solution that measures is measurement-harness
      else:
          step = advance_a_solution(solution, tier_results)             # proposed (working name); chooses which solution to apply next, with its parameters and inputs
  form = application_form(step, intent)                             # gap: no solution; solution_prompt.py prints a solution's definition fields only

output = apply(solution, intent, parameters, inputs, target_intent)
  candidates = find_applicable_solution(purpose, problems, ideals, within_class)   # specified; hook exists: find_applicable.py::find, no finder ships; within_class not built
  row = apply_solution(candidate, intent, parameters)               # checks exist: applied.py::apply_solution (rule S70); writing the row not built
  kept = kept_output(solution, inputs, parameters)                  # a read solution; reuse_outputs/reuse.py::lookup exists but only two arms call it; input hashes not built
  if kept.reused:
      output = kept.outputs
  else:
      output = selected_implementation(solution, context)(inputs, parameters)      # selection exists: assemble.py::Assembler.pick, selection_cascade.py::choose; promote-the-winner switches by metric; esoi.run passes no parameters
  if output is a specification:                                     # the output kind is not declared on a solution: not built
      keep_an_artifact_current(target_intent, output, mode)         # proposed; the writer today is rowedit.py::set_fields

specify(intent)                                                     # one branch, reached when the next step is to specify; nested in apply(write_specifications)
  repeat until owner_confirmed or not pass_changed, at most 5 times, then ask the owner:   # stopping rule and maximum named; not built as a loop
      type = decide_next_to_specify(state)                          # gap: no solution (16.1)
      one_liners = brainstorm_specifications(type, intent)          # specified; only the question reader exists (TemplateQuestion)
          for each measure of success of the solution:              # loop over a set
              found = find_applicable_solution(purpose, within_class=measuring_solution)   # specified; class restriction proposed
              if no match: create a specialization of the class     # proposed ("Creating a solution of a required class")
          for each candidate in one_liners:                         # loop over a set
              found = find_applicable_solution(candidate.purpose)   # specified
              if found: apply_solution(found, intent, parameters)   # checks exist
      kept = owner_input(one_liners)                                # decided, not built
      specs = write_specifications(kept, type)                      # specified; helpers exist (RateAndRewrite)
      if type is solution: form_metric(specs)                       # 16.6: the metric is created by `specs add ... metric` (built); choosing measures and weights is not built
      owner_input(specs)                                            # decided, not built
```

### Loops in code today

How a loop is cached and resumed is owned by Run a solution flow (drafts below). What exists today for loops in code: none in any flow. `next_milestone.py::descend` recurses over sub-intents (depth limit 12), `build_parts.py::assemble` builds parts in dependency order, and `esoi run --stale` re-runs stale results where the recorded rows are the progress. None of these is a flow loop with a named stopping rule.

## Code support for carrying out solution flows automatically

Read from the code, not assumed.

- **Declared interface.** A solution declares it with `@solution(id, kind=, entry=)` (`runtime/implementation_selection/declare.py::solution`). Verified.
- **Typed parts.** An implementation declares what it needs as constructor parameters typed with a solution's Protocol, often `Lazy[Protocol]` (`runtime/assemble_by_name/lazy_need.py`). `Assembler.needs_of` reads them, `build_parts.py::construct` injects each part's selected implementation, built on first use for a `Lazy` one. `esoi.run` reaches all of this. Verified.
- **A flow today is hand-written Python.** `standards/flow.py::StandardsFlow`, `runtime/flow.py::RuntimeFlow`, `structure/flow.py::StructureFlow`, `understanding/flow.py::UnderstandingFlow` and `optimization/flow.py::OptimizationFlow` each call every part's entry in turn and gather the reports (each is a `review`). Verified. `structure/structure_quality/flow.py` is a different thing: a quality dimension that compares the written flow with the code.
- **Branches and loops in those flows.** Branches only, and few: `StructureFlow.review` skips the check when `ESOI_IN_ENTRY_CHECK` is set and catches `ImportError` for the coherence check; `StructureFlow.copies_of` catches `SkillError`; `RuntimeFlow`, `OptimizationFlow` and `StandardsFlow` have none. No loops. Verified.
- **Executing a flow from a specification.** Built since: `esoi run-flow INTENT_ID` runs a flow written as data in `flow.json` (see "Built since"). The hand-written flows below are still code. The specifications hold only `uses_solution_ids` per implementation and the solution coherence paragraph; nothing reads them to run anything. Verified (the readers of `uses_solution_ids` check, draw or synchronize it).
- **The diagram and the code.** The generated diagram (`readable_specs/diagram.py`, written by `esoi diagram` and `esoi check --write-docs`) is drawn from solution `outputs` and `uses_solution_ids`, and shows data edges only (no order, no `if`, no loop). Rule S8 reports it out of date. `Assembler.uses_problems` (`dependency_graph.py`) reports a disagreement between `uses_solution_ids` and the constructor parameters, and `sync_uses` writes the column from them. The coherence gate (`structure_check/coherence.py`, rule S38) checks that the paragraph, the hand-written `solution_diagram` field and the code agree on the edges. So the edges are kept in step by those rules; the order, branches and loops of a flow are not in any specification, so nothing keeps them in step.
- **Where `if`, `for each` and `repeat until` would live.** Only in Python today. As data in the specification, the diagram could show them and the code could not drift from them; in Python, neither. Proposed in "Proposed solutions that carry flow execution and conditions (drafts)".
- **Chained-output cache and resume.** They would attach to a flow runner as steps: a step is one call with named inputs and outputs, which is exactly what the cache key and the input-hash walk need. They cannot attach to hand-written Python flows, because the runner would not know the steps or their inputs.

## Proposed solutions that carry flow execution and conditions (drafts)

Status: the runner is built (`esoi run-flow`, `flow_run.py`; conditions are evaluated by `conditions.evaluate`); the names below are working names the author has not accepted. Drafts in the field style of a solution specification, for the author to accept; nothing here is written into the specifications. The detail that was spread over this page now lives in these two solutions.

### Run a solution flow

- **Name:** Run a solution flow.
- **Purpose:** Let an intent's flow run from its specification, re-running only what changed.
- **Approach (one line):** Walk the flow's steps in order, call each through `esoi.run` only when its input hashes differ from the recorded run, and record each output hash.
- **Description:**
  - The flow is data in the solution-call notation: sequence, `if`, `for each`, `repeat until`, and nested calls. The diagram's order, conditions and loops are generated from the same data, so the diagram and the flow cannot drift.
  - For each step: compute the input hashes (including the hash of each upstream output); look up a kept output under the solution, the implementation version, the inputs and the parameters (`reuse_outputs` today); call the step only on a miss; record the output hash; stop the walk early when a recomputed output has the same hash as before (early cutoff). A resume or rerun continues at the first step, or the first iteration, whose input hashes differ from the recorded run; the steps before it are skipped.
  - Branches: each condition is evaluated every run by Evaluate a condition, and its result (not its variables) goes into the keys of what follows, so a variable that changed without flipping the result causes no recompute. A flip recomputes only the branch now taken, and only the steps there whose own input hashes changed. A name bound in only one branch cannot be used after the `if` unless both branches bind it or a default is declared. The run records, per condition, the expression, the names it read and their hash, the result, and the branch taken.
  - Loops: the set has a defined order and each element has an id used in its iteration key, not its position, so an added element computes only its own iteration. If the element ids, each element's inputs and the carried values are unchanged, every iteration is skipped; a changed element recomputes its iteration and, if carried values changed, the later ones. Values carried from one iteration to the next are declared (a carry list) and included in the next iteration's key. A `repeat until` needs its stopping rule (the owner confirms, a pass changes nothing, or a measure reaches a value), a maximum number of iterations and a stated outcome at the limit (stop and ask the owner); iterations already recorded are replayed from their recorded outputs, the stopping rule is evaluated again after each, and resuming starts at the first iteration whose keys changed. The stopping rule is recorded with the run.
  - Waiting for a person: a step that waits (owner input) makes the runner record the run state and pause; the person's answer becomes an input, and its hash changes the keys after it. A model-written step is not recomputed unless its input hashes changed or someone asks for a fresh one, and a condition that depends on one follows the same rule, so it does not flip branches at random.
  - Recorded state: a condition that reads recorded state not supplied as an input could leave a kept output stale. Reading recorded state is therefore a step that calls a solution which names the value (for example `has_results = tier_results(milestone)`); the read is tracked as a dependency, its hash is part of the keys after it, and the composite flow's own key includes the hashes of the state it read.
  - An implementation's own conditions and loops never change a solution's interface. Evaluating and hashing is small next to recomputing a step, so for a one-step flow, or one whose steps all cost less than hashing their inputs, the comparison is not worth it and the flow may stay plain Python.
- **Application question:** Which flow should run for this intent, from which step, and is a fresh run asked for?
- **Parameters:** `flow` (the flow specification to run); `default_max_iterations` (for a loop that states none; 5).
- **Inputs:** `flow_inputs` (the flow's own declared inputs); `prior_run` (the recorded run, optional); `person_answers` (answers of steps that waited).
- **Outputs:** `flow_outputs`; `run_record` (per step: input hashes, output hash, run or skipped; per condition and loop: as above); `waiting_for` (the step waiting for a person, when paused).
- **Effects:** keeps each step's output under its key; writes the run record; draws the diagram from the flow.
- **Measures of success:** foundational: Reproduce results from kept records (`measure-provenance-completeness`), Measure steps followed (`measure-steps-followed`), Measure structure return for cost (`measure-structure-cost-against-catches`). Its own: the share of skipped steps whose output equals a fresh run (the no-stale-output tier of Reuse unchanged outputs, applied per step) and the count of steps recomputed that no changed input required (none).
- **Milestone (draft):** tier 3: the specify flow of one real intent runs from data, and a changed owner answer resumes at the first changed step; then thirty reruns.
- **Out of scope:** evaluating a condition (Evaluate a condition); writing the flow; the gap checks (the scripted tier of Measure structure completeness); the check that a metric is of the Measuring solution class; creating or revising an artifact (Keep an artifact current).
- **Comparable ideas:** build systems and workflow engines that skip up-to-date steps work the same way. ESOI adds that each step is a solution with an implementation selected by its metric, so the step's code can change by measurement while the flow stays. Risk: a flow language grows into a programming language, so it is limited to these constructs and everything else is a solution.
- **Exists today:** `reuse_outputs` (a key by solution, inputs and parameters, with the version stored beside it), `esoi.run`, and the generated diagram (edges only). Nothing else of this is built.

### Evaluate a condition

- **Name:** Evaluate a condition.
- **Purpose:** Let a flow, a cascade and a milestone state a condition once and get the same exact answer everywhere.
- **Approach (one line):** Check a pure Python expression against an allowlist, bind its named values, evaluate it, and return the result with the names it read.
- **Description:**
  - A condition (in `if`, in a `repeat until` stopping rule, and any selection inside `for each`) is a Python expression evaluated by code with the named values supplied as variables. Allowed: comparisons, `and`/`or`/`not`, arithmetic, membership, indexing and attribute reads on the values, comprehensions, and pure builtins such as `len`, `min`, `max`, `sum`, `any`, `all`, `sorted`, `abs`, `round`.
  - The values are exactly the names bound before the condition: the solution's inputs and parameters, outputs of earlier steps (including the owner's answer and kept outputs), and the outputs of a read or judge solution called as its own step. Values are JSON-like, so they hash in a canonical form.
  - Purity: deterministic and without side effects: no imports, no I/O, no clock or random reads (a time or a random value is a named value bound by a step), with time and size limits.
  - Safety: Python's `eval` with restricted builtins is not a security boundary, and flows may come from shared or library intents. The expression is checked against an AST allowlist before it runs: no dunder access, no calls except the allowlisted pure builtins, no lambdas that escape, no comprehension over an unbounded generator. An expression that fails is a finding and is not executed.
  - Every name must be bound before the condition, checked statically from the AST; an unbound or misspelled name is a gap found by the gap check.
  - Reusable by cascade bars, milestone end conditions and circumstance matching, because its best differs from the runner's: exactness, safety and speed of one expression, where the runner's is re-running only what changed.
- **Application question:** What must be true, and which named values does it read?
- **Parameters:** `time_limit`, `size_limit`, `allowlist` (each with a default).
- **Inputs:** `expression`; `values` (the named values).
- **Outputs:** `result`; `names_read`; `findings` (unbound names and disallowed constructs).
- **Effects:** none; it writes nothing.
- **Measures of success:** foundational: Measure the share of tries that turned out right (`measure-success-share`, expressions evaluated as a person expects) and Reproduce results from kept records (`measure-provenance-completeness`, the same expression and values give the same result). Its own: the detection rate on seeded unsafe expressions (an import, a dunder access, an unbounded comprehension), and the time per evaluation.
- **Milestone (draft):** tier 2: every existing circumstance expression gives an identical result through it; tier 3: one cascade bar and one milestone end condition are expressed through it.
- **Out of scope:** where the values come from, caching, and what is done with the result.
- **Who owns condition evaluation today:** no solution. The code is `structure/intent_registry/circumstances.py` (`parse`, `holds`, `matches`), listed in the component Circumstance Slicing (`esoi/components.csv`), which serves Compare implementations by metric (`leaderboard`) and Select implementations by context (`implementation-selection`). It evaluates `field op value` terms joined by `and`, with `in a|b`, against a mapping of facts. It is code, and conditional selection entries and case filters use it. It is not a Python expression: no `or`, `not`, arithmetic or indexing.
- **Extend before adding:** extend that grammar into this evaluator (its terms become valid Python comparisons once values are quoted, so existing circumstance expressions can be translated or kept parsed as they are) rather than add a parallel one. Whether it stays part of Select implementations by context or becomes its own solution is for the author; the recommendation is its own solution, since the cascade, milestones and flows in three containers use it and its best differs.
- **To subsume the cascade bar comparison:** `tiers.py::bar_passed` compares a pass rate with `min_pass_rate`, handles `gate=all-pass`, and for `competitive` compares with rivals' results. A stage's bar would be an expression over named values (pass rate, cases, cost, time, rivals' results) bound by the harness.
- **To subsume the milestone end condition:** it is the owner's prose today (`milestones_end_condition`), and only its `archived` date is evaluated. It would take an optional expression field beside the owner's sentence, over names such as the date and a metric's results, evaluated to set `archived`; the prose stays the owner's words.
- **Exists today:** only the circumstances grammar above; `ast.literal_eval` appears in `framework_judged.py` to read a literal, and no code evaluates a general expression.

### Who owns what, so nothing is restated

The gap checks for flows (unbound names, expressions outside the allowlist, loops without a stopping rule or a maximum) belong to the scripted tier of Measure structure completeness, using Evaluate a condition's static check. The check that a metric is of the Measuring solution class belongs to that class. The flow field is an intent template field, for the author to approve (see the proposed template wording). Creating, improving and revising an artifact belongs to Keep an artifact current.

## How an intent specifies its flow, and how the runner caches and skips (proposed)

Status: **proposed, nothing built**. What exists: `reuse_outputs` (a kept output under a key), `esoi.run` (calls a solution by id), and the generated diagram (edges only). Hand-written Python flows cannot use output caching or skipping, and this section is how an automated flow would.

1. **The standard place.** The intent specification already has two optional fields: Solution coherence ("a paragraph which describes how all the intent's solutions fit together to accomplish the intent's vision statement") and Solution diagram ("how are solutions connected in the intent's implementation, what is transferred in each edge, and in what direction?"), from `data/esoi_template.csv`. Today `readable_specs/diagram.py` generates `diagram.md` from the solutions' `outputs` and the implementations' `uses_solution_ids` (rule S8 reports it out of date), and rule S38 (`coherence.py`) checks that the paragraph, the hand-written diagram field and the code agree on the edges. Proposed: a structured **flow** field on the intent, or on the implementation that is a sub-intent of a composite solution, written as data in the solution-call notation of "The ESOI solution flow" with its four constructs (sequence, `if`, `for each`, `repeat until` with a named stopping rule). The diagram and the edges of the coherence paragraph would be generated from it, so they cannot drift. What would change:
   - the template gains a field with its wording, for the author to approve (the author alone changes the template);
   - the diagram generator reads the flow, and draws order, `if` and loops as well as edges;
   - S8 and S38 compare against the flow, and the check for gaps reads the same data (every step a declared solution, every condition checked by Evaluate a condition, every loop with a stopping rule and a maximum).
2. **Running it.** The flow runs through Run a solution flow, which caches each step and skips every step whose inputs are unchanged (drafts above). A hand-written Python flow cannot do this, because its caching is per implementation and invisible to the specifications, and its order, branches and loops are not data. A fixed-structure hand-written flow, such as the `review` flows of the six containers, may stay Python; the flows an intent specifies (next, specify, application flows) are data.

## No intent yet: the entry in detail (proposed)

Status: **proposed**; values are drafts. Found in the specifications and code (checked), then proposed. (Here "actor" is the specifications' word; proposed: end user.)

End to end for a person with no intent (scenario 1), all proposed:
1. The person asks for help; `esoi next` returns the `entry` act (see "What `esoi next` returns today (run in this repository's source, version 0.18.0, in fresh fixtures, with `--config` the fixture). With `--json` the output always nests the act: `{"kind": ..., "act": {...}}`; for an intent it also carries `intent_id`, `intent_name`, `containing`, `next`, `down` and `has_container`, and the `act` of an intent has the keys `kind`, `applies`, `parameters`, `holder` and `text`. The human text of an act on an intent starts with "Next act:"; the `text` field in the JSON does not.
- No `esoi.toml` above the working folder (and no `--config`): `Error: No esoi.toml or [tool.esoi] table found`, exit code 2.
- An `esoi.toml` with no intent: an act of kind `entry`, exit code 0. Text: "no intent yet: apply Start where the owner is (start-where-owner-is). Its question: What's top of mind right now? As specified, a prompt given with nothing else is to be taken as the answer, so the question is to be asked once, and only when nothing was given; an empty answer or I don't know goes straight to the default entry, Life Design, with no re-ask (specify-integrated-self). Holder: not required; whoever applies the solution (an AI or the person)." With `--json` the act has `applies`, `question`, `default`, and empty `holder {type, name}` and `perspective {kind, name}`.
- An intent whose five specification files are empty: an act of kind `specify-first-type`. Text: "the intent has no specifications yet: apply Write specifications (specification-writing) with specification_type=problems. Candidate one-liners are proposed from the intent's focus, and the owner keeps, cuts or rewords them before any field is written in full." The act has `"applies": "specification-writing"`, `"parameters": {"specification_type": "problems"}` and an empty `holder`.
- An intent with some types specified: an act of kind `specify-next-type`. Text (a body intent with one problem): "the intent has 1 of its 3 types specified: apply Write specifications (specification-writing) with specification_type=ideals." The values of `specification_type` are plural everywhere: `problems`, `ideals`, `solutions`.
- Several parent-less intents and none named: an act of kind `choose-intent`. A subfolder intent under a top intent is not parent-less: parent-less means no parent folder and an empty `implements`, so a project with one top intent and subfolder intents no longer returns this act (checked: a top intent plus three subfolder intents returned the specify act for the top intent). Text for several top intents (an init project plus an intent `garden`): "several intents have no parent, so none is picked for you. Which of these is this about, or is it something new? t (t); garden (Garden). Naming one (`esoi next ID`) continues with it. Something new means answering the entry question, What's top of mind right now? (the entry: start-where-owner-is). Holder: not required; whoever applies the solution (an AI or the person)." The act has `question`, `candidates` (a list of `{id, name}`; an intent with no name is shown as "(unnamed)", not run in a fixture), `entry`, `entry_question`, and empty `holder` and `perspective`.
- A fresh `esoi init` folder is not empty: it holds the example intent, so `esoi next` prints that example solution's first milestone.

The entry act's own text says what is specified: the question is "to be asked once", and only when nothing was given; an empty answer or "I don't know" goes straight to Life Design with no re-ask; and "Holder: not required; whoever applies the solution (an AI or the person)". `esoi next --prompt TEXT` binds the prompt as the answer (built). It acts on a clear top candidate, and otherwise returns one question with at most four specification candidates plus find, learn, new-intention, none and whole-life, each with its exact command (real output in "Built since pass 8"). The `holder` and `perspective` fields of the acts are empty because `start-where-owner-is` names none. `esoi next --help` now prints its options and the subject. The `understand-next-focus` inputs `recipient`, `intent` and `scope` have no command-line flags today (`esoi next` takes only a subject, `--json`, `--all`, `--target`, `--met`, `--work`, `--artifacts`, `--by` and `--replace-human`).

Built: the four acts above. Not built: `esoi next` returns the act and does not ask the question, apply the entry or run the Specify loop.


- **The rule `intents_of(owner)`.** No solution owns it. With no argument, `next_milestone.py::resolve` takes the one intent with no parent (`intents.py`: `is_top` is "no parent"); with none, `esoi next` returns the `entry` act; with two or more parent-less intents (`implements` empty) it returns the `choose-intent` act (built; the real text and the JSON fields are in "What `esoi next` returns today"), so it no longer picks the first silently. An intent has one `owner` field ("Who has the intent or is currently responsible for it?", optional in the template) and no archived marker. Proposed: Hold intent specifications (`intent-registry`) answers `intents_of` as a read entry; an intent counts when the person is its owner and it is not archived (co-owners and an archived marker are new fields, for the author). Proposed: the form in the product that asks which intent the focus belongs to, with the whole-life intent as the default if one exists. Each new intention is its own parent-less intent (S28 reports it as an advisory; see "Placement of intents").
- **The entry.** Start where the owner is (`ui/start_where_owner_is`), specified: parameter `default_entry` (Specify an integrated self by default); inputs `owner`, `top_of_mind` (the answer to the entry question: a prompt sent with nothing else is bound here) and `existing_material` (optional, for a project under way; taken from the same answer, with no second entry question); output `intent` (its own parent-less intent (S28 reports it as an advisory) with no parent, or the set Life Design proposes); application question "What's top of mind right now?". One implementation, `product-esoi-integration`, none selected, no code in this repository. What goes first depends on what is top of mind; the default, when nothing is said and there is no project context, is Life Design (the draft below); for a project it is not the route. The specification's own text, "Life Design comes first", is right as the default. The outside `@life-design` library that the top intent refers to is not read here and is not needed to run the entry.
- **The entry question.** Start where the owner is asks one question, "What's top of mind right now?" (it asks for the input `top_of_mind`, so it is not its application question). A prompt sent to ESOI, AHOHS or the task runner with nothing else is automatically the answer, and the question is asked aloud only when nothing was given. The question is asked once; an empty answer, "I don't know" or nothing said goes straight to Specify an integrated self (Life Design), with no re-ask. `esoi next --prompt TEXT` is that binding (built; see "Built since pass 8"). The single question replaces the two earlier ones (starting point, and current focus).

| What the person says | Result |
|---|---|
| A new intention | Created as its own top-level intent with no parent, written with `esoi intent add` (see "Who creates the intent"). In a project with no intent yet, the first intent becomes the top intent in `esoi/intent.csv`; later ones are subfolders (for example `esoi/garden/`). It is unplaced (no parent yet), and the Specify loop (16.3) places it later (see "Where an intent sits"). Two rows in one `intent.csv` fail S28. |
| A project under way | As for a new intention, and `existing_material` is taken from the same answer (their words and anything they point to). It is passed to the Specify loop, which uses it when proposing the first one-liners, and recorded as knowledge where it informs a solution (the writer is `esoi knowledge add --solution ID --claim ... --source ... --apply`; interim: the actor runs it for each piece the owner confirms). It is not stored in the intent and is not taken as specifications. Applying ESOI to a finished project in depth is the retrofit case and is out of this entry. |
| "My whole life", or similar | Routes to Life Design (`specify-integrated-self`), the same as not known. |
| Not known or not said (empty, or "I don't know") | Defaults to Life Design, the solution Specify an integrated self (`specify-integrated-self`; the name is its display name): it creates the person's integrated-self top intent first, and the other intents it proposes become sub-intents in subfolders, each confirmed by the person (see "Life Design's several intents" below). |

Routing rule, stated once: the person's one answer to "What's top of mind right now?" decides the row; no second question is asked at entry. Any further question about existing material belongs to the Specify steps, not the entry. The question is asked once. An empty answer, "I don't know" or nothing said goes straight to Specify an integrated self (Life Design), with no re-ask.

Life Design's several intents. Built since: `esoi intent design NAME --vision TEXT --areas "Body;Work;Home" --apply` writes the integrated-self top intent, one solution per area and one sub-intent per area that implements it (real output in the companion's "Built since"), so the shape is the recommended one: the integrated-self top intent, with the areas as its sub-intents already connected. The author still confirms this shape. `esoi intent add --implements SOLUTION_ID` adds a further sub-intent already connected; without `--implements` a later intent is unplaced (an S28 advisory) until `esoi place`.

A new intention is a top-level intent with no parent, and S28 flags it (advisory: "isn't connected to a solution yet") until it is placed with the place flow (built). That is a known, stated gap and not a contradiction between these pages and the rule.

An answer that matches no row gets one clarifying question from the actor, and if it is still unmatched it is treated as an unplaced new intention with that answer as its focus. This routing is specified: it is the `usage_notes` of `start-where-owner-is` (whole life, or not known or not said, goes to `specify-integrated-self`; a project under way is treated as a new intention with what exists already passed as `existing_material`).


- **The form handler.** The application form is a gap (`application_form`; `solution_prompt.py` prints a solution's parameters and inputs but assembles no form). For this case, until it exists, the actor (expected: an AI) asks the entry question in chat from the specification's `application_question`, `parameters` and `inputs` columns, and for Life Design follows the draft below. Once built, the form of the next interface produces it for people and for AI alike.
- **What the person sees while none is selected.** The selection of `start-where-owner-is` raises "no implementation is selected" in `selection_cascade.py::nothing_selected`; the interim is the chat entry above.
- **When the intent is empty (proposed).** `specifications_of(intent)` is a read solution (not built). With no problems, ideals or solutions the intent has no milestone, so `work_toward_next_milestone` has nothing to return (`next_milestone.py::next_of` returns none for a solution without milestones, and an intent with no solutions has none). Understand next focus still answers: the next focus is to specify the first type, problems (the order in 16.1: problems, ideals, solutions), then the flow rejoins from the top. The person sees candidate one-liners from Brainstorm specifications, proposed from the focus, and keeps, cuts or rewords them (16.4) before any field is written in full.
- **Interim for the empty intent.** Interim for the empty intent, while Brainstorm specifications and the Specify loop are not built: the actor (expected: an AI) proposes candidate problems as one-liners in chat from the intent owner's focus; the owner keeps, cuts or rewords them; then the actor writes each kept one with `esoi specs add INTENT problem|ideal|solution "TEXT" --apply` (built), or fills fields of an existing row with `esoi specs set ID FIELD VALUE --by ai`; `esoi check` names the fields only the owner can write. What the person sees: the one-liners in chat, then their edits applied, and nothing written in full before they have answered. Ideals and solutions follow the same way in that order (`esoi new solution ID --intent INTENT_ID` writes a solution's rows and code skeleton).
- **Reshaping (proposed).** Reshaping stops when the intent owner confirms; proposed: a maximum of 3 rounds, then the actor asks whether to continue (consistent with the loop rules: a stopping rule, a maximum, and an outcome at the limit).
- **The intent created.** The actor proposes the name and the vision statement from the answers, and the intent owner confirms them before the row is written. Fields from the template: name (required), vision statement (required, present tense one line), owner (the person), A new intention has no `implements` at entry: the first intent of a project is its top intent (in `esoi/intent.csv`), and later ones are subfolder intents (S28 reports a parent-less subfolder intent as an advisory). Later link (decided by Joshua, 2026-12-19, not built): when the owner's whole-life intent later has a solution this intent serves, the Specify loop records the link, recording the link with `esoi place CHILD --solution ID --apply`. The find-and-apply step (16.3) of the whole-life intent's loop finds it, and Hold intent specifications writes it after the intent owner confirms (the `esoi place` command, built). Nothing about a parent is asked at entry. It is written as a row of the person's own `intent.csv`. `rowedit.py` can edit (`set_fields`, kind `intent`) and add (`add_row`) rows of an existing file. Creating the folder: see the next bullet.
- **Who creates the intent folder (built; checked in a scratch fixture).**

`intent-registry:intent-from-confirmed-answers` of Hold intent specifications (`intent-registry`, the writer) is built, as `esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH] [--apply]` (a dry run without `--apply`). The actor proposes the intents from the owner's answers, the intent owner confirms each one (keep, cut or reword), and only then does the actor run it. It writes `esoi/<id>/intent.csv` (one row) and the five specification files with headers only, with no example content and no `esoi.toml`: a subfolder intent has no `esoi.toml` of its own, and the project's one at the root governs it. Tested in a scratch fixture: `esoi next <id>` returns the `specify-first-type` act; `esoi check` right after fails S8 (generated pages missing or out of date) until `esoi check --write-docs` and `esoi readmes` are run. What remains after that, for a later intent, is the S28 advisory (it is not connected to a solution yet), until it is placed with `esoi place`.

Running the writing commands: use the project folder as `--config` (for example `python3 -m esoi --config <project> intent add NAME --vision TEXT --owner NAME --apply`), because without it the command looks for `esoi.toml` from the working folder upward and fails from elsewhere. `--under` names an existing folder of the project, and it is relative to the config root. Tested from another folder: `--config ../proj` wrote the first intent into `proj/esoi/intent.csv`, and `--under sub` failed with "is not a folder" until `proj/sub` existed.

The command says the intent has no parent and is its own top-level intent. For the first intent that is true: it is the project's top intent. For a later intent, S28 treats a subfolder intent as a sub-intent and reports an unplaced one as an advisory (a root that is not the single top intent still errors), so where these pages say "no parent" for a later intent, read "no parent yet". `esoi place` is the fix.

`esoi init FOLDER` stays for a person's first project only. It still writes: `.gitignore`, `README.md`, `esoi.toml`; in `esoi/` the project's top intent `intent.csv` (name and vision statement empty), the five specification files holding an example solution, `components.csv`, `waivers.csv`, `esoi_template.csv`, generated pages and `tracker/`; `evaluation/` with example cases and a scorer; an example package; and `tests/test_greet.py`. Adding the first project for a person with no repository: make a folder with an `esoi.toml` (for example `package = "x"`, `layers = ["core"]`, `structure_dir = "esoi"`), then run `esoi intent add NAME --vision TEXT --owner NAME --apply`. Tested in a folder with only `esoi.toml` and an empty `esoi/`: the intent is written as the top intent (`esoi/intent.csv`) and `esoi next` finds it. The gap is that no command writes only `esoi.toml`: `esoi init` writes it together with the example project, so a person who wants a clean project writes the file by hand or removes the example. In an `esoi init` project the top intent already exists (its name and vision statement empty), `esoi specs set INTENT_ID name`, `vision_statement` and `owner` fill it, and `esoi intent add` then adds subfolder intents. The example solution stays until the owner removes it; removing it by hand (delete the example package, `evaluation/`, `tests/`, the root `README.md` and `esoi/tracker/`, and cut the five specification files to their header line) leaves S1 findings, and `esoi init --no-example` would fix that: proposed, not built.

With several parent-less intents, `esoi next` with no argument returns the `choose-intent` act (built); it no longer takes the first silently. Proposed: the form in the product that asks which intent the focus belongs to.


### Writing an intent: the real sequence (built; checked in a fresh fixture with `--config` the fixture)

- **Owner confirmation.** The dry-run output (the command without `--apply`) is what the intent owner confirms. Real dry run for the first intent: "would write (add --apply to write) the intent integrated-self in <config root>/esoi (the project's first intent, so its top intent): esoi/intent.csv ... its link to a solution it serves is recorded later by the Specify loop". For a later intent: "would write (add --apply to write) the intent garden2 in esoi/garden2 (placed in the folder of integrated-self, implements nothing yet; this project's intent.csv has no human_written_fields column, so who chose the words is not recorded):".
- **Options.** `--by ai|owner`: an AI-chosen name and vision counts as the AI's until a person edits it (the `human_written_fields` column stays empty), and `owner` means the owner wrote or confirmed them; where the project's `intent.csv` has no `human_written_fields` column, the dry run says that who chose the words is not recorded. `--owner "a;b"` is accepted as given. `--id ID` sets the id (lower case ASCII words joined by hyphens); a name with no ASCII words gets a hash id (tested: a name in Chinese characters got `intent-0e2aee89`). `--if-missing` reports an existing intent as kept and writes nothing: "esoi: kept: an intent 'body' already exists, nothing was written", exit 0.
- **`--under` is refused** for the first intent of an empty project ("esoi: --under is not for the first intent of a project: it becomes the top intent, in the structure folder; leave --under out") and for a folder outside the structure folder or the `beside_code` folders ("esoi: /tmp is neither inside the structure folder esoi nor a beside_code folder of esoi.toml; --under is relative to the config root").
- **The command sequence after a write.** `esoi intent add ... --apply`, then `esoi check --write-docs`, then `esoi readmes`, then `esoi check`. Repeat `esoi check --write-docs` and `esoi readmes` after every `esoi specs apply`: tested, after adding a problem through the SPECS page, `esoi specs apply` printed "new problem prob-body-not-cared-for" and `esoi check` reported S8 again (`esoi/body/README.md: out of date (run esoi readmes)`).
- **The real remaining findings in a clean project** (a folder with only `esoi.toml`, after generation): S1 for every file (there is no `components.csv`, so each file "belongs to no component"; fix: add component rows in `esoi/components.csv`), S26 R1 for each empty specification file ("no specifications"), S26 R2 and R3 for a new problem (fields not filled; no solution addresses it; no ideal opposes it), and advisory S28 and S46 (reported as "to do", never failing the check). `esoi check` ends "structure check: FAIL" because of S1 and S26.
- **The SPECS page of a new intent** (the older interim, replaced by `esoi specs add`) has empty `## Problems`, `## Ideals` and `## Solutions` headings ("None yet."), so the interim step works: add a `### new` section with `**Name:**` and `**Description:**` under a heading, then `esoi specs apply` (tested).
- **Resume.** The state is read from the folders, so `esoi next` is the resume: it returns the next act for what exists (`specify-first-type`, then `specify-next-type`). A repeated batch uses `--if-missing`. The claims in the flow-runner and product sections that answers are kept as inputs and a changed answer resumes at the first changed step are proposed, not built.

## Rules inform a backlog of milestones, and each has a correcting solution (decided by Joshua; partly built)

Joshua: "Life design is not appropriate for many projects. Rules like this shouldn't block, they inform backlog of things that could be done according to a milestone, in this case milestones may become unmet again after being met, with justified adjusted dates." And: "whenever a rule is broken we can provide solution that would correct it; every rule should have a solution that can be used to correct it." So rules and findings do not block: they inform a backlog of things that could be done according to a milestone. A milestone may become unmet again after being met, and its date is then adjusted with a recorded, justified reason. Life Design is one example: it is not appropriate for many projects, so a finding about it is a backlog item and not a stop.

Which findings have a correcting step now (observed in `esoi check` output, with "fix CODE:" lines): S1 ("add the file to the path of the component that owns its folder, or a new component row, in esoi/components.csv"), S8 ("regenerate the page: `esoi readmes` (README pages) or `esoi check --write-docs` (SPECS pages and diagrams)"), and S28 for an unplaced subfolder intent ("Fix: place it, by linking it to the solution of its parent that it implements: the S28 advisory now points to `esoi next body` and the place flow, not `esoi specs set`; S28 is advisory there). The build reports the same for S17; It was not seen in a fixture. None yet: S22, S24, S26 and S32; `esoi check` prints "no correcting step is written yet for: S26".

## Cases with no handler yet

The Build rule: a walk passes a scenario only when a working command handles it end to end. The latest direct score, from running each walker's checks in a fresh copy of the start state, is 23 of 28 development scenarios passing. Failing: s07, s10, s20, s21, s23. The reserve set s29 to s34 is not built. Commands exist for the cases below; the walk column is the latest score.

| Scenario | Case | Command now | Latest walk | What is still open |
|---|---|---|---|---|
| s09 | Merge duplicates | `esoi retire ID --into ID2` | pass | Splitting an intent |
| s10 | The intent owner is unavailable | `esoi away` (acts wait) | fail | A stand-in rule beyond the parent's owner |
| s13 | Retire | `esoi retire` | pass | A retire of an intent with its folder |
| s19 | Import existing material | `esoi import` (`--items --marker`) | pass | Proposing one-liners from it (a model or the owner) |
| s21 | The budget runs out | `esoi run-flow` caps and the `budget-out` act | fail | `budget-unmeasurable` and `paid-refused` not run in a fixture |
| s23 | A runtime failure in the middle of an act | the failure record and the `recover` act | fail | Flow authoring |
| s24 | Roll back | `esoi rollback` | pass | Only a person's recorded change; otherwise git |
| s26 | Retrofit | `esoi retrofit` (component rows and `esoi components set`) | pass | Depth: which solution each part serves |

The other development scenarios (s01 to s06, s08, s11, s12, s14 to s16, s18, s19, s22, s24 to s28 and the rest of the 28 except the failing six) pass in the latest walk; s07 fails. The reserve set is s29 to s34.

## Choosing what to do now, and replanning everything a person is responsible for (proposed)

Status: **proposed**; no code exists for either. Joshua asked: "Will it be able to handle constraints of current context flexibly, for what would be best to do now... what area they're focusing on according to current schedule (for [the task runner] fully solve), what they were just working on which means less cost of context switching, physical location or other constraints of what they can do right now... if some current urgent thing comes up from what's top of mind, then the action could be to create that as a milestone and therefore change what to do next... Also some solution will need to look holistically at everything someone is responsible for, estimate likely future progress based on past as well as current differences from the past like more availability and change of focus, and adjust milestones dates and orders. This will be very useful for [the product]."

**(a) Choose what to do now** (working id `choose-what-to-do-now`).
- Purpose: pick the milestone, and so the act, that is best now.
- Approach: score the candidate milestones against an optional context bundle; with no context the order is the milestone order (what `esoi next` does today).
- Inputs: the intent or the intents considered; an optional context bundle: the schedule focus, what the person just worked on (less cost of context switching), location or device or time available, and other constraints.
- Outputs: the chosen milestone and act, and the context it used, printed in the act.
- An urgent top-of-mind item becomes a milestone first, and then the choice is made again.
- The task runner supplies the calendar and quest context (it is expected to solve the schedule part fully).
- Metric idea: the share of chosen acts that the owner accepts without changing, compared with plain milestone order.

**(b) Replan a person's whole responsibilities** (working id `replan-responsibilities`).
- Purpose: keep milestone dates and orders realistic across everything a person is responsible for.
- Approach: estimate likely progress from the past rate, adjusted for current differences (more availability, a change of focus), then adjust milestone dates and order with a recorded reason.
- Inputs: all the intents and milestones the person owns, their past progress, and the current differences.
- Outputs: adjusted dates and order, each with a reason.
- Metric idea: how close the new dates are to when the milestones are actually met, against the old dates.

**Default recipient.** Recommendation: whoever the caller names; else the intent's owner; in the task runner the logged-in user; in AHOHS the named representative served. The act prints who it assumed and is never silent about it. The `understand-next-focus` inputs `recipient`, `intent` and `scope` have no command-line flags today.

### Placing an intent: the place flow (built; checked in a fresh fixture with `--config` the fixture)

`esoi next CHILD` for an unplaced intent returns an act of kind `place-intent`. Choices carry a stable id and the exact command, with no numbers. Real output with two solutions in the parent (`my-life`):
"Body isn't connected to anything yet. My life has these solutions. Which one does Body help carry out?" then "- keep-fit: Keep fit: Keep fit" with the command `esoi place body --solution keep-fit --apply --by Me`, "- keep-strong: Keep strong: Keep strong" with its command, and "- later: None of these, I'll decide later (it stays unconnected and tracked)" with no command.
- **One solution:** "My life has this solution. Does Body help carry it out?" with "- keep-fit: Keep fit: Keep fit (suggested)" preselected, and the `later` choice.
- **None:** "Body isn't connected to anything yet, and My life has no solutions yet, so there is nothing to connect it to. Next: specify one with `esoi next my-life`, then come back."
- **`--json`:** the act has `choices`, a list of `{id, solution_id, name, purpose, command, dry_run, preselected}`; the `id` is the solution id, or `later`; `dry_run` is the same command without `--apply`.
- **`esoi place CHILD --solution ID [--apply] [--replace]`:** a dry run by default ("would change (add --apply to write) body: implements: (empty) -> keep-fit"), and `--apply` writes ("wrote body: implements: (empty) -> keep-fit"). It refuses an unknown solution and lists the valid ones ("'nope' is not a solution of my-life, the parent of body; valid: keep-fit, keep-strong"), an intent with no parent ("my-life has no parent intent, so there is nothing for it to implement; `esoi place` is for an intent in a folder below another"), an unknown intent ("'ghost' is not an intent here; known: body, my-life"), and an already placed intent unless `--replace` is given ("body is already placed (it implements keep-fit); add --replace to change it").
- **`esoi check`:** the S28 advisory now reads "Body isn't connected to a solution yet. Run `esoi next body`: it asks which of its parent's solutions Body helps carry out (until then it is tracked, not a failure)". Fix lines read "fix CODE: why. Next: step." (observed for S1 and S8, listed for S17 and S28 and not run in a fixture). Exact commands appear only in `esoi check --json`, whose keys are `problems`, `advisory`, `fixes` and `ok`; each fix has the reason, `next` and `command`.
- **Who answers.** `esoi next` is stateless and prints the question. A person in a terminal runs the printed command. An AI actor (an AHOHS or task runner representative) asks the person in chat and then runs the command of the chosen choice. The product shows buttons that run it. The rule: a human sees a plain question and choices, an AI sees the command.
- **Determinism.** Each choice carries a stable id and the exact command with the stable solution id, so the command guarantees it lands right.
- This replaces the earlier interim `esoi specs set ... implements ...`: use the place flow.

## Pending choices, deferral and remembered answers (proposed)

Status: partly built. Built: `esoi knowledge add`, the latest-interaction record with `esoi pending`, `esoi defer`, `esoi reply` and `esoi next --person --focus`, and a confirmation stored as knowledge (`k-shed-1` after `esoi place --by Me`). Not built: an ordering of the pending list by the choose-what-to-do-now chooser, and a question that starts from a remembered answer. Joshua asked: "How does it save choices that need choosing and queue them and prioritize them, and remember previous answers for later knowledge".
1. **Open choices are derived, not stored.** An open choice comes from an open finding that has a correcting solution, so it is never lost or stale. `esoi next --pending` would list them, each as a milestone of its intent, ordered by the choose-what-to-do-now chooser (default: intent depth, then age).
2. **Deferral.** "Decide later" would store a dated deferral with a reason and a revisit date (a milestone unmet again, with a justified adjusted date). **Open item for the author:** every deferral can inform something, and what it should inform is open. Each deferral is recorded with its reason and can inform: (a) question quality (a repeatedly deferred choice may be badly worded, missing information, or not the person's to make; the deferral rate is a metric on the question's solution); (b) priority and replanning (a capacity signal); (c) who to ask (maybe another holder; Consciousness can try); (d) knowledge for the next actor, so it does not ask the same way. The choice of use is left to the author.
3. **Remembered answers.** Every confirmed choice is recorded as knowledge on the relevant solution (question, options, answer, who, when, reason) through `esoi knowledge add`. Later the same kind of question starts from it ("last time you chose X because Y": preselected, changeable). It feeds Tier 3 ratings.
4. **Three layers, and who asks.** ESOI states the open choice (derived from findings, with the question, the exact commands and the correcting solution). AHOHS Consciousness sits between ESOI and the product's decision-requests: `request_intake` receives it, `prioritization` ranks it against everything else, `judgment_calls` decides whether an AI representative can answer or a person must, and `representatives` or `simulated_people` may try first. These are the hub's seat names in its `CLAUDE.md` (the folders exist under `hubofhubs/consciousness/`); whether each exists as code is being mapped and is not stated here. The product's decision-requests ("Asks for you") are where a person is asked, when Consciousness decides one is needed. The answer returns as the chosen command, and ESOI records it as knowledge. ESOI does not decide who is asked or when.

## Built in the last batch (checked in fresh fixtures with `--config` the fixture)

The author's ruling on what counts: a walk passes a scenario only when a working command handles it end to end ("Build"). The 28 scenarios (s01 to s28) are the build backlog. A survey before this batch found 0 of 28 handled.

Verified by running it:
- `esoi init DIR --no-example` writes only `esoi.toml` (with the comment "an esoi configuration for a project that is not software: its intents and specifications, and no code") and an empty `esoi/intent.csv` (header only). Its next step: "add the first intent with `esoi intent add NAME --vision TEXT --apply`, then `esoi next`". `esoi next` there returns the `entry` act. (In that project `esoi new solution` is refused, "a solution needs an id and a configured package", and a solution is added with `esoi specs add`; `esoi check` then reports S7 for the solutions file's missing `implementations` and `selected` columns, with no correcting step yet.)
- `esoi next --prompt "TEXT"`: for "I don't know" (or empty) it prints "your answer to "What's top of mind right now?" was empty or not known, so the route is Life Design: apply Specify an integrated self (specify-integrated-self). Holder: not required; whoever applies the solution (an AI or the person)." For other text it returns an `entry-routed` act with `route: needs-judgement`, `input: {"top_of_mind": TEXT}` and four routes: a new intention (`esoi intent add NAME --vision TEXT --apply`); a project under way (the same, with what exists already kept as existing material through `esoi knowledge add --intent ID ...`); my whole life (Specify an integrated self); anything else (one clarifying question, then an unplaced new intention). What still needs a model or a person: choosing among new intention, project under way, whole life and unmatched.
- `esoi specs add INTENT problem|ideal|solution "TEXT" [--apply]`: dry run "would add (add --apply to write) problem prob-my-body-is-not-kept-in to body: My body is not kept in good shape"; with `--apply` "wrote problem prob-my-body-is-not-kept-in to body: ...". This replaces the interim of hand-editing a SPECS page.
- `esoi specs move ID --to INTENT` (dry run by default): "would move (add --apply to write) problem prob-my-body-is-not-kept-in: body -> shed", then "moved problem prob-my-body-is-not-kept-in: body -> shed". `esoi intent add --unplaced` writes the holding intent for loose specifications, named "Unplaced" with a vision when you give neither (tested: `esoi intent add --unplaced --apply` wrote the intent `unplaced`, in the folder of the top intent, advisory), and it needs an intent to sit under. Specifications are moved out of it with `esoi specs move`.
- `esoi knowledge add --intent ID --claim ... --source ... --apply` ("added k-body-1"); `esoi next body` then shows "Existing material for this intent (1): I already run twice a week."
- Co-owners: a second owner who answers differently does not overwrite the earlier answer. The different answer is recorded as a disagreement, and `esoi next` returns the `owners-disagree` act first. The parent intent's owner resolves it with `esoi place INTENT --solution ID --replace --by PARENT_OWNER --apply`; when the parent has no owner, the co-owners agree with `--replace --by NAME --agreed-by Me,Sam` (all of the intent's owners). `esoi place INTENT --show` lists each owner's answer and who decides. A different answer on a field (not a placement) is `esoi disagree ID FIELD --answer TEXT --by NAME --apply`, resolved with `esoi specs set ID FIELD TEXT --by NAME --confirm`. (Real output: "Built since pass 8".)
- `esoi check` prints a fix line for S26 ("run `esoi next INTENT_ID`, or `esoi specs set ID FIELD VALUE --by person`"). S22, S24, S32 still have none; S7 and S61 also have none.

Not run in a fixture (they need a structured milestone or a solution run, which the clean fixtures do not have): an idea-tier measurement with no command now prints a real `esoi spec prompt ...` command; the "Reference" line says milestones are prose and `esoi milestones migrate --apply` gives ids; the `next` heading carries the solution id; error messages say "specs" and "no solution/specification 'X' in <config root>" with a hint to use `--config`; kept-output reuse now runs on every `esoi.run` of an event or evaluate solution (`reused` False, True, False on an identical then a changed input; `ESOI_REUSE=never` turns it off).

## Built since (batches A2 to G6; each run in a fresh fixture with `--config` the fixture)

The Build rule stands: a walk passes a scenario only when a working command handles it end to end. Real output follows; `<fixture>` stands for the scratch folder.

**Life Design shape (G1).**
- `esoi intent design NAME --vision TEXT --areas "Body;Work;Home" --owner Me [--apply]`, in an empty project: "wrote the integrated self integrated-self with 3 area(s): Body, Work, Home" then "body-area (Body): intent body implements it" for each. It creates the integrated-self top intent, one solution per area (`body-area`, `work-area`, `home-area`) and one sub-intent per area that implements it. In a project that already has an intent: "esoi: this project already has an intent; the integrated self is the top intent of an empty project (add areas with `esoi specs add` and `esoi intent add --implements`)".
- `esoi intent add NAME --vision TEXT --implements SOLUTION_ID --apply`: "wrote the intent garden in <fixture>/esoi/garden (implements body-area of integrated-self; ...)". An unknown id lists the solutions that exist: "esoi: --implements 'bad-id' is not a solution of an intent here. Solutions that exist (1): keep-fit. Add the solution first (`esoi specs add INTENT solution "TEXT" --apply`) or use one that exists, for example: esoi intent add "Child" --vision "I am a child." --implements keep-fit --apply" (exit 2).

**Specify loop (G2).**
- `esoi next` on the top intent now returns an act of kind `specify-field` for the first incomplete solution: "the solution body-area is not complete (9 step(s) left). Next: approach. An inspiring sentence and normative principle ... Write it with `esoi specs set body-area approach "YOUR TEXT" --by person`, then ask `esoi next integrated-self` again" (the text is long; the act has `spec_id`, `spec_kind`, `field` and `question`). After the field is written, the next call names the next field (`purpose`, 8 steps left).
- `esoi specs write ID FIELD TEXT [--mode upsert|create|update|keep] [--by person|ai] [--apply]`: dry run "would create (add --apply to write) body-area.approach: create"; apply "wrote body-area.approach: create"; with `--mode create` on a field that holds text: "esoi: body-area.approach already holds text and --mode create only writes an empty field"; with `--mode keep`: "kept body-area.approach as it is (mode keep)".
- `form-metric`: for a solution with no metric `esoi next` returns an act of kind `form-metric` with the dry-run command `esoi specs add INTENT metric "WHAT THE METRIC MEASURES, as a share or a count" --solution SOLUTION_ID` (read from the code; not run in a fixture).
- `esoi find TEXT`: "candidates for 'keep my body fit', found by the default lexical finder (it ranks by words shared with each solution's name, purpose and approach; it cannot tell that different words mean the same thing, and the hub of hubs' finding is better; adopt one with ESOI_FINDER=module:function): 0.33  body-area: Body".

**Flow, budget, failure, rollback (G3).**
- A flow is data in `flow.json` in the project's structure folder: `{"inputs": ..., "budget": {...}, "steps": [...]}` with steps `call`, `bind`, `if`, `for_each` and `repeat_until`; every `input` and condition is an expression written as a string. `esoi run-flow INTENT_ID` is a dry run: "would run the flow of flow-demo (add --apply to run it):" then each step ("count: bind total = len(items)", "check: if total > n" with its `then` and `else`, "each: for each item in items") and "budget: calls 2". With `--apply` a condition is recorded: "condition check: total > n -> True (read total, n), branch then".
- Differences from what the code claims: (1) a step whose `input` is a JSON object and not an expression string raised a Python traceback ("'dict' object has no attribute 'strip'") instead of a message. (2) A `call` to `evaluate-a-condition` from a project that does not declare it ended with the outcome `failed`: "evaluate-a-condition failed: EntryError: evaluate-a-condition declares no interface: declare it with @solution(...) (rule S37)", so a flow can call a solution the project declares, and the library's own solutions are not reachable from a project that lacks them.
- A failed call is a failure record. `esoi next flow-demo` then returns an act of kind `recover` ("evaluate-a-condition failed on 2026-12-19T23:38:29 (EntryError: ...; inputs aa20d88535515538). Choose: retry ... (`esoi run-flow flow-demo --apply`); another-implementation ...") with `choices` that have ids (`retry`, `another-implementation`, ...) and no numbers.
- Budget cap: `"budget": {"calls": 0}` and a call: "flow of budget-demo: outcome budget-out (ev: the next call would pass the cap of 0 call(s))", and `esoi next budget-demo` says "the flow of budget-demo stopped: budget out (...). Done: nothing; remaining: ev; spent: nothing. Choose: raise the cap and resume (`esoi run-flow budget-demo --apply --budget calls=N`: it continues at the first call whose input changed, the calls done are not repeated), or lower the scope (edit the steps in flow.json)". The outcomes `budget-unmeasurable` and `paid-refused` need a call that reports no usage or is declared `PAID = True`; They were not run in a fixture, and they are described in `flow_run.py`.
- `esoi rollback ID [--field F] --why TEXT [--by person|ai] [--force] [--apply]`: after two person edits of `prob-not-fit.significance`, the dry run "would roll back (add --apply and --why TEXT to write) prob-not-fit.significance one step back (1 change(s) are recorded for it): now: Matters most; back to: Matters a lot"; apply "rolled back ... recorded why on my-life, as done by person". Its limit: for a field with no recorded person change, "no change to prob-not-fit.name is recorded by `esoi` (only a person's change over earlier text is); the only history is git. To read it (nothing is run here): git -C <fixture> log -p --follow -- esoi/problems.csv ... then put the earlier text back with `esoi specs set prob-not-fit FIELD "TEXT" --by person`".

**The latest-interaction record (D).** The default store needs no variable; `ESOI_INTERACTION_STORE` takes `module:factory` (an object with `load(key)` and `save(key, ...)`), and a path as its value raised "ModuleNotFoundError". `esoi next body --person key-1 --focus body` prints the place question with choices as `- keep-fit: Keep fit: Keep fit` plus the exact command, and "Act a-f9c9f8cb70: answer with `esoi reply --person key-1 --act a-f9c9f8cb70 --choice ID --apply` (choices: keep-fit, keep-strong, later)". `esoi pending --person key-1` lists it ("a-f9c9f8cb70  open  body: ... (choices: keep-fit, keep-strong, later)"). `esoi defer ACT --person KEY --until DATE --why TEXT` printed "deferred a-f9c9f8cb70 until 2027-01-10: not now" and `esoi pending` then said "nothing is open for this person". `esoi reply` is refused for a key that is not an owner ("esoi: key-1 is not one of the owners of body (Me), so cannot answer for it"); with `--person Me` the dry run is "would answer a-f9c9f8cb70 with keep-fit (add --apply to write): would change ... body: implements: (empty) -> keep-fit", apply gives "answered a-f9c9f8cb70 with keep-fit by Me: wrote body: implements: (empty) -> keep-fit; recorded: Me confirmed it; it is closed for everyone", and a repeat says "was already answered by Me (keep-fit); it is closed for everyone, nothing changes". `esoi focus` lists what a caller may pass as a focus (intents and solutions, for example "intent    body: Body (I have a body.)").

**Owners, retire, override, away (G4).**
- `esoi retire ID [--into ID2] --why TEXT [--by person|ai] [--apply]`: "would retire (add --apply and --why TEXT to write) problem prob-duplicate-not-fit: archived = 2026-12-19: merged into prob-not-fit; same problem", "nothing else links to it"; apply "retired problem ... recorded why on my-life".
- `esoi override SOLUTION --implementation ID --why TEXT --by person --apply` (an owner's choice over the metric's): with no such implementation "esoi: 'simple' is not an implementation of keep-fit; known: none", and `--by ai`, or an AI agent that names no person: "esoi: an override of the metric's choice is a person's: ...". It holds until a person lifts it (`esoi override SOLUTION --lift --why TEXT --apply`): later results only propose a switch.
- `esoi override-finding CODE KEY --why TEXT --by person --apply`: "wrote S26 prob-not-fit: override by owner on 2026-12-19: accepted risk; recorded on my-life; `esoi check` counts overridden findings". With `--by Me`: "esoi: an override of a finding is a person's, never an AI's: --by person".
- `esoi away OWNER --intent ID --until DATE --why TEXT --apply`: "recorded: Me is away from my-life until 2026-12-31". Then `esoi next my-life` returns: "every owner of My life is away (until 2026-12-31 at the earliest) and no owner of a parent intent can stand in, so the act waits: put it off with `esoi defer ACT --person KEY --until 2026-12-31 --why "owner away"`. Nothing is decided for an owner meanwhile."
- `advance-solution`: the act that chooses what to apply from a run's failed cases; it needs a latest failed run of the selected implementation, which these fixtures do not have (read from `specify_acts.py::advance_act`).

**Review after a change (G5).**
- `esoi affects ID --why TEXT [--by person|ai] [--apply]`: "3 specification(s) depend on prob-not-fit, nearest first:" then "solution keep-fit ... review with `esoi next keep-fit`", "implementation keep-fit:body ...", "intent body ... review with `esoi next body`". With `--apply`: "recorded REVIEW on the solutions and intents above; `esoi next ID` returns a review act for each until `esoi reviewed ID --of prob-not-fit --why TEXT --apply`".
- The act `review-after-change`: `esoi next keep-fit` says "keep-fit depends on prob-not-fit, which changed (reworded). Look at it: `esoi specs show keep-fit` and `esoi why keep-fit` show what it rests on; change what no longer fits with `esoi specs set`; then close the review with `esoi reviewed keep-fit --of prob-not-fit --why "WHAT YOU DECIDED" --apply`." `esoi reviewed keep-fit --of prob-not-fit --why "still fits" --by person --apply`: "closed the review of keep-fit after the change of prob-not-fit".
- `esoi why ID`: "solution keep-fit: Keep fit (selected: body) ... because of: problem prob-not-fit: Not fit (a root of this trace: nothing above it)".
- In the numbered lines of `esoi affects` the number is the depth from the changed specification, not a choice.

**Interpret, learn, feedback, import, retrofit (G6).**
- `esoi interpret TEXT --person KEY`: with no classifier it says "answered by model-free (it reads nothing of the words): Which of these do you mean? Run the command of the one you mean (or say none of them):" and lists open acts and intents, each with its exact command; a classifier is supplied with `ESOI_CLASSIFIER` (not set here, so not exercised).
- `esoi learn [TOPIC] --person KEY [--explain] [--known] [--paid-ok] [--apply]`: with no topic it lists the topics (the six specification types: intent, problem, ideal, solution, implementation, metric, then the principles); `esoi learn problem --person Me --explain` prints "What a problem is: ...", "What it is not: ...", "What it connects to: the specifications that name it." and "(drawn from ESOI's own text; nothing was written for you. When you know it: `esoi learn problem --person KEY --known --apply`)"; `--known --apply` prints "recorded: Me knows problem, so it is not explained again", and the next call prints "Me has said they know problem; nothing is shown (`--explain` shows it anyway)". A judge is supplied with `ESOI_JUDGE` (not set here).
- `esoi feedback ID --text TEXT --by KEY --apply`: without `--by` "esoi: feedback says what was wrong and who says it: --text TEXT and --by KEY"; with it "recorded the feedback of person on keep-fit: the wording is too vague; it then waits as a review on keep-fit ... `esoi rollback keep-fit --why TEXT` ... `esoi specs write keep-fit FIELD "TEXT" --by person --apply`".
- `esoi labels COMPONENT [--correct CASE --field F --value V | --confirm CASE]`: with a component that has no cases "esoi: 'demo' has no cases to review (ModuleNotFoundError: No module named 'demo')"; There was no component with cases in the fixture, so the correction and confirmation paths are not run here.
- `esoi import INTENT_ID --from FILE [--by KEY] [--apply]`: "would import (add --apply to write) 1 paragraph(s), 4 list item(s), 2 table row(s) of doc.md (digest 586ebd24b4) as knowledge on body; no specification is written", with `--apply` "imported ... 7 new, 0 already held and kept". Every word is kept: a list item or table row is one item, a paragraph over 600 characters is split where a sentence ends, and headings are the `context` of what follows. Text, Markdown and .docx are read; a PDF or another format is refused with how to convert it.
- `esoi retrofit [PATH] [--intent ID] [--apply]`: "would write (add --apply to write) for <fixture>: 1 component row(s), one per folder, with a path and no role (what a folder is for is the owner's to say): esoi/** (18 file(s))", then "next: ... say what each folder is for: `esoi specs set COMPONENT role "TEXT"`; in depth, which solution each part serves, is for a model or the owner". With `--intent body --apply` it also says "recorded the source on body".

## Who stores what

- **ESOI** owns the specifications and a pluggable latest-interaction record: an opaque person key, with no chatbot. The caller passes the focus (`--focus`), ESOI does no free-text interpretation, and a caller's classifier (`ESOI_CLASSIFIER`) does. The record is in the default store, or in the one `ESOI_INTERACTION_STORE=module:factory` names.
- **AHOHS** owns identity, the queue and the ranking, and holds only pointers (the act id and the command) to what ESOI states.
- **The task runner and the product** own the conversation and the buttons: the product shows the choices as buttons that run the printed command, and its decision-requests are where a person is asked.

Still open, because it needs a model or a person: flow authoring (who writes `flow.json`), the learn judge (`ESOI_JUDGE`), proposing one-liners from imported material, how deep a retrofit goes, and the s22 topic choice.

## Built since pass 5 (each run in a fresh folder with `--config` the fixture)

- **`esoi learn`** has six specification topics, each with its own description (the last: "metric  (specification type: A way to measure the distance between the implementations of a solution and an ideal which the solution was...)"), then the principles of the bundled skill (16 more topics, for example `application_questions`, `epistemology`, `purpose`, `vocabulary`). `esoi learn specification --person Me` is refused: "esoi: 'specification' is not a topic; the topics are: intent, problem, ideal, solution, implementation, metric, application_questions, ... (`esoi learn` with no topic names them)". `esoi learn metric --person Me --explain` prints "What a metric is: ...".
- **`esoi intent design NAME --vision V`** needs `--areas` or `--seed`. Without either: "esoi: the areas are proposed from what the person gathered (their end statement and the list of what they want and must do): pass them with --areas \"Name;Name=vision\" (a model or the owner proposes them; `esoi next` for the entry names who). With nothing gathered yet, `--seed` uses a labelled seed of four areas to start from". With `--seed`: "would write (add --apply to write) the integrated self integrated-self with 4 area(s) [a labelled seed, not proposed from anything the person gathered]: Body, Relationships, Work, Meaning". With `--areas "Body=Look after the body;Work" --apply`: "wrote the integrated self integrated-self with 2 area(s): Body, Work". The specification of `specify-integrated-self` now says one integrated-self top intent.
- **`--by owner`** still works as `--by person`, with a note on stderr: "esoi: note: --by owner is the old word for --by person; it still works".
- **`esoi next --prompt TEXT`** with text that is not "I don't know" returns an `interpret-request` act (inside `entry-routed`, `route: choose-among-candidates`). Real text: "your prompt is taken as the answer to "What's top of mind right now?": 'I want a shed'. ESOI does not read the words; the person holds this choice. Candidates (id, then the exact command): - find: Find a solution that does this   esoi find "I want a shed"; - learn: Learn what a part of ESOI is   esoi learn; - new-intention: Start a new intention   esoi intent add NAME --vision "I want a shed"  (add --apply to write); - whole-life: Design the whole life   esoi intent design NAME --vision TEXT --areas "A;B"  (add --apply to write)". Existing intents are listed as further candidates (for example `my-life`, `esoi next --focus my-life`). With `ESOI_CLASSIFIER=module:function` (a function of `(text, candidates)` that returns `{"choice": ID, "reason": TEXT}`; returning a bare string raised an `AttributeError`) the text becomes "ESOI does not read the words; the classifier clf2:classify chose my-life: run its command." A classifier that declares `PAID = True` is not called: "(the classifier clf3:classify is declared PAID = True, so it was not called; set ESOI_PAID_OK=1 once the spend is approved)"; with `ESOI_PAID_OK=1` it is called and "chose find".
- **`esoi next SOLUTION`** can end with "Also, ID: text `command`" lines (listed in the code: `ids` results, `override-selection`, `label-cases` and `recheck-dependents`; not run in a clean fixture). New acts run: `add-problem` (for `keep-fit`: "keep-fit names no problem that exists, and a solution is there because of one. Write the problem: `esoi specs add my-life problem "WHAT GOES WRONG WITHOUT keep-fit, in one sentence"` shows what would be written (add --apply to write it), then link it with `esoi specs set keep-fit problem_ids PROBLEM_ID --by person`."), and `specify-field` for an incomplete problem ("the problem prob-something-wrong is not complete (3 step(s) left). Next: who_has_it ..."). `propose-one-liners` was not run in a fixture. The `entry` act is asked once per person: the first `esoi next --person Me` in a project with no intent returned it with "Act a-26634246de: answer with `esoi reply ...`", and the next call went on to the intent.
- **`esoi components set ID role "TEXT" [--apply]`** (dry run "would change (add --apply to write) component src: role: (empty) -> The code"; apply "wrote component src: role: (empty) -> The code"). `esoi retrofit PATH --apply` now also writes `layers = ["core"]` into `esoi.toml` and a clean empty `esoi/intent.csv` ("a clean esoi.toml and an empty esoi/intent.csv (kept if present), 1 component row(s) ..."), and its next line names `esoi components set COMPONENT role "TEXT" --apply`; the S2 fix line says the same ("fix S2: a component has no role, or a layer the project does not use. Next: say what the folder is for: `esoi components set COMPONENT role "TEXT" --apply` (a role is the owner's to say).").
- **`esoi run-flow`**: the spend line is always "spent: calls 0, seconds 0.0". In `esoi next` the flow outcome (for example budget out) comes before the failure recovery. The runner calls the project's own solutions, and the no-interface message names the project root.
- **`esoi select SOLUTION`** with no implementation selected: "esoi: no implementation is selected for 'keep-fit': no layer of the cascade ... names one and none is declared or recorded". The note for a specification that selects an implementation the code does not declare was not produced in a clean fixture.
- **`esoi specs set`** prints, when something depends on the changed specification, "1 specification(s) depend on prob-not-fit: review with `esoi affects prob-not-fit --why TEXT --apply`" (after `check:` lines for the change).
- **Co-owners:** see "Co-owners (one statement)" in "Built since pass 8".
- **`__main__`** treats only the first word as a command: `esoi next run` works for a solution named `run` ("run names no problem that exists ...").
- **S72** (advisory): "S72 metric-a-share: the metric traces back to no measuring solution and no parent metric; next: name the measuring solution its way of measuring comes from (`esoi specs set METRIC measuring_solution_ids ID --by person`), or override this finding as the owner". `esoi check --json` has the fix with `code`, `why`, `next` and `command`. `esoi override-finding S72 do --why accepted --by person --apply` wrote "wrote S72 do: override by owner on 2026-12-20: accepted".
- **Smaller:** `esoi labels nonesuch`: "esoi: 'nonesuch' is not a component with cases; the components with cases are: none (a metric gets cases with `esoi specs add INTENT metric ... --solution ID --apply`)". `esoi specs show my-life` lists the held rows ("Holds problems: prob-not-fit"). `esoi away Nobody --intent nonesuch ...`: "esoi: 'nonesuch' is not an intent here"; the plain message for an intent with no owners was not produced.
- **Labeling is built, not open:** the solution `label-cases` ("Label cases": let the people who know say what is right in a metric's cases, apart from the labels written first) exists and `esoi labels COMPONENT [--correct CASE --field F --value V | --confirm CASE]` handles it. Open: the correction and confirmation paths need a component that has cases, which these fixtures did not have.

Differences noted earlier: `esoi learn` lists six specification types and also 16 principle topics; `ESOI_CLASSIFIER` must return a mapping, not a string; `esoi specs set` printed the dependents line only when a dependent existed.

## Built since pass 6 (each run in a fresh folder with `--config` the fixture)

- **Dry runs first.** `esoi new solution keep-more` is a dry run in a project with a package ("would write esoi/problems.csv", "would write esoi/solutions.csv", ..., "would write p7b/keep_more.py"); `--apply` writes ("wrote esoi/problems.csv", ...). In a project with no `package` it says "esoi: a solution needs an id and a configured package (`package` in esoi.toml)". `esoi knowledge add --solution ID --claim ... --source ...` is a dry run ("would add a  item on keep-fit: 'x' (source: s); add --apply to write it"; the kind is missing, leaving a double space); with `--apply`: "added k-keep-fit-1".
- **`esoi components set ID path "GLOB" [--apply]`** creates a component: "would add (add --apply to write) component src: path src/**; then say what it is for: `esoi components set src role "TEXT" --apply`", then "wrote component src: path src/**; ...".
- **`esoi next --prompt TEXT`** for an unmatched prompt now ends: "Which candidate fits is chosen by the person or the classifier, never by ESOI. For the whole life ("My whole life") the command is `esoi intent design NAME --vision V --areas "A;B"` (areas proposed from what the person gathered; `--seed` with nothing gathered; a dry run until --apply)." `ESOI_CLASSIFIER` accepts a bare id string as well as a mapping with `choice` (tested: a function returning "find" gave "the classifier clf4:classify chose find: run its command").
- **The entry act** names the holding intent: "Specifications with no intent yet are held, not lost: `esoi intent add --unplaced --apply` writes the holding intent, and `esoi specs move ID --to INTENT` moves them out later."
- **`esoi find`** on a poor match prints the create route: "none", then "no solution of this project does this yet: create one through the Specify loop. Dry run: `esoi specs add my-life solution "buy a boat on the sea"` (add --apply to write), then `esoi next my-life` names what to fill in. Or: a new solution with code, `esoi new solution SOLUTION_ID` (a dry run; add --apply), or a new intention, `esoi intent add NAME --vision "buy a boat on the sea"` (a dry run; add --apply). Which fits is for you or a model to choose; ESOI reads no words." With `--json` the keys are `finder`, `candidates`, `act`, `otherwise` and `poor_match`, and `act` is `{"kind": "create-solution", "applies": "specification-writing", "parameters": {"specification_type": "solutions"}, "command": ..., "new_solution_dry_run": ...}`.
- **`esoi select`, `esoi leaderboard` and `esoi cascade`** print the same line: "selected implementation of greet-a-person: live (the specifications' `selected`: p7b/greet.py; the code runs: greet, decided by the project layer)". (`select` prints it indented under the cascade layers, `leaderboard` under each solution, `cascade` after its header.)
- **`esoi run-flow`** says "one: kept: input and code unchanged (the earlier output is reused)" for a call whose input and code did not change (a rerun: "spent: calls 0, seconds 0.0"), and "one: ran" otherwise. `--budget calls=2` replaced the flow's own cap of 1 (the help text says "a lower cap for this run; the flow's own cap also holds", but a higher value was accepted and the second call ran). On budget-out the resume command is concrete: "the flow of p7f stopped: budget out (two: the next call would pass the cap of 1 call(s)). Done: one; remaining: two; spent: calls 1, seconds 1.56608. Choose: raise the cap and resume (`esoi run-flow p7f --apply --budget calls=2`: it continues at the first call whose input changed, the calls done are not repeated), or lower the scope ..., or ask the owner."
- **`esoi feedback`'s review act** offers four choices, each with its exact command: "see-why: `esoi why keep-fit`; correct-a-field: `esoi specs write keep-fit FIELD "TEXT"`; roll-back: `esoi rollback keep-fit --field FIELD --why "WHY" --apply`; close-review: `esoi reviewed keep-fit --of feedback-by-person --why "WHAT YOU DECIDED" --apply`."
- **`esoi override`** refuses an implementation the code does not declare and lists what is known: "esoi: 'nope' is not an implementation of greet-a-person; known: evaluation/components/greet_a_person/impls/live.py, evaluation/components/greet_a_person/impls/shout.py, greet, live, p7b/greet.py, shout". (The list mixes file paths and names, not only the declared implementations.)
- **`esoi retire ID --into ID2`** previews each dependent: "would retire (add --apply and --why TEXT to write) solution greet-a-person: archived = 2026-12-20: merged into keep-more; same", then "repoint solution_ids of greeting-by-hand in esoi/problems.csv: greet-a-person -> keep-more", and for each implementation "stays with the retired greet-a-person (kept archived with it); move it to keep-more: `esoi specs set greet-a-person:live solution_id keep-more --by person`; or retire it too: `esoi retire greet-a-person:live --why TEXT --apply`", for the metric "moved to keep-more by the merge ... if keep-more already has a metric that measures the same thing, merge them: `esoi retire greeting-pass-rate --into METRIC_ID --why TEXT --apply`", and for the cases "kept in evaluation/components/greet_a_person/ (nothing is moved or deleted); decide whether keep-more's metric uses them: `esoi specs set METRIC_ID metric_command "esoi run greet_a_person --impl NAME" --by person`".
- **`esoi spec show` of an unknown id**: "esoi: no specification 'greet-a-persn' in <fixture> (a project's own specifications are read with --config <its folder>); did you mean: greet-a-person, greet-a-person:live, greet-a-person:shout, greet-a-person:greet? (`esoi spec show ID --tier 2`)"; with no near match (`nonexist`) there is no "did you mean" part.
- **`esoi check`:** S1 no longer fires on a no-code project's own `esoi.toml` (checked: none reported for a project with only an intent). The S1, S22 and S24 fix lines changed; S1 was seen only in the older form, and S22 and S24 were not run.
- **`esoi next INTENT`** carries "Also, fix-S8: S8 a generated page is older than the specifications it is made from (...). Next: regenerate the pages. Or override it as the owner: `esoi override-finding S8 esoi/COMPONENTS.md --why TEXT --by person --apply`. `esoi readmes; esoi check --write-docs`" lines (also `fix-S26`, `fix-S28`).
- **`esoi next PARENT`** returns the child's `owners-disagree` first: "the owners of Body gave different answers about the solution it helps carry out (Me: keep-fit, Sam: keep-strong); it goes to the owner of My life: Me, Sam. Whoever decides runs `esoi place body --solution ID --replace --apply --by NAME`." and then the "Also, fix-..." lines.
- **`esoi override-finding`** without `--by` records the user: "wrote S26 prob-not-fit: override by owner on 2026-12-20 (by sduser): accepted".
- **`esoi learn`** shows the six types, then one line "Principles (16), by id: application_questions, difficulties, documenting, ...", then "A novice starts with `intent`, then `problem`, `ideal` and `solution`, in that order; a model or a person chooses, ESOI does not read words to guess."
- **`esoi rollback`** with no recorded change prints the git commands and "then put the earlier text back with `esoi specs set keep-fit FIELD \"TEXT\" --by person`". Since pass 8 it also names the handler (see "Built since pass 7").
- **Not reproduced:** `esoi why` on a cycle ("root: a problem/ideal nothing above it but the links that go round to it"), the changed S22 and S24 fix lines, and the "is an ideal" article fix (no message was found that uses it).

## Built since pass 7 (each run in a fresh folder with `--config` the fixture)

- **`esoi run-flow` pauses and asks a model.** A step `{"id": "okay", "pause": "Does this greeting look right?", "as": "answer"}` stops the run: "flow of p8a: outcome waiting-for-person (okay: Does this greeting look right?)", then "question: Does this greeting look right?" and "answer TEXT: `esoi run-flow p8a --answer okay=TEXT --apply` (your answer)". With `--answer okay=yes` the run goes on: "first: kept: input and code unchanged (the earlier output is reused)", "okay: pause", "last: bind", "outcome done". A step `{"id": "ask", "ask_model": EXPRESSION, "as": "verdict"}` with no `ESOI_ASK_MODEL` waits for a person: "outcome waiting-for-person (ask: ask: a judgment is needed (no model arm is set (ESOI_ASK_MODEL=module:function), so a person answers))". With `ESOI_ASK_MODEL=module:function` (called as `function(prompt, data)`) it runs ("ask: ask_model", "calls 1"). An arm that declares `PAID = True` is refused without `--paid-ok` and a person answers instead ("the arm paidmdl:ask is declared PAID = True and the run was not given --paid-ok, so a person answers"); with `--paid-ok` it ran. A library `call` with no code falls back to the same ask-model-or-pause (read from `flow_run.py`; a call to an unknown solution still ended `failed` in a fixture).
- **The converge flow** is the function `settle_specifications` in `implementations/python/esoi/understanding/flow.py` (it was `flow.json` when this was observed). A dry run (`esoi run-flow understanding`, read only, with the repository as `--config`) lists eight steps: `trace`, `grouped`, `best`, `extend` and `coherence` ("ask the model arm (a person if none)"), `coverage` ("call measure-perspective-coverage with {'survivors': 'extend', 'intent': 'intent'}"), `ties` ("ask the model arm") and `owner` ("pause for a person: Keep, cut, merge or reword each survivor? The set is the owner's to decide.").
- **The dissertation terminal project** is `product/ai_driven/dissertation_method_esoi/` (its README says it writes nothing into the dissertation folder). It holds one intent, `dissertation-method-specifications` (owner joshua), knowledge made of four drafts of the method specification and the 93 open suggestions, and `esoi/flow.json`, the same eight steps. `esoi --config PROJECT next --person joshua` returned "Next act: 155 imported paragraph(s) of material wait for this intent: ...", and `esoi --config PROJECT run-flow dissertation-method-specifications` is a dry run of the flow. The README's commands: `esoi run-flow dissertation-method-specifications --apply`, then `--answer "trace=YOUR ANSWER" --apply` for each step, then `owner=kept` or `owner=revise`.
- **The metric is two-stage.** The walk metric is `implementations/python/evaluation/components/structure_completeness/`. A case passes only when discovery holds and then the `checks` the walker names (a command and the expected text) run in a fresh copy of the start state: "execution: the pass names no `checks` (the working commands and the text each must print), so nothing was run" is the failure when there are none; with checks, "N command(s) ran in a fresh copy and printed what was expected". `cases.csv` holds 34 cases (s01 to s34); its `pass_requires` text carries the Build rule ("a step marked proposed or not built does NOT count as addressed; a working command must handle the step end to end, and the commands you name are run in a fresh copy of the start state and their effect is checked"). The reserve set is s29 to s34: concurrent answers (s29), a stale answer (s30), a portfolio (s31), a vague non-English prompt (s32), authority (s33) and a partial failure (s34), all marked held out. The walker brief requires `checks`.
- **Latest walk.** The latest direct score, from running each walker's checks in a fresh copy of the start state, is 23 of 28 development scenarios passing. Failing: s07, s10, s20, s21, s23. The reserve set s29 to s34 is not built.
- **`esoi override-finding CODE KEY --why TEXT --by NAME --apply`** requires `--by` ("esoi: an override records who made it: pass --by NAME (a person's name); nothing is written without it") and an open finding ("esoi: no open finding S99 names 'nothing': `esoi check --findings` lists the open ones, and each line starts with its code and the key to give here"). Waivers now record `by`: the file `esoi/waivers.csv` has the columns `rule,path,reason,by`, and the row is "S26,prob-not-fit,2026-12-20: accepted,person". The override is a knowledge item of kind `override`.
- **Knowledge kinds** `away`, `review`, `reviewed`, `override` and `archived` replace prefixes. `esoi retire ID --into ID2 --why TEXT --apply` writes "retired problem prob-duplicate: archived = 2026-12-20: merged into prob-not-fit; same (kept as a knowledge item of kind archived, not a column)": the problems file has no new column, and `esoi knowledge list` shows "k-my-life-2 (archived; person): prob-duplicate: ...".
- **`esoi specs write`** is an alias of `esoi specs set`: it writes the field ("wrote prob-not-fit.significance: create"), and its output wording differs from `specs set`.
- **`esoi import INTENT --from FILE --items --marker "☐"`** imports one knowledge item per marked list item: "would import (add --apply to write) 2 list item(s) of list3.md ... as knowledge on my-life", then "list item 1: ☐ Walk for half an hour every day" and "2 new, 0 already held and kept". An item is a line that starts with a mark or a number, whatever its length.
- **Smaller changes, checked:** `esoi why keep-fit` is short ("solution keep-fit: Keep fit", then "(a root of this trace: nothing above it)"; a cycle and the "also rests on (shown elsewhere)" line were not produced in a fixture). `esoi rollback keep-fit --field name --why x` ends "The handler is a person with git access (the owner, or whoever keeps the repository): an AI reads the history with the commands above but does not rewrite it. The act that names this is `esoi next keep-fit` (review-after-change: choices see-why, correct-a-field, roll-back, close-review)." `esoi override keep-fit --implementation zzz` says "known: none" when the code declares none. `esoi knowledge add` dry run says "would add an knowledge item on keep-fit: 'x' (source: s); add --apply to write it" (the article is wrong). `esoi new solution zzz` in a project with no package says "esoi: a solution's code lives in a package: add one with `echo 'package = "mine"' >> esoi.toml` and `mkdir mine`, then run `esoi new solution zzz` again". `--budget calls=2` overrides the flow's own cap of 1.
- **Not described here:** the five new problems and the module moves (specifications beside code) were not examined.

## Built since pass 8 (each run in a fresh folder with `--config` the fixture; scores from running each walker's checks in a fresh copy)

**Latest walk.** Direct score: 23 of 28 development scenarios pass. Failing: s07, s10, s20, s21, s23. The reserve set s29 to s34 is not built. A scenario passes only when the checks its walker names run in a fresh copy and print what was expected.

**Flows.** The runner executes all seven step kinds (`bind`, `if`, `for_each`, `repeat_until`, `pause`, `ask_model`, `call`).
- `esoi flow new INTENT [--template converge|loop]`: "wrote esoi/flow.json: a valid starter (3 steps). `esoi run-flow p9a` shows the steps, `--apply` runs them; `esoi learn flows` prints the grammar". The `loop` template is a `bind`, a `repeat_until` with `"max": 5` and an `if`; with no template it is a `bind`, a `for_each` with a `pause` and an `ask_model`; `converge` is the converge flow of the understanding intent.
- `esoi run-flow p9a` (dry run) prints each step ("again: repeat until level >= limit (at most 5 times; at the limit: stop and ask the owner)", "check: if level > 2" with `then` and `else`) and "what the calls cost against the cap (nothing is run or written): total: 0 call(s) when every loop body runs once". `--simulate-calls` runs the flow with a free placeholder in place of the model and writes nothing ("simulated: every model call is answered by a free placeholder, nothing is recorded or spent", "flow of p9a: outcome done [simulated]", "condition check: level > 2 -> True (read level), branch then", "loop again: rule-met after 3 iteration(s)"). `--explain-budget` prints the same cost lines. `--budget calls=N` overrides the flow's own cap, higher or lower.
- A loop that reaches its maximum ends `limit-reached`: "the rule `n > 99` was not met after 2 iteration(s); the owner is asked", and `esoi next limit` says "The owner decides: accept where it stands, raise the maximum in flow.json, or change the rule ... To accept where it stands: `esoi accept limit --why TEXT --by NAME --apply`". `esoi accept INTENT --why TEXT --by NAME [--apply]` accepts a stopped run where it stands ("would accept (add --apply and --why TEXT) the flow of limit where it stands (limit-reached; done: nothing; left: nothing)", then "accepted the flow of limit where it stands ... recorded why on limit"). It refuses a run that is waiting for a person ("the flow of starter has no stopped run to accept (its last outcome: waiting-for-person)") and an AI ("accepting where a run stands is a person's decision: pass --by NAME (a person's name)").
- `esoi learn flows --person KEY` prints the grammar: "A flow is data: flow.json in an intent's folder, {"inputs": {NAME: VALUE}, "budget": {"calls": N}, "steps": [STEP, ...]}. Every step has an "id" and exactly one of these keys:" and one line per key.

**Co-owners (one statement).** Co-owners: a second owner who answers differently does not overwrite the earlier answer. The different answer is recorded as a disagreement, and `esoi next` returns the `owners-disagree` act first. The parent intent's owner resolves it with `esoi place INTENT --solution ID --replace --by PARENT_OWNER --apply`; when the parent has no owner, the co-owners agree with `--replace --by NAME --agreed-by Me,Sam` (all of the intent's owners). `esoi place INTENT --show` lists each owner's answer and who decides. Real output with owners `Me;Sam` on `body` and the owner `Boss` on `my-life`: `esoi place body --solution keep-fit --by Me --apply` wrote "body: implements: (empty) -> keep-fit"; `--solution keep-strong --by Sam --apply` said "esoi: body is already placed (it implements keep-fit); Sam's different answer, keep-strong, is recorded, and `esoi next body` shows the disagreement"; `esoi place body --show` listed "Me answered keep-fit", "Sam answered keep-strong" and "the owners disagree: the owner of my-life (Boss) decides with `esoi place body --solution ID --replace --apply --by NAME`"; `--replace --by Sam` said "body was placed on keep-fit by Me, so Sam's different answer, keep-strong, is recorded as a disagreement, not written over it"; `--replace --by Boss --apply` wrote "body: implements: keep-fit -> keep-strong". With no owner on the parent, `--replace --by Me --agreed-by Me,Sam --apply` wrote the replacement, and `--agreed-by Me` alone (not every owner) recorded a disagreement.

**`esoi next --prompt TEXT` is built.** Real output for "walk more" in a project with one intent: "your prompt is taken as the answer to "What's top of mind right now?": 'walk more'. ESOI does not interpret the words; the person holds this choice. The one question: Which of these do you mean? Run the command of the one you mean. Candidates (id, then the exact command): - my-life: My life   esoi next --focus my-life; - find: Find a solution that does this   esoi find 'walk more'; - learn: Learn what a part of ESOI is   esoi learn; - new-intention: Start a new intention   esoi intent add NAME --vision "I am ..." ...; - none: None of these   esoi next --prompt "YOUR WORDS, more specific"". It acts on a clear top candidate and otherwise asks that one question with at most four specification candidates.

**Rollback.** `esoi rollback ID --why TEXT [--by person] [--apply]`: `--by` takes only `person`; with `--by ai` the command prints its usage and does nothing, so an AI cannot roll back and a person answers. An add is undone by retiring the row ("would undo the add of keep-fit (added to my-life by `esoi specs add`): an add is undone by retiring the row, so its history stays"; with `--apply`: "retired solution keep-fit: archived = 2026-12-20: retired; undo the add"). Moves and retires are recorded and undone the same way. A person's change over earlier text is rolled back one step ("would roll back ... prob-not-fit.who_has_it one step back (1 change(s) are recorded for it): now: Me and Sam; back to: Me"). A `specs set` or `specs write` on an empty field, and `specs group`, are not recorded yet: "no change to prob-not-fit.who_has_it is recorded by `esoi` ...; the only history is git".

**Selection and pending builds.** `esoi select SOLUTION` prints one line: "selected implementation of keep-more: simple (source: the code declares it; runs: simple)". After `esoi override keep-more --implementation fancy --why TEXT --by person --apply` it reads "selected implementation of keep-more: fancy (source: the owner's override (person: owner chose it); runs: simple; fancy has no code declared, so the code runs simple instead)", and the override says "recorded. To make it run, add code: `esoi new implementation keep-more fancy --apply` (a dry run without --apply); until then the selection is a pending build, and the code runs simple". `esoi new implementation SOLUTION NAME [--apply]`: "would write evaluation/components/keep_more/impls/fancy.py (a `build` stub) and the implementation keep-more:fancy in esoi/implementations.csv", then "wrote ...". In the fixture the stub existed, so `esoi run keep_more` ran it and failed ("raised NotImplementedError: write the fancy implementation of keep-more"). `esoi run` has a `--fallback` option. A run without `--impl` refuses (exit 2) when the selected implementation is only a stub: "esoi run: the selected implementation fancy has no code. To make it run, its code is only the stub in evaluation/components/keep_more/impls/fancy.py: write it there; `--fallback` runs simple instead". With `--fallback`: "selected fancy has no code; ran simple instead (--fallback)" and the run passed. `esoi run keep_more --impl fancy --record` runs the stub and records the failure ("raised NotImplementedError: write the fancy implementation of keep-more"). The failure is recorded against that implementation: `esoi next keep-more` then says "keep-more (fancy) failed on 2026-12-20T06:13:49 (RuntimeError: 1 of 1 cases failed (C-1); inputs ...). Choose: fix-the-code: ... (`esoi run keep_more --impl fancy --failed`); another-implementation: Switch to simple, the best other implementation that has code ... (`esoi override keep-more --implementation simple --why "fancy failed" --by NAME --apply`); see-the-failure ...; roll-back-the-change ...", with an "Also, recover-first" line.

**Names and ids.** "Keep an artifact current" is not a solution id in this repository: `esoi spec show keep-an-artifact-current` prints "(keep-an-artifact-current is an act `esoi next` returns; it is carried out by specification-writing)". The proposed base solution of that name is a working name only. A problem id keeps the first 8 words of its text: "the id prob-not-fit-at-all-today-and-tomorrow-and keeps the first 8 words of the text; the whole text is the description".

**The metric-form step (16.6).** A metric for a new solution is created by `esoi new metric SOLUTION_ID "TEXT" [--apply]` (a dry run unless `--apply`) or by `esoi specs add INTENT metric "TEXT" --solution ID --apply`. Real output of `esoi new metric keep-fit "Share of walks done"`: "would add (add --apply to write) metric metric-keep-fit to my-life: Share of walks done", "would write the cases file evaluation/components/keep_fit/cases.csv (header only: the cases are yours to write) and link keep-fit to metric-keep-fit", then "next: fill what only the owner knows: `esoi specs set metric-keep-fit formula "[(MEASURING_SOLUTION_ID, 1.0)]" --by person` (the measuring solutions and their weights), and the cases in the cases file; `esoi next keep-fit` names each empty field"; with `--apply` it wrote both. `esoi next SOLUTION` names the missing metric through the `form-metric` act. Built: once a solution has a problem and an ideal linked and its `purpose` and `approach` written, `esoi next SOLUTION` returns the `form-metric` act: "keep-fit has no metric, so nothing can say whether an implementation of it is better. Create one: `esoi specs add my-life metric "WHAT THE METRIC MEASURES, as a share or a count" --solution keep-fit` shows what would be written (add --apply to write it, with the cases file evaluation/components/keep_fit/cases.csv, header only) ... Who writes the cases: the owner of the intent my-life (or whoever ran `esoi new solution keep-fit`); ... a case is {"id": "C-1", "kind": "run", "args": {}, "expect": {}} ... and `esoi labels COMPONENT` lets a person review them." With `--apply` it wrote "metric metric-share-of-walks-done" and the header-only cases file, and the next act named the next empty field ("measures_of_success"). Not built: choosing the measuring solutions and the weights, and writing the cases (the owner or an AI writes them); before the problem is linked the act is `add-problem`.

**A flow pause is a pending act.** A `pause` step writes an open act for the person it names, or for the intent's owner when it names none. With `"role": "Sam"`: "flow of roles: outcome waiting-for-person (ok: Does Sam accept this?)", then "open act a-4ea973d89a for Sam: `esoi pending --person Sam` lists it"; `esoi pending --person Sam` prints "a-4ea973d89a  open  roles: Does Sam accept this?  (choices: TEXT)", `--json` carries the command "esoi run-flow roles --answer ok=TEXT --apply", and `esoi pending --person Me` says "nothing is open for this person". An unknown key is rejected (exit 2): "esoi: step ok: a pause step has no key 'who'; the keys it has are as, choices, id, pause, question, role, show", followed by the grammar. A loop limit is an open act for the owner: "flow of roles: outcome limit-reached (again: the rule `n > 99` was not met after 2 iteration(s); the owner is asked: `esoi run-flow roles --answer again=continue|stop --apply`)" (exit 1), `esoi pending --person Me` lists "the rule `n > 99` was not met after 2 iteration(s): go on (up to twice the limit) or stop here?  (choices: continue, stop)", and `esoi run-flow roles --apply --answer again=stop` ends "outcome done" with "loop again: accepted by the owner after 2 iteration(s)".

**Budget-out needs a model call.** With no `ESOI_ASK_MODEL` set a real run prints why the cap cannot stop it and names the way to see the stop: "no model arm is set, so no model call is made and the cap cannot stop this run; to see the stop use --simulate-calls, or set ESOI_ASK_MODEL", then waits for a person at the `ask_model` step. `--simulate-calls` answers each model call with a free placeholder and shows the stop: "flow of cap: outcome budget-out (ask: the next call would pass the cap of 0 call(s)) [simulated]".

**Which failures are recorded.** A run of an implementation that is not the selected one is recorded as a failure only when it raises. Failing cases are a measured result: `esoi run greet_a_person --impl shout --record` printed "component greet_a_person / shout: 1/2 passed (dev 1/2, held-out 0/0) ..." and "recorded in evaluation/components/results.csv", and `esoi next greet-a-person` then showed no recover act (the results line reads "Also, results: recorded results of greet_a_person: live 2/2 (selected), shout 1/2"). A failed run of the selected implementation, or a stub that raises, is the case that produces the recover choices (see the pass 11 text).

**s23: live and greet.** In the `esoi init` project the leaderboard, `esoi select`, `esoi cascade` and `esoi next greet-a-person` agree. The leaderboard says "greet_a_person (selected: live)". `esoi select`, `esoi cascade` and `esoi next` (in its "Also, decide:" line) print "selected implementation of greet-a-person: live (source: the metric's leader; runs: greet; live is code in evaluation/components/greet_a_person/impls/live.py (measured, not declared with `@implementation`), so a call to the solution runs greet instead; declare it to make it run)". So the metric's leader is `live`, and a call runs `greet` until `live` is declared.

**Owners away, deferral, pending.** `esoi away OWNER --intent ID --until DATE --stand-in NAME --why TEXT --apply`: "recorded: Pat is away from solo until 2027-01-01; Lee covers". The stand-in need not be an owner of the intent, and the command says so: "Lee is not an owner of solo; the acts for Pat go to Lee until 2027-06-01 (a stand-in need not be an owner)". Then `esoi next solo --person Lee` says "every owner of Solo is away (Pat until 2027-01-01), so the act goes to the stand-in recorded for it: Lee, who is the stand-in", and `esoi pending --person Lee` lists the act. `esoi defer ACT --person KEY --until DATE --why TEXT` works only for an act that `esoi next --person KEY` showed: "esoi: no open act 'a-nothing' for Me: an act is recorded for a person only when `esoi next --person KEY` shows it (`esoi next` without --person records nothing), and `esoi pending --person Me` lists what is open for that key".

**Specifications and material.** `esoi import INTENT --from FILE --items [--marker TEXT]` takes only the list items, short ones too, and says that the rest of the document was not taken. `esoi specs group INTENT_A INTENT_B ... --under PARENT [--apply]` moves up to three intents into the parent's folder: "would move (add --apply to write) 2 intent(s) under parent: alpha: esoi/alpha -> esoi/parent/alpha". `esoi retire ID` lists dangling links in its preview: "still listed by keep-fit in problem_ids: `esoi specs set keep-fit problem_ids "LIST WITHOUT prob-a-problem-that-will-be-retired-soon" --by person`, or merge instead with `esoi retire ... --into OTHER --why TEXT --apply`". `esoi labels COMPONENT` needs a component that has cases: given the metric id, the solution id or the component name of a metric whose cases file is header-only, it says "esoi: 'keep_fit' is not a component with cases; the components with cases are: none (a metric gets cases with `esoi specs add INTENT metric ... --solution ID --apply`)".

## Built since pass 12 (each run in a fresh folder with `--config` the fixture; score unchanged: 23 of 28)

- **Field disagreements: `esoi disagree ID [FIELD] [--answer TEXT] [--by NAME] [--apply]`.** A different answer on a field of a specification (a placement is `esoi place`) is held beside the written one and never written over it. From an owner it is a proposal: `esoi next INTENT` returns the act, and it is resolved with `esoi specs set ID FIELD TEXT --by NAME --confirm`; when the parent intent lists no owner, `--agreed-by A,B` must name the co-owners, and one owner's `--confirm` alone is refused (exit 2) while another's text differs. From anyone else it is a dissent ("Zed is not an owner of my-life (Me, Sam), so it is not binding and nothing waits for it"). Both are shown under the field on SPECS.md and by `esoi disagree ID` ("Sam (an owner) answers differently, not decided yet: Matters less"), and stay until the one who gave them agrees: the same command with the written text as `--answer`. After a decision by the parent's owner a differing text is still listed ("still answers differently"). It sits next to the placement disagreement: a placement is resolved with `esoi place ... --replace --by PARENT_OWNER`. Names are not verified.
- **`esoi intent add` in a project with specification files and no intent** works: with an empty `esoi/problems.csv` present, `esoi intent add "First" --vision "I am first." --owner Me --by person --apply` wrote "the intent first in <fixture>/esoi (the project's first intent, so its top intent; recorded in human_written_fields: the words are the owner's)", and `esoi next` then returned "Next act: the intent has no specifications yet".
- **`esoi new metric "ONE-LINER" [--apply]`** defaults to the project's one solution: with one solution (`keep-fit`) it wrote "metric metric-keep-fit to my-life: Share of walks done". With two solutions the text is read as a solution id: "esoi: 'Another' is not a solution here; `esoi new metric SOLUTION_ID "WHAT IT MEASURES" [--apply]`" (exit 2).
- **A budget-out ends with the next step.** With a model arm set (`ESOI_ASK_MODEL`) and a cap of 2 calls on a loop of model calls: "flow of flo: outcome budget-out (ask: the next call would pass the cap of 2 call(s))", then "next: raise the cap: `esoi run-flow flo --budget calls=3 --apply`, or accept where it stands: `esoi accept flo --why TEXT --by NAME --apply`" (exit 0).
- **`run-flow --answer STEP=VALUE` with a value that is not in the choices** (see "Built since pass 13") now ends "outcome invalid-answer" and exits 2.
- **`--explain-budget` counts loop bodies by `--max-iterations`.** For a loop of up to 3 iterations with one model call in the body: the default and `--max-iterations 1` print "total: 1 model call(s) when every loop body runs once; with calls=2 the run completes", and `--max-iterations 3` prints "model call 1 of the cap", "model call 2 of the cap", "model call 3 of the cap  <- a run with calls=2 stops BEFORE this step (budget-out)" and "total: 3 model call(s) when every loop body runs once; with calls=2 the run stops at call 3". With no model arm it says "no model calls are made here, so no cap can stop the run: a person answers every judgment (set ESOI_ASK_MODEL, or run with --simulate-calls to see a cap stop)".
- **`esoi next` with no subject** returns the top intent's act: for this repository it prints "Next milestone (1 of 1) of solution "Apply the framework" (apply-framework)" (read only); for a project with one intent, that intent; with none, the entry act; with several parent-less intents, the `choose-intent` act.

## Built since pass 13 (each run in a fresh folder with `--config` the fixture; score unchanged: 23 of 28)

**Where the walk stopped.** The direct score is 23 of 28 development scenarios (each walker's checks are run in a fresh copy of the start state, and the metric now ignores cached results); the reserve set is 0 of 6, not built. The five that still fail lack this:
- s07: a command to write a metric's formula and weights from the measuring solutions (`esoi next` names the empty `formula`, and `esoi specs set metric-ID formula "[(MEASURING_SOLUTION_ID, 1.0)]" --by person` writes text, but no command picks the measuring solutions or checks the weights).
- s10: who may stand in for an absent owner versus acts only the owner may answer. The walkers judge owner-only acts, and a stand-in is offered only the choice `done`.
- s20: field disagreements. `esoi disagree` holds a second owner's answer beside the written one, and a walker's check of the whole resolution did not pass.
- s21: a budget stop needs a model call. With no model arm a run waits for a person, so the cap never stops it; `--simulate-calls` shows the stop.
- s23: a selection with no declared code. The selection (`esoi select`) says which implementation the metric prefers and which one runs, and the walkers expected one answer.

- **A pause answer that is not a choice is invalid.** For a pause with `"choices": [{"id": "yes"}, {"id": "no"}]`, `esoi run-flow pick --apply --answer pick=maybe` prints "flow of pick: outcome invalid-answer (pick: 'maybe' is not one of the choices: yes, no (`esoi run-flow pick --answer pick=CHOICE --apply`))" and exits 2; the answer is not kept, a plain run still waits ("outcome waiting-for-person", "answer yes: `esoi run-flow pick --answer pick=yes --apply`"), and `--answer pick=yes` ends "outcome done".
- **`esoi specs set ID FIELD TEXT --by NAME --confirm` has one rule: the parent intent's owner decides; with no parent owner the co-owners agree and one of them decides.** With the parent `parent` owned by Boss and `kid` owned by Me and Sam: `--by Sam` says "'Sam' does not decide here: the owner of parent decides (Boss)" (exit 2), `--by Zed` says the same, and `--by Boss` wrote the value. With a parent that lists no owner: `--by Zed` says "'Zed' does not decide here: parent lists no owner, so the co-owners decide (Me, Sam)" (exit 2), and `--by Me` wrote it.
- **`esoi new metric X "TEXT"` after `esoi new solution X`** exits 0 and says "metric-keep-more exists (created by `esoi new solution`): set its text with `esoi specs set metric-keep-more purpose "Share done" --by person`, then `esoi next keep-more` names the formula and the cases". `esoi new solution keep-more --apply` writes `evaluation/components/keep_more/cases.json` (with `__init__.py` and `score.py`), and `esoi specs add INTENT metric ... --solution keep-more` reuses it: "the cases file evaluation/components/keep_more/cases.json already exists (nothing is written over it) and link keep-more to metric-another-measure". In a project with no package (`esoi init --no-example`) the cases file that `new metric` writes is the header-only `cases.csv`. Once `purpose`, `approach` and the links are written, `esoi next keep-more` offers the metric's next empty field: "metric-keep-more measures keep-more and its formula is still empty: the measuring solutions it applies and their weights, written [(measuring-solution-id, weight), ...]. Write it with `esoi specs set metric-keep-more formula "TEXT" --by person`, then `esoi next keep-more` again; the cases are written in evaluation/components/keep_more/ (`esoi labels` reviews them)."
- **Recover choices after a failed selected implementation** (`esoi next keep-more --json`, act kind `recover`): "fix-the-code: Fix the code of the implementation that failed, then rerun only the failed cases" (`esoi run keep_more --impl fancy --failed`); "another-implementation: Switch to simple, the leaderboard's best with code (not measured yet) (this records the owner's selection; the code then runs simple; `esoi select` only reports) (owner only)" (`esoi override keep-more --implementation simple --why "fancy failed" --by NAME --apply`); "see-the-failure: See the last failure and its inputs" (`esoi next keep-more --json`); "roll-back-the-change: If a change to its specification caused it, put the field back (a person decides)" (`esoi rollback keep-more --why "WHY" --apply`); and "ask-owner: Ask the owner (owner only)" (`esoi defer ACT_ID --person KEY --until YYYY-MM-DD --why "asked the owner about keep-more"`). The owner-only choices carry `owner_only: true` in the JSON and "(owner only)" in the label.
- **Owner-only refusal, as run.** The act recorded for the owner (Boss, via `esoi next keep-more --person Boss --focus keep-more`) listed all five choices. `esoi reply --person Zed --act ID --choice another-implementation` was refused as "esoi: Zed has no act 'a-bd290cb1f8'; `esoi pending --person Zed` lists them" (exit 2): a non-owner does not hold the act, so the refusal does not name the owner. With the owner away and Lee as stand-in, Lee's act offered only the choice `done`, and `--choice another-implementation` was refused: "esoi: 'another-implementation' is not a choice of this act; the choices are: done". A refusal that names the owner was not produced.
- **`esoi next` caps the "Also" block at 4 lines.** With more, the last line is "Also, more: 1 more lines about keep-more: `esoi next keep-more --all` shows them" (the form `esoi next ID --all`).
- **Exit codes.** A successful `esoi specs set ... --confirm` exited 0 here.

## Diverse perspectives and samples (proposed)

Status: **proposed**, not built. Today a tier's `perspective` takes one value. The list, the pair expansion and coverage-chosen sets below are proposed and not built.

1. **A set of perspectives.** A tier's `perspective=` may take a set: an explicit list now, chosen by perspective coverage later (a decision item for the author).
2. **Pairs.** The parts still to measure become (case, perspective) pairs. Each pair's result is recorded separately, and the results are combined through the weighing solution (`weighing-metric-parts`): code shares weight equally among siblings, and the model never writes a weight. The `holder` may differ per perspective.
3. **Samples.** A sample is built by applying a case-writing solution once per perspective, with the per-item perspective label assigned by the caller and not by the model. It is checked by Measure perspective coverage (`measure-perspective-coverage`: the perspectives that bear on what is measured, divided into those that contributed or were named as missing). Open question for the author: whether to add a small distinctness measure, so that items written from different perspectives are not near-duplicates.

### Handed to AHOHS

How the pairs are grouped into calls, which model or holder runs each group, escalation, cost caps, and comparing strategies are decided by AHOHS and are not specified by ESOI. Nothing is assumed about what AHOHS already has; these are questions to AHOHS.
- **Grouping:** one batched call told to take a different specific perspective per item, one call per perspective, or one agent per case?
- **Who runs each group:** which model or holder runs each group?
- **Near-duplicates:** how are items that collapse into near-duplicates found, and how are they escalated (for example to a different model or holder)?
- **Cost caps:** what caps apply per call, per group and per run?
- **Comparing strategies:** are strategies compared by coverage and distinctness per unit of cost?

What ESOI gives AHOHS: the (case, perspective) pairs, the perspective labels, the measures (perspective coverage, and a distinctness measure if the author adds one), and the value-of-information rule. Its wording is in the specification `epistemology:value-of-information` (SKILL.md does not contain that phrase): "Data is enough when collecting more would cost more than the loss expected from deciding wrongly", with the stakes derived from the priority of the ideals the decision serves; the principle behind it is "A measurement is worth running only when what it could change in the decision is worth more than it costs" (`principles/field_examples.md`, citing Howard, Information Value Theory, 1966).

What ESOI expects back: the result per pair, the holder that produced it, and the cost.

## Placement of intents (proposed)

(In this section "actor" is the specifications' word; proposed: end user.)

Status: **proposed**, not decided, nothing built. This resolves the S28 block that scenario 1 met.

1. **The gap.** A project or repository has one top intent with a known solution interface it implements, and it should tie to the owner's life intent (the integrated self), with the product helping across environments. Today there is no assurance of that. Joshua states that many ESOI projects on the dev server, inside and outside the author's organization, do not tie up to anyone's integrated self; not checked. The mechanism that exists is the top intent's `implements`, which S28 lets be empty or name another project's solution as `@project_id/solution_id` (optionally `:implementation`); S29 says such references are "listed in the local ESOI index, not read here". Nothing requires the field, and nothing reads the referenced project.
2. **Unplaced intents (Joshua's ruling).** Intents can still be created without a known place, and then be tracked for moving into the right place when possible. Not everything is perfect to start, and the structure stays flexible to the human and AI thinking process. Draft: an intent has a placement. **Placed**: it implements a solution of a parent intent, or it is a project's single top intent with the interface it implements. **Unplaced**: tracked until placed.
3. **What S28 checks today** (read from `structure_check/rules/intents.py`). One row per `intent.csv`, a unique `intent_id`, every field of the intent template filled. A top intent is a root: `implements` empty, or `@project_id/solution_id[:implementation]` of another project. Every intent below the top is a sub-intent: its folder is named by its `intent_id`; its `implements` names an implementation of a solution of its parent; that implementation names it back in `sub_intent`; and it states `opportunities`. A second intent in a subfolder is a sub-intent, so with an empty `implements` it fails (`implements '', which is not an implementation specification`) and needs `opportunities`. The rule has no waiver check.
4. **What would change.** An unplaced subfolder intent is an S28 advisory (built), a tracked state and not an error. `esoi next` offers "place this intent" as an act for it. The act applies a solution to find or create the right place: Find an applicable solution, extended to find parents (today it finds solutions, not intents). Who does it: the actor. Who confirms: the intent owner. The placement is recorded on the intent (template wording below).
5. **Scenario 1.** A new intention is created unplaced, and so is each Life Design intent after the first (the first is the project's top intent); the Specify loop (16.3) places them. Today S28 reports them as an advisory until they are placed with `esoi place`. In the interim the intent owner, through the actor, either keeps the S28 advisory (`esoi next INTENT_ID` asks which solution it helps carry out) or places the intent now with `esoi place CHILD --solution ID --apply`.

## Open design questions: reuse across projects, environments and organizations

Status: **open**; Joshua is unsure, and nothing here is decided. A recommendation is given per question, with a one-line why.

1. **Can a solution or implementation be reused across projects and environments?** Across projects, a reference does part of it today (below). Across environments, only where the repository path or URL named in the configuration resolves there. Recommendation: yes, by reference and never by copy, because one source of truth is what rule S53 already protects.
2. **Should AHOHS or the task runner consider solutions across projects, across environments, and publicly shared ones?** Recommendation: yes, as a scope of Find an applicable solution, because that interface already has a `scope` parameter (libraries and intents).
3. **Is there an order of preference?** Recommendation: the own project, then the owner's other intents, then the organization, then public, because the nearest ownership is the most trusted and the selection cascades also take the nearest layer first. Unknown: whether public solutions need a mark of trust.
4. **Boundary scoping, such as organizations.** An organization is itself an intent with an intent owner, so scope follows the intent hierarchy and ownership. Recommendation: scope is an intent subtree plus the owner's relations, because it adds no new concept.
5. **What exists today** (read from `structure/library_adoption/resolve.py` and the selection code): a row's `adopts` or `specializes` cell `@<library>/<solution>` is resolved through `[adopts.<library>]` in the configuration (a repository path, optionally a URL), with the library read by the same loader and nothing copied; an adoption chain is followed to its root row (at most eight hops); `esoi projects` keeps a local index of where ESOI is applied on one machine; the assembler's selection reads its own scope first and then each parent's defaults. Applied rows carry `version_policy` (`latest` or `pinned:<version>`).
6. **Unknown.** How environments (a dev machine, a production machine) are named; access and permission across organizations; trust and versioning of public solutions; and what AHOHS and the task runner do across projects today (not read).

### Unplaced specifications and regrouping (proposed)

Status: **proposed**, extending the placement proposal above (no new concept). A legitimate process: a person or AI creates a group of intents for a project to brainstorm first, and finds the structure afterwards; or even a set of solutions, problems and ideals that go into not-yet-known intents. The grouping may evolve over time. So placement is not only for intents. Unplaced specifications (a problem, ideal or solution with no intent yet, or an intent with no parent) need a home and a tracked state. Regrouping later (moving specifications between intents, splitting or merging intents, finding a project's single top intent and the interface it implements) is a normal act, not a failure.

1. **Where an unplaced specification lives today** (read from the layout, the rules and `besidecode.py`). Every specification is a row in a file of an intent folder (`intent.csv` and five files). The layout has no place for a specification outside an intent. No rule checks a specification outside an intent. The nearest home is the older two-level layout (specification files in the structure folder with no `intent.csv`), which is still loaded as before (`esoi intent migrate` converts it).
2. **What is built today.** `esoi specs place` and `esoi specs gather` move specification rows between the structure folder and the folders beside the code. They change where a row is kept, not which intent holds it: "a row never moves out of its intent". `esoi specs set` changes a field of a row by id. `rowedit.py` has `add_row` and `remove_row` as functions. `esoi specs move ID --to INTENT` moves a row between intents (built); no command splits or merges intents.
3. **Proposed home.** An unplaced specification lives in a holding intent: an intent whose placement (the field above) says `unplaced`. The specification's placement then follows its intent's, so the Placement field is reused and no new field is needed.
4. **Who places and regroups.** The actor proposes by applying Find an applicable solution extended to parents (for an intent) and to intents (for a problem, ideal or solution); the intent owner confirms. `esoi next` offers "place this" for an unplaced intent or specification and "regroup" for a group whose structure has changed. Each is a solution applied, not built.
5. **Tying a brainstorm group to the project's top intent later.** Either each group intent is placed with `esoi place CHILD --solution ID --apply` onto a solution of the top intent (the Specify loop, 16.3, runs it), or one of the group becomes the top intent, which then implements the interface it was found to serve (`@project/solution` of the owner's integrated self, or empty for a root).
6. **Built and proposed, in short.** Built: moving rows between the structure folder and the folders beside code. Built: the holding intent (`esoi intent add --unplaced`), the act "place this" (`esoi next CHILD`, `esoi place`) and moving rows between intents (`esoi specs move`). Proposed: the act "regroup", and splitting and merging intents.

Scenarios the flow must cover: there are 28 (s01 to s28; the blind walks hold the full list). Named in these pages: s01, a person with no intent asks for help designing their life (the "No intent yet" section); s27, brainstorm a group of intents for a project and structure it later; s28, specifications with no intent yet are grouped and moved as understanding grows.

## Life Design: a draft solution and the product's flow (proposed)

Status: **specified, not built**. Life Design is in ESOI, translated from the product's life design flow into ESOI and then back. The solution `specify-integrated-self` and its implementation `life-design-flow` now exist in the specifications (neither is selected, and there is no code); the rest of this section is a reading of them against the product's flow. Nothing in the product is changed.

### The solution, as now specified (`specify-integrated-self`, display name Specify an integrated self)

- **Name:** Specify an integrated self.
- **Purpose:** Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.
- **Approach (one line):** Start from what they would say at the end of their life, gather everything they want and must do, propose a coherent few top intents that cover it, and let them reshape and confirm.
- **Application question:** At the end of your life, what is one thing you could say to remind yourself that you're satisfied with the life you lived? (the product's own first question; the input is `end_statement`.)
- **Parameters:** `owner` (whose meaning is represented, the person); `suggestion_count` (the target number of top intents, about four; the product allows more and reminds gently at five or more); proposed, not in the specification: `max_reshaping_rounds` (3; at the limit the actor asks whether to continue).
- **Inputs:** `end_statement` (the person's answer); `everything` (everything they want to do in their life and must do in a day or year, one item per line); `existing_intents` (those already kept); `feedback` (optional, how to change the proposals).
- **Outputs:** `top_intents` (each a name and a vision statement; every item of `everything` is covered by at least one intent, or left out on purpose).
- **Effects (as specified):** the AI suggests the top-level intents (names and vision statements) from the person's answers; the person confirms each one, keeping, cutting or rewording it; only then is each confirmed intent created, in one batch, by Hold intent specifications (`intent-registry`) as the writer. A name already kept is updated and not duplicated. The first created intent is the project's top intent and the others are subfolder intents.
- **Measures of success (draft):** foundational: Measure intent fidelity (`measure-intent-fidelity`), Intent owner value efficiency (`measure-intent-owner-value-efficiency`, the person's time to a confirmed set) and Measure application effort (`measure-adoption-effort`). Its own: the share of the person's items covered, and the share of proposed intents the person keeps.
- **Milestone (draft):** one real owner completes it and keeps the set; then thirty simulated owners (as the specification of Start where the owner is states for the entry).
- **Out of scope:** what happens after the intents exist (the Specify loop for each intent); placing existing work under the intents; the first piece of work.
- **Implementation (one):** derived from the product's life design flow, below.

### What the product's flow does, step by step, in ESOI terms

Read from the product's own guide for life design and from its backend and frontend code. The product's files, functions and ids are not named here, because this repository holds no code of an adopter (see the repository rules).
1. **Open.** A card "Redesign your life" with Start, a Life Design button above the quest list, Settings, or right after sign-up. A warning screen shows the steps; Begin starts, Not now leaves and is respected. In ESOI this is the entry, not a Specify step.
2. **Question 1, start at the end.** One answer, `end_statement`. The person's own words: an owner input.
3. **Question 2, start with everything.** The person lists what they want to do and must do, one item per line, typed or dictated. `everything`: an owner input.
4. **Question 3, suggestion.** The AI proposes about four top intents, each with a name and a vision statement, covering every item, and not repeating intents already kept. This is Brainstorm specifications for intents: one-liners, proposed from the person's words, persisting nothing until accepted.
5. **Reshaping.** The person renames, rewrites, removes or adds intents; the product's "Refine intents" button asks the AI to rewrite only the intents that need it, following the person's feedback, typed or spoken. In ESOI this is not a separate solution (it is not in the specifications): it is the reshaping step of `specify-integrated-self`, which takes the optional input `feedback`. This is the owner input at the end of an iteration, and the loop repeats until the person confirms; the product states no maximum, and ESOI proposes a maximum of 3 rounds, then asks whether to continue.
6. **Create my intents.** The confirmed intents are created in one batch when the person accepts them (in the product the person's accept creates them). In ESOI this is the confirm step before the write, with `intent-registry` as the writer, and each intent is a subfolder intent.
7. **Place your existing quests.** The AI suggests where each existing quest belongs, with a reason; the person changes any and confirms; nothing moves until then. This is product-specific (quests are the product's work items). It is outside the draft solution.
8. **Start your first quest,** for a person with none. Product-specific onboarding, also outside it.
9. **Saving and resuming.** Answers save as the person goes in the person's stored preferences (the two answers, the current step, whether it was completed and whether the card was dismissed), with no history; the person returns to the step they left.

### The vice versa: what the product's flow would change to follow the ESOI solutions (a list only)

- The product's three questions become the inputs of the solution, and the product calls the solution instead of owning its own copy of the prompts.
- The suggestion step follows Brainstorm specifications: one-liners marked reused, applied or new.
- Reshaping follows the owner-input step with a stated stopping rule and a maximum number of rounds.
- Proposed, not built: the answers are kept as inputs with hashes, so a changed answer resumes at the first changed step; the product keeps the raw answers only.
- The product's intent fields (`name`, `vision_statement`) already match ESOI's; the mapping between the product's intents and `intent.csv` rows is a decision.
- Placing existing quests and starting the first quest stay product-specific and are separate from this solution.

### What was not found or not read

- No ESOI specification of the life design flow exists in the product's specifications. The nearest is the product's specification for holding life intents and their placements, which is a store and not this flow.
- The frontend screens, the frontend's specifications and a life design prototype page were not read beyond its header. The step list comes from the product's own guide and the backend code, not from running the app.
- The `@life-design` library that the top intent refers to is not in this repository or read here.

## In one paragraph

A person or an AI asks what to do next. The answer is a solution to apply, shown as a form. Applying it means finding it, putting it into the intent as an applied row, calling it with its parameters and inputs, selecting an implementation, running it (or returning the kept output), and putting the output where it belongs. Writing specifications is not a second flow beside this one. It is what runs inside the call: when the next focus is "specify", the form returned is the solution Write specifications (parameter `specification_type`), it is applied through the same steps as any solution, and the implementation selected for it is the Specify loop. Each step of that loop (Brainstorm specifications, Find an applicable solution, Apply a solution, Write specifications, owner input) is itself applied through the same steps, so the general flow is called again from inside it. In the diagram below, part 2 is the expansion of step 16, "run the implementation", numbered 16.1 and on.

## The code flow

### What runs today

Each line is `file::function`, indented under the function that calls it, in the order the calls happen. Paths are under `implementations/python/esoi/`.

```
esoi next [subject]
optimization/commands.py::run_next
  (--target / --met)  keep_metric_record/next_milestone.py::set_field    (sets a milestone field, returns)
  (--work / --artifacts)  next_milestone.py::write_work                  (writes the latest work, returns)
  next_milestone.py::run_cli
    next_milestone.py::resolve                       solution | intent | milestone id | error
    if a solution:
      next_milestone.py::next_of
        next_milestone.py::entry                     (a structured milestone)
          next_milestone.py::work_fields
          next_milestone.py::act_for
            next_milestone.py::act_for_tier          (a tier of a metric: first tier with no passing result;
                                                      reads pass or fail per tier only, never chooses among kinds of work)
        next_milestone.py::prose_entry               (instead of entry, when milestones are still prose)
      next_milestone.py::descend                     (into the intents that implement it; calls next_of again)
    if a milestone id:
      next_milestone.py::milestone_result            (calls entry)
    if an intent:
      next_milestone.py::for_intent
        next_milestone.py::containing_solution, next_of      ("Informs priorities")
        next_milestone.py::next_of per own solution, order
        next_milestone.py::descend
    next_milestone.py::render                        (text) or json.dumps (--json)
```

```
esoi.run(id, input)
__init__.py::run
  runtime/assemble_by_name/entry.py::run
    runtime/implementation_selection/call_context.py::framework        (once per call; the layer passed, else the project's, else the author's)
      call_context.py::resolve
        runtime/implementation_selection/declare.py::resolve("interpret-philosophy")
          selection_cascade.py::choose                                 (the five-layer cascade, used here)
        standards/interpret_philosophy/interface.py::JudgedMerge.interpret    (with a person's layer only)
          runtime/reuse_outputs/reuse.py::call                         (the merge decision is kept; REUSE IS CALLED HERE)
    runtime/assemble_by_name/target_lookup.py::locate                  (via entry.py::prepare)
    runtime/assemble_by_name/target_lookup.py::declared
    if the declared interface is a function:
      entry.py::run_function
        declare.py::resolve -> selection_cascade.py::choose            (five layers)
        entry.py::call_entry                                           (calls the arm with the input)
    else:
      entry.py::interface_handle
        entry.py::build_handle
          assemble.py::Assembler.pending_needs, seat_blockers.py::blockers     (raises Pending if something is missing)
          build_parts.py::assemble
            assemble.py::Assembler.pick -> cascade_layers.py::layers   (explicit name, consumer selections, selection environ,
                                                                       lock, scope default, parent defaults; a different
                                                                       cascade from selection_cascade.choose)
            build_parts.py::construct                                  (builds the arm)
      entry.py::entry_answer
        entry.py::call_entry                                           (calls the arm's entry method with the input)
          THE ARM RUNS
            standards/apply_philosophy/interface.py::ModelJudge.apply
              runtime/reuse_outputs/reuse.py::call                     (the judgement is kept; REUSE IS CALLED HERE)
            any other arm: nothing calls reuse_outputs; no output is kept
```

Two facts the tree shows. `run` never calls `reuse_outputs`; only two arms do. And `run` takes `input` only: no applied row, no parameter values and no target intent reach it.

### What the designed flow would run

Python style; every line is a real function (same names as above, or in `find_applicable.py`, `applied.py`, `rowedit.py`, `reuse.py`) or a stub with a comment saying so.

```python
next_step = understand_next_focus(recipient, intent)       # specified (`understand-next-focus`); not built as a form; today next_milestone.run_cli
# when the subject is a solution with a metric that has results:
to_apply = advance_a_solution(solution, metric_results)  # PROPOSED, not built (working name, specified nowhere yet)
#   returns the next action: the solution chosen to be applied next, with its parameters and inputs. Examples of which solution might be chosen, not named actions:
#   the solution that runs the next tier | Write implementations with the current best as input |
#   Write implementations with another implementation as input | Write implementations with no input (create) |
#   the metric-forming solution with the current metric and its results as input (labeling included, open design)
#   switching the selected implementation is NOT a candidate: it is automatic by metric (esoi select --promote)
#   forecasts = approach_choice(...)                      # Choose approaches by likelihood: specified, no code found calling it from next
#   stop = explore_or_improve(...)                        # Explore alternatives' stopping rule: specified
#   to_apply = max(candidates, key=expected_progress_per_resource)   # PROPOSED
#   anything that changes the solution's own specification is handed off to another solution   # PROPOSED
# next_step is the form: solution, application_question, inputs with prompts, parameters,
# context from the connected specifications, ordered candidates     # not built

def apply(solution, intent, parameters, inputs, target_intent):
    if choosing_whether_to_use_an_existing_solution(next_step):    # not built
        candidates = find_applicable.find(entries, purpose, approach, problems, ideals, count, scope)   # hook exists, no finder ships
    row = applied.apply_solution(row, lookup, scope, containing_parameters)   # exists: reads the origin, checks bindings
    write_applied_row(intent, row)                                 # not built
    steps_to_redo = first_changed_step(flow, recorded_input_hashes, current_input_hashes)   # decided, not built
    #   walk the steps in order; the first input-hash mismatch is the next part to change;
    #   steps before it are skipped; steps after it are redone only if their input hash changed
    choice = selection_cascade.choose(solution.id)                 # exists (function solutions); interface solutions use cascade_layers.layers
    version = reuse.version_of(arm_class)                          # exists
    key_inputs = hash_of(inputs, upstream_output_hashes)           # decided, not built; today the key uses the whole inputs
    kept = reuse.lookup(solution.id, key_inputs, parameters, version, keep)   # function exists; today only two arms call it, the flow calling it is designed, not built
    if kept["reused"] and solution.id not in steps_to_redo:
        output = kept["outputs"]
    else:
        output = entry.run(solution.id, inputs, framework=layer)   # exists; passing parameters and target_intent is not built
        reuse.record(solution.id, key_inputs, parameters, version, output)    # function exists; designed to be called by the flow, today only by two arms
        if hash_of(output) == recorded_output_hash:                # decided, not built: early cutoff
            return output                                          # nothing downstream is redone
    if solution.output_kind == "specification":                   # not built (the call has no target)
        rowedit.set_fields(config, spec_id, changes, by="ai")      # exists, reached by id; never overwrites a field a person wrote
    return output                                                  # a value output goes to the caller

# Writing specifications is this same apply(), reached recursively.
next_step = understand_next_focus(recipient, intent)       # "specify": the form is Write specifications(specification_type)
apply(WRITE_SPECIFICATIONS, intent, {"specification_type": "solutions"}, inputs, intent)
    # entry.run selects the implementation: the Specify loop                       # decided, not built (today the selected arm is rate-and-rewrite)
    def specify_loop(intent, specification_type):
        candidates = apply(BRAINSTORM_SPECIFICATIONS, intent, {"specification_type": specification_type}, ...)   # one-liners; proposing not built
        # each measure of success becomes purposes; metric solutions are found by purpose WITHIN the measuring solution class
        # (not built); a purpose with no match creates a specialization of that class (proposed)
        for candidate in candidates:                               # solutions only
            apply(FIND_APPLICABLE_SOLUTION, intent, {}, {"purpose": candidate.purpose, "within_class": required_class}, intent)   # no finder ships; within_class not built (proposed)
            # no match: apply(WRITE_SPECIFICATIONS, intent, {"required_class": required_class}, ...) writes `specializes` (proposed, not built)
            apply(APPLY_SOLUTION, intent, {}, {"solution": found, "intent": intent}, intent)       # check exists, writer not built
        apply(OWNER_INPUT, intent, {}, candidates, intent)         # 16.4: decided, not built; default is feedback at the end of each iteration
        apply(WRITE_SPECIFICATIONS_FIELDS, intent, ..., target_intent=intent)    # 16.5: helpers exist (RateAndRewrite), the writer is rowedit.set_fields
        apply(FORM_AUTHORITATIVE_METRIC, intent, ...)              # 16.6: decided, not built; calls BRAINSTORM, find, apply, weighing; accepted only if of the measuring solution class and its measures pass (proposed)
        apply(OWNER_INPUT, intent, {}, written_specifications, intent)   # 16.7: owner input on the full specifications; decided, not built
        # 16.8: repeat until a pass changes nothing, using first_changed_step     # decided, not built
```

## The whole flow at a glance

Part 1 is the general flow. Part 2 is what runs inside step 16.

```
PART 1  GENERAL FLOW                                             STATUS                    KEPT
 1  esoi next: ask what to do                                    exists                    no
 2  find the subject (solution, intent, milestone id)            exists                    no
 3  find the next milestone                                      exists                    no
 4  find the next measurement toward it                          exists                    no
 4a decide the next action from the metric's results (Advance a solution, working name)  PROPOSED, not built   yes, forecasts (not built)  CHAIN
 5  show it (all esoi next returns today)                        exists                    no
 6  Understand next focus as the top solution                    specified, not built      no
 7  next solution as a form (question, inputs, parameters)       specified, not built      no
 8  context: connected specifications, measures of success       specified, not built      no
 9  ordered candidates when the question is "use existing?"      specified, not built      no
10  Find an applicable solution                                  hook exists, no finder    yes, = (not built)  CHAIN
11  Apply the solution to the intent (applied row)               check exists, no writer   no
12  Call it: esoi.run(id, input)                                 exists (no parameters)    no
13  carry the interpretive framework                             exists                    memory only (built)
14  select the implementation                                    exists                    no
15  reuse an unchanged output                                    exists, two callers       the step itself
16  run the implementation                                       exists                    yes, = (built for 2 solutions)  CHAIN
17  put the output where it belongs (value or specification)     writer by id exists       no
18  a created solution sits in its origin intent                 decided, not built       no

PART 2  what runs inside step 16 when the solution applied is Write specifications
16.1 decide the set of one type: problems, ideals, solutions      specified, not built      no
16.2 Brainstorm specifications (one-liners)                       question exists, rest not yes, = (not built)  CHAIN
16.3 find and apply what exists (10 and 11, again)               specified, not built      see 10
16.4 owner input on the one-liners                                decided, not built       no
16.5 write the full specifications                                helpers exist             no  CHAIN
16.6 form the solution's authoritative metric                     create built; measures and weights not built   no  CHAIN
16.7 owner input on the full specifications                       decided, not built        no
16.8 check the set (arms, overlap, links), then iterate           decided, not built        no  CHAIN
16.9 Learn ESOI only when the person lacks what the moment needs  specified, not built      no

NATURAL LANGUAGE  interpret the person's words once             decided, not built        yes, key = the exact words  CHAIN
```

## Words used

- **Parameter**: set once, when a solution is put into a structure.
- **Input**: supplied each time the system uses the solution.
- **Applying a solution**: calling it with its parameters and inputs. An intent that reuses a solution never copies its problems, ideals and solutions.
- **Origin**: the intent where a solution was created and is stored. Other intents refer to it there.
- **Applied row**: one line of an intent's `applied_solutions.csv` saying "this intent uses that solution": the origin, a version policy, the parameter values and the answer to the solution's application question. Columns: [Apply a solution to an intent](../how-to/apply-a-solution-to-an-intent.md).
- **Target intent**: the intent a call writes its specification output into. It is named by the call.
- **Application question**: the question a solution asks of whoever applies it (a column of `solutions.csv`).

## Part 1: the general flow

The top-level solution of ESOI is **Understand next focus** (`understand-next-focus`, implementation `esoi-next`, specified): parameter `scope` (the areas considered, the whole person by default); inputs `recipient` (whose attention is directed and who acts, written `type` or `type:name`, for example `ai`, `human` or a named person; an intent owner by default), `intent` (whose intent the focus advances, separate from the recipient) and `current_focus` (optional context only); output `next_focus`. It was chosen by comparison, recorded as knowledge `k-understand-next-focus-5`, a best guess for the author to confirm; the claims behind its inputs are knowledge `k-understand-next-focus-1` to `-4` (perspective, from a shared ChatGPT conversation). `esoi next` is the command line on top of it. Whatever an intent owner or an actor needs to do on any intent or project, they should do by asking for the next step. The answer is always a solution interface, never an open list of options.

### What `esoi next` does today (steps 1 to 5, exist)

1. **Ask.** `esoi next [solution | intent | milestone id] [--json] [--all]`. Takes the subject and flags; prints text or JSON. Lives in `optimization/commands.py::run_next`, which calls `optimization/keep_metric_record/next_milestone.py::run_cli`.
2. **Find the subject.** `next_milestone.resolve(config, argument)` returns a solution, an intent (the top intent when none is given) or a milestone id (`<solution id>#<key>`).
3. **Find the next milestone.** Takes the subject, returns its first milestone not met or archived.
   - `next_of`: a solution's first open milestone.
   - `for_intent`: adds the containing solution's milestone ("Informs priorities") and each own solution's, earliest target first.
   - `descend`: follows a selected sub-intent down.
4. **Find the next measurement.** `act_for` and `act_for_tier` return the first tier of the milestone's metric with no passing result, and its command; or a task such as "the intent owner rates the specification". `tiers.py::walk` records, per stage, `passed` or a reason text. `act_for_tier` takes the first stage whose text does not start with `passed` and returns a `run` act with that tier's command (a `rate` act when the owner rates the stage; "not yet run; no command records it" when no command exists). It does not tell a failed tier from an unrun one: the reason text exists in `TierStatus.why`, and the act does not use it.
4a. **Decide the next action from the metric's results** (proposed, not built; section "Deciding the next action from a metric's results"). Today `act_for_tier` calls `tiers.status_of` and returns the first tier with no passing result. It reads whether each tier passed, and never what fell short or which kinds of work could help, so it never chooses which solution to apply next.
5. **Show it.** `render` prints one block per level. The output is a milestone and a measurement, not a solution to apply.

### What the next interface still has to return (steps 6 to 9, specified, not built)

6. **Understand next focus as a solution.** First branch, a person with no intent yet: `esoi next` now returns an act of kind `entry` (applies `start-where-owner-is`, question read from the specification, default Life Design), and for an intent with no specifications an act of kind `specify-first-type` (see "What `esoi next` returns today"). The entry is **Start where the owner is** (`ui/start_where_owner_is`): parameter `default_entry`, inputs `owner`, `top_of_mind` and `existing_material`, output the `intent` the owner enters at. The entry is one question, with Life Design as the default (see "No intent yet"); a new intention is its own parent-less intent (S28 reports it as an advisory), linked later by the Specify loop. The specification exists with one implementation, `product-esoi-integration`, none selected, and no code in this repository. A new user sees value through this entry before Learn ESOI (16.9). The rest of this step: It is now specified (`understand-next-focus`, implementation `esoi-next`), but `esoi next` does not return its interface. `ui/apply_esoi.py::review` (`apply-framework`) is a read-only report, and still carries `starting_point` and the two-question text (left to change once the entry is approved). Still to merge: `esoi next` becomes the command line of this solution.
7. **The next solution to apply, as a form.** Takes the solution chosen; returns its application question, which asks for the parameters only (when building a structure or applying to a new one), and each input with a prompt of its own for how to answer it. One form for people and one for AI. The columns exist (`application_question`, `parameters`, `inputs` in `solutions.csv`), and `understanding/solution_consideration/solution_prompt.py` prints a solution's definition fields including parameters and inputs. Nothing assembles them as the answer to `esoi next`.
8. **The context shown.** The specifications connected to the solution in the intent where it is applied, and its measures of success. Not the original intent.
9. **Candidates.** When the question is whether to use an existing solution: an ordered list from step 10.

### Applying the chosen solution (steps 10 to 18)

10. **Find an applicable solution.** `understanding/find_applicable_solution/find_applicable.py::find(entries, purpose, approach, problems, ideals, count, scope, finder)`.
    - Takes: `purpose` (required); `approach`, `problems`, `ideals` (optional); parameters `scope` and `count` (default 5).
    - Returns: candidates, best first, each `{id, likelihood, adapting_parameter}`. An id outside the scope raises.
    - Status: the interface and the hook exist (`adopt(function)` or `ESOI_FINDER=module:function`). This repository ships no finder, so `adopted()` raises `FinderNotAdopted`. A project that adopts one provides it.
    - Callers today: `spec_search/spec_search.py`, `spec_search/spec_index.py`, `solution_consideration/knowledge.py`.
11. **Apply the solution to the intent.** `structure/library_adoption/applied.py::apply_solution(row, lookup, scope, containing_parameters)`.
    - Takes: an applied row and a lookup that reads the origin.
    - Returns: `Applied` (`ok`, `problems`, `read_through`, `update_available`).
    - `understanding/apply_solution/interface.py::AppliedRow.problems(project)` runs it over a project; rule S70 reports it.
    - Exists: reading and checking. Not built: writing the applied row from an answer (the `copy-into-intent` arm has no code) and drafting the answer.
12. **Call it.** `esoi.run(id, input)` in `__init__.py::run` calls `runtime/assemble_by_name/entry.py::run(target, input, assembler=..., arms=..., options=..., provided=..., lock=..., framework=...)`.
    - It resolves the target (`prepare`), builds the handle (`build_handle`, which raises `Pending` naming what is missing) and calls the entry (`entry_answer` or `run_function`).
    - Returns what the declared kind gives: `event`, `evaluate` or `store`.
    - Not built: passing an applied row's parameter values, and a target intent. The only parameters bound today are those written in an implementation name (`variants.py::split`, such as `name(param=value)`).
13. **Carry the interpretive framework.** `runtime/implementation_selection/call_context.py::framework()` resolves once per call: the layer passed, else the project's, else the author's. See [Set the interpretive framework once](../how-to/set-the-interpretive-framework.md).
14. **Select the implementation.** Two cascades exist, by how the solution is declared.
    - A solution declared on an interface class (the usual case in `esoi.run`): `assemble.py::Assembler.pick` takes the first layer of `cascade_layers.py::layers` that names an arm: explicit name, consumer selections, selection environ, lock, scope default, parent defaults. `build_parts.py::construct` then builds it.
    - A function solution, and `esoi select`: `declare.py::resolve` calls `selection_cascade.py::choose(solution_id, using, environ, scope)`. The first of five layers wins: `call` (`using=`), `context` (`override()`), `environment`, `deployment` (`[selection]` in `esoi.toml`), `project` (the specification's `selected`).
    - Both return the arm and the layer that chose it. Neither reads the call's inputs or parameters. The one condition it reads is the caller's circumstance mapping, through conditional entries `name@key=value` (`assemble_by_name/hierarchy.py`, compared by `circumstances.holds`). Selection by measured circumstance is [Measure an implementation per circumstance](../how-to/measure-per-circumstance.md); the general idea is [Choosing by metric](../explanation/choosing-by-metric.md).
15. **Reuse an unchanged output.** `runtime/reuse_outputs/reuse.py::call(solution_name, call_inputs, call_parameters, implementation_version, compute, keep, expiration_days, fresh, directory)` returns the kept output or runs `compute()` and keeps it. `version_of(*objects)` digests the source of the modules an implementation lives in. **Today:** called only from inside two implementations (Apply philosophy's judge and Interpret philosophy's merge); step 12 does not call it. **Designed:** the flow itself looks up and records around the run (the `apply()` pseudocode above), which is not built. See the next section.
16. **Run the implementation.** The selected arm computes the output (`entry.py::entry_answer` calls its entry method). For Write specifications this is the Specify loop, expanded in part 2 as 16.1 to 16.9.
17. **Put the output where it belongs.**
    - A value output is returned to the caller (step 12).
    - A specification output (problem, ideal, solution, implementation or metric) is written, as an effect, into the target intent.
    - Writer today: `structure/intent_registry/rowedit.py::set_fields(config, ident, changes, by, replace_human)` (command `esoi specs set`). It writes only the fields given, stamps `human_written_fields`, refuses an AI write over a person's text unless `replace_human`, and records a person's change as a correction (`write_changes`).
    - Not built: the target intent as part of the call, and `effects` acting on it. The `effects` column is specification text; `entry.py` and `declare.py` do not read it.
    - The intent's stored specification is the source of truth.
18. **Where a created solution sits.** In its origin intent, with one general solution for writing solutions and none per created solution. An intent that applies it holds an applied row (step 11). Decided, not built: `understanding/solution_placement` is specified (proposes the implementing intent of a matching solution) and has no code.

### Open decisions in part 1

- Whether the form for a person and the form for AI are one structure shown two ways, or two structures.
- Whether `esoi next` stays the command and `esoi run` the call, or the call is reached from the next answer.

## What is kept once first computed

Design: caching works like `cachetools`. An output is kept under a key of the solution, the implementation version, the inputs and the parameters; the same key returns the kept output without recomputing. For a specification output, the target intent and the owner's corrections are inputs, so a correction changes the key. On a hit, the effect writes the specification only if the target differs, and never overwrites fields a person wrote. Each solution states whether its outputs may be kept: deterministic ones always, nondeterministic ones only where one run's answer is good enough.

Code today (`runtime/reuse_outputs/reuse.py`; store `.esoi_cache/outputs`, or in the folder `ESOI_REUSE_DIR` names):
- The entry key is a digest of solution name, inputs and parameters. The implementation version is stored in the entry. Another version is a miss; recording replaces the entry and tells the registered dependents.
- `keep` is `never`, `always` or `until expiration` (`expiration_days`); `fresh=True` forces a new output. The calling code chooses it; the default is `always`.
- `stale(current_versions)` lists solutions with an output made by another version.

| Designed (not built) | Code today |
|---|---|
| Version is part of the key | Version is stored beside the output, one per key |
| Target intent and corrections are inputs of a specification output | No specification output goes through it |
| On a hit the effect writes only if the target differs | No effect is attached to a hit |
| Each solution states whether its outputs may be kept | The `keep` argument is chosen by the caller; nothing reads the solution's specification |
| Applied to any call | Called inside two implementations |

Usually kept once first computed:

| Output | Status |
|---|---|
| Judgements of Apply philosophy (`standards/apply_philosophy/interface.py`, `ModelJudge.apply`), under the framework's fingerprint, so a changed assumption recomputes them | Built |
| Contradictions decided when a person's layer is merged over the author's (`standards/interpret_philosophy/interface.py`, `JudgedMerge.interpret`) | Built |
| The resolved framework within one process (`call_context.CACHE`) | Built, memory only, not this store |
| Derived assumptions from Design the framework | Not built |
| Applicability answers from Find an applicable solution | Not built (no finder here) |
| Brainstorm one-liners | Not built; open whether one run's answer is good enough to keep |

### Cache and natural language (decided, not built)

The key stays exact: solution, implementation version, inputs, parameters. Fuzzy matching is never the key, because a wrong near-match silently returns the wrong output.

Natural language is handled one step earlier:
1. A person's words are interpreted once into a structured specification, kept under a key of those exact words.
2. Every later step takes the structured output as its input.
3. Different phrasings that interpret to the same specification therefore hit the downstream caches.

A solution may opt in to a wider notion of "same input" by declaring what counts as the same for it. A same-meaning judge decides, and that judge is itself a solution with its own metric (agreement with a person on a sample). It stays off until measured. ESOI specifies the interface and the measure; AHOHS provides the implementation (embeddings, search, judges), as with Search specifications.

### Chained outputs and skipping ahead (decided, not built)

Often a kept output is the input of the next step. The design:

1. **Hashes of inputs.** Each kept output records a content hash of every input it was made from, including the hash of the earlier kept output it consumed. A step's key can use an upstream output's hash instead of its whole text, so comparing is cheap.
2. **Walk to the first change.** When something changes (a person's words, a correction, an edit to a specification, an implementation version, a parameter), the flow walks its steps in order and compares each step's recorded input hashes with the current ones. The first mismatch is the next part that needs to change. Steps before it are skipped. Steps after it are recomputed only if their input hash actually changed. This is what `esoi next` should return for a flow: computed, never stored.
3. **Early cutoff.** If a step is recomputed and its output has the same hash as before, nothing downstream is recomputed.
4. **Model-written steps.** A rerun usually gives different text, so the hash would change and cascade for no reason. Rule: do not recompute a nondeterministic step unless its input hashes changed or the owner asks for a fresh one. When it is recomputed and the owner keeps the old output, keep the old hash.
5. **People's edits.** A person's edit to a specification changes its hash, so what depends on it is recomputed. A field a person wrote is never overwritten by a recompute.

What exists today, from `runtime/reuse_outputs/reuse.py`:
- `DEPENDENTS` holds callbacks per solution name. `record` calls them, with the solution and the old and new implementation version, only when it replaces an entry made by a different implementation version. A changed output made by the same version tells no one.
- `stale(current_versions)` lists solutions whose kept output was made by another version.
- A kept output stores its implementation version, its outputs, the time and an expiration. It stores no hash of its inputs or of upstream outputs.

Not built: hashes of upstream outputs as keys, the ordered walk to the first changed step, and early cutoff. The diagram marks the steps this applies to with CHAIN.

## Part 2: what runs inside step 16 for Write specifications

When the next focus is to specify, the form from step 7 is the solution Write specifications (`understanding/specification_writing`, parameter `specification_type`). Steps 10 to 15 apply it like any solution; at step 16 the implementation selected is the Specify loop (today the selected arm of that solution is `rate-and-rewrite`, which holds helpers, not the loop). Each step below is itself applied through steps 10 to 18, so the general flow is called again inside it. Numbers are 16.n to show where they sit. The order in one iteration is: 16.2 brainstorm one-liners (with 16.3 for solutions), 16.4 owner input, 16.5 write the full specifications (16.6 for a solution's metric), 16.7 owner input, then 16.8 the check and the next iteration. Sources: `understanding/specification_writing/solutions.csv` (`usage_notes`) and `understanding/brainstorm_specifications/`. Steps 16.4, 16.6, 16.7 and 16.8 below record decisions of 2026-12-19; the specifications in this repository are not changed yet.

16.1 **Decide the set of one type**, in the order problems, ideals, solutions, each needing the one before. Specified, not built.
16.2 **Brainstorm specifications** (`brainstorm_specifications/interface.py`, entry `questions(project)`).
   - Parameter: `specification_type`. Inputs: `intent_context`, `available_solutions`.
   - Output: candidate one-liners, each marked reused, applied or new. Writes nothing.
   - Exists: the arm `TemplateQuestion` reads the question each type answers from `data/esoi_template.csv`. Proposing candidates is not built.
16.3 **Find and apply what exists** (for solutions), and, for the owner's whole-life intent, find the solution a separately created intent serves and record the link (`implements`; decided, not built): steps 10 and 11 of part 1 for each candidate. For a measure of success this searches within the measuring solution class, and a purpose with no match creates a specialization of that class (proposed, "Creating a solution of a required class"). Specified, not built (no finder ships).
16.4 **Owner input on the one-liners.** One solution decides where the intent owner's input adds most, using the intent owner value efficiency measure (`measure-intent-owner-value-efficiency`). Its default is feedback at the end of each iteration: the owner adds, cuts, merges or rewords the one-liners. Decided, not built. Corrections are already kept once made (`rowedit.write_changes`, `corrections.csv`).
16.5 **Write the full specifications**, link them, and check that each critical problem has an opposing ideal. `understanding/specification_writing/interface.py::RateAndRewrite` provides `brief`, `rate`, `passes` and `guide`. Exists as those helpers; the writer is step 17 of part 1.
16.6 **Form the solution's authoritative metric.** This is its own solution, called by Brainstorm specifications.
   - It finds metric solutions by purpose (step 10), applies each with Apply a solution (step 11), and takes the weights from the weighing solution (`weighing-metric-parts`, in `optimization/measurement_harness/weighing/`).
   - It checks that the authoritative metric is of the measuring solution class, and accepts it only if it passes the class's measures (proposed, "Creating a solution of a required class").
   - Decided, not built.
16.7 **Owner input on the full specifications.** The same owner-input solution, the second time in an iteration, only for the one-liners kept and only for the new specifications. Decided, not built.
16.8 **Check the set, then iterate.** The two checks left from the old review step are measured in the solutions set metric (`metric-specification-set`), not run as a separate step: arms with different jobs mean a mis-defined solution, and overlap with sibling solutions. What reuse finds can change an earlier type, so return until a pass changes nothing or the owner says it is done. Decided, not built as a loop.
16.9 **Learn ESOI** runs only when the person lacks what the moment needs, judged by the context-sufficiency judge. It does not come before everything: for a new user it comes after they see value, and the whole of `SKILL.md` is not read at every turn. Specified in `ui/the_steps/learn_esoi`; no judge exists in the code.

A created solution sits in its origin intent (step 18 of part 1).

## Checking the flow for gaps (proposed)

Status: **proposed**, not decided. Question: how does a flow ensure that no decision is made implicitly where a solution is needed, and that foundational solutions are used where they should be?

The proposed checks:
1. **Every step is a solution call.** Each step is a call to a solution with a declared interface, and every edge carries an output that feeds a declared input of the step it goes to (a condition or a loop does not add inputs: its names are bound values; see the constructs list above). A step with no solution, or an edge carrying something no interface names, is a gap. A condition naming an unbound value, an expression outside the allowlist, and a loop without a stopping rule or a maximum are gaps too; the rules for each are owned by Evaluate a condition and Run a solution flow. A scripted check.
2. **Every judgement sits inside a solution.** Scan the call sites of model calls and the branches taken on a judgement; any not reached through a declared solution is an implicit decision. Then a model audit reads each step in prose and asks what it decides that is not one of its declared inputs or parameters.
3. **Foundational solutions per step.** Run Find an applicable solution on the step's purpose, problems and ideals. A foundational or library candidate with high likelihood that the step does not use must be applied or declined with a reason (risks R2 and R4). It is the mechanism used to consider existing solutions before writing a new one (`understanding/solution_consideration`).
4. **Where it would live.** One measure in the metric of Follow application steps (`the-steps`). The scripted part (check 1 and the call-site scan of check 2) can run in `esoi check`.

What exists that is close, and how far it goes (read from `structure/structure_check/` and `runtime/consumer_check/`):
- Code tied to a solution: rule S30 (every `@solution` and `@implementation` in the measured code has its specification row), S7 and S14 (an interface class is named by a solution), and `components.csv` (every file in one component). They cover code that exists, not a step that has no code.
- Edges between solutions: rule S38 (`structure_check/coherence.py`) checks that the coherence paragraph states every uses edge, that the roots reach every solution, that `diagram.md` is current, and which edges the code shows by imports or names. It reads declared edges, not the steps of a flow such as this page's.
- Entry: rule S37 (opt-in) makes every declared solution answer its one line.
- Foundational candidates: rule S69 requires a consideration record per solution, listing the existing and more foundational solutions found by Find an applicable solution and the decision. It is off unless a file is named, it covers solutions and not the steps of a flow, and it depends on a finder, which this repository does not ship.
- `esoi consumer check` checks a dependent system's points of dependence on a library's solutions, not the inside of a flow.
- Not found: any scan of model call sites or of branches on judgements, and any check that an edge's output matches a declared input.

### Checks 1 and 2 applied by hand to this page's flow

Read from the specifications and the code. A step is listed when it has no solution, or has one without a declared interface or not reached through it.

No solution in the specifications:
- Step 6, Understand next focus: specified as `understand-next-focus`, but `esoi next` does not return its interface.
- Steps 7 to 9, assembling the form, the context shown and the candidate list.
- The same-meaning judge for the cache (proposed in this page only).
- Interpreting a person's words once into a structured specification (the natural language step). `communicate-intent` is the nearest solution, and it has no such declared step.
- 16.1, deciding the order of types and what to specify next. It is decided inside the composition, not by a solution.
- 16.4 and 16.7, owner input where it adds most value.
- 16.6, forming the authoritative metric.
- 16.8, the two checks left from the old review step. Measured in `metric-specification-set`, but no solution carries them.
- 16.9, the context-sufficiency judge for Learn ESOI. The solution `learn-esoi` is specified (`ui/the_steps/learn_esoi`); no judge solution exists.
- 18, deciding where a created solution goes. `solution-placement` is specified with no code and no declared interface.

A solution exists but its interface is not declared in code, or the step does not go through it:
- Step 10, Find an applicable solution. The specification names `interface_name` `find_applicable_solution` (a module); `find_applicable.py` carries no `@solution`, and no implementation is listed.
- Steps 1 to 5, `esoi next`. The solution Work toward the next milestone (`keep-metric-record`) is declared with entry `readings`, but `run_next` imports `next_milestone.py` directly instead of calling that entry.
- Step 17, writing a specification. The writer `rowedit.py::set_fields` belongs to Hold intent specifications (`intent-registry`), whose declared entry is `count`; the writer is not reached through that interface.
- Step 11, Apply a solution. Declared (`ApplySolution`), but its entry is `problems` (a check); writing an applied row has no entry.
- Steps 12 to 14 and 15: declared and reached through their solutions (`assemble-by-name`, `implementation-selection`, `reuse-outputs`), though the interface entries (`names`, `choose`, `lookup`) are not the functions the flow calls (`entry.run`, `Assembler.pick`, `reuse.call`).

Check 2, judgements. In the code read for this page, the model calls are inside `ModelJudge.judge` (Apply philosophy) and `JudgedMerge.decide` (Interpret philosophy), both declared solutions. The judgements in the designed flow that are not in a solution are the ones listed above as having none: what to specify next, where owner input adds most, whether the context is sufficient, whether two phrasings mean the same, and where a created solution goes. Not every call site of the repository was scanned.

Check 3 has not been run on any step. No finder ships, so no step has been compared against foundational or library candidates.

### A measure that the structure is fully built (proposed)

Status: **proposed**. A foundational measuring solution, working name **Measure structure completeness**, applied by Ensure structure (`ensure-structure`). It is not an extension of Assess how a structure divides work (`structure-quality`): that solution measures how well a structure divides its work as one number and says it is not a rule that stops a change, while completeness asks whether anything is missing, and its best differs (no gap at all, not a good division).

The metric is a cascade of tiers, cheapest first, with equal shares inside a tier (weights from Weigh metric parts):
1. **Scripted, no model calls.**
   - The share of problems with a solution, and of ideals with a solution working toward them.
   - The share of solutions with an interface, a metric and a selected callable implementation.
   - The share of declared edges whose output matches a declared input.
   - The count of implicit decisions (model calls or judgement branches not inside a declared solution).
   - The findings of the rule "Metric solutions always trace back" (below), with overridden findings counted as overridden.
2. **Scenario walks.** A held-out set of scenarios (apply to a new intent, review labeling for a metric, correct a field, create a metric, an implementation wins on the metric and selection follows it), each walked through next with real calls. A scenario passes only if it completes through solution interfaces alone, with no open-ended choice and nothing the actor fills in silently. The set is the owner's definition of everything people can do.
3. **Seeded gaps.** Inject known gaps (remove an implementation, orphan a problem, add an unlisted model call), and seeded metrics with a hardcoded weight, a literal bar or a direct model call, so the rule above has a measured detection rate. The metric must detect most of them, and a known-good structure must pass. A blind reviewer on a different model hunts for gaps and is compared with the author's list. Without a detection rate on seeded gaps the metric is not trusted (step 14 of `steps.md`, check the metric before trusting it).
4. **Real use.** Gap incidents per 100 uses, where an incident is a person stuck or an AI filling a gap that next should have covered.

What exists today, tier by tier:
- **Tier 1, partly, in `esoi check`:**
  - S36 (opt-in): the top intent's root solution has a problem, an ideal, an authoritative metric and at least two implementations, and every problem, ideal and metric of the top intent links up to it.
  - S30, S7, S14: declared code has its specification rows, and interface classes and selection entries match solutions. S11, S19: components and solutions are linked.
  - S37 (opt-in): every declared solution answers its one line. S38: declared edges are stated, labelled in the diagram and shown by the code.
  - S69 (opt-in, off without a file): a consideration record per solution.
  - Not built: the share of every problem and ideal that has a solution working toward it across all intents, a share of solutions with an interface, a metric and a selected callable implementation as one number, edge outputs matched to declared inputs, and the count of implicit decisions.
- **Tier 2:** not built. No scenario set exists.
- **Tier 3:** not built for structure, and no seeded metrics exist. Seeded known-worse cases exist for metrics in general (`discriminating-cases`, arms `broken-baselines` and `mutation-testing`), and nothing seeds gaps in a structure.
- **Tier 4:** not built. No incident is recorded.

### Metric solutions always trace back (decided, not built)

Status: **decided, not built**. Joshua, 2026-12-19. Every metric solution, including a newly created one, traces back to the root assumptions. After the decision on classes (next subsection) this is carried by the class, not by a separate rule per metric. This replaces most of the earlier four-point proposal.

What the class carries. The parent class (see "Classes through `specializes`") has these as measures, so every specialization inherits them:
- Every number in a metric solution (weight, pass bar, tier threshold, scale, case selection) names where it comes from: a weighing derivation, a recorded measurement, or the owner's stated priority.
- Every model call from a metric implementation goes through Apply philosophy, so it carries the interpretive framework.

What remains, because inheriting a requirement does not prove it is met:
1. **A check that a specialization satisfies the class's measures.** A scripted rule in `esoi check`, in the scripted tier of the completeness measure: a literal weight, bar or direct model call is a finding.
2. **A class check at creation.** The producing solution's result (the one that creates or improves a metric) is accepted as a metric only if it is of the class and passes the class's measures. It lives in that solution. No specification of a solution that creates a metric exists yet, so the check has nowhere to live until one does.
3. **A seeded test.** Seeded metrics with a hardcoded weight, a literal bar or a direct model call must be flagged. This is part of tier 3 of the completeness measure, so the detection rate of check 1 is measured.
4. **The owner's override, with recording** (below).

What the class does not guarantee: an implementation can still bypass it (a literal weight, a direct model call). Being of the class states the requirement; only the check shows it is met, which is why the check stays.

How this relates to waivers, read from the code:
- A waiver today is one row of `waivers.csv` with three columns (`rule`, `path`, `reason`), for example the S49 waiver on `structure-check`. A rule asks `ctx.waived(rule, key)` (`structure_check/rules/base.py`) and a finding at that key is dropped. S9 reports a waiver that no longer excuses anything or has no reason.
- It records no author and no date, nothing limits it to a person (an AI can edit the file), and a waived finding disappears from the output instead of being counted as overridden. Entry-rule S39 shows whether the waiver sets grew, which is the only count today.
- So the override is not the existing mechanism as it stands. The decision adds to it, for this rule: who and when, a person only, a record on the metric solution as knowledge, and a count of overridden findings. Whether other rules get the same is not decided.
- In the owner's weighing terms an override is accurate as a claim with basis `owner` (the intent owner's own stated priority for their own intent): `framework_judged.py` defines that basis, and D5 is its root judgement of the owner's perspective.

### Classes through `specializes` (inheritance built, required classes not)

Decided (Joshua, 2026-12-19), not built:
1. **What a solution inherits essentially determines its type.** A solution's class is its chain of `specializes`. The extension of `specializes` to mean inheritance of parameters, inputs, outputs, effects, application question and measures is accepted (see the subclassing subsection above).
2. **Interface items can require a class**, like type requirements in code: a parameter, input or output may be declared as "a solution of class X (or a specialization of it)". Today an interface item is a name and a description (`interface_items.py::Item`), and `library_adoption/applied.py::bind_problems` checks that each binding names a real parameter of the origin, that a pass-down names a parameter of the containing solution, and that every required parameter is bound. It does not look at what a value is. What would change: an item carries an optional class, and `bind_problems` also checks that the bound solution's `specializes` chain reaches that class (S70 would report it). A value that is not a solution is outside this.
3. **A parent class associated with being a metric** (working name "Metric"). The names that exist today: a metric specification names `measuring_solution_ids`, the measures it applies; "Provide measuring solutions" (`provide-measuring-solutions`) gives every metric a measuring solution to apply; the foundational measures are the `measure-*` solutions under `optimization/provide_measuring_solutions/measuring`; and a solution names its `authoritative_metric_id`. So the existing term is **measuring solution**, and the proposal is to use and generalize it as the class rather than add "Metric", for Joshua to confirm. The base class now exists in the specifications: `measure-by-perspective`, which every measuring solution specializes by default (`resolve.py::BASE_CLASS`), with `perspective` and `holder` as its parameters. Every metric solution specializes the class. A solution's authoritative metric must be of that class. The tracing requirement is a measure of the class (previous subsection).

### Other classes, a candidate and not a decision

The same pattern may suit other classes: producers (the base "Keep an artifact current"), metrics (above), and judges (any solution that judges inherits the requirement to go through Apply philosophy). Whether to adopt classes beyond metrics is not decided.

### Creating a solution of a required class (proposed)

Status: **proposed**. It follows from the decided class rule; nothing else here is decided.

1. **The slot gives the class.** A slot is an interface item, or a solution field such as the authoritative metric or a measure of success. If it requires class X, whatever fills it must be of class X. Typed code works the same way: the declared slot type drives the constructor.
2. **Creation follows the slot's requirement, in this order.**
   - Find within the class first: Find an applicable solution restricted to specializations of X, foundational ones first.
   - Apply one if it fits.
   - Otherwise create a new solution as a specialization of X. The creating solution takes the class as a parameter (for example `required_class`), writes `specializes`, and starts from the class's inherited interface, parameters and measures. A new metric therefore begins with the measuring solution class's measures, including the tracing measures.
   - The result is accepted only if it is of that class and passes the class's measures (the class check at creation).
3. **Specifications.** The producing solutions (Write specifications with its parameter `specification_type`, the metric-forming solution, Write implementations) specialize the base "Keep an artifact current" and add the class parameter. A specification type (problem, ideal, solution, implementation, metric) and a solution class are different things. The type says what kind of specification a row is, and comes from the template. The class says which solutions a solution is a specialization of. They meet at one place: for a specification of type solution, the required class applies to the solution created; for the other types the specification type itself plays the part of the class.
4. **Where it sits in Part 2.** In 16.2 and 16.3, Brainstorm specifications breaks each measure of success into purposes and finds metric solutions by purpose, searching within the measuring solution class; a purpose with no match creates a specialization of that class. In 16.6, the metric-forming step checks the authoritative metric is of that class.

What exists today, and what would change:
- **Fields that hold a solution's metrics** (`solutions.csv`): `metric_ids`, `authoritative_metric_id`, `governs_metric_ids`, and the text field `measures_of_success`. A metric specification names `measuring_solution_ids`. None of these carries a class. Not built: a class on these slots, and a check that what fills them is of the class.
- **Find an applicable solution:** the `scope` parameter narrows by library or intent, not by class, and the entries it searches carry `id`, `kind`, `title`, `summary`, `refs`, `intent`, `purpose`, `approach` and `parameters`, with no `specializes`. Not built: a class restriction, which needs `specializes` in the entries and a `within_class` input.
- **Write specifications** (`specification-writing`): parameters `rated_specification`, `owner_words`, `rater` and `specification_type`. **Brainstorm specifications:** parameter `specification_type`. Neither has a class parameter, and neither is a specialization of anything. Not built: `required_class`, and the base solution.
- **Anything that could carry a class today:** `specializes`, which is read as a chain for two parameters only: `class_value` in `resolve.py` walks it to find a measuring solution's default `perspective` and `holder`, ending at the base class `measure-by-perspective`. Not built: inheritance of other fields, the class on interface items, and the class check at creation.
- A metric for a new solution is created by `specs add INTENT metric "WHAT IT MEASURES" --solution ID --apply` (it also writes the header-only cases file), and by `esoi new metric`. `esoi next SOLUTION` names the missing metric through the `form-metric` act. What is still not built is choosing the measuring solutions and the weights (see 16.6).

### Proposed template wording, for the author to approve

Only the author changes the template and `SKILL.md`; this page does not edit either. Drafts in the style of the template's other field questions:

- **Solution field "Specializes (optional)":** "Is this solution a narrower form of another solution, with the same interface plus more? Name it as `@library/solution` or by id. It then inherits that solution's parameters, inputs, outputs, effects, application question and measures, may add its own or override, and keeps its own measure of quality on top. Say where its definition of best differs from the one it specializes; if it does not differ, apply that solution instead of specializing it. Leave empty when it stands alone."
- **Interface-item field for the required class (parameter, input or output):** "Does this item have to be a solution of a particular class? If so, write the class after the name (for example `metric (a solution of class Measuring solution, or a specialization of it)`). Whoever applies this solution then binds a solution of that class or of one that specializes it. Leave it out when any value fits."
- **Intent field "Placement (optional)":** "Where does this intent sit? Write `placed` and name the solution it implements (`<solution id>:<implementation id>` of its parent intent, or `@<project>/<solution>` of another project when it is a project's single top intent), or write `unplaced` and, if you know it, where it might go. An unplaced intent is tracked until it is placed, and a problem, ideal or solution with no intent yet is kept in an intent marked `unplaced` until it is moved. The actor proposes the place and the intent owner confirms it. Leave it empty for a placed intent whose `implements` already says it."
- **Intent field "Solution flow (optional)":** "In what order does the intent call its solutions, and what does each call take and return? Write it as `outputs = solution(inputs, parameter=value)`, one call per line, in the order they happen. You may use `if`, `for each` and `repeat until`. A condition is a Python expression over names bound before it (inputs, parameters, earlier outputs, the owner's answer); reading recorded state is a call to a solution that returns the value. A `for each` makes one call per element, and the element is that call's input. A `repeat until` names its stopping rule (the owner confirms, a pass changes nothing, or a measure reaches a value), a maximum number of iterations and what happens at the limit. Conditions and loops never change a solution's inputs or parameters. A call may itself be a flow of another intent. The diagram's edges are generated from this field, so do not draw them again. Leave it empty when the solution coherence paragraph and the implementations' dependencies say all there is."

## Deciding the next action from a metric's results (proposed)

Status: **proposed** unless a line says otherwise. This is one of the most important parts of the next flow: a metric run shows what was not ideal, and that decides what to do next for a solution. It is step 4a in the diagram.

1. **Scope.** "What to do next for a solution" is a more general solution, with the working name **Advance a solution** (specified nowhere yet). Its scope is doing whatever is needed for progress on the solution as already specified. Work toward the next milestone (`keep-metric-record`) is an implementation of it, not the whole solution. Changes to the solution's own specification (revise, split, retire, change the milestone) belong to a different solution, and the next flow hands those off.
2. **What it chooses.** The next action is to apply the solution chosen, with its parameters and inputs. There is no list of named actions: Advance a solution chooses which solution to apply, and what it is applied to, from the metric run's results. These are examples of which solution might be chosen, not named actions: the solution that runs the next tier; Write implementations with the current best as input (aimed at the cases and aspects where the run fell short), with another implementation as input, or with no input to create one; the metric-forming solution with the current metric and its results as input.
   - **Decided (Joshua, 2026-12-19): switching is not chosen here.** Switching the selected implementation is automatic by metric. The solution is Promote the best implementation (`promote-the-winner`, arm `margin-promotion`), run by `esoi select --promote` (`optimization/commands.py::run_select` calls `promote_the_winner/interface.py::run_cli`). A metric's `switching_tier` (default tier 4, `optimization/leaderboard/switching_policy.py`) sets the first tier at which the best implementation is worth switching to. A solution opts out with `promotion = proposal`, and `--apply` then applies the change. Exists. The optional confirmation tier after a switch (tier 3 by default, so the new implementation does not go from passing to failing) is a parameter of Operate ESOI (`confirmation_tier`); No code reads it.
   - **Decided: improving a metric includes improving its labeling** (the labelled cases). The solution `label-cases` exists and `esoi labels` handles it (see "Built since pass 5"); the open part is that the correction and confirmation paths were not run without a component that has cases. Creating a metric is the same solution applied with no starting metric (point 5).
3. **Prioritizing with metrics, not a rule of thumb.** (This chooser ranks the candidate actions inside one milestone; the ranking in "Adapting next to any kind of work" decides across milestones and kinds of work.) Each candidate action (a solution to apply, with its parameters and inputs) gets a forecast: the likelihood of improving, the size of the gain toward the milestone, and the cost.
   - Forecasts come from Choose approaches by likelihood (`understanding/approach_choice`, selected arm `foundation-scales`), which records outcomes and updates its prior by calibration.
   - The explore-or-improve stopping rule comes from Explore alternatives (`optimization/alternative_exploration`): continue only while another alternative is likely to gain more than waiting costs.
   - Weights come from Weigh metric parts (`weighing-metric-parts`), and the certainty each stage needs from Set measure priorities from ideals (`measurement-philosophy`).
   - The chooser's own metric is realized milestone progress per resource spent, compared with simple policies (always apply the next-tier run, always apply Write implementations to the best), plus the calibration of its forecasts.
   - The outcome of each chosen action is read from the metric before and after, as Work toward the next milestone already does.
   - All of these solutions are specified. No code calls them from `esoi next`.
4. **Justification and root assumptions.** Nothing special is added. The forecast and the chooser's metric are ordinary metric solutions and trace back to the root assumptions the way every metric solution does, through the interpretive framework. Verified in the code for the two judges that exist: Apply philosophy keeps each judgement under the framework's fingerprint and names the assumptions it applies (`standards/apply_philosophy/interface.py`), and the `framework-judged` arm of Weigh metric parts reads `call_context.framework()` and judges through Apply philosophy (`optimization/measurement_harness/weighing/interface.py`). Not verifiable for the forecast and the chooser's metric, which are not built. No separate fingerprint step is added; if one were needed here, the structure would be wrong.
5. **Creating, improving and revising** is the proposal in the next subsection (proposed; Joshua is deciding, and it sets a precedent for every solution).

### Creating, improving and revising through subclassing (proposed)

Status: **proposed**, nothing decided. There is no separate solution per thing created, and no separate "Revise a specification" solution. Joshua's intuition is that the writing solutions support revising, doing whatever is next given the current state, like an upsert wrapper around create versus update. His further point: this sounds like many parameters that could apply to any or many solutions, so it is the need for subclassing.

1. **A base solution** (working name **Keep an artifact current**, which is not a solution id here: it resolves to the act of that name, carried out by `specification-writing`) defines the shared interface.
   - Parameters: `mode` (upsert by default, create only, update only, keep) and protection of the fields a person wrote (never overwritten).
   - Inputs: the target, the current state (optional), and the evidence of what was not ideal.
   - Outputs: the artifact, and whether it changed.
   - The rule on state: absent means create; present with a shortfall means revise; present and nothing to improve means return it unchanged and write nothing (the same-key cache hit).
   - Its own measures: no unnecessary rewrite, a person's fields kept, the same input gives the same result.
2. **Producing solutions specialize it.** Write specifications, Write implementations, the metric-forming solution, and any other solution that produces a persistent artifact (specifications, implementations, metrics, labelled cases) inherit the base's parameters, inputs, outputs, effects, application question and measures. They may add their own (for example `specification_type`) or override, and keep their own quality measure on top. For specifications, best is precision, efficiency and clarity to the owner's meaning, the same for create and revise; with a starting artifact the same metric also measures preservation of what a person wrote and what already passed. A specialization's authoritative metric combines the base's measures with its own, in equal shares at each level, so tracing back to the root assumptions is inherited. Solutions that return only a value (judgements) are plain cached functions and need none of this. Propagation to what was built from the artifact, and to every intent that applies the solution, is not part of the writing solution: it comes from the dependency layer (the input-hash walk, and Reuse unchanged outputs telling dependents).
3. **Three relations that must not be confused.**
   - An implementation is an alternative for one solution.
   - Applying a solution calls it with parameters and inputs and never copies it. Joshua's insight of 2026-12-16 rejects subclass-style copying for reusing an intent.
   - Subclassing is only between solution definitions: a narrower job with the same interface plus more. A specialization is justified where its definition of best differs (principle 2).
4. **What exists today: `specializes`.** Read from the code and specifications, and extend before adding a relation.
   - Reads it: `library_adoption/resolve.py` (`KINDS`, `references`) parses `@<library>/<solution id>` and `unresolved` checks that the library and solution exist; `intent_registry/specs.py` accepts the column; `readable_specs/readme_adopted.py` prints "Specializes `@library/solution`" on the generated page.
   - Rules: S53 (advisory) reports an unresolvable reference, stays silent about overlap with a library solution when the row has `specializes`, and points to it as the answer for a different job. It is a field of the specification template since version 16.
   - Inheritance (built with version 16 of the template, `library_adoption/inheritance.py`): a solution inherits every field, the metric and the best implementation it doesn't state from the one solution it specializes ([what it inherits](../explanation/a-solution-inherits-from-the-one-it-specializes.md)). What follows was the state before. `follow` walks only `adopts` chains to a root row whose words are shown, and the inherited-fields check (`INHERITED` in `adoption_rules.py`) applies to adopted rows only. A specialized row holds a full specification of its own, as the docs say ("needs your data", scoped to one part the library cannot know). Nothing reads the base's parameters, inputs, outputs or measures for it.
   - Decided (Joshua, 2026-12-19), not built: extend `specializes` to mean inheritance. What would change: the template field description; rule checks (the base resolves, no cycle, the specialization does not drop a base field without saying so); the applied row reading the base's parameters through the specialization; and a substitutability rule, that anything calling the base can be served by a specialization, and a specialization must satisfy the base's measures.
5. **The same need elsewhere.** The design-rule solutions discussed earlier show it: fitting a 320px phone is a specific form of fitting every standard screen size, and a docked prompt layout is an implementation of the one most expected thing to do.
6. **Prompts are stored once.** A prompt for a parameter or input (its question, its example) is stored once on the solution that owns it, and users refer to it; a user rewords it only with a reason recorded where it differs. Today there is no reference mechanism: users carry text pointers (an item described as "the same values as" another, or a field that names the solution to read), and those are what is used. Whether to add a reference mechanism is a decision for the author.
7. **Alternatives and risks.**
   - Alternatives: one general revising solution; a revise solution per kind of artifact; writing solutions that do whatever is next (a wrapper function with the mode parameter); and the subclassing above, which would make the third one the base.
   - Risks: a larger interface on every producing solution; a hidden decision between create and revise unless it is a rule on state, which this is; and an inheritance chain makes a solution's full interface harder to read, so the page of a specialization should show the resolved interface with the base's fields marked as inherited.
   - Reused or generalized from the specifications: Explore alternatives, Write the implementations (`write-implementations`), Refine metrics toward owner value (`metric-refinement`) and Provide measuring solutions. No specification of a solution creates a metric as such; forming the authoritative metric is the decided-not-built step 16.6.

## Adapting next to any kind of work (proposed)

Status: **proposed**. Question: how can `esoi next` determine the next step across any kind of work, from building a solution to reviewing a metric's data labels to one field of a specification?

1. **Everything doable is a solution application.** `next` does not know kinds of work. It collects the pending applications and ranks them.
2. **Candidate sources.**
   - (a) The next unmet milestone of each solution. Exists: `next_milestone.py::next_of`, `for_intent`.
   - (b) The next measurement toward that milestone. Exists as task text in `act_for` and `act_for_tier`, whose `kind` is `run`, `rate`, `describe`, `mark-met`, `sub-intent`, `translate`, `measure` or `migrate`. A human task is only a line of text (for example "the intent owner rates the specification"). A solution for labeling cases exists now: `label-cases` (`esoi labels`). `labelled-answer-check` measures an implementation's answers against labelled cases, and does not ask a person to label anything.
   - (c) Outputs made stale by the input-hash walk. Decided, not built.
   - (d) Gaps from the flow check above. Proposed.
   - (e) Owner input from the owner-input solution. Decided, not built.
   - (g) What the metric's results show was not ideal: the solution Advance a solution chooses to apply next (proposed, section above).
   - (f) What the focuser says they want. Decided (Joshua, 2026-12-19): Find an applicable solution runs first, on their words as the purpose. If none applies, the words go into the Specify loop as the owner's words, which brainstorms problems and ideals first and then solutions (part 2, in that order). There is no fallback that writes a new solution directly. Not built (no finder ships, and the Specify loop is not built).
3. **Ranking.** Milestone order decides. Inside a milestone, the action with the best forecast progress per unit of resource comes first, formalized as in "Deciding the next action from a metric's results" (forecasts, weights, a stopping rule, and a metric of the chooser itself), with the intent owner value efficiency measure for owner effort. Which governs: the chooser of step 4a ranks the candidate actions inside one milestone, and this section's ranking decides across milestones and kinds of work which one is shown first; a focuser's stated want overrides both. Today: a solution's own milestone list order, and across the solutions of an intent the earliest target completion time (`next_milestone.py::order`, `rank`). There is no ranking across kinds of work, no effort measure and no focuser words.
4. **Granularity is a parameter.** Today `resolve` accepts only a solution id, an intent id or a milestone id (`<solution id>#<key>`), and nothing finer. A specification, or one field of it, can be located by id for reading and writing (`rowedit.py::locate`, `set_fields`; `esoi specs show`), but `next` has no result for it: a field has no milestone and no metric tier. To take one, `resolve` would accept a specification id and field, and the field would need an applicable solution (such as Write specifications with that field as the parameter) whose next measurement is its rating.
5. **A new kind of work is a new solution.** It enters the pool by being attached to a milestone or a metric tier, or by being found from a purpose. Nothing in `next` changes.

What exists today: only 2a and 2b, milestone-level only.

## Where the code does not yet match

`esoi next` shows a milestone, not a solution form. Understand next focus is specified but `esoi next` does not return its interface. No finder ships. An applied row is checked but not written. `run` passes no applied row parameters and no target intent. Reuse is not applied around calls and has no rule for specification outputs. The Specify loop is a set of specifications and helpers, not a running flow, and the decisions in part 2 steps 4, 6 and 7 are not yet in the specifications.

## Decisions waiting for the author, the full list

(The short list is on the human page. Each item has the recommendation already in these pages.)


- Name of the metric class: recommend **Measuring solution** (the existing term) over a new name "Metric".
- Template wording for three fields ("Specializes (optional)", the class an interface item requires, and the intent's "Solution flow (optional)"): drafts are in the companion; recommend approving them.
- Whether create, improve and revise through subclassing is final: recommend yes, with a base solution "Keep an artifact current" that producing solutions specialize.
- Labeling a metric's cases is the solution `label-cases` with `esoi labels`: recommend approving it as the sub-solution.
- Whether the two proposed solutions, Run a solution flow and Evaluate a condition, are accepted, and their names: recommend yes, with Evaluate a condition extending the existing circumstances evaluator.
- The entry as one question, "What's top of mind right now?", asked once, with Life Design as the default (no re-ask) when nothing or "I don't know" is given; the binding of a prompt sent with nothing else as that answer (proposed; not built); the display name of the Life Design solution (`specify-integrated-self`, "Specify an integrated self"): recommend approving them. Also `understand-next-focus` was chosen by comparison recorded as knowledge `k-understand-next-focus-5`, a best guess for the author to confirm.
- The next step for an empty intent (specify the first type, problems, with owner feedback on the one-liners before any field is written): recommend approving it as drafted.
- A new intention created unplaced (no parent yet) and placed later by the Specify loop (Joshua's ruling on the link; the placement field is proposed below); how a subfolder intent with no `implements` passes S28: Also the creation of the intent folder: recommend the proposed implementation of Hold intent specifications.
- `apply-framework` still carries `starting_point` and the two-question text: left to change once the entry is approved.
- Prompts stored once and referenced (see the companion's subclassing section): whether to add a reference mechanism, since today there are only text pointers.

To read a specification from outside the repository: `env PYTHONPATH=<repo> python3 -m esoi --config <repo> spec show ID --tier 2` (or `spec related ID`) (the `--config` option goes before the subcommand and points at the repository; without it the command looks for `esoi.toml` from the working folder upward).
- Vocabulary (proposed, not approved): replace "actor" for solutions with "end user" (SKILL.md already says it); keep intent owner, holder and perspective; drop beneficiary; and reword `specify-integrated-self`, `start-where-owner-is` and `understand-next-focus` from AI and person wording: recommend yes.
- `start-where-owner-is`: name a perspective and a holder, since the acts of `esoi next` carry empty ones (the routing, including whole life and the unmatched-answer rule, is now specified in its `usage_notes`): recommend yes.
- Placement: approve the placement field (placed or unplaced), S28 passing an unplaced intent as a tracked state, and `esoi next` offering "place this intent": recommend yes; the exact wording is in the companion.
- Open questions on reuse across projects, environments and organizations (recommendations in the companion, nothing decided): reuse by reference and never by copy (yes); AHOHS and the task runner consider solutions across projects, environments and public ones through `scope` (yes); order of preference own project, the owner's other intents, the organization, public (yes); scope follows the intent hierarchy and ownership (yes).
- Unplaced specifications and regrouping through a holding intent and the Placement field, with moving specifications between intents as a normal act: recommend yes, reusing the Placement field.
- `esoi init --no-example` and one command for a person's first project (today `esoi init`, `esoi specs set`, then `esoi intent add`): recommend yes.
- The entry act: its text now says "as specified", and its `holder` and `perspective` are empty because `start-where-owner-is` names none: recommend naming them in the specification.
- A maximum of 3 reshaping rounds in `specify-integrated-self`: recommend yes.
- A tier's `perspective=` taking a set, chosen by perspective coverage later: recommend an explicit list first, coverage-chosen sets later.
- A small distinctness measure beside Measure perspective coverage, so that items written from different perspectives are not near-duplicates: recommend yes, small and optional.
- `start-where-owner-is` has the optional input `existing_material` and no question for it, which is consistent with one question at entry: no change needed on the specification side.
- Life Design's several intents: `esoi intent design` now writes the integrated-self top intent with one sub-intent per area, already connected: recommend approving this shape.
- Holding intent plus `esoi specs move ID --to INTENT`, in plain words: an intent called a holding intent is a place where specifications wait when no intent fits them yet, and a command (not built) would move one specification from there into the intent it belongs to, when someone finds out. Today `esoi specs place` and `esoi specs gather` only change where a row is stored, never which intent holds it. Recommendation: yes, because it gives unplaced work a home and a tracked state without a new field, and moving it later is the normal act.
- Retrofit and import staying outside the entry, in plain words: the entry only starts a new person or a new intention. Applying ESOI in depth to a finished project (retrofit), and bringing existing material in (import), are bigger jobs with their own steps, so they are tracked as their own solutions and the entry does not try to do them. Recommendation: yes, because the entry stays one question and the big jobs get their own measures.
- Life Design's output shape: the integrated-self top intent first and the others as unplaced children, or all as peers. Recommendation: the integrated-self top intent, then the others as unplaced children, because a project has one top intent and the children are linked later by the Specify loop. Today the first intent written is the top intent, arbitrarily.
- Approved: AI wording counts as the AI's until the owner edits it (`--by ai`), and the owner takes a list ("a;b") plus who recorded it.
- Pending choices, deferral and remembered answers (proposed): what a deferral should inform (question quality, priority and replanning, who to ask, knowledge for the next actor): open for the author; recommend recording each deferral with a reason and using it first for question quality.

Decisions waiting, batch B (grouped; each with the recommendation already in the docs):
- Flow runner and condition evaluator (Run a solution flow, Evaluate a condition): recommend yes, with the evaluator extending the existing circumstances grammar and the flow limited to sequence, `if`, `for each`, `repeat until` with a named stopping rule and a maximum.
- Advance a solution (choosing which solution to apply next from a metric's results): recommend yes, with switching left to promotion by metric.
- Owner override with recording: recommend person only, with who, when and why recorded as knowledge, and overridden findings counted as overridden.
- Keep an artifact current (create, improve and revise as one solution through subclassing) and the dependency walk (input hashes, resume at the first changed step, early cutoff): recommend yes.
- Metric writer (a solution that creates or improves a metric; none exists): recommend yes, as the same solution applied with no starting metric.
- Finder (Find an applicable solution has no implementation here): recommend adopting one and extending it to parents.
- Merge and retire (s09, s13): recommend separate solutions, each with a correcting step for the findings it fixes.
- Pause rule (a step that waits for a person records the run state and pauses): recommend yes.
- Learn ESOI (runs only when the person lacks what the moment needs, after they see value): recommend yes.
- Labeling of a metric's cases as its own solution (`label-cases`, built): recommend yes.
- Import and retrofit stay outside the entry and are tracked as separate solutions: recommend yes.
- Budget cap (s21), failure record (s23) and rollback (s24): recommend a cap per act, a recorded failure with the act it interrupted, and git as the rollback until a solution exists.
- Specializes trace (every metric solution traces to the root assumptions through the Measuring solution class, `measure-by-perspective`): recommend yes.
- The companion's "Built since pass 5" lists the real output of the latest commands and the differences from what was described earlier.
- The companion's "Built since pass 6" lists the real output of the latest commands and where it differed from what was reported.
