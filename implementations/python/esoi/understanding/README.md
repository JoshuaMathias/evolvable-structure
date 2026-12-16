# ESOI library's understanding tools

**Vision statement:** An intent is understood as its owner means it by everyone who carries it out.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's understanding tools

This sub-intent is an implementation of the solution `esoi-understanding` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Understanding of an intent could reach each person and AI in the medium in which they learn best. An AI that acts by its owner's principles could carry that understanding into work no person reads. Each correction could teach every later writer, so an intent owner's standard outlasts their attention.

## How the solutions fit together

An intent is understood as its owner means it when the framework is taught to people and to AI, and when each specification is written, read, corrected, reviewed and found without losing that meaning; the solutions here follow in that order, each keeping one of these from failing. Framework guidance teaches anyone to apply ESOI without its author. It takes the order of the work from Application steps, and it reaches those who apply it through Guidance distribution, which delivers the author's current guidance whole and safe. Application steps conveys the author's own text, so it reaches its readers through Guidance distribution as well. ESOI applied to AI behaviour gives an AI the principles in the way that measures best. It reads the principles from the copy that Guidance distribution delivers, and its metric takes each verdict that fixed patterns can't settle from ESOI behaviour judge, whose agreement with the author is measured before its verdicts are trusted. Every metric here that runs on cases is run by Real measurement. Specification writing holds every specification to its owner's meaning through rating, rewriting and what the owner's corrections teach. It records each rating on the scale that Cascading comparison keeps for a metric's first tier, fills the templates that Template following keeps in step with the author's words, shows a writer the owner's confirmed example of a field in the form that Readable specifications gives it, and draws its lessons from the guidance that Guidance distribution delivers. Readable specifications displays an intent so a person understands it at a glance. Specification correction lets the owner change a field where they read it. It shows each field in the form that Readable specifications gives it, and writes each change through the one writer of Intent registry, which retains what a person replaced; Specification writing brings those corrections to whoever writes next, so a correction is made once. Remote copy sync carries a change made in another system back to the source of truth. Review tracker puts the whole intent and its latest results before its owner in one place. As an intent grows, Specification search brings each reader only the specifications that bear on the task. It begins from the few that Word ranking proposes, at no cost, by the words a task shares with them. Solution relevance names every solution a matter concerns. It ranks them from what Specification search finds. Solution consideration informs a judgement about each solution with what that solution has already learned. It learns from Solution relevance which solutions the matter concerns. Intent orientation points whoever begins work to where each intent is specified. Each solution declares its interface and its alternatives through Contextual selection, so a better implementation takes the place of the selected one without change to what depends on it. A correction thereby returns both to the specification and to every later writing, and the owner's meaning is carried further each time it is corrected. Approach choice is the critical thinking of the step where problems and ideals become chosen solutions: before a candidate has runs, it forecasts how likely the candidate is to work from the evidence for its kind, its fit, the perspectives weighed and the skill of what carries it, and recorded outcomes later test that reasoning.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["ESOI applied to AI behaviour<br/>(esoi-for-ai)"]
    s1["Readable specifications<br/>(readable-specs)"]
    s2["Solution consideration<br/>(solution-consideration)"]
    s3["Solution relevance<br/>(solution-relevance)"]
    s4["Specification search<br/>(spec-search)"]
    s5["Specification correction<br/>(specification-correction)"]
    s6["Specification writing<br/>(specification-writing)"]
    s7["Framework guidance<br/>(the-standard)"]
    s8["ESOI behaviour judge<br/>(esoi-behaviour-judge)"]
    s9["Word ranking<br/>(word-ranking)"]
    s10["Guidance distribution<br/>(skill-distribution)"]
    s11["Application steps<br/>(the-steps)"]
    s1 -->|"A page of each intent that opens with what a reader needs first, and every field of a specification as text a person can read, with lists as lists and connections as links"| s5
    s1 -->|"A page of each intent that opens with what a reader needs first, and every field of a specification as text a person can read, with lists as lists and connections as links"| s6
    s3 -->|"Solutions best first, each with a score and the specifications that brought it"| s2
    s4 -->|"The specifications that bear on the task, best first, each with what it connects to, and an indication when nothing bears on the task"| s3
    s8 -->|"A verdict, pass or fail, with its reason in one line"| s0
    s9 -->|"The specifications that share words with the task, best first, each with its score and the words matched"| s4
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s0
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s6
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s7
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s11
    s11 -->|"The next step, until the intent is specified, built, measured and its best implementation selected"| s7
```

## Running experiments

1. `x-research-standard` One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## Problems and ideals

**Problems**

- **[Approaches chosen by impression](approach_choice/SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
- **[AI behaviour drifts from principles](esoi_for_ai/SPECS.md#prob-ai-behaviour-drifts-from-principles):** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- **[Applied structure rediscovered](local_application_index/SPECS.md#prob-applied-structure-is-rediscovered):** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
- **[Specifications unreadable at a glance](readable_specs/SPECS.md#prob-specs-unreadable-at-a-glance):** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- **[Copies of a specification drift apart](remote_copy_sync/SPECS.md#prob-remote-copy-drifts):** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- **[Review requires reading implementations](review_tracker/SPECS.md#prob-review-needs-implementations):** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- **[Uninformed judgement](solution_consideration/SPECS.md#prob-solution-skipped-in-a-broad-pass):** A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
- **[Relevant solutions unknown](solution_relevance/SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
- **[Relevant specifications not found](spec_search/SPECS.md#prob-intent-specs-not-found-for-new-input):** Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- **[Correction out of reach](specification_correction/SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
- and 6 more: all 16 are in [specification_writing/SPECS.md](specification_writing/SPECS.md#problems)

**Ideals**

- **[Reasoned approach choice](approach_choice/SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- **[Principled behaviour](esoi_for_ai/SPECS.md#ideal-principled-behaviour):** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- **[Known structure](local_application_index/SPECS.md#ideal-found-structure):** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- **[Glanceable intent](readable_specs/SPECS.md#ideal-glanceable-intent):** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- **[Informed judgement](solution_consideration/SPECS.md#ideal-each-solution-considered):** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
- **[Relevant awareness](solution_relevance/SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- **[Focused attention](spec_search/SPECS.md#ideal-right-spec-at-the-right-time):** Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- **[Effortless correction](specification_correction/SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- **[Exact specification](specification_writing/SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
- **[Calibrated judgement](esoi_for_ai/esoi_behaviour_judge/SPECS.md#ideal-calibrated-judging):** A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- and 2 more: all 12 are in [the_standard/skill_distribution/SPECS.md](the_standard/skill_distribution/SPECS.md#ideals)

## Solutions

### [Approach choice](approach_choice/README.md) (`approach-choice`)

**Purpose:** Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

**Approach:** Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Application question:** What approach are you weighing, toward what ideals and problems, and in what context?

**Out of scope:** Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

- **Entry call:** No entry declared
- **Selected implementation:** **[Foundation scales and forecast](approach_choice/SPECS.md#approach-choicefoundation-scales):** Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can. **Uses:** [Cascading comparison](../optimization/leaderboard/README.md).
- **Metric:** **[Approach choice quality](approach_choice/SPECS.md#metric-for-approach-choice):** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Approach choice quality](approach_choice/README.md):** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.

### [Approach choice quality](approach_choice/README.md) (`measure-approach-choice`)

**Purpose:** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.

**Approach:** Rate the reasons behind each forecast of an approach on its scale, and once outcomes are recorded compare the share fulfilled among approaches forecast at each level with the prior stated for it.

**Application question:** Which approaches are forecast, at which levels, and against which prior?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [ESOI applied to AI behaviour](esoi_for_ai/README.md) (`esoi-for-ai`)

**Purpose:** Ensure AI acts by ESOI's principles in its own work.

**Approach:** Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them.

**Application question:** What AI should work by ESOI's principles, and in what situations should it show it does?

**Out of scope:** The general ability of an AI; only whether it acts by the principles. It's also not the judgement of one piece of work, only of how an AI behaves across situations.

- **Entry call:** `esoi.run("esoi-for-ai", '.')`
- **Selected implementation:** **[Standing instructions](esoi_for_ai/SPECS.md#esoi-for-aiskill-as-standing-instructions):** The principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them. **Uses:** [ESOI behaviour judge](esoi_for_ai/esoi_behaviour_judge/README.md), [Guidance distribution](the_standard/skill_distribution/README.md).
- **Metric:** **[Real measurement](esoi_for_ai/SPECS.md#metric-for-esoi-applied-to-ai-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: situations, each testing one principle, including situations that call for restraint, with work that acts by the principle as the reference. Pass rule: a situation passes when an AI's work acts by the principle it tests; the shares per principle and for situations that call for restraint are kept beside the value. Ensures: Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,. Limits: The situations are written by the author of the principles, so behaviour the author did not anticipate is not tested. Where a judge decides whether work acts by a principle, the result inherits how far that judge agrees with the author. A situation is one exchange, so behaviour across long work is not seen.

### [Intent orientation](local_application_index/README.md) (`local-application-index`)

**Purpose:** Orient those who carry out intents to where each intent is specified.

**Approach:** Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to.

**Application question:** Where are you beginning work, or what intent are you looking for?

**Out of scope:** What an intent's specification says, and which of its specifications bear on a task; this solution only points to where understanding begins.

- **Entry call:** `esoi.run("local-application-index", '.')`
- **Selected implementation:** **[Index kept by the person](local_application_index/SPECS.md#local-application-indexlive_index):** The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part.
- **Metric:** **[Real measurement](local_application_index/SPECS.md#metric-for-intent-orientation):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: starts of work, each with the intents the work concerns; where no one begins (the offline tier) a start is a question of where to begin and only its answer is judged. Pass rule: a start passes when whoever begins is pointed to every intent the work concerns, with less attention spent before the first relevant specification is read than with the best available baseline. Ensures: Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew. Limits: The questions and the simulated starts are constructed, so the metric doesn't see how current a person keeps whatever the implementation asks them to keep, on which its value in use depends. It doesn't see whether being pointed correctly led to the specification being read. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

### [Readable specifications](readable_specs/README.md) (`readable-specs`)

**Purpose:** Display an intent specification for people to understand at a glance.

**Approach:** Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications.

**Application question:** What intent do you want to read as a page?

**Out of scope:** Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not where a specification is corrected, nor a person's own account of the intent, which is kept apart from the generated pages and left as written.

- **Entry call:** `esoi.run("readable-specs", '.')`
- **Selected implementation:** **[At a glance, full specification below](readable_specs/SPECS.md#readable-specsat_a_glance):** The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full.
- **Metric:** **[Real measurement](readable_specs/SPECS.md#metric-for-readable-specifications-readme-fidelity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pages generated from specifications, and pages made to differ from what their specifications generate. Pass rule: a case passes when a page equals what its specifications generate, or a page made to differ is reported. Ensures: Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. Limits: It sees that a page matches its specifications, not that either is right or readable.
- **Metric:** **[Real measurement](readable_specs/SPECS.md#metric-for-readable-specifications-readme-glanceability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents' pages as a first-time reader meets them at first sight, judged first by the properties of a clear page and then by simulated and real readers. Pass rule: the result is how much of what an intent is, how its solutions fit together and where to go next a reader gains; implementations compete and the best is kept. Ensures: Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next. Limits: Without a reader, it checks properties that a clear page has, which can't say whether a person finds the page clear. A simulated reader reads differently from a person. What a reader sees at first sight depends on where and how they read, which a count of lines only approximates.

### [Remote copy sync](remote_copy_sync/README.md) (`remote-copy-sync`)

**Purpose:** Let people correct an intent specification in the system where they already work.

**Approach:** Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost.

**Application question:** Where do people correct your intent's specification, and whose words should stand when both sides changed the same field?

**Out of scope:** Judging which of two conflicting corrections is right; a stated preference takes effect, and the other text is kept and shown for a person to judge. It's also not the connection to any particular system, which belongs to whoever uses that system.

- **Entry call:** `esoi.run("remote-copy-sync", '.')`
- **Selected implementation:** **[Two-way sync through an adapter](remote_copy_sync/SPECS.md#remote-copy-syncadapter_sync):** Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies. **Uses:** [Intent registry](../structure/intent_registry/README.md).
- **Metric:** **[Scripted check](remote_copy_sync/SPECS.md#metric-for-remote-copy-sync):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Scripted check](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every change reaches the other side whole and no text is lost, in each situation (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, the pairing between a specification and its copy lost). Scripts: python -m pytest implementations/python/tests/test_remote_sync.py -q, against a stand-in copy until a real system is paired. Ensures: Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost. Limits: Without a real system the copy is a stand-in, so the limits of a real system (how often it may be called, the types of its fields, removals it makes itself) are not seen. It sees that text arrives, not whether people then correct more where they work.

### [Review tracker](review_tracker/README.md) (`review-tracker`)

**Purpose:** Bring the whole of an intent and its latest results before its owner for review.

**Approach:** Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns.

**Application question:** What intent do you want to review, and what kinds of its specifications do you want to see?

**Out of scope:** Judging whether a result passes; this solution shows that judgement and keeps the reviewer's response to it. It's also not where a specification is written or corrected.

- **Entry call:** `esoi.run("review-tracker", '.')`
- **Selected implementation:** **[Spreadsheet of the whole network](review_tracker/SPECS.md#review-trackertracker-and-sheet):** The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again.
- **Metric:** **[Real measurement](review_tracker/SPECS.md#metric-for-review-tracker):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: review decisions, each made by a simulated or real intent owner from what is shown alone; where no one reviews (the offline tier) a decision is a case: a specification found beside its latest result, or a note found again after what is shown is refreshed. Pass rule: a decision passes when it is made from what is shown alone with the note on each kept; the value is the share of decisions that pass, over all decisions evaluated. Ensures: Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept. Limits: It sees whether a decision could be made and a note was kept, not whether the decision was a good one, nor whether the owner's contributions move toward the parts of the structure where they yield the most value. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

### [Solution consideration](solution_consideration/README.md) (`solution-consideration`)

**Purpose:** Inform every judgement about a solution with what that solution has already learned.

**Approach:** Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available.

**Application question:** What matter do you need to judge, what solution does it concern, and how much can the briefing hold?

**Out of scope:** Reaching the verdict; this solution prepares what whoever judges reads, and they decide. It's also not the choice of which solutions a matter concerns.

- **Entry call:** `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})`
- **Selected implementation:** **[Network by closeness](solution_consideration/SPECS.md#solution-considerationnetwork_tiered):** A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out. **Uses:** [Solution relevance](solution_relevance/README.md).
- **Metric:** **[Real measurement](solution_consideration/SPECS.md#metric-for-solution-consideration):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: cases, each with the facts a supported verdict depends on and what to leave out, and where an AI judges, the supported verdict. Pass rule: a case passes when the briefing holds the facts the verdict depends on and leaves out what the case says to leave out (where an AI judges, when the supported verdict is reached); the result is balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. Limits: Where no one judges (tier 2), it sees whether the deciding fact is present, not whether a reader uses it. Most cases are constructed after one real occasion or drawn from ESOI's own specifications, so other intents may differ. The cases on knowledge are few and were written alongside the selection they test.
- **Metric:** **[Metric fit](solution_consideration/SPECS.md#metric-for-solution-consideration-fit):** Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Metric fit](solution_consideration/README.md):** Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.

### [Metric fit](solution_consideration/README.md) (`measure-solution-consideration-fit`)

**Purpose:** Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.

**Approach:** Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1.

**Application question:** Which metric is rated, and which question of validity is asked of it?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Solution relevance](solution_relevance/README.md) (`solution-relevance`)

**Purpose:** Identify every solution a matter concerns.

**Approach:** Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each.

**Application question:** What matter do you want matched to your solutions, and to how many of them?

**Out of scope:** What each solution then makes of the matter. It's also not a search for a specification to read.

- **Entry call:** `esoi.run("solution-relevance", ...)`
- **Selected implementation:** **[Word matches weighted by connections](solution_relevance/SPECS.md#solution-relevanceindex_with_links):** A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out. **Uses:** [Specification search](spec_search/README.md).
- **Metric:** **[Metric fit](solution_consideration/SPECS.md#metric-for-solution-consideration-fit):** Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Metric fit](solution_consideration/README.md):** Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- **Metric:** **[Real measurement](solution_relevance/SPECS.md#metric-for-solution-relevance):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: matters, drawn from requests and from summaries of changes in history, each with the solutions it concerns. Pass rule: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. Limits: A case drawn from history takes the summary of a change as the matter, which is shorter and more technical than a person's request, and a change that altered something for an unrelated reason labels a solution it did not concern. The cases labelled by hand are few. The cost of an implementation that calls an AI is an estimate.
    - **[Labelled-answer check](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The matters and the solutions each concerns, labelled by hand and from history before any implementation is scored; an implementation that learns is scored only on matters it did not learn from.

### [Specification search](spec_search/README.md) (`spec-search`)

**Purpose:** Bring each reader the specifications that bear on their task.

**Approach:** Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears.

**Application question:** What task are you beginning, and how many of the specifications that bear on it do you want to read?

**Out of scope:** Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.

- **Entry call:** `esoi.run("spec-search", ...)`
- **Selected implementation:** **[Staged search with a confidence gate](spec_search/SPECS.md#spec-searchlexical-vector-gated):** Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, as Word ranking proposes them, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer. **Uses:** [Word ranking](spec_search/word_ranking/README.md).
- **Metric:** **[Real measurement](spec_search/SPECS.md#metric-for-specification-search):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: tasks, each with the specifications it concerns, and tasks that concern none. Pass rule: a task passes when every specification it concerns is among the few returned and nothing is returned for a task that concerns nothing; the value is the average over tasks. Ensures: Ensures each reader receives the specifications that bear on their task, and an indication when none do. Limits: Which specifications a task concerns is a labeller's judgement, so the metric inherits what the labeller noticed. With no judgement of meaning supplied, a task that shares no words with what it concerns is expected to be missed, and what an intent's own judgement adds is seen only where that intent measures it.
    - **[Reference-set check](../optimization/measurement_harness/reference_set_check/README.md):** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
      - **Parameters:** For each task the specifications it concerns, none forbidden, and the cap of a few returned; a task that concerns nothing needs none, and anything returned for it fails.

### [Specification correction](specification_correction/README.md) (`specification-correction`)

**Purpose:** Let an intent owner correct a specification at the moment and place they notice a fault.

**Approach:** Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime.

**Application question:** What do you want to correct in a specification, and whose words should stand if the same field was changed elsewhere meanwhile?

**Out of scope:** Deciding what a specification should say, or whether a correction improves it.

- **Entry call:** `esoi.run("specification-correction", '.')`
- **Selected implementation:** **[Field-by-field correction](specification_correction/SPECS.md#specification-correctionspecs_page):** Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it. **Uses:** [Intent registry](../structure/intent_registry/README.md), [Readable specifications](readable_specs/README.md).
- **Metric:** **[Scripted check](specification_correction/SPECS.md#metric-for-specification-correction):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Scripted check](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: a correction takes effect at the first attempt, only what was changed reaches the specification, and no other change is lost. Scripts: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q; the steps each correction took from noticing the fault are kept beside the result. Ensures: Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost. Limits: It counts whether a correction took effect and what it cost, not whether the correction improved the specification. A simulated intent owner notices and corrects differently from a person.

### [Specification writing](specification_writing/README.md) (`specification-writing`)

**Purpose:** Represent the intent owner's meaning exactly in every specification.

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing.

**Application question:** What specification do you want rated against what you mean, and who should rate it?

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.

- **Entry call:** `esoi.run("specification-writing", '.')`
- **Selected implementation:** **[Rated writing taught by corrections](specification_writing/SPECS.md#specification-writingrate-and-rewrite):** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. **Uses:** [Cascading comparison](../optimization/leaderboard/README.md), [Intent registry](../structure/intent_registry/README.md), [Readable specifications](readable_specs/README.md), [Guidance distribution](the_standard/skill_distribution/README.md).
- **Metric:** **[Specification quality](specification_writing/SPECS.md#metric-for-specification-writing):** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Specification quality](specification_writing/README.md):** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

### [Specification quality](specification_writing/README.md) (`measure-specification-quality`)

**Purpose:** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

**Approach:** A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result.

**Application question:** Which specifications do you want rated?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Framework guidance](the_standard/README.md) (`the-standard`)

**Purpose:** Enable anyone to apply ESOI without its author.

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Application question:** What intent do you want to apply ESOI to, and will a person or an AI do it?

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

- **Entry call:** `esoi.run("the-standard", '.')`
- **Selected implementation:** **[Documentation by reader need](the_standard/SPECS.md#the-standarddocumentation-folder):** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps. **Uses:** [Application steps](the_standard/the_steps/README.md), [Guidance distribution](the_standard/skill_distribution/README.md).
- **Metric:** **[Application effort](../SPECS.md#metric-for-framework-application):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Application effort](../README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Guidance sufficiency](the_standard/SPECS.md#metric-for-framework-guidance):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Guidance sufficiency](the_standard/README.md):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

### [Guidance sufficiency](the_standard/README.md) (`measure-docs-and-templates`)

**Purpose:** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Approach:** Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention.

**Application question:** What does the newcomer set out to apply, and from which guidance alone?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [ESOI behaviour judge](esoi_for_ai/esoi_behaviour_judge/README.md) (`esoi-behaviour-judge`)

**Purpose:** Judge whether AI work acts by ESOI's principles as ESOI's author would.

**Approach:** Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts.

**Application question:** What should judge your AI's work by ESOI's principles, in what situations, and with what examples of your own verdicts?

**Out of scope:** The quality of work in general; only whether it acts by the principle at stake.

- **Entry call:** `esoi.run("esoi-behaviour-judge", '.')`
- **Selected implementation:** **[AI judge by stated criteria](esoi_for_ai/esoi_behaviour_judge/SPECS.md#esoi-behaviour-judgemodel-judge-on-the-rubric):** An AI reads each piece of work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the work that plainly fails.
- **Metric:** **[Real measurement](esoi_for_ai/esoi_behaviour_judge/SPECS.md#metric-for-esoi-behaviour-judge):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: examples of work with a known verdict, some that should pass and some that should fail. Pass rule: an example passes when the judge gives the known verdict; the counts passed that should fail and failed that should pass are kept beside the value, and a thirty-example tier needs 0.9 of them. Ensures: Ensures a judge's verdicts on an AI's work agree with those ESOI's author would give. Limits: Agreement is only as good as the source of the known verdicts: where they come from whoever wrote a judge's criteria, it shows consistency with that writer, not calibration against the author. The examples are few and were written for the purpose, so agreement on work as it arises may differ.
    - **[Labelled-answer check](../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The examples and their known verdicts, each marked as the author's own or as written by whoever wrote the judge's criteria; the share that are the author's own is kept beside the result.

### [Word ranking](spec_search/word_ranking/README.md) (`word-ranking`)

**Purpose:** Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.

**Approach:** Rank every specification by the words it shares with the task, propose the few that rank highest, and keep one line of each for scanning.

**Application question:** What task's words should be matched against your specifications, and how many specifications should be proposed?

**Out of scope:** Meaning beyond the words: a specification that bears on a task worded differently is not found here. It's also not the decision of what reaches the reader, only of what is proposed.

- **Entry call:** `esoi.run("word-ranking", ...)`
- **Selected implementation:** **[Weighted words](spec_search/word_ranking/SPECS.md#word-rankingweighted-tfidf):** A word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. A specification's rank is the sum of what each word it shares with the task counts, with singular and plural forms taken as one word.
- **Metric:** **[Real measurement](spec_search/word_ranking/SPECS.md#metric-for-word-ranking):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: labelled tasks over the library's own specifications, and the scan of one line for each specification. Pass rule: a task passes when every specification it concerns is among the first few ranked, and the scan passes when its lines, all taken together, are under a set fraction of every specification in full. Ensures: Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full. Limits: A task that shares no words with the specification it concerns is expected to be missed. The tasks are labelled over this library's own specifications, so the result may not hold for specifications written in another vocabulary.
    - **[Reference-set check](../optimization/measurement_harness/reference_set_check/README.md):** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
      - **Parameters:** For each task the specifications it concerns, none forbidden, and the cap of the few ranked; the scan's cap is the set fraction of every specification in full.

### [Guidance distribution](the_standard/skill_distribution/README.md) (`skill-distribution`)

**Purpose:** Deliver an author's current guidance, whole and safe, to all who would apply it.

**Approach:** Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive.

**Application question:** Where do you keep your guidance, what of it is for others, and what must stay private?

**Out of scope:** What the guidance says; its author decides that. It's also not where a shared copy is hosted, nor who may receive it.

- **Entry call:** `esoi.run("skill-distribution", '.')`
- **Selected implementation:** **[Generated public copy](the_standard/skill_distribution/SPECS.md#skill-distributiongenerated-public-copy):** The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step.
- **Metric:** **[Real measurement](the_standard/skill_distribution/SPECS.md#metric-for-guidance-distribution):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: copies of an author's guidance: sound, stale, differing from another copy, holding planted private content, and a fresh installation beside the published copy. Pass rule: a case passes when verification answers correctly: a sound copy passes, a copy that is stale, differs or holds private content is caught, and a fresh installation equals the published copy. Ensures: Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it. Limits: It sees only the kinds of difference and of private content its cases plant, so private content of a kind the author did not name is not seen. A copy already in someone's hands that has since fallen behind is not seen.

### [Application steps](the_standard/the_steps/README.md) (`the-steps`)

**Purpose:** Guide anyone applying ESOI to their next step.

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** What intent or change are you starting, and how large is the work?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete ordered steps](the_standard/the_steps/SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. **Uses:** [Guidance distribution](the_standard/skill_distribution/README.md).
- **Metric:** **[Steps followed](the_standard/the_steps/SPECS.md#metric-for-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Steps followed](the_standard/the_steps/README.md):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

### [Steps followed](the_standard/the_steps/README.md) (`measure-steps-followed`)

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Application question:** Which order of steps is followed, and which change is made partway?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Approach choice](approach_choice/README.md)** (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- **[Approach choice quality](approach_choice/README.md)** (solution with implementations): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- **[ESOI applied to AI behaviour](esoi_for_ai/README.md)** (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- **[Intent orientation](local_application_index/README.md)** (solution with implementations): Orient those who carry out intents to where each intent is specified.
- **[Readable specifications](readable_specs/README.md)** (solution with implementations): Display an intent specification for people to understand at a glance.
- **[Remote copy sync](remote_copy_sync/README.md)** (solution with implementations): Let people correct an intent specification in the system where they already work.
- **[Review tracker](review_tracker/README.md)** (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- **[Solution consideration](solution_consideration/README.md)** (solution with implementations): Inform every judgement about a solution with what that solution has already learned.
- **[Metric fit](solution_consideration/README.md)** (solution with implementations): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- **[Solution relevance](solution_relevance/README.md)** (solution with implementations): Identify every solution a matter concerns.
- **[Specification search](spec_search/README.md)** (solution with implementations and parts below it): Bring each reader the specifications that bear on their task.
- **[Specification correction](specification_correction/README.md)** (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- **[Specification writing](specification_writing/README.md)** (solution with implementations): Represent the intent owner's meaning exactly in every specification.
- **[Specification quality](specification_writing/README.md)** (solution with implementations): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
- **[Framework guidance](the_standard/README.md)** (solution with implementations and parts below it): Enable anyone to apply ESOI without its author.
- **[Guidance sufficiency](the_standard/README.md)** (solution with implementations and parts below it): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/understanding/approach_choice](approach_choice/README.md), [implementations/python/esoi/understanding/esoi_for_ai](esoi_for_ai/README.md), [implementations/python/esoi/understanding/local_application_index](local_application_index/README.md), [implementations/python/esoi/understanding/readable_specs](readable_specs/README.md), [implementations/python/esoi/understanding/remote_copy_sync](remote_copy_sync/README.md), [implementations/python/esoi/understanding/review_tracker](review_tracker/README.md), [implementations/python/esoi/understanding/solution_consideration](solution_consideration/README.md), [implementations/python/esoi/understanding/solution_relevance](solution_relevance/README.md), [implementations/python/esoi/understanding/spec_search](spec_search/README.md), [implementations/python/esoi/understanding/specification_correction](specification_correction/README.md), [implementations/python/esoi/understanding/specification_writing](specification_writing/README.md), [implementations/python/esoi/understanding/the_standard](the_standard/README.md), [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_for_ai/esoi_behaviour_judge/README.md), [implementations/python/esoi/understanding/spec_search/word_ranking](spec_search/word_ranking/README.md), [implementations/python/esoi/understanding/the_standard/skill_distribution](the_standard/skill_distribution/README.md), [implementations/python/esoi/understanding/the_standard/the_steps](the_standard/the_steps/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
