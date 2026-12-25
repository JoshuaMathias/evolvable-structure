# How a solution is applied, from start to finish

Whatever an intent owner or an actor (proposed: end user) needs to do on an intent, it should be one call to the next solution to apply, shown as a form with its question, inputs, parameters and context. This page shows that flow at the level of solutions, and, nested in it, the flow for writing specifications. The detail with the code references and the proposals is in [the AI companion](../reference/how-a-solution-is-applied-ai-detail.md).

## From what somebody says to somebody doing it

A person says what is on their mind, in any order and as much as they like. Everything it answers is filled in at once. Where several things could be done, they are compared and the person chooses before anything is asked about one of them. Then somebody does something, and it is looked back at.

| Step | What goes in | What comes out | Who can do it | Done again when |
|---|---|---|---|---|
| 1 Gather | What was said, everything that is open, the solutions there are | Every option in one list: a line, a planned step, a solution of this project or a library, another way, an idea nobody had. What the words say about each is filled in | Anyone | The choice was wrong, is reached or no longer holds, or its owner asks |
| 2 Show | The options and how they compare | The best few, and how many more there are | ESOI shows it, by itself | Each time something is to be chosen |
| 3 Compare | The options, what is known of the person | The best few in order: why the first comes first, what would make each other one come first | Anyone who knows the person | A problem or an ideal changes; for something new, only that against what was chosen |
| 4 Choose | The best few, or all of them | What they will do, by number or in their own words | The intent's owner, or whoever they hand it to | What the choice rests on is gone, its owner says it is no longer right, or something new comes before it |
| 5 Apply | The chosen one, with what their words say about its values, how, who does it and how to tell that it works | Their answers, shown together and confirmed, changed or added to in one reply; a contradiction is shown with both answers | Anyone works them out; the intent's owner confirms | A value is still open, contradicts what they said, or would change |
| 6 Run | The line, its values, how, the usage notes, and the inputs, which are explained and given each time | Whether it worked, and what happened | The solution's operator | Every time: many times for one choice |
| 7 Look back | What happened | Another value, another way or something to know next time; or it was the wrong choice, and the other options come back | Anyone; the owner, when what they chose would change | It didn't work, or its owner says that the choice was wrong or is reached |

**Nobody does all seven each time.** What each step gives is kept, with what it rests on, and used again while that holds. `esoi next` goes to the first step whose result is missing or no longer holds, names it (`step` in the data), and says in one line why something is asked again: "Your choice from Monday no longer holds: "My shift ends at 11" is no longer there." When a text it rests on was only reworded, the choice goes on, and the next screen asks once: "You changed the wording of "My shift ends at 6". Is your choice still right?" So on most days the person sees their own part of step 6, or nothing at all. A choice rests on the problems and ideals its line serves (all of them where it names none), and on what else it was said to rest on (`rests_on`). The options and their comparison are kept in `esoi/interactions/`, for all owners who share that store; that a line is only an option is in `applied_solutions.csv` too (`state`), so every copy of the project knows what was chosen.

**Choosing costs no turn when there is nothing to choose.** With one option, or when the person plainly said what they will do ("I will", or Decided), the flow goes on to step 5. "I'd love to" and "maybe" are options. If a comparison puts something else first, that is said once, in one line.

**Nothing is recommended without its reason,** the strongest other option and how many were compared. While nothing was, the screen says "Not compared with anything else yet." What wasn't chosen is kept with its reason and what would make it come first: `esoi answer --options` shows all of it. A way that was tried is set aside only with what was tried, over which range, and what would make it worth another try.

**Why it was chosen is kept with the choice.** Before the choice, `Why` and `Comes first if` are drafts of one field, `[Applied solution: Reason]`. Afterwards the reason stands in the `reason` column of the line in `applied_solutions.csv` and travels with the project: why this one comes first, what it was chosen instead of, and what would have made the strongest others come first. When the person gave a reason of their own (`reason` beside `choose`, or `--because`), their words are kept instead and marked as theirs (`human_written_fields`); one that somebody else worked out is not. When nothing was compared and nobody said why, it stays empty.

**Why the answer is this one is another field**, `[Application: Reason]`, in the column `answer_reason`: "Noon, since lunch is free" is a reason for noon, and not for walking. It isn't shown by itself. `esoi answer --options` shows it, `--json` has it, and whoever drafts an answer for the same solution later gets the earlier ones with their reasons (`answers_before`).

**Ways are compared too, and have neither reason.** A way is an implementation, one of the alternatives that carry out the same solution. What speaks for it and against it, and what was tried over which range, goes to its Advantages and Disadvantages.

**Who does a step** is said by the [operator](../reference/operator.md) of the solution that carries it out: `brainstorm-specifications` (1), `readable-specs` (2), `understand-next-focus` (3), `approach-choice` (4), `apply-solution` (5), the chosen solution itself (6) and `keep-metric-record` (7). ESOI names one for steps 4 and 5, the intent's owner; an empty one means anyone. The owner sets another by applying that solution to the intent with an operator, in any words that set its limits: "Ana chooses, as long as it costs nothing". Then Ana is asked and the owner isn't. An automation does its step by itself, and nobody is asked. ESOI itself calls no model.

**Where an answer comes from decides what happens to it.**

| | Means | Then |
|---|---|---|
| Stated | They would say "yes, that is what I said" | Used, and not asked again |
| Implied | Worked out from their words | Shown with those words until they say something about it |
| Suggested | Nothing they said is behind it | Shown as a suggestion |

How sure they are is kept where their words show it, and shown beneath what they said with those words: `Certainty: Just an idea so far ("maybe")`. "B is definite" changes it (`esoi answer --certainty B=Decided`). What is only an idea comes after what is sure, and is handed over as something to try out. A draft has no certainty until they have seen it. "I don't know" is an answer too: the same isn't asked again, and options are suggested. An answer they said nothing about in their reply is neither kept nor cut, and comes back once, later. An option they said nothing about stays an option.

**Every item says the exact field it fills.** A line that is shown has its field behind it, such as `[Application: Arguments, wind down]`, by the name the template gives it. `Solution` stands for what the solution itself holds, for everyone who applies it. What belongs to this one use of it is a field of the `Application` (Answer, Arguments, Certainty, Reason) or of the `Applied solution` (Reason, Operator, Implementation), and the `id` in the data is then the `applied_id` of its [row](../how-to/apply-a-solution-to-an-intent.md#the-row). An intent can apply one solution more than once, with one row each. In the data (`--json`) an item is `label`, `value`, `field` (`type`, `id`, `field`, `part`), `applied_as`, `origin`, `words` and `certainty`; where it fills more than one field, `also_fills` names the others. The one item without a field is how something went: it says which metric it is a `result_of`.

**How the screen is read.** What they said comes first and needs no yes. What was worked out or suggested follows, counted, each as a question with its answer, and `From:` with their words where it was worked out from them. Without a `From:` it is a suggestion. A parameter is asked in the words behind its name, so write them as a question to the person: `length (How long will it take?)`. A measure of success names a parameter in braces, `Nights a week asleep by {asleep_by}`, and is read with this use's value. Something they said in two ways comes before everything else, with both sayings. Lines of what to do have a letter and answers a number, which stay the same, so that a reply can be "4: a bath, drop 5". A person at a terminal sees it styled and wrapped to the window (`NO_COLOR` turns that off); a file, a pipe and an AI agent get the same words as plain text.

**Who is prompted, and when.** The owner: to choose, where there are several options, once for everything understood of the chosen one, and again only for what is still open, contradicts what they said, or would change what they chose. The operator: when a line is ready, with what to know this time. A required operator is waited for. An automation does it by itself, and nobody is asked; until it runs, whoever sets it up is the operator. Without an operator, anyone can do it.

### An example

Somebody says: "I'm wiped after work, mostly because I'm on my phone till 1. I'd love to be asleep by 11 on work nights, and maybe walk a bit before I get home." Those are two options. Whoever reads it adds others, compares the best, and they are shown:

```
NEXT, OUT OF 5 OPTIONS

  1  Asleep by 11 on work nights [Application: Answer]
     Why:              The other options work better once you are rested [Applied solution: Reason]
  2  Walk a bit before I get home [Application: Answer]
     Comes first if:   You already sleep enough [Applied solution: Reason]
  3  Ask about a different shift [Application: Answer]
     Comes first if:   Two weeks of better sleep change nothing [Applied solution: Reason]

Compared with each other: 3 of the 5.

What will you do? Reply with a number, or in your own words. "Show all" lists the other 2.
```

They answer "1". Only what that one still needs is shown. "1, but by midnight" or "1, and all good" would do both at once:

```
WHAT YOU TOLD ME

  What gets in the way?   I'm on my phone till 1, so I'm wiped after work [Problem: Description]
  What will you do?       A. Asleep by 11 on work nights [Application: Answer]
                             Certainty: Leaning ("I'd love to") [Application: Certainty]

PLEASE CHECK THESE 6 ANSWERS

About your goal overall

  1  What should we call this? [Intent: Name]
     Answer: Energy after work

  2  What is it like once this goes well? [Intent: Vision Statement]
     Answer: I come home with energy left for the evening
     From:   "I'm wiped after work"

  3  What would you notice? [Ideal: State Description]
     Answer: I wake up rested on work days
     From:   "I'd love to be asleep by 11 on work nights"

About A: Asleep by 11 on work nights

  4  How will you wind down? [Application: Arguments, wind down]
     Answer: Phone out of the bedroom at 10:30 pm
     From:   "I'm on my phone till 1"

  5  What is one way to do it? [Implementation: Description]
     Answer: Leave the phone charging in the kitchen

  6  How will you tell that it works? [Solution: Measures of Success]
     Answer: Nights a week asleep by 11 pm
     From:   "asleep by 11 on work nights"

Reply in your own words, for example: "All good", or "6: your own answer".
```

They answer "All good", and whoever does it is handed:

```
TO DO NOW

  What to do            Asleep by 11 on work nights [Application: Answer]
  Who does it           Anyone [Solution: Operator]
  Solution it applies   Keep a set bedtime [Solution: Name]
  Wind down             Phone out of the bedroom at 10:30 pm [Application: Arguments, wind down]
  How to do it          Leave the phone charging in the kitchen [Implementation: Description]
  Find out this time    Whether anything makes tonight different [Solution: Inputs, tonight]

AFTERWARDS, SAY HOW IT WENT

  How to tell that it works    Nights a week asleep by 11 pm [Solution: Measures of Success]
  If it was the wrong choice   Say so and why: 4 other options are kept
```

It didn't: "Phone was in the kitchen but I got it at one." Two things are asked: what should change, and whether it was the right choice. If it wasn't (`esoi answer --wrong "WHY" --apply`), the other options come back, with what they learned. If it was, what follows is kept with the solution, a new way to do it and something to know next time, and the new way comes first the next time. When the same solution is applied in another intent, the way that worked and what was learned come along. What is true for one use only (`"field": "here"`) stays with it, and what must never happen (`"field": "never"`) is shown to whoever does it, each time. A person who works alone, with nobody to read their words, is asked one short question at a time instead, and answers what is shown by its number: `esoi answer --choose 1 --apply`, then `esoi answer --answer 4="A bath" --cut 5 --keep all --apply`.

### The call

`esoi answer INTENT` prints what is understood and open, with the form of an answer; `--json` gives it as data. `esoi answer INTENT --from FILE --apply` takes the answers back, from any caller. All of it is checked first, and written together or not at all. The words an answer came from have to be found in what the person said.

```json
{"said": "1. A bath, not the phone rule. No kitchen, and my phone keeps me up. The rest is good.", "choose": 1, "keep": "all", "cut": [5],
 "answers": [{"about": 4, "answer": "A bath", "origin": "stated", "words": "a bath"},
             {"about": "problem", "answer": "My phone keeps me up", "origin": "stated", "words": "my phone keeps me up"},
             {"about": "way", "for": "A", "answer": "Lend the phone out overnight", "origin": "suggested"}]}
```

The same reply can bring `options`, a comparison (`compare`), what the choice rests on (`rests_on`) and what became of an earlier one (`choice`):

```json
{"options": [{"answer": "Ask about a different shift"}],
 "compare": [{"option": "Asleep by 11 on work nights", "why": "The other options work better once you are rested"},
             {"option": "Ask about a different shift", "first_if": "Two weeks of better sleep change nothing"}]}
```

The acts of `esoi next --json` say what is asked: `gather-options`, `compare-options` and `choose-option`, `apply-option` for a chosen idea that no solution does yet, then `keep-applied`, `answer-application-question`, `carry-out` and `look-back`. Each has its `step`, its `holder`, `how` that one is asked where it differs (`run`: nobody is; `wait`: somebody else is waited for) and, for the first three, the `options`. An act with an empty `question` asks nobody who reads it.

What a person said is kept in `esoi/interactions/`, which version control leaves out unless its `.gitignore` is emptied. How each try went is kept with the project's other results.

## Roles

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

## The flow

Marks: `[exists]`, `[specified]` (written down, not built), `[gap]` (no solution carries it). A condition is a Python expression over names bound before it (for example `if tier_results.failed_tiers and attempts < 3:`), and every loop names a stopping rule and a maximum. The flow runner executes `bind`, `if`, `for_each`, `repeat_until`, `pause`, `ask_model` and `call` (built). `esoi flow new INTENT [--template converge|loop]` writes a valid starter `flow.json` (`loop` has a `bind`, a `repeat_until` with a `max` and an `if`; `converge` is the converge flow; with no template, a `bind`, a `for_each` with a `pause` and an `ask_model`), and `esoi learn flows` prints the grammar.

```
next_focus = understand_next_focus(recipient, intent)             [specified]
  has_intent = intents_of(owner)                                [gap, see "No intent yet"]
  if not has_intent:
      intent = start_where_owner_is(owner, top_of_mind)             [specified]
  specs = specifications_of(intent)                              [gap, a read]
  if specs.is_empty:                                              # no problems, ideals or solutions
      step = specify(intent, first_type="problems")                [specified; then ask again from the top]
  else:
      milestone = work_toward_next_milestone(intent)                  [exists]
      tier_results = tier_results(milestone)                          [gap]
      if not tier_results.has_results:
          step = run_next_tier(milestone)                             [exists, as a task line]
      else:
          step = advance_a_solution(solution, tier_results)         [specified, working name]
  form = application_form(step, intent)                           [gap]

output = apply(solution, intent, parameters, inputs, target_intent)
  candidates = find_applicable_solution(purpose, problems, ideals, within_class)   [exists as an interface, no finder]
  row = apply_solution(candidate, intent, parameters)             [exists: esoi apply]
  kept = kept_output(solution, inputs, parameters)                [exists, used by two solutions]
  if kept.reused:
      output = kept.outputs
  else:
      output = selected_implementation(solution, context)(inputs, parameters)      [exists; selection by metric is automatic]
  if output is a specification:
      keep_an_artifact_current(target_intent, output, mode)       [specified]

specify(intent):                                  # reached when the next step is to specify; runs inside apply(write_specifications)
  repeat until owner_confirmed or not pass_changed, at most 5 times, then ask the owner:   [specified]
      type = decide_next_to_specify(state)                        [gap]
      one_liners = brainstorm_specifications(type, intent)        [specified]
          for each measure of success: find a metric solution by purpose, or create one   [specified]
          for each candidate: find_applicable_solution, then apply_solution if one fits    [specified]
      kept = owner_input(one_liners)                              [specified]
      specs = write_specifications(kept, type)                    [exists as helpers]
      owner_input(specs)                                          [specified]
```

## No intent yet

(Here "actor" is the specifications' word; proposed: end user.)

A person with no intent gets the entry Start where the owner is (specified, nothing built). All values below are proposals, not final.

- **Who decides "has an intent".** No solution owns it today. Proposed: Hold intent specifications answers `intents_of(person)`, and Start where the owner is acts on the answer. An intent counts if the person is its owner (the intent's `owner` field), and is not archived. Today an intent has one `owner` field and no archived marker, so co-owning and archiving need new fields. Built: with two or more parent-less intents and none named, `esoi next` returns the `choose-intent` act, which asks which of the listed intents this is about, or whether it is something new (answering the entry question); it no longer picks the first silently. Proposed: the form in the product that asks the same question.
- **The entry question.** Start where the owner is asks one question, "What's top of mind right now?" (it asks for the input `top_of_mind`, so it belongs to the entry itself and is not its application question). A prompt sent to ESOI, AHOHS or the task runner with nothing else is automatically the answer, and the question is asked aloud only when nothing was given. The question is asked once; an empty answer, "I don't know" or nothing said goes straight to Specify an integrated self (Life Design), with no re-ask. Today ESOI has no such binding: `esoi next` takes an id, `esoi spec prompt --task` takes text, and the task runner passes the prompt as the user message. The binding is proposed. The single question replaces the two earlier ones (starting point, and current focus).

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

- **What the person sees.** Life Design is in ESOI: translated from the product's life design flow into ESOI and then back. What goes first depends on what is top of mind. When nothing is said and there is no project context, the default is Life Design (for a project it is not the route), an implementation of a solution to specify one integrated self with a coherent set of top-level intents. The specification's own text, "Life Design comes first", is therefore right as the default. Both solutions are specified (`start-where-owner-is` with the implementation `product-esoi-integration`, and `specify-integrated-self` with `life-design-flow`), and none of their implementations is selected or built. The solution is drafted in the companion. The outside `@life-design` library that the top intent refers to is not read here. Until an implementation is selected, the actor (expected: an AI) asks the entry question in chat and, for Life Design, follows the companion's draft.
What `esoi next` returns today (run in this repository's source, version 0.18.0, in fresh fixtures, with `--config` the fixture). With `--json` the output always nests the act: `{"kind": ..., "act": {...}}`; for an intent it also carries `intent_id`, `intent_name`, `containing`, `next`, `down` and `has_container`, and the `act` of an intent has the keys `kind`, `applies`, `parameters`, `holder` and `text`. The human text of an act on an intent starts with "Next act:"; the `text` field in the JSON does not.
- No `esoi.toml` above the working folder (and no `--config`): `Error: No esoi.toml or [tool.esoi] table found`, exit code 2.
- An `esoi.toml` with no intent: an act of kind `entry`, exit code 0. Text: "no intent yet: apply Start where the owner is (start-where-owner-is). Its question: What's top of mind right now? As specified, a prompt given with nothing else is to be taken as the answer, so the question is to be asked once, and only when nothing was given; an empty answer or I don't know goes straight to the default entry, Life Design, with no re-ask (specify-integrated-self). Holder: not required; whoever applies the solution (an AI or the person)." With `--json` the act has `applies`, `question`, `default`, and empty `holder {type, name}` and `perspective {kind, name}`.
- An intent whose five specification files are empty: an act of kind `specify-first-type`. Text: "the intent has no specifications yet: apply Write specifications (specification-writing) with specification_type=problems. Candidate one-liners are proposed from the intent's focus, and the owner keeps, cuts or rewords them before any field is written in full." The act has `"applies": "specification-writing"`, `"parameters": {"specification_type": "problems"}` and an empty `holder`.
- An intent with some types specified: an act of kind `specify-next-type`. Text (a body intent with one problem): "the intent has 1 of its 3 types specified: apply Write specifications (specification-writing) with specification_type=ideals." The values of `specification_type` are plural everywhere: `problems`, `ideals`, `solutions`.
- Several parent-less intents and none named: an act of kind `choose-intent`. A subfolder intent under a top intent is not parent-less: parent-less means no parent folder and an empty `implements`, so a project with one top intent and subfolder intents no longer returns this act (checked: a top intent plus three subfolder intents returned the specify act for the top intent). Text for several top intents (an init project plus an intent `garden`): "several intents have no parent, so none is picked for you. Which of these is this about, or is it something new? t (t); garden (Garden). Naming one (`esoi next ID`) continues with it. Something new means answering the entry question, What's top of mind right now? (the entry: start-where-owner-is). Holder: not required; whoever applies the solution (an AI or the person)." The act has `question`, `candidates` (a list of `{id, name}`; an intent with no name is shown as "(unnamed)", not run in a fixture), `entry`, `entry_question`, and empty `holder` and `perspective`.
- A fresh `esoi init` folder is not empty: it holds the example intent, so `esoi next` prints that example solution's first milestone.

The entry act's own text says what is specified: the question is "to be asked once", and only when nothing was given; an empty answer or "I don't know" goes straight to Life Design with no re-ask; and "Holder: not required; whoever applies the solution (an AI or the person)". `esoi next --prompt TEXT` binds the prompt as the answer (built). It acts on a clear top candidate, and otherwise returns one question with at most four specification candidates plus find, learn, new-intention, none and whole-life, each with its exact command (real output in the companion). The `holder` and `perspective` fields of the acts are empty because `start-where-owner-is` names none. `esoi next --help` now prints its options and the subject. The `understand-next-focus` inputs `recipient`, `intent` and `scope` have no command-line flags today (`esoi next` takes only a subject, `--json`, `--all`, `--target`, `--met`, `--work`, `--artifacts`, `--by` and `--replace-human`).

Built: the four acts above. Not built: `esoi next` returns the act and does not ask the question, apply the entry or run the Specify loop.

- **When the intent is empty.** A new intent has no problems, ideals, solutions or milestone, so there is no next milestone. Understand next focus still answers: the next focus is to specify the first type, problems (the order is problems, ideals, solutions), through the Specify loop, and then the flow starts again from the top. The person sees candidate one-liners proposed from their focus, and keeps, cuts or rewords them; nothing is written in full until they have given that feedback.
- Interim for the empty intent, while Brainstorm specifications and the Specify loop are not built: the actor (expected: an AI) proposes candidate problems as one-liners in chat from the intent owner's focus; the owner keeps, cuts or rewords them; then the actor writes each kept one with `esoi specs add INTENT problem|ideal|solution "TEXT" --apply` (built), or fills fields of an existing row with `esoi specs set ID FIELD VALUE --by ai`; `esoi check` names the fields only the owner can write. What the person sees: the one-liners in chat, then their edits applied, and nothing written in full before they have answered. Ideals and solutions follow the same way in that order (`esoi new solution ID --intent INTENT_ID` writes a solution's rows and code skeleton).
- **Reshaping.** Reshaping stops when the intent owner confirms; proposed: a maximum of 3 rounds, then the actor asks whether to continue (consistent with the loop rules: a stopping rule, a maximum, and an outcome at the limit).
- **The intent created from the answers.** The actor proposes the name (a short phrase from the answers) and the vision statement (a one-line present-tense sentence, "I am ...") from the answers, and the intent owner confirms them before the row is written. The owner of the new intent is the person (expected use). A new intention has no parent: the first intent of a project is its top intent, and later ones are subfolder intents. Later link (decided by Joshua, 2026-12-19, not built): when the owner's whole-life intent later has a solution this intent serves, the Specify loop records the link, recording the link with `esoi place CHILD --solution ID --apply`. The find-and-apply step (16.3) of the whole-life intent's loop finds it, and Hold intent specifications writes it after the intent owner confirms (the `esoi place` command, built). Nothing about a parent is asked at entry. It is written as a row of `intent.csv` in the person's own intent folder, never in a shared one.

Who creates the intent: `intent-registry:intent-from-confirmed-answers` of Hold intent specifications (`intent-registry`, the writer) is built, as `esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH] [--apply]` (a dry run without `--apply`). The actor proposes the intents from the owner's answers, the intent owner confirms each one (keep, cut or reword), and only then does the actor run it. It writes `esoi/<id>/intent.csv` (one row) and the five specification files with headers only, with no example content and no `esoi.toml`: a subfolder intent has no `esoi.toml` of its own, and the project's one at the root governs it. Tested in a scratch fixture: `esoi next <id>` returns the `specify-first-type` act; `esoi check` right after fails S8 (generated pages missing or out of date) until `esoi check --write-docs` and `esoi readmes` are run. What remains after that, for a later intent, is the S28 advisory (it is not connected to a solution yet), until it is placed with `esoi place`.

Running the writing commands: use the project folder as `--config` (for example `python3 -m esoi --config <project> intent add NAME --vision TEXT --owner NAME --apply`), because without it the command looks for `esoi.toml` from the working folder upward and fails from elsewhere. `--under` names an existing folder of the project, and it is relative to the config root. Tested from another folder: `--config ../proj` wrote the first intent into `proj/esoi/intent.csv`, and `--under sub` failed with "is not a folder" until `proj/sub` existed.

The command says the intent has no parent and is its own top-level intent. For the first intent that is true: it is the project's top intent. For a later intent, S28 treats a subfolder intent as a sub-intent and reports an unplaced one as an advisory (a root that is not the single top intent still errors), so where these pages say "no parent" for a later intent, read "no parent yet". `esoi place` is the fix.

`esoi init FOLDER` stays for a person's first project only. It still writes: `.gitignore`, `README.md`, `esoi.toml`; in `esoi/` the project's top intent `intent.csv` (name and vision statement empty), the five specification files holding an example solution, `components.csv`, `waivers.csv`, `esoi_template.csv`, generated pages and `tracker/`; `evaluation/` with example cases and a scorer; an example package; and `tests/test_greet.py`. Adding the first project for a person with no repository: make a folder with an `esoi.toml` (for example `package = "x"`, `layers = ["core"]`, `structure_dir = "esoi"`), then run `esoi intent add NAME --vision TEXT --owner NAME --apply`. Tested in a folder with only `esoi.toml` and an empty `esoi/`: the intent is written as the top intent (`esoi/intent.csv`) and `esoi next` finds it. The gap is that no command writes only `esoi.toml`: `esoi init` writes it together with the example project, so a person who wants a clean project writes the file by hand or removes the example. In an `esoi init` project the top intent already exists (its name and vision statement empty), `esoi specs set INTENT_ID name`, `vision_statement` and `owner` fill it, and `esoi intent add` then adds subfolder intents. The example solution stays until the owner removes it; removing it by hand (delete the example package, `evaluation/`, `tests/`, the root `README.md` and `esoi/tracker/`, and cut the five specification files to their header line) leaves S1 findings, and `esoi init --no-example` would fix that: proposed, not built.

With several parent-less intents, `esoi next` with no argument returns the `choose-intent` act (built); it no longer takes the first silently. Proposed: the form in the product that asks which intent the focus belongs to.

Writing an intent (built; checked in a fresh fixture). The dry run of `esoi intent add NAME --vision TEXT` (without `--apply`) is what the intent owner confirms; a later intent is reported as "placed in the folder of integrated-self, implements nothing yet". Then run `esoi check --write-docs` and `esoi readmes`, and again after every `esoi specs apply`. Options: `--by ai|owner` (AI wording counts as the AI's until the owner edits it), `--owner "a;b"`, `--id`, `--if-missing` (a repeated batch resumes), and `--under` is refused for the first intent and for folders outside the structure folder. The state is read from the folders, so `esoi next` is the resume. In a clean project `esoi check` still reports S1 (no `components.csv`) and S26 (empty files); the companion has the real output.

Rules inform a backlog (Joshua): "Life design is not appropriate for many projects. Rules like this shouldn't block, they inform backlog of things that could be done according to a milestone, in this case milestones may become unmet again after being met, with justified adjusted dates", and "whenever a rule is broken we can provide solution that would correct it; every rule should have a solution that can be used to correct it." Findings with a correcting step now: S1, S8, S28 (advisory). None yet: S22, S24, S26, S32.

Cases with no handler yet: handled now are s01, s02, s11, s15, s16, s20, s27, s28 and the cases named in the companion's table (s09 merge duplicates, s10 unavailable owner, s13 retire, s19 import, s21 budget out, s23 runtime failure, s24 rollback, s26 retrofit), each by a command; the other numbers (s03 to s08, s12, s14, s17, s18, s22, s25) are in the blind walks. Import (s19) is built (`esoi import`); proposing one-liners from imported material still needs a model or the owner. Retrofit and import stay outside the entry and are tracked as separate solutions.

Choosing what to do now, and replanning everything a person is responsible for (proposed, no code): two solutions, one that scores candidate milestones against the context (schedule focus, what was just worked on, location or time, constraints) with plain milestone order as the default, and one that adjusts milestone dates and order from past progress with a recorded reason. The default recipient is whoever the caller names, else the intent's owner, and the act prints who it assumed. The companion has the drafts.

Placing an intent (built; checked in a fresh fixture). `esoi next CHILD` for an unplaced intent returns a `place-intent` act: "Body isn't connected to anything yet. My life has these solutions. Which one does Body help carry out?", each choice a stable id with its exact command (for example `keep-fit` with `esoi place body --solution keep-fit --apply --by Me`) and a last choice `later`. Choices have no numbers. `esoi place CHILD --solution ID [--apply] [--replace]` is a dry run by default and refuses an unknown solution, an intent with no parent, an unknown intent, and an already placed intent without `--replace`. Who answers: `esoi next` prints the question; a person in a terminal runs the printed command, an AI actor asks the person in chat and then runs the chosen command, and the product shows buttons. See "Who stores what" below.

Pending choices, deferral and remembered answers (proposed). Open choices are derived from open findings that have a correcting solution, so none is lost. "Decide later" would record a deferral with a reason; what a deferral should inform (question quality, priority, who to ask, knowledge for the next actor) is an open item for the author. Confirmed choices are recorded as knowledge. ESOI states the choice, AHOHS Consciousness ranks it and decides who answers, and the product's decision-requests ask a person; ESOI does not decide who is asked or when. Nothing here is built except `esoi knowledge add`.

## Where an intent sits (proposed)

A project or repository should have one top intent that implements a known solution interface, tied to the owner's life intent (the integrated self). Today nothing assures that: many ESOI projects on the dev server, inside and outside the author's organization, do not tie up to anyone's integrated self (not checked). Rule S28 only allows a top intent's `implements` to be empty or to name another project's solution, and requires every intent in a subfolder to implement a solution of its parent.

Proposed: an intent has a placement. It is placed (it implements a solution of a parent, or it is a project's single top intent with the interface it implements) or unplaced (tracked until placed). An unplaced subfolder intent is an S28 advisory (built), a tracked state and not an error, and `esoi next` offers "place this intent" as an act. The actor does it (Find an applicable solution, extended to find parents), and the intent owner confirms. A new intention is created unplaced, and so is each Life Design intent after the first (the first is the project's top intent); the Specify loop (16.3) places them. Today S28 reports them as an advisory, until they are placed with `esoi place`. In the interim the intent owner, through the actor, either keeps the S28 findings (`esoi next INTENT_ID` still works) or places the intent now. Exact wording for the template field is in the companion.

Unplaced specifications and regrouping (proposed). A group of intents may be created to brainstorm first, or a set of problems, ideals and solutions may exist before their intents are known, and the grouping may evolve. Regrouping later is a normal act, not a failure. `esoi specs place` and `esoi specs gather` move rows only between the structure folder and the folders beside the code; `esoi specs move ID --to INTENT` (built) moves a row between intents, and `esoi intent add --unplaced` (built) writes a holding intent. An unplaced specification lives in a holding intent marked `unplaced`; proposed: `esoi next` offers "place this" and "regroup", the actor proposes and the intent owner confirms, and a brainstorm group is tied to the project's top intent by `implements`. Details are in the companion.

Scenarios the flow must cover: there are 28 (s01 to s28; the blind walks hold the full list). Named in these pages: s01, a person with no intent asks for help designing their life (the "No intent yet" section); s27, brainstorm a group of intents for a project and structure it later; s28, specifications with no intent yet are grouped and moved as understanding grows.

Diverse perspectives and samples (proposed). A tier may take a set of perspectives, so the remaining parts become (case, perspective) pairs, each recorded separately and combined by the weighing solution. How the pairs are batched, which model or holder runs them and at what cost is handed to AHOHS as questions. The companion has the detail; today a tier takes one perspective.

## Who stores what

- **ESOI** owns the specifications and a pluggable latest-interaction record: an opaque person key, with no chatbot. The caller passes the focus (`--focus`), ESOI does no free-text interpretation, and a caller's classifier (`ESOI_CLASSIFIER`) does. The record is in the default store, or in the one `ESOI_INTERACTION_STORE=module:factory` names.
- **AHOHS** owns identity, the queue and the ranking, and holds only pointers (the act id and the command) to what ESOI states.
- **The task runner and the product** own the conversation and the buttons: the product shows the choices as buttons that run the printed command, and its decision-requests are where a person is asked.

Still open, because it needs a model or a person: flow authoring (who writes `flow.json`), the learn judge (`ESOI_JUDGE`), proposing one-liners from imported material, how deep a retrofit goes, and the s22 topic choice.

## What is built

The author's ruling on what counts: a walk passes a scenario only when a working command handles it end to end ("Build"), and the pass is decided by running the walker's `checks` (a command and the expected text) in a fresh copy of the start state. The scenarios (s01 to s34; s29 to s34 are the reserve set) are the build backlog. The latest direct score, from running each walker's checks in a fresh copy of the start state, is 23 of 28 development scenarios passing. Failing: s07, s10, s20, s21, s23. The reserve set s29 to s34 is 0 of 6 and not built. The metric now ignores cached results. What the five lack is in the companion under "Where the walk stopped". The table says, for each part, which of these scenarios it serves where that is known.

| Part | Command or state | Latest walk |
|---|---|---|
| The next milestone and the next measurement | `esoi next` | s07 fails |
| The entry for a person with no intent, and text that is not "I don't know" | `esoi next`, `esoi next --prompt` (acts on a clear top candidate, else one question), `esoi init --no-example` | s01 pass; s32 not built |
| Writing, placing and moving intents and specifications | `esoi intent add`, `intent design`, `place`, `specs add`, `specs move`, `intent add --unplaced` | in the summary above |
| Co-owners confirming a placement | `esoi place --by`, `place --show`, `place --replace --by PARENT_OWNER`, and `esoi disagree ID FIELD --answer TEXT --by NAME` for a field; a disagreement is recorded and goes to the parent's owner | see the summary above |
| The Specify loop | `specify-field` act, `esoi specs write`, `form-metric`, `esoi find` | in the summary above |
| Running a flow written as data | `esoi flow new`, `esoi run-flow` (`bind`, `if`, `for_each`, `repeat_until`, `pause` with a `role`, `ask_model`, `call`; budget cap, `--simulate-calls`, `--explain-budget`, failure record, `recover` act; a loop limit and a pause are open acts for `esoi pending --person KEY`), `esoi accept` | s20, s21, s23 fail |
| Rollback, retire and merge, override, away | `esoi rollback` (a person only; adds, moves and retires are undone), `retire`, `override`, `override-finding`, `away` (with `--stand-in`) | s09, s13, s24 pass; s10 fails (a stand-in need not be an owner) |
| Review after a change | `esoi affects`, `reviewed`, `why` | in the summary above |
| The latest-interaction record | `esoi next --person --focus`, `reply`, `pending`, `defer`, `focus` | in the summary above |
| Interpret, learn, feedback, labels, import, retrofit | commands exist; the model parts (a classifier, a judge, proposing one-liners, retrofit depth) are open | s19, s26 pass |
| Findings with a correcting step | S1, S2, S8, S17, S26, S28 (S72 advisory); none yet for S22, S24, S32 | in the summary above |
| Finding an applicable solution | interface only; the default finder is lexical | in the summary above |
| Choosing which solution to apply from a metric's results; chained outputs; classes by `specializes` | specified, not built | in the summary above |

## Can flows run automatically?

The hand-written flows of the containers are Python that calls each part in turn. Since the last batch `esoi run-flow INTENT_ID` runs a flow written as data in `flow.json` (sequence, `if`, `for each`, `repeat until`, a budget cap and a failure record); the diagram still shows only the edges between solutions.

Two proposed solutions would carry this: **Run a solution flow** (runs a flow written as data, caching each step and resuming at the first changed one) and **Evaluate a condition** (evaluates a condition safely). Both names are working names; drafts are in the companion.

## Decisions waiting for the author

1. The walk rule: the two-stage metric (discovery, then `checks` run in a fresh fixture) as the pass rule, with walkers required to submit `checks`. Recommend yes; the latest direct score under it is 23 of 28 development scenarios, with the reserve set s29 to s34 not built.
2. Life Design: the entry as one question with Life Design as the default when nothing is said and there is no project context, and the shape of its output (an integrated-self top intent with the areas as connected sub-intents, `esoi intent design`). Recommend approving both.
3. Vocabulary: replace "actor" for solutions with "end user", keep intent owner, holder and perspective, and reword `specify-integrated-self`, `start-where-owner-is` and `understand-next-focus` from AI and person wording. Recommend yes.
4. Template wording for four fields: "Specializes (optional)", the class an interface item requires, the intent's "Solution flow (optional)", and "Placement (optional)". The exact text is in the companion. Recommend approving it.
5. The flow runner and condition evaluator as solutions (Run a solution flow, Evaluate a condition), including pause, ask a model, budget cap and failure record. Recommend yes, with the evaluator extending the circumstances grammar.
6. Create, improve and revise as one solution through subclassing (Keep an artifact current), with the Measuring solution class so every metric traces to the root assumptions. Recommend yes.

The longer list, with every recommendation, is in the companion under "Decisions waiting for the author, the full list".
