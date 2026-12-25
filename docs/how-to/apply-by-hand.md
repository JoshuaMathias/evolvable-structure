# Apply ESOI by hand

No tools are needed: a sheet of paper is enough to begin. Start with the short form. Go on to the longer one only when more people or more alternatives depend on it.

## When to skip this

- **You don't lack a way, you have too many things to do.** [Choose what comes first](choose-what-comes-first.md).
- **You know what to do and aren't doing it.** Do twenty minutes of it first. Then, if you like, write only lines 6 and 7.
- **It happens once, can be undone, or everyone agrees.** Just do it.
- **It finds out what it is by being made**, as a story or a painting does. Don't write down its ending or a measure. If you are stuck, write two ways back in, try each for an evening, and go where you want to go on.
- **Someone has died, or left.** Nothing here is needed now. One small thing for tomorrow is enough, the rest of the house can stay as it is, and there is somebody to ring.
- **It is done for its own sake**, or watching a sign makes you grasp at it. Leave it unmeasured.
- **There is one exam, and soon.** Don't compare ways to study. Mix them and begin with what you are least sure of. Being scared before it is common, and a small start helps more than a better method.
- **You don't know yet what you want.** Then line 1 can't be filled in, and that is fine. For a few weeks note what you look forward to and what you put off, spend a day with two people who live differently, and try the cheapest piece of what drew you. Come back when a sentence wants to be written.
- **Something keeps you safe or well**: a treatment, a medicine, meetings, a sponsor. Don't test it against something else. Keep it, add to it, and ask the people who treat or know you.

On a day with little energy three lines are enough: what matters today, what I drop, and how I will know to stop. Doing nothing new is a valid result.

## The short form: seven lines, about ten minutes

1. **What I want**, as if it were already so. Ask what it would give you: sometimes that is the real wish. If there are many things, list them one to a line, pick the one the others wait for, and name what you drop for now.
2. **Who it is for and who decides**, and what I have really heard from them. Also who it should reach and doesn't, and who does the work and what it costs them. If the one who decides can't be reached: what I do meanwhile, and what waits.
3. **What is in the way.**
4. **What has to be done about it**, without choosing the way yet.
5. **Two ways to do it.** The way you do it now can be one.
6. **How I will tell which is better**: one thing to look at that someone else could see too, and when. Look a second time once the new has worn off. **And what must not happen** to anyone, whatever that one thing says.
7. **The cheapest thing I can do today** that would tell me something.

When the day comes, write down what you saw and which way you chose. Then change the line that turned out wrong, and look again at everything that rests on it. When it is line 1, that is lines 3 to 6 and what you saw so far, because it answered another question. What doesn't rest on it still stands. That is all of ESOI in small.

When a way is tried on people, ask them first; with patients, pupils or a study, ask whether an ethics review is needed. Comparing cases that are already over is safer. Where health, safety, law or a lot of money is at stake, bring what you found to the person who answers for it: it helps them decide.

A better number never makes up for what must not happen. If nine of ten finish the new form faster and a blind person can't use it at all, the new form has lost, not won.

### An example from a life

A nurse has moved to a new country and wants to nurse again.

1. I work as a nurse here.
2. For me and my two children; I decide. The children say: not another move this year.
3. My diploma isn't recognised, and nobody has told me which papers are missing.
4. Get the hospital's yes on my diploma without losing the income we live on.
5. A: send everything to the licensing office myself. B: start as a care assistant at a hospital that helps its staff through the process.
6. Which one gets me a written list of missing papers first. I look on 1 March. What must not happen: a month without pay.
7. Today: call the hospital's staff office and ask, "Do you help nurses with a foreign diploma get their licence?"

On 1 March the hospital had sent the list and the office hadn't answered. So: B. Lines 1 to 4 didn't change.

### A small one, for the evenings

You want to read again and end up scrolling. 1: I read most evenings. 2: for me; I decide. 3: the phone is beside the bed. 4: make the book the easier thing to reach. 5: A, the phone charges in the kitchen; B, ten pages before the phone. 6: one word each night, *read* or *not*; no less sleep than now.
7: tonight, A. Take turns, one night A and one night B, for eight nights, then look. A missed night is skipped, not made up for.

Taking turns by the day works only when what a way does ends with the day. When an effect comes days later or carries over, as with pain, sleep or exhaustion, stay with one way for longer and rest in between.

### When two people want different things

Then there are two lines 1 and two lines 6, and neither person writes the other's.

| | Ana | Ben |
|---|---|---|
| What I want | I sleep before a workday | I play the drums again |
| My sign | asleep by eleven, four workdays of five | three hours of playing a week |
| What must not happen | being woken twice in one week | having to ask each time |

First agree on the signs and on the day to look, before anyone argues for a way. A way counts only if both signs are met: *drums until eight* gave Ana five nights of five and Ben one hour, so it isn't the winner, however good Ana's number is. *Practice pads at home and the club's room on Saturday* met both. "We have no way yet that
works for both" is a fair result. It says what to look for next.

When a choice changes people's hours, pay, load or safety, they agree on what "better" means and can refuse the result. A vote is a good line 6.

**When the one who decides says no**, ask what they are afraid of and write it down as their line, in their words. Then write what you can do within the no, what would show them that the fear doesn't come true, and when you may ask again.

### The same, kept by a command

If you like a terminal, or your AI does it for you, nine short commands keep what you want, the two ways, what you look at and the results, and do the comparing. The other lines stay on your paper, or `esoi next` asks for them one at a time. Nothing in them is code.

```bash
esoi init
esoi intent add sell-bread --vision "Neighbours buy my bread every week" --apply
esoi new solution find-buyers "Find people who buy bread" --apply
esoi new implementation find-buyers "Ask ten customers" --apply
esoi new implementation find-buyers "Tuesday market" --apply
esoi new metric find-buyers "Share of people asked who buy" --apply
esoi attest find-buyers "Tuesday market" --result 8/10 --each-separate --reason "eight of ten who stopped bought"
esoi attest find-buyers "Ask ten customers" --result 3/10 --each-separate --reason "three of ten said yes"
esoi select --promote find-buyers
```

The last one says which way is ahead and how sure that is. `--each-separate` says that the ten are ten people, who answered each for themselves, so they count as ten. Leave it out when one event gave the number, such as 8 of 10 points on one evening: then it is one try, and one try of each says little. However clear the numbers are, it only suggests: it shows both with your notes, and you decide. When something happened that must not, add `--crossed "WHAT"` to the result: that way is then never chosen by its number. When something only happened meanwhile, and the way didn't cause it, say `--happened "WHAT"` instead: it is kept beside the result. When less is better, say `--lower-is-better`. To choose yourself, say why, and it holds until you change it: `esoi override find-buyers --implementation "Ask ten customers" --why "felt better" --apply`. Add `--ruled-out "Flyers: nobody read them"` to keep what you decided against, so nobody proposes it again. An AI that runs this for you has to add `--by` with the name of the person who decided.

To be reminded of the day you look again, write it into the reason of your choice (`--why "it is free. Look again on 25 January 2027"`) or give it when `esoi next` asks how often you can try. From that day on, `esoi next` and `esoi check` begin with it until you answer.

### When you can't measure within the hour

Most things outside software can't be run ten times. Then a case is one real event: a customer you talked to, a week, a planting. Decide beforehand what you look at, when, and which result would make you choose the other way. Give both ways a fair chance: similar customers, the same season, half of the good district each, and half of them the other way first. Otherwise the winner may only have had the better district, or the better month. When each way is tried with other people, count both groups ("65 of 84"); `esoi attest` compares them when you add `--each-separate`. The same holds in a life: the support you turn to on the hardest days will always look worse in the count.

**Something you learn can't be unlearned**, so taking turns doesn't work for studying. Split the topics: one way for half of them, the other for the rest, then test yourself on both.

**Several places** can need different ways. Look at each place by itself before you average, and let each choose, while what they share stays the same.

**One long relationship**, between two people or two countries, has no second case. Keep both ways going, write down each turn and what followed, and don't name a winner.

**Neither may be enough.** Besides which way is better, write the amount below which neither counts: what a month or an hour has to bring, your own time included. The program compares numbers and no sentences: where such an amount stands only in words, `esoi select --promote` quotes it as not checked yet, with the command that gives it as a number.

Ask also who gains if the number rises, and how they could raise it without the result. If that is easy, let someone else keep a second sign.
Three events are a hint and not a proof, so write down how sure you are.

### When you can choose only once

Leaving a profession or selling a house can't be tried twice. Measure what comes before it: talk to three people who did it, live for a month on the new income, ask what you would regret. Keep what can be undone open as long as it costs little, and say who
else has to agree. When you choose between several things once, write for each: what it would let you decide or do, how likely that is, what it costs if you are wrong, and the cheapest look at it you could take first. [Choose what comes first](choose-what-comes-first.md) does this for a whole list, and with the tools [an idea can be rated before it is built](../explanation/first-stage-needs-no-model.md#rate-ideas-before-anything-is-built). When a body or a contract sets the date and not you, begin the next thing small while the present one still pays. When health, law or a lot of money is at stake, ask someone who answers for it.

## The longer form

A folder of text files and a spreadsheet are enough, or a copy of the
[Project Documentation board](../explanation/project-documentation-board.md). Plan an afternoon, not an hour, when you fill in the templates; questions marked optional can stay empty.

It is a first pass through [the steps](../../skill/evolvable-structure/steps.md): section 1 covers steps 1 to 10 in brief, section 2 steps 11, 12 and 16, section 3 steps 13, 14, 17 and 18, section 4 step 19, and section 5 steps
20 to 23. It leaves out step 15 (review from other perspectives), so do that before relying on the result.

Once the specifications are CSV files in a repository, a person can edit them as a page: see [Edit the specifications where you work](../explanation/edit-the-specs-where-you-work.md).

### 1. Write the intent

Copy [intent.md](../reference/templates/intent.md) and give the intent a name and a vision statement in present tense ("The
world is ..."). Then write one to three problems and ideals, one top solution that everything falls under, the
alternative ways of carrying it out as implementations, and one metric for the solution. Say in the vision or the problems who it is for, and write down what you have heard from them. Use short ids such as `prob-slow-reports`
and `ideal-fast-answers`. Keep them together in one folder: the folder is the intent.

### 2. Write the first detailed solution

Start coarse. Give a part its own solution only when it has a different definition of best that could impact the success of
the intent, and a sub-intent only for an opportunity (see [when-to-create-a-sub-intent.md](../explanation/when-to-create-a-sub-intent.md)).

Pick one part of the work. Copy [solution.md](../reference/templates/solution.md) and answer the questions that aren't optional. Copy
[problem.md](../reference/templates/problem.md), [ideal.md](../reference/templates/ideal.md), [implementation.md](../reference/templates/implementation.md)
and [metric.md](../reference/templates/metric.md) as needed, once per specification. Link them: the solution names its problems, ideals,
metric and implementations, and each of those names the solution back. If the part builds on a solution somewhere else,
write that solution's id on the implementation.

### 3. Make the metric real

Write five to ten cases: an input and what a good output looks like. If there are fewer, such as four classes, use all of them and try both ways in each. Run each implementation on them, by hand if need be,
and record one row for each in a table with four columns: the date, which way, how it went ("4 of 5"), and what happened. When you change the cases, begin a new table. Two groups of different people can still be
compared, when they are alike and each person counts once. If you can build only one of the ways, don't build them all to compare: see [When you can choose only once](#when-you-can-choose-only-once).

### 4. Decide and write it down

Mark the way you chose and why: it won, it tied and you kept it for a stated reason, or it lost and you are
keeping it anyway until a named decision. Put that under "Which way is chosen" on the solution. "Not decided yet" is an answer too: leave the way empty, and write what you are waiting for and the day you look again.

### 5. Make it a habit

- Add a row to the results table each time an implementation or the cases change.
- Review the intent's vision statement, problems and ideals when direction changes, and the results when something is rerun.
- Use [review-sheet.md](../reference/templates/review-sheet.md) to lay the specifications out as a spreadsheet for someone else to review.
- Copy [repository-standard.md](../reference/templates/repository-standard.md) once the shape has settled, and keep it short.

When the files multiply, move to [the tools](apply-with-tools.md), which check that links agree, that every file has an
owner, and that results are fresh.
