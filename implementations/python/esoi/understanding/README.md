# Pragmatic Understanding

**Vision statement:** An intent specification provides a full picture of the intent from every angle necessary to delegate its fulfilment.

Breadcrumb: [Top](../../../../esoi/README.md) > Pragmatic Understanding

This sub-intent is an implementation of the solution `communicate-intent` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** Understanding of an intent could reach each person and AI in the medium in which they learn best. An AI that acts by its owner's principles could carry that understanding into work no person reads. Each correction could teach every later writer, so an intent owner's standard outlasts their attention.

**Description:** An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified.

**Advantages:** The documentation and templates need no installation, so a person can begin by hand and an AI can begin from its instructions alone. The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. Displaying specifications as editable pages, with corrections tracked, makes it efficient for a person to correct what AI wrote and for AI to learn from it.

**Disadvantages:** Its guidance is written in one person's words, so readers of a different background may need those words translated before they understand. Its tools read specifications kept in the library's conventions and layout; specifications kept elsewhere are understood by hand. Rating the quality of a specification relies on judgement, which costs attention or model calls each time.

**Artifacts:** [implementations/python/esoi/understanding/flow.py::UnderstandingFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("communicate-intent", "."); [implementations/python/esoi/understanding/](.) | the tools themselves, one folder per solution; [docs/](../../../../docs) | the documentation, with the specification templates under reference/templates; [skill/](../../../../skill) | the instructions an AI loads; $ esoi specs show | displays a specification as a document; $ esoi spec find | finds the specifications a task concerns; $ esoi tracker build | gathers the specifications and their latest results for review

## How the solutions fit together

An intent is understood as its owner means it when the framework is taught to AI, and when each specification is written, read, corrected, reviewed and found without losing that meaning. Apply ESOI in AI behaviour gives an AI the principles in the way that measures best. It reads the principles from the copy that Distribute guidance delivers, whole and safe, and takes each verdict that fixed patterns can't settle from Judge ESOI behaviour, whose agreement with the author is measured before its verdicts are trusted. Every metric here that runs on cases is run by Measure implementations on real cases. Write specifications holds every specification to its owner's meaning through rating, rewriting and what the owner's corrections teach. It records each rating on the first-tier scale of Compare implementations by metric, fills in the templates through Follow the specification template, shows a writer the owner's confirmed example of a field in the form given by Display specifications readably, and draws its lessons from what Distribute guidance delivers. Display specifications readably shows an intent so a person understands it at a glance. Correct specifications in place lets the owner change a field where they read it. It shows each field in the form given by Display specifications readably, and writes each change through the one writer in Hold intent specifications, which retains what a person replaced. Write specifications brings those corrections to whoever writes next, so a correction is made once. Write specifications also writes the problems, ideals and solutions of an intent, full fields only for the one-liners the owner kept and only for the new ones, because each type needs the one before it. Write specifications takes those one-liners from Brainstorm specifications, which reuses before it proposes. For problems, it begins from what happened: Ground problems in context accounts for the signals gathered and gives Brainstorm specifications those that no problem explains yet. Brainstorm specifications finds an existing solution that could do a job with Find an applicable solution, and puts each one that fits among the intent's solutions through Apply a solution to an intent, which keeps one definition of that solution for every intent that uses it. Brainstorm specifications also breaks each solution's measures of success into purposes and finds a metric solution for each with Find an applicable solution, applying it or proposing a new one. Brainstorm specifications then proposes new candidates, reading the question the type exists to answer from the templates that Follow the specification template keeps in step with the author's words. Write specifications writes only the candidates marked new. What reuse finds can change the set of an earlier type, and the specifying repeats, with the owner's feedback at the end of each iteration, until the owner confirms the whole set. Sync remote copies carries a change made in another system back to the source of truth in Hold intent specifications. Review intents with their results puts the whole intent and its latest results before its owner in one place. As an intent grows, Search specifications brings each reader only the specifications that bear on the task. It begins from the few that the finder the repository adopts proposes; ESOI specifies only the finder's interface and measure. Identify relevant solutions names every solution a matter concerns. It ranks them from what Search specifications finds. Consider existing solutions informs a judgement about each solution with what that solution has already learned. It learns from Identify relevant solutions which solutions the matter concerns. For a new solution, it also lists the existing and the more foundational candidates in order of the similarity of their problems and then their ideals. Find the risk tags names the circumstances a solution or file is in, from what is written on it, on what it specializes and in its code, and Apply the risk tags brings the standards, settings and measuring solutions each one calls for. Place a new solution takes those ranked candidates from Consider existing solutions and proposes the implementing intent of the match the new solution belongs beneath. Orient to where intents are specified points whoever begins work to the place each intent is specified. Each solution here declares its interface and its alternatives through Select implementations by context, so a better implementation takes the place of the selected one without change to what depends on it. Choose approaches by likelihood is the critical thinking of the step where problems and ideals become chosen solutions: before a candidate has runs, it forecasts how likely the candidate is to work from the evidence for its kind, its fit, the perspectives weighed and the skill of what carries it, and recorded outcomes later test that reasoning.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Pragmatic Understanding connect
    accDescr: 13 solutions and 10 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Apply a solution to an intent<br/>(apply-solution)"]
    s1["Brainstorm specifications<br/>(brainstorm-specifications)"]
    s2["Apply ESOI in AI behaviour<br/>(esoi-for-ai)"]
    s3["Find an applicable solution<br/>(find-applicable-solution)"]
    s4["Ground problems in context<br/>(ground-problems-in-context)"]
    s5["Display specifications readably<br/>(readable-specs)"]
    s6["Consider existing solutions<br/>(solution-consideration)"]
    s7["Place a new solution<br/>(solution-placement)"]
    s8["Identify relevant solutions<br/>(solution-relevance)"]
    s9["Search specifications<br/>(spec-search)"]
    s10["Correct specifications in place<br/>(specification-correction)"]
    s11["Write specifications<br/>(specification-writing)"]
    s12["Judge ESOI behaviour<br/>(esoi-behaviour-judge)"]
    s0 -->|"applied_solution"| s1
    s1 -->|"candidates (candidate specifications of the type as one-liners only, each with a name and one sentence, what it draws on, and marked reused, applied or new; for solutions also the one-line purpose of each measure of success), which the owner reviews before anything is written in full"| s11
    s3 -->|"candidates"| s1
    s4 -->|"ordered_problems, unexplained_signals, open_questions, accounted_share"| s1
    s5 -->|"intent_page, readable_fields"| s10
    s5 -->|"intent_page, readable_fields"| s11
    s6 -->|"briefing, overflow, solution_relations, offered_knowledge, new_solution_outputs"| s7
    s8 -->|"ranked_solutions"| s6
    s9 -->|"relevant_specifications, nothing_relevant_indication"| s8
    s12 -->|"verdict"| s2
```

The same in words:

- Apply a solution to an intent gives applied solution to Brainstorm specifications
- Brainstorm specifications gives candidates (candidate specifications of the type as one-liners only, each with a name and one sentence, what it draws on, and marked reused, applied or new; for solutions also the one-line purpose of each measure of success), which the owner reviews before anything is written in full to Write specifications
- Find an applicable solution gives candidates to Brainstorm specifications
- Ground problems in context gives ordered problems, unexplained signals, open questions, accounted share to Brainstorm specifications
- Display specifications readably gives intent page, readable fields to Correct specifications in place
- Display specifications readably gives intent page, readable fields to Write specifications
- Consider existing solutions gives briefing, overflow, solution relations, offered knowledge, new solution outputs to Place a new solution
- Identify relevant solutions gives ranked solutions to Consider existing solutions
- Search specifications gives relevant specifications, nothing relevant indication to Identify relevant solutions
- Judge ESOI behaviour gives verdict to Apply ESOI in AI behaviour

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
applied_solution = apply_solution(solution, intent, answer)
part_ratings, forecast_likelihood, reach = approach_choice(candidate_approach, intent, public_evidence, rating_scale=rating_scale, prior_strength=prior_strength)
result = brainstorm_specifications(intent_context, available_solutions, specification_type=specification_type)
best_presentation, adherence_share = esoi_for_ai(principles, ai, ai=ai, presentation=presentation, situations=situations, measuring_budget=measuring_budget)
candidates = find_applicable_solution(purpose, approach, problems, ideals, scope=scope, count=count)
owning_intent, related_intents, known_intents, no_intent_indication = local_application_index(work_location, intent_name, all_intents_request)
ordered_problems, unexplained_signals, open_questions, accounted_share = ground_problems_in_context(problems, gathered_signals, background, stale_after_days=stale_after_days)
intent_page, readable_fields = readable_specs(specifications)
synced_copies, conflict_report = remote_copy_sync(specification, remote_copy, conflict_winner=conflict_winner, carry_removals=carry_removals)
review_rows = review_tracker(specifications, recorded_results, shown_kinds=shown_kinds)
found = find_risk_tags(specifications, files, table, table=table)
called = apply_risk_tags(found, table, standards, table=table)
briefing, overflow, solution_relations, offered_knowledge, new_solution_outputs = solution_consideration(solution, matter, intent_knowledge, new_solution_inputs, briefing_attention=briefing_attention)
intent, match = solution_placement(new_solution, candidates, intents=intents)
ranked_solutions = solution_relevance(matter, specifications, result_count=result_count)
relevant_specifications, nothing_relevant_indication = spec_search(task, specifications, adopted_finder, own_ranking, changed_files, result_count=result_count, connections=connections, tags=tags)
corrected_specification, pending_report = specification_correction(correction, editor=editor, conflict_side=conflict_side)
ratings, owner_lessons, specifications, links, wont_do, knowledge, open_questions, shared_constraints, applied_solutions, split_decision, reuse_findings, metric = specification_writing(specification, intent, known, difficulties, earlier_specifications, existing_solutions, confirmed_candidates, rated_specification=rated_specification, owner_words=owner_words, rater=rater, specification_type=specification_type)
verdict = esoi_behaviour_judge(situation, work, judge=judge, criteria=criteria, author_verdict_examples=author_verdict_examples, perspective=perspective, holder=holder)
```

## Running experiments

1. `x-research-standard` One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10; overdue after that day)

## Problems and ideals

**Problems**

- **[Approaches chosen by impression](approach_choice/SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
- **[Set decided from what was named](brainstorm_specifications/SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.
- **[AI behaviour drifts from principles](esoi_for_ai/SPECS.md#prob-ai-behaviour-drifts-from-principles):** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- **[Applicable solution unfound](find_applicable_solution/SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
- **[Applied structure rediscovered](local_application_index/SPECS.md#prob-applied-structure-is-rediscovered):** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
- **[Problems written from belief](problem_context/SPECS.md#prob-problems-written-from-belief):** The problems of an intent are often written from what the writer already believes, so what has happened to people is missing from the set or is added to a problem afterwards to support it.
- **[Specifications unreadable at a glance](readable_specs/SPECS.md#prob-specs-unreadable-at-a-glance):** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- **[Copies of a specification drift apart](remote_copy_sync/SPECS.md#prob-remote-copy-drifts):** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- **[Review requires reading implementations](review_tracker/SPECS.md#prob-review-needs-implementations):** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- **[Known risk met unaware](risk_tags/SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.
- and 11 more: all 21 are in [solution_consideration/SPECS.md](solution_consideration/SPECS.md#problems)

**Ideals**

- **[Reasoned approach choice](approach_choice/SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- **[Nothing that matters missed](brainstorm_specifications/SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.
- **[Principled behaviour](esoi_for_ai/SPECS.md#ideal-principled-behaviour):** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- **[Known structure](local_application_index/SPECS.md#ideal-found-structure):** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- **[Recognised problems](problem_context/SPECS.md#ideal-problems-people-recognise):** The problems an intent sets out to solve are the ones people meet.
- **[Glanceable intent](readable_specs/SPECS.md#ideal-glanceable-intent):** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- **[Prepared for known risks](risk_tags/SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.
- **[Informed judgement](solution_consideration/SPECS.md#ideal-each-solution-considered):** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
- **[Relevant awareness](solution_relevance/SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- **[Focused attention](spec_search/SPECS.md#ideal-right-spec-at-the-right-time):** Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- and 7 more: all 17 are in [specification_correction/SPECS.md](specification_correction/SPECS.md#ideals)

## Solutions

### [Apply a solution to an intent](apply_solution/README.md) ([`apply-solution`](apply_solution/SPECS.md#apply-solution))

**Purpose:** Let an intent use a solution that already exists, in its own terms, instead of writing a new one.

**Approach:** Present the solution's application question and parameters once, when it is added to the intent, and keep the answer, the values it chooses and the solution's origin.

**Out of scope:** Deciding whether the solution applies.

**Normally carried out by:** the intent's owner (human)

- **Problems:**
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Applicable solution unfound](find_applicable_solution/SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
- **Ideals:**
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Brainstorm specifications](brainstorm_specifications/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("apply-solution", '.')`
- **Selected implementation:** **[Applied Row Read Through to Its Origin](apply_solution/SPECS.md#apply-solutionapplied-row):** The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin. `esoi apply` shows the solution's question and parameters, takes an answer or a draft, or a whole drafted set, and writes the rows after a preview. Steps, each with what it takes and gives: (1) say what is on your mind (gives the person's words as they are; operator: the intent's owner (human, required)); (2) fill in what the words answer (takes the words, what is open and the solutions there are; gives lines with their values, each stated, implied or suggested); (3) confirm, change or add (takes all of it, shown together; gives one reply; operator: the intent's owner (human, required)); (4) take the reply apart (takes the reply and what is drafted or open; gives every change it means, written together, and a contradiction with both answers); (5) carry the line out (takes its values, how and the inputs of this time; gives how it went; operator: the solution's own); (6) look at what didn't work (takes what happened; gives another value, another way or something to know next time). A step without an operator can be worked out by anyone from what it takes. `esoi answer` does steps 2, 4 and 6 in one call each. A draft has no certainty until the intent's owner has seen it. No model is called: whoever fills in says which values the words choose.
- **Latest result:** not measured yet
- **Metric:** **[Measure intent fidelity](apply_solution/SPECS.md#metric-for-apply-a-solution-to-an-intent):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the owner of the intent that applies the solution. Specification: the intent's specifications with the applied solution. Decisions: how the applied solution serves the intent, rated by the owner against a solution written for it.

### [Choose approaches by likelihood](approach_choice/README.md) ([`approach-choice`](approach_choice/SPECS.md#approach-choice))

**Purpose:** Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

**Approach:** Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Out of scope:** Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

**Normally carried out by:** the intent's owner (human)

- **Problems:**
  - **[Approaches chosen by impression](approach_choice/SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
  - **[Best alternative unknown](../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Reasoned approach choice](approach_choice/SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- **Uses:** [Define rating scales](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Evolve code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Foundation Scales and Forecast](approach_choice/SPECS.md#approach-choicefoundation-scales):** Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](approach_choice/SPECS.md#metric-for-choose-approaches-by-likelihood):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 0.5), (measure-likelihood-calibration, 0.5)]
  - **Measured by:**
    - **[Rate a measure's specification](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the approach-choice scale and the scale of each application. Intended measurement: how likely an approach is to fulfil its role. Scale: rating-quality. Before outcomes: the reasons behind each forecast of an approach are rated on the scale, and a second rater who did not write them checks the rating. Was the solution Approach choice quality (measure-approach-choice), now only these parameters. Purpose: Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded. Approach: Rate the reasons behind each forecast of an approach on its scale, and once outcomes are recorded compare the share fulfilled among approaches forecast at each level with the prior stated for it. Measures of success: Before outcomes, the agreement of a second rater with the first on the rating of reasons; after outcomes, how close the share fulfilled at each forecast level is to its stated prior. Limitations: Until outcomes are recorded it checks the reasoning, not whether the forecast is right.
    - **[Measure likelihood calibration](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#measure-likelihood-calibration):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
      - **Parameters:** Results: the forecasts of approaches, by level. After outcomes are recorded: the share fulfilled among approaches forecast at each level is set against the prior stated for that level.

### [Brainstorm specifications](brainstorm_specifications/README.md) ([`brainstorm-specifications`](brainstorm_specifications/SPECS.md#brainstorm-specifications))

**Purpose:** Put in front of whoever decides a set of specifications every candidate worth considering, reused where one exists and new where none does, including those they had not named.

**Approach:** Find what already exists, apply what fits, and propose new candidates only for the rest. (1) Find the existing specifications of the type that could apply: for solutions with Find an applicable solution, foundational and library ones first; for problems or ideals, reusable ones from the library, if any. (2) For solutions only, apply each found candidate with Apply a solution to an intent, which answers its application question with a certainty, binds its parameters and applies its measures, and marks the candidate applies, does not apply, or applies but needs a new one. For each solution, also break its measures of success into potential purpose statements, one for each thing that would show success, covering every part of its approach and every ideal it works toward; find a metric solution for each purpose with Find an applicable solution (a metric is a solution, foundational measures first), apply it, or, when none is found, propose a new metric solution starting from that purpose. (3) Propose new candidates freely and widely for what is still uncovered, using the question the type exists to answer, read from the template data by the type.

**Application question:** What do you need ideas for?

**Out of scope:** Deciding which candidates belong, writing the new ones in full, linking them and judging whether they are true; a candidate is a proposal.

- **Problems:**
  - **[Set decided from what was named](brainstorm_specifications/SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.
- **Ideals:**
  - **[Nothing that matters missed](brainstorm_specifications/SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.
- **Uses:** [Follow the specification template](../structure/intent_registry/template_sync/README.md), [Find an applicable solution](find_applicable_solution/README.md), [Apply a solution to an intent](apply_solution/README.md), [Ground problems in context](problem_context/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Follow application steps](../ui/the_steps/README.md), [Write specifications](specification_writing/README.md), [Write the implementations](../ui/the_steps/write_the_implementations/README.md), [Communicate intent](../README.md), [Reach an intended state](../structure/reach_an_intended_state/README.md)
- **Entry call:** `esoi.run("brainstorm-specifications", '.')`
- **Selected implementation:** **[Proposals for What a Search Leaves Uncovered](brainstorm_specifications/SPECS.md#brainstorm-specificationspropose-from-context):** First, the existing specifications of the type that could apply are found: for solutions with Find an applicable solution, foundational and library solutions first, and for problems or ideals the reusable ones from the library, if any. For solutions only, each found candidate is then applied with Apply a solution to an intent and marked applies, does not apply, or applies but needs a new one. Each solution's measures of success are broken into purpose statements, and a metric solution is found for each purpose with Find an applicable solution and applied, or a new one is proposed from the purpose. Last, from the question the type exists to answer, read from the template data by the parameter, and the intent's vision, background, what is already specified and, for problems, the signals from Ground problems in context that no problem explains yet, many new candidates are proposed, only for what is still uncovered, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, marked reused or new, and the choice is left to the owner or to Write specifications. All of this can be worked out by anyone from what is given; one step has a required operator, the intent's owner (human): choosing what to keep, cut, change or add. For solutions, `esoi apply --to INTENT` with the drafted lines hands over what may already do each, and with `--drafts` keeps the set as a draft, each line marked applied or new.
- **Latest result:** not measured yet
- **Metric:** **[Measure exploration yield](brainstorm_specifications/SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** [(measure-exploration-yield, 0.25), (measure-perspective-coverage, 0.25), (measure-intent-owner-value-efficiency, 0.25), (measure-success-share, 0.25)]
  - **Measured by:**
    - **[Measure exploration yield](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
      - **Parameters:** Alternatives: the candidates proposed for one set. Considered before: what the owner had named. Counted: a candidate that is in the final set and had not been named.
    - **[Measure perspective coverage](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage):** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
      - **Parameters:** Subject: the set of candidates. Perspectives: those that bear on the set, from the framework's judgement of what counts as known. Counted: a perspective that contributed a candidate or was named as missing.
    - **[Measure intent owner value efficiency](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
      - **Parameters:** Owner: the intent owner. Contribution: the owner's time spent deciding the set. Fulfilment: how much of the intent the final set covers, rated by the owner.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a candidate that the owner or Write specifications accepts into the set. Tries: the candidates proposed.

### [Apply ESOI in AI behaviour](esoi_for_ai/README.md) ([`esoi-for-ai`](esoi_for_ai/SPECS.md#esoi-for-ai))

**Purpose:** Ensure AI acts by ESOI's principles in its own work.

**Approach:** Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them.

**Application question:** What AI works for you, and where does it most need to work your way?

**Out of scope:** The general ability of an AI; only whether it acts by the principles. It's also not the judgement of one piece of work, only of how an AI behaves across situations.

- **Problems:**
  - **[AI behaviour drifts from principles](esoi_for_ai/SPECS.md#prob-ai-behaviour-drifts-from-principles):** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- **Ideals:**
  - **[Principled behaviour](esoi_for_ai/SPECS.md#ideal-principled-behaviour):** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- **Uses:** [Judge ESOI behaviour](esoi_for_ai/esoi_behaviour_judge/README.md), [Distribute guidance](../structure/skill_distribution/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** `esoi.run("esoi-for-ai", '.')`
- **Selected implementation:** **[Standing Instructions](esoi_for_ai/SPECS.md#esoi-for-aiskill-as-standing-instructions):** The principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them.
- **Latest result:** `reference_good`, 100% (52 of 52 cases), 2026-10-18
- **Metric:** **[Measure implementations on real cases](esoi_for_ai/SPECS.md#metric-for-apply-esoi-in-ai-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: situations, each testing one principle, including situations that call for restraint, with work that acts by the principle as the reference. Pass rule: a situation passes when an AI's work acts by the principle it tests; the shares per principle and for situations that call for restraint are kept beside the value. Ensures: Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,. Limits: The situations are written by the author of the principles, so behaviour the author did not anticipate is not tested. Where a judge decides whether work acts by a principle, the result inherits how far that judge agrees with the author. A situation is one exchange, so behaviour across long work is not seen.

### [Find an applicable solution](find_applicable_solution/README.md) ([`find-applicable-solution`](find_applicable_solution/SPECS.md#find-applicable-solution))

**Purpose:** Let anyone about to create a solution, or to implement a job, find the existing solution that could do it instead.

**Approach:** Search from the purpose of the job, narrowed by its approach, problems and ideals when given, and return the solutions most likely to apply, each with how to adapt it.

**Application question:** Where might you have solved something like this before?

**Out of scope:** Creating the new solution when nothing applies.

- **Problems:**
  - **[Applicable solution unfound](find_applicable_solution/SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Used by:** [Brainstorm specifications](brainstorm_specifications/README.md), [Communicate intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric:** **[Measure solution applicability](find_applicable_solution/SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.
  - **Formula:** [(measure-solution-applicability, 1)]
  - **Measured by:**
    - **[Measure solution applicability](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.
      - **Parameters:** Judges: two independent judges on each job's candidate pool, to check the judgement itself. Inputs: the job's purpose, and for each candidate returned its purpose with the problems and ideals connected to it. Weighted by rank: each rank's weight is that of a standard discounted gain, 1 over log2 of the rank plus one.

### [Orient to where intents are specified](local_application_index/README.md) ([`local-application-index`](local_application_index/SPECS.md#local-application-index))

**Purpose:** Orient those who carry out intents to where each intent is specified.

**Approach:** Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to.

**Out of scope:** What an intent's specification says, and which of its specifications bear on a task; this solution only points to where understanding begins.

- **Problems:**
  - **[Applied structure rediscovered](local_application_index/SPECS.md#prob-applied-structure-is-rediscovered):** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Known structure](local_application_index/SPECS.md#ideal-found-structure):** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** `esoi.run("local-application-index", '.')`
- **Selected implementation:** **[Index Kept by the Person](local_application_index/SPECS.md#local-application-indexlive_index):** The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part.
- **Latest result:** Index Kept by the Person (`live_index`), 100% (10 of 10 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](local_application_index/SPECS.md#metric-for-orient-to-where-intents-are-specified):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: starts of work, each with the intents the work concerns; where no one begins (the offline tier) a start is a question of where to begin and only its answer is judged. Pass rule: a start passes when whoever begins is pointed to every intent the work concerns, with less attention spent before the first relevant specification is read than with the best available baseline. Ensures: Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew. Limits: The questions and the simulated starts are constructed, so the metric doesn't see how current a person keeps whatever the implementation asks them to keep, on which its value in use depends. It doesn't see whether being pointed correctly led to the specification being read. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

### [Ground problems in context](problem_context/README.md) ([`ground-problems-in-context`](problem_context/SPECS.md#ground-problems-in-context))

**Purpose:** Direct an intent to the problems people meet, so the work that follows is spent where it is needed.

**Approach:** Gather what happened before deciding what the problems are, and account for every signal in the set.

**Application question:** How long can a problem stay quiet before you'd wonder whether it's still there?

**Out of scope:** Reading the places where signals are found, which needs access and judgement, deciding whether something said is a signal, and setting the significance of a problem.

- **Problems:**
  - **[Problems written from belief](problem_context/SPECS.md#prob-problems-written-from-belief):** The problems of an intent are often written from what the writer already believes, so what has happened to people is missing from the set or is added to a problem afterwards to support it.
- **Ideals:**
  - **[Recognised problems](problem_context/SPECS.md#ideal-problems-people-recognise):** The problems an intent sets out to solve are the ones people meet.
- **Uses:** [Hold intent specifications](../structure/intent_registry/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Brainstorm specifications](brainstorm_specifications/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("ground-problems-in-context", '.')`
- **Selected implementation:** **[Occasions Read From The Record](problem_context/SPECS.md#ground-problems-in-contextread-recorded-signals):** A person or an AI gathers the signals and writes them as lines, one per occasion. A reader with no model counts separate occasions and sources, dates each problem, orders the set, and returns every signal that no problem explains.
- **Latest result:** `recorded_signals`, 100% (18 of 18 cases), 2026-12-22
- **Metric:** **[Measure the share of tries that turned out right](problem_context/SPECS.md#metric-for-ground-problems-in-context):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.5), (measure-exploration-yield, 0.5)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a gathered signal that is in the context of a problem in the set, or set aside with a reason. Tries: the signals gathered before the set was decided. No number when none were gathered.
    - **[Measure exploration yield](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
      - **Parameters:** Alternatives: the problems the gathered signals suggested. Considered before: the problems the owner had named. Counted: a problem in the final set that had not been named.

### [Display specifications readably](readable_specs/README.md) ([`readable-specs`](readable_specs/SPECS.md#readable-specs))

**Purpose:** Display an intent specification for people to understand at a glance.

**Approach:** Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications.

**Out of scope:** Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not where a specification is corrected, nor a person's own account of the intent, which is kept apart from the generated pages and left as written.

- **Problems:**
  - **[Specifications unreadable at a glance](readable_specs/SPECS.md#prob-specs-unreadable-at-a-glance):** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- **Ideals:**
  - **[Glanceable intent](readable_specs/SPECS.md#ideal-glanceable-intent):** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../structure/structure_check/README.md), [Correct specifications in place](specification_correction/README.md), [Write specifications](specification_writing/README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("readable-specs", '.')`
- **Selected implementation:** **[At a Glance, Full Specification below](readable_specs/SPECS.md#readable-specsat_a_glance):** The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full.
- **Latest result:** Whole Specification in Order (`full_page`), 0% (0 of 4 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](readable_specs/SPECS.md#metric-for-display-specifications-readably-readme-fidelity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pages generated from specifications, and pages made to differ from what their specifications generate. Pass rule: a case passes when a page equals what its specifications generate, or a page made to differ is reported. Ensures: Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. Limits: It sees that a page matches its specifications, not that either is right or readable.
- **Metric:** **[Measure implementations on real cases](readable_specs/SPECS.md#metric-for-display-specifications-readably-readme-glanceability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents' pages as a first-time reader meets them at first sight, judged first by the properties of a clear page and then by simulated and real readers. Pass rule: the result is how much of what an intent is, how its solutions fit together and where to go next a reader gains; implementations compete and the best is kept. Ensures: Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next. Limits: Without a reader, it checks properties that a clear page has, which can't say whether a person finds the page clear. A simulated reader reads differently from a person. What a reader sees at first sight depends on where and how they read, which a count of lines only approximates.

### [Sync remote copies](remote_copy_sync/README.md) ([`remote-copy-sync`](remote_copy_sync/SPECS.md#remote-copy-sync))

**Purpose:** Let people correct an intent specification in the system where they already work.

**Approach:** Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost.

**Application question:** When two people change the same words, whose should stand?

**Out of scope:** Judging which of two conflicting corrections is right; a stated preference takes effect, and the other text is kept and shown for a person to judge. It's also not the connection to any particular system, which belongs to whoever uses that system.

- **Problems:**
  - **[Copies of a specification drift apart](remote_copy_sync/SPECS.md#prob-remote-copy-drifts):** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
  - **[Correction out of reach](specification_correction/SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
- **Ideals:**
  - **[Effortless correction](specification_correction/SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- **Uses:** [Hold intent specifications](../structure/intent_registry/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Hold intent specifications](../structure/intent_registry/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("remote-copy-sync", '.')`
- **Selected implementation:** **[Two-Way Sync through an Adapter](remote_copy_sync/SPECS.md#remote-copy-syncadapter_sync):** Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies.
- **Latest result:** not measured yet
- **Metric:** **[Check promises with scripts](remote_copy_sync/SPECS.md#metric-for-sync-remote-copies):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every change reaches the other side whole and no text is lost, in each situation (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, the pairing between a specification and its copy lost). Scripts: python -m pytest implementations/python/tests/test_remote_sync.py -q, against a stand-in copy until a real system is paired. Ensures: Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost. Limits: Without a real system the copy is a stand-in, so the limits of a real system (how often it may be called, the types of its fields, removals it makes itself) are not seen. It sees that text arrives, not whether people then correct more where they work.

### [Review intents with their results](review_tracker/README.md) ([`review-tracker`](review_tracker/SPECS.md#review-tracker))

**Purpose:** Bring the whole of an intent and its latest results before its owner for review.

**Approach:** Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns.

**Application question:** What do you want to look over?

**Out of scope:** Judging whether a result passes; this solution shows that judgement and keeps the reviewer's response to it. It's also not where a specification is written or corrected.

- **Problems:**
  - **[Review requires reading implementations](review_tracker/SPECS.md#prob-review-needs-implementations):** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- **Ideals:**
  - **[Optimized human value](../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../structure/structure_check/README.md), [Follow application steps](../ui/the_steps/README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("review-tracker", '.')`
- **Selected implementation:** **[Spreadsheet of the Whole Network](review_tracker/SPECS.md#review-trackertracker-and-sheet):** The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again.
- **Latest result:** `live_tracker`, 100% (10 of 10 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](review_tracker/SPECS.md#metric-for-review-intents-with-their-results):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: review decisions, each made by a simulated or real intent owner from what is shown alone; where no one reviews (the offline tier) a decision is a case: a specification found beside its latest result, or a note found again after what is shown is refreshed. Pass rule: a decision passes when it is made from what is shown alone with the note on each kept; the value is the share of decisions that pass, over all decisions evaluated. Ensures: Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept. Limits: It sees whether a decision could be made and a note was kept, not whether the decision was a good one, nor whether the owner's contributions move toward the parts of the structure where they yield the most value. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

### [Find the risk tags](risk_tags/README.md) ([`find-risk-tags`](risk_tags/SPECS.md#find-risk-tags))

**Purpose:** Name every known risk that a solution or a change is exposed to, without its author having to think of it.

**Approach:** Read the tags stated on the solution, on what it specializes and on the approaches its implementation applies, and add each tag whose condition a file or a word in it meets, naming what shows it.

**Out of scope:** What a tag brings about, which Apply the risk tags does. Saying what kind of solution it is, which specializing does. Finding similar or connected solutions, which search and the links between specifications do.

- **Problems:**
  - **[Known risk met unaware](risk_tags/SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.
  - **[Structure rules decay](../structure/structure_check/SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- **Ideals:**
  - **[Prepared for known risks](risk_tags/SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.
  - **[Structural integrity](../structure/structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Stated Tags and Conditions](risk_tags/SPECS.md#find-risk-tagsstated_and_conditions):** The tags written on the specification, those of the general solutions it specializes, and each tag whose condition is met: a pattern the path of a file matches, or a word in the text being written. The conditions are written once, in the tag's row.
- **Latest result:** Stated Tags and Conditions (`stated_and_conditions`), 100% (11 of 11 cases), 2026-12-23
- **Metric:** **[Measure implementations on real cases](risk_tags/SPECS.md#metric-for-find-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: solutions and files, each with the tags it is exposed to; some state a tag, some inherit it, some show it in a file and some only look as if they do. Pass rule: a case passes when exactly the expected tags are found, each with what shows it. Ensures: Ensures that a known risk is named for an author who does not know the tag. Limits: The examples are written by hand, so they show that the implementation does what it says and not how often a real risk is found.

### [Apply the risk tags](risk_tags/README.md) ([`apply-risk-tags`](risk_tags/SPECS.md#apply-risk-tags))

**Purpose:** Bring what is known about a risk to whoever works on a solution exposed to it, at the moment it matters.

**Approach:** Collect the rules, settings and measures that the tags of a solution call for, each with the tag and what showed it.

**Out of scope:** Deciding which tags apply, which Find the risk tags does. Judging whether a rule was held, which the measuring solutions do.

- **Problems:**
  - **[Known risk met unaware](risk_tags/SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.
  - **[Structure rules decay](../structure/structure_check/SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- **Ideals:**
  - **[Prepared for known risks](risk_tags/SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.
  - **[Structural integrity](../structure/structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** `esoi check`
- **Selected implementation:** **[Tag Table](risk_tags/SPECS.md#apply-risk-tagsfrom_the_tag_table):** The rules are the standards that have the tag. The settings and the solutions that judge the work are in the tag's row.
- **Latest result:** Tag Table (`from_the_tag_table`), 100% (6 of 6 cases), 2026-12-23
- **Metric:** **[Measure implementations on real cases](risk_tags/SPECS.md#metric-for-apply-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: sets of found tags, a tag table and standards, each with what has to follow. Pass rule: a case passes when nothing is missing and nothing is added. Ensures: Ensures that what is known about a risk reaches the work exposed to it. Limits: Whether the author then follows the rule is outside it.

### [Consider existing solutions](solution_consideration/README.md) ([`solution-consideration`](solution_consideration/SPECS.md#solution-consideration))

**Purpose:** Inform every judgement about a solution, and everyone who carries it out, with what that solution has already learned.

**Approach:** Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available, and for each new solution list the existing and the more foundational candidates in order of the similarity of their problems and then their ideals.

**Out of scope:** Reaching the verdict; this solution prepares what whoever judges reads, and they decide. It's also not the choice of which solutions a matter concerns. How candidates are found and ordered is Find an applicable solution's, whose implementation the repository adopts.

- **Problems:**
  - **[Uninformed judgement](solution_consideration/SPECS.md#prob-solution-skipped-in-a-broad-pass):** A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
  - **[Solution misused](../SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.
- **Ideals:**
  - **[Informed judgement](solution_consideration/SPECS.md#ideal-each-solution-considered):** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Identify relevant solutions](solution_relevance/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Place a new solution](solution_placement/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})`
- **Selected implementation:** **[Network by Closeness](solution_consideration/SPECS.md#solution-considerationnetwork_tiered):** A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out.
- **Latest result:** Network by Closeness (`network_tiered`), score 1.00 (22 of 22 cases), 2026-11-08
- **Metric:** **[Measure implementations on real cases](solution_consideration/SPECS.md#metric-for-consider-existing-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: cases, each with the facts a supported verdict depends on and what to leave out, and where an AI judges, the supported verdict. Pass rule: a case passes when the briefing holds the facts the verdict depends on and leaves out what the case says to leave out (where an AI judges, when the supported verdict is reached); the result is balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. Limits: Where no one judges (tier 2), it sees whether the deciding fact is present, not whether a reader uses it. Most cases are constructed after one real occasion or drawn from ESOI's own specifications, so other intents may differ. The cases on knowledge are few and were written alongside the selection they test.
- **Metric:** **[Rate a measure's specification](solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.

### [Place a new solution](solution_placement/README.md) ([`solution-placement`](solution_placement/SPECS.md#solution-placement))

**Purpose:** Put each new solution in the intent that implements the solution it belongs beneath.

**Approach:** Propose the implementing intent of a matching solution as the home of a new solution, naming the problems and ideals that made it match.

**Out of scope:** Ordering the candidates, which Solution consideration does, and moving solutions that already exist.

- **Problems:**
  - **[Relevant solutions unknown](solution_relevance/SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Relevant awareness](solution_relevance/SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Consider existing solutions](solution_consideration/README.md), [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Communicate intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Implementing Intent of the Match](solution_placement/SPECS.md#solution-placementimplementing-intent-of-match):** The best-ranked candidate from Solution consideration that has an implementing sub-intent, and shares both a problem and an ideal with the new solution, is proposed as its home; when the candidates share only problems, or none has a sub-intent, no intent is proposed and the new solution stays beside its siblings.
- **Latest result:** not measured yet
- **Metric:** **[Measure intent fidelity](solution_placement/SPECS.md#metric-for-place-a-new-solution):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the owner of the intent a new solution is proposed for. Specification: the intent's specifications. Decisions: where each new solution is placed, rated by the owner against where they would place it.

### [Identify relevant solutions](solution_relevance/README.md) ([`solution-relevance`](solution_relevance/SPECS.md#solution-relevance))

**Purpose:** Identify every solution a matter concerns.

**Approach:** Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each.

**Out of scope:** What each solution then makes of the matter. It's also not a search for a specification to read.

- **Problems:**
  - **[Relevant solutions unknown](solution_relevance/SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
  - **[Existing solution unused](../SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **Ideals:**
  - **[Relevant awareness](solution_relevance/SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Search specifications](spec_search/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Consider existing solutions](solution_consideration/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("solution-relevance", ...)`
- **Selected implementation:** **[Word Matches Weighted by Connections](solution_relevance/SPECS.md#solution-relevanceindex_with_links):** A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out.
- **Latest result:** Word Matches Weighted by Connections (`index_with_links`), score 0.56 (46 of 86 cases), 2026-12-26
- **Metric:** **[Rate a measure's specification](solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.
- **Metric:** **[Measure implementations on real cases](solution_relevance/SPECS.md#metric-for-identify-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: matters, drawn from requests and from summaries of changes in history, each with the solutions it concerns. Pass rule: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. Limits: A case drawn from history takes the summary of a change as the matter, which is shorter and more technical than a person's request, and a change that altered something for an unrelated reason labels a solution it did not concern. The cases labelled by hand are few. The cost of an implementation that calls an AI is an estimate.
    - **[Check answers against labels](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The matters and the solutions each concerns, labelled by hand and from history before any implementation is scored; an implementation that learns is scored only on matters it did not learn from.

### [Search specifications](spec_search/README.md) ([`spec-search`](spec_search/SPECS.md#spec-search))

**Purpose:** Bring each reader the specifications that bear on their task.

**Approach:** Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears.

**Out of scope:** Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.

- **Problems:**
  - **[Relevant specifications not found](spec_search/SPECS.md#prob-intent-specs-not-found-for-new-input):** Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
  - **[Duplicate solution](../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Focused attention](spec_search/SPECS.md#ideal-right-spec-at-the-right-time):** Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](../optimization/keep_metric_record/README.md), [Identify relevant solutions](solution_relevance/README.md), [Measure change quality](../optimization/provide_measuring_solutions/measuring/change_quality/README.md), [Optimize intent](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("spec-search", ...)`
- **Selected implementation:** **[Staged Search with a Confidence Gate](spec_search/SPECS.md#spec-searchlexical-vector-gated):** Relevance is found in stages of rising cost. Specifications are first found by the implementation of Find an applicable solution the repository adopts (with none adopted the search stops and says so), and what it returns is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, what the adopted finder returned is the answer.
- **Latest result:** `gated`, 100% (6 of 6 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](spec_search/SPECS.md#metric-for-search-specifications):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(reference-set-check, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: tasks, each with the specifications it concerns, and tasks that concern none. Pass rule: a task passes when every specification it concerns is among the few returned and nothing is returned for a task that concerns nothing; the value is the average over tasks. Ensures: Ensures each reader receives the specifications that bear on their task, and an indication when none do. Limits: Which specifications a task concerns is a labeller's judgement, so the metric inherits what the labeller noticed. With no judgement of meaning supplied, a task that the adopted finder does not match to what it concerns is expected to be missed, and what an intent's own judgement adds is seen only where that intent measures it.
    - **[Check returned sets against references](../optimization/measurement_harness/reference_set_check/README.md):** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
      - **Parameters:** For each task the specifications it concerns, none forbidden, and the cap of a few returned; a task that concerns nothing needs none, and anything returned for it fails.

### [Correct specifications in place](specification_correction/README.md) ([`specification-correction`](specification_correction/SPECS.md#specification-correction))

**Purpose:** Let an intent owner correct a specification at the moment and place they notice a fault.

**Approach:** Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime.

**Application question:** Whose words should stand if someone else changed the same thing meanwhile?

**Out of scope:** Deciding what a specification should say, or whether a correction improves it.

- **Problems:**
  - **[Correction out of reach](specification_correction/SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Effortless correction](specification_correction/SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Hold intent specifications](../structure/intent_registry/README.md), [Display specifications readably](readable_specs/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../structure/structure_check/README.md), [Follow application steps](../ui/the_steps/README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("specification-correction", '.')`
- **Selected implementation:** **[Field-by-Field Correction](specification_correction/SPECS.md#specification-correctionspecs_page):** Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it.
- **Latest result:** not measured yet
- **Metric:** **[Check promises with scripts](specification_correction/SPECS.md#metric-for-correct-specifications-in-place):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: a correction takes effect at the first attempt, only what was changed reaches the specification, and no other change is lost. Scripts: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q; the steps each correction took from noticing the fault are kept beside the result. Ensures: Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost. Limits: It counts whether a correction took effect and what it cost, not whether the correction improved the specification. A simulated intent owner notices and corrects differently from a person.

### [Write specifications](specification_writing/README.md) ([`specification-writing`](specification_writing/SPECS.md#specification-writing))

**Purpose:** Represent the intent owner's meaning exactly in every specification.

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. For problems, ideals and solutions, decide the set (with candidates from Brainstorm specifications), write each, link them with the check that every critical problem is opposed by an ideal, reuse where an existing one serves, and iterate until a pass adds or changes nothing. For a solution, combine the metric solutions that Brainstorm specifications applied into the solution's one authoritative metric, with equal shares at each level of its structure unless a reason is stated, write its cases and its cascade, and check that the metric tells a worse implementation from a better one.

**Application question:** What do you want put into words, and who can say whether it's what you meant?

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, not a means of choosing between implementations, and not the specifications of an intent or of an implementation, which Define the intent and Write implementations write.

- **Problems:**
  - **[Intent lost in its specification](specification_writing/SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
  - **[Corrections repeated](specification_writing/SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
  - **[Problems missing or untrue](specification_writing/SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
  - **[Ideals leave problems unopposed](specification_writing/SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
  - **[Solution reinvented or underspecified](specification_writing/SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.
  - **[Best undefined before build](specification_writing/SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Exact specification](specification_writing/SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
  - **[True problems](specification_writing/SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
  - **[Every critical problem opposed](specification_writing/SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
  - **[Solution ready to carry out](specification_writing/SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.
  - **[Best decided first](specification_writing/SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Define rating scales](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Hold intent specifications](../structure/intent_registry/README.md), [Display specifications readably](readable_specs/README.md), [Distribute guidance](../structure/skill_distribution/README.md), [Brainstorm specifications](brainstorm_specifications/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Follow application steps](../ui/the_steps/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("specification-writing", '.')`
- **Selected implementation:** **[Rated Writing Taught by Corrections](specification_writing/SPECS.md#specification-writingrate-and-rewrite):** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. For problems, ideals and solutions it also decides, writes and links the set, in the order problems, ideals, solutions. It decides each set from the candidates that Brainstorm specifications proposes, and gives a part its own solution only where its definition of best differs. It writes and rates each specification as above, links them, and checks that every critical problem is opposed by an ideal. It writes only the candidates that Brainstorm specifications marks new, since it has already found and applied the existing ones for solutions. What reuse finds, such as the problems and ideals an existing solution came from or a need already met, can change the set of an earlier type, so it returns there until a pass adds or changes nothing or the owner says it is done. It asks the owner only for the open questions, to confirm the ideals and where a choice sets direction.
- **Latest result:** not measured yet
- **Metric:** **[Measure content representation](specification_writing/SPECS.md#metric-for-write-specifications-specification-quality):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
  - **Formula:** [(content-representation, 1)]
  - **Measured by:**
    - **[Measure content representation](../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/README.md):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
      - **Parameters:** Medium: words, as the specification-quality application of the content-representation measure. Owner: the intent owner whose meaning each specification states. Audience: a reader holding only the specification's words. Areas: Precision, Efficiency and Clarity (the last two together are revising), each rated field by field by a rater who did not write the specification, the three combined into one rating whose weights, level steps and pass bar Weighing records. Was the solution Specification quality (measure-specification-quality), now only these parameters. Purpose: Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original. Approach: A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result. Measures of success: Precision: the share of fields whose stated content matches the owner's meaning, as judged by a blind rater. Efficiency: the share of fields in which a blind rater finds every word carrying meaning. Clarity: the share of fields a blind rater understands at first read. Combined rating: the share of specifications that pass. Delegation: the share of rated fields on which a delegate given only the specification acts as the owner would. Limitations: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.
- **Metric:** **[Rate a field against its definition](specification_writing/SPECS.md#metric-for-write-specifications-specification-set):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.25), (measure-success-share, 0.25), (measure-solution-applicability, 0.25), (measure-perspective-coverage, 0.25)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Field definition: the template's question, parts and what it is not, for each field of each specification written, whatever its type.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: for problems, a problem that a person who knows the field accepts as true and not a strawman; for ideals, a critical problem opposed by an ideal or moved to the list of what will not be done, with its reason. Tries: the problems or critical problems of the set.
    - **[Measure solution applicability](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.
      - **Parameters:** Judges: one. Inputs: for each need of the intent, the purpose and the existing solutions found, and whether one was applied. Used for the solutions type only.
    - **[Measure perspective coverage](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage):** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
      - **Parameters:** Subject: the full specifications written, at the owner's feedback on them, and the metric written for each solution. Perspectives: those that bear on the subject, from the framework's judgement of what counts as known. Counted: a perspective that contributed or was named as missing.

### [Judge ESOI behaviour](esoi_for_ai/esoi_behaviour_judge/README.md) ([`esoi-behaviour-judge`](esoi_for_ai/esoi_behaviour_judge/SPECS.md#esoi-behaviour-judge))

**Purpose:** Judge whether AI work acts by ESOI's principles as ESOI's author would.

**Approach:** Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts.

**Application question:** What work of your AI would you praise, and what would you send back?

**Out of scope:** The quality of work in general; only whether it acts by the principle at stake.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Uncalibrated judgement](esoi_for_ai/esoi_behaviour_judge/SPECS.md#prob-behaviour-verdicts-uncalibrated):** A judgement that stands in for the author's own, on whether work acts by ESOI's principles, may disagree with the author in ways that are not known.
- **Ideals:**
  - **[Calibrated judgement](esoi_for_ai/esoi_behaviour_judge/SPECS.md#ideal-calibrated-judging):** A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Apply ESOI in AI behaviour](esoi_for_ai/README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("esoi-behaviour-judge", '.')`
- **Selected implementation:** **[AI Judge by Stated Criteria](esoi_for_ai/esoi_behaviour_judge/SPECS.md#esoi-behaviour-judgemodel-judge-on-the-rubric):** An AI reads each piece of work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the work that plainly fails.
- **Latest result:** `regex_only`, 100% (104 of 104 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](esoi_for_ai/esoi_behaviour_judge/SPECS.md#metric-for-judge-esoi-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: examples of work with a known verdict, some that should pass and some that should fail. Pass rule: an example passes when the judge gives the known verdict; the counts passed that should fail and failed that should pass are kept beside the value, and a thirty-example tier needs 0.9 of them. Ensures: Ensures a judge's verdicts on an AI's work agree with those ESOI's author would give. Limits: Agreement is only as good as the source of the known verdicts: where they come from whoever wrote a judge's criteria, it shows consistency with that writer, not calibration against the author. The examples are few and were written for the purpose, so agreement on work as it arises may differ.
    - **[Check answers against labels](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The examples and their known verdicts, each marked as the author's own or as written by whoever wrote the judge's criteria; the share that are the author's own is kept beside the result.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Apply a solution to an intent](apply_solution/README.md)** (solution with implementations): Let an intent use a solution that already exists, in its own terms, instead of writing a new one.
- **[Choose approaches by likelihood](approach_choice/README.md)** (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- **[Brainstorm specifications](brainstorm_specifications/README.md)** (solution with implementations): Put in front of whoever decides a set of specifications every candidate worth considering, reused where one exists and new where none does, including those they had not named.
- **[Apply ESOI in AI behaviour](esoi_for_ai/README.md)** (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- **[Find an applicable solution](find_applicable_solution/README.md)** (solution with implementations): Let anyone about to create a solution, or to implement a job, find the existing solution that could do it instead.
- **[Orient to where intents are specified](local_application_index/README.md)** (solution with implementations): Orient those who carry out intents to where each intent is specified.
- **[Ground problems in context](problem_context/README.md)** (solution with implementations): Direct an intent to the problems people meet, so the work that follows is spent where it is needed.
- **[Display specifications readably](readable_specs/README.md)** (solution with implementations): Display an intent specification for people to understand at a glance.
- **[Sync remote copies](remote_copy_sync/README.md)** (solution with implementations): Let people correct an intent specification in the system where they already work.
- **[Review intents with their results](review_tracker/README.md)** (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- **[Find the risk tags](risk_tags/README.md)** (solution with implementations): Name every known risk that a solution or a change is exposed to, without its author having to think of it.
- **[Apply the risk tags](risk_tags/README.md)** (solution with implementations): Bring what is known about a risk to whoever works on a solution exposed to it, at the moment it matters.
- **[Consider existing solutions](solution_consideration/README.md)** (solution with implementations): Inform every judgement about a solution, and everyone who carries it out, with what that solution has already learned.
- **[Place a new solution](solution_placement/README.md)** (solution with implementations): Put each new solution in the intent that implements the solution it belongs beneath.
- **[Identify relevant solutions](solution_relevance/README.md)** (solution with implementations): Identify every solution a matter concerns.
- **[Search specifications](spec_search/README.md)** (solution with implementations): Bring each reader the specifications that bear on their task.
- **[Correct specifications in place](specification_correction/README.md)** (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- **[Write specifications](specification_writing/README.md)** (solution with implementations): Represent the intent owner's meaning exactly in every specification.

## Specification files

- Specifications beside the code: [implementations/python/esoi/understanding/apply_solution](apply_solution/README.md), [implementations/python/esoi/understanding/approach_choice](approach_choice/README.md), [implementations/python/esoi/understanding/brainstorm_specifications](brainstorm_specifications/README.md), [implementations/python/esoi/understanding/esoi_for_ai](esoi_for_ai/README.md), [implementations/python/esoi/understanding/find_applicable_solution](find_applicable_solution/README.md), [implementations/python/esoi/understanding/local_application_index](local_application_index/README.md), [implementations/python/esoi/understanding/problem_context](problem_context/README.md), [implementations/python/esoi/understanding/readable_specs](readable_specs/README.md), [implementations/python/esoi/understanding/remote_copy_sync](remote_copy_sync/README.md), [implementations/python/esoi/understanding/review_tracker](review_tracker/README.md), [implementations/python/esoi/understanding/risk_tags](risk_tags/README.md), [implementations/python/esoi/understanding/solution_consideration](solution_consideration/README.md), [implementations/python/esoi/understanding/solution_placement](solution_placement/README.md), [implementations/python/esoi/understanding/solution_relevance](solution_relevance/README.md), [implementations/python/esoi/understanding/spec_search](spec_search/README.md), [implementations/python/esoi/understanding/specification_correction](specification_correction/README.md), [implementations/python/esoi/understanding/specification_writing](specification_writing/README.md), [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_for_ai/esoi_behaviour_judge/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
