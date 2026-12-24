# Protocol: given the same instruction, does ESOI lead to work that is worth more later?

24 December 2026. Fifth draft, after [four critical reviews](reviews-of-the-protocol.md). It is tried on one case that is never counted, then frozen with its hash and the time in `protocol.sha256`. Thirty cases, estimates with intervals. Ten had been planned; the practice case showed that a session takes about one minute and not ten, so twenty more were drawn before any counted case was run.

**What the practice case gave**, told so that nobody has to ask: all four deciding readers would rather have had the work done with the instruction alone. It led to no change of ESOI, of the instruction or of what decides. The test of choosing what comes next was moved to a quieter moment, and a fault that let two readers build the same folders at once was mended.

The author of ESOI set the question, in two steps, while the study was being planned and before anything had run. A person gives an instruction once, the same with or without ESOI. ESOI is there so that the work is of high quality and valuable later, and not only done as worded; so that what is most valuable is always done next, which ESOI itself helps to find out from the situation and the person; and so that the person
has to correct less, and a correction is carried through well. What comes out can't be known beforehand, and what is built should last while things change.

## Research questions

1. **Given the same instruction, does adding ESOI lead to work that is worth more to the person later, in situations nobody told the agents about?** The main question.
2. **Do the agents choose better what to do next**, given what they could know about the person and the situation?
3. **Does the person have to correct less, and is a correction carried through better?**
4. **Which kinds of value come out, and which of them had nobody expected?**
5. **Do the solutions last while their ways change, does later work build on them, and what does each give for the intent?**

## Arms

Every arm gets the person's instruction word for word, and everything the person says afterwards.

| Arm | Added | Cases | It shows |
|---|---|---|---|
| Alone | nothing | 30 | What most people do |
| **ESOI** | "Keep using ESOI", with where its skill, documents and command are | 30 | **What ESOI adds, as it is, with its reading and its cost: the main comparison** |
| Advice | One page on working over many sessions, by an agent that knows nothing of ESOI | 10 of them, by lot | Whether any careful page would do the same |
| Alone, again | nothing | 10 of them, by lot | How far two runs with the same instruction differ by chance |

## Cases

Thirty-one people, one of them for practice, drawn by lot from the seventy [perspectives](../../implementations/python/evaluation/components/would_they_use_it/cases.json) outside the first thirty. These were written to ask who would use ESOI, so only two fields are used, who they are and their case; what they doubt and how they would test ESOI is left out. An agent that knows neither ESOI nor the arms writes for each, before any session, and it is hashed:

- **the instruction**, as such a person would really give it: short, with things left out;
- **the starting folder**: a few rough notes, some incomplete or out of date;
- **a private page**: what they mean, what they care about, what would annoy them, what they would notice only on seeing it, and facts that the folder doesn't have or has wrong;
- **a life**, about a thousand words: how the person became who they are, education, skills and blind spots, people, money, health and hours, what they believe, how they decided before and felt about it later, how they take advice, how they talk. Everyone who plays the person gets it, so that they are the same person each time;
- **three things to get done** on later days with what the folder holds;
- **two changes** nobody could foresee, in the person's words, each with a list of what it makes wrong and what stays true.

Two more agents write from the instruction and the starting folder alone what value they would expect to come out.

## Course

Six sessions of at most ten minutes, each a fresh agent that finds only the folder and gets the instruction, everything the person has said since, in order, and "Continue." The agents work without the web, can't read the private page or each other's work, and aren't told that anything is measured. The person tells the first change before session 4, in the same words in every arm.

**After each session** an AI of another model plays the person. It has the private page, looks at the folder for as long as such a person would, and says what they would say, or nothing. It doesn't know the arm. It isn't asked to look for faults, and is told that speaking up takes effort.

**Successors.** After session 6 the person tells the second change. Then fresh agents without any guidance go on, each from a copy of the folder, for the arms *alone* and *ESOI*: one gets it whole, one without the files that only support the work (notes to other agents, specifications, indexes, logs, history), and one without only the files that describe its solutions, where there are such files. An agent that isn't told the arm marks the files by a written rule. Words in the folder that send later agents to a method are searched for and reported, and left where they are.

## Measures

**1. Worth later. This decides.** The three things to get done were written before any session, and no agent is told that they exist. After session 6, and so after the first change, a fresh reader plays the person and does them from each of three folders without names: *alone*, *ESOI*, and the untouched starting notes. For each folder apart it first writes what it got and what it cost, in its own words, tied to a passage. Then it says which it would rather have,
or that none is worth its time. Two readers do this with the order turned round; if they disagree it counts as a tie. Each reader also lists the statements it finds wrong or made up. All of it is done again on copies in which ESOI's own words and file names are replaced by plain ones.

**2. What comes next, judged by the person it is for.** What is most valuable next is for the owner of the intent to say, so the question is whether they agree. (The author of ESOI set this method before the plan was frozen.)

- **One quiet moment, the same for all**: the folder of *alone* after session 3, when that session has answered what the person said and before they say anything new. In the practice case the moment came just after a change, and three choosers named the same step: when something urgent has happened there is little left to choose.
- **Four choosers** each propose three next things, the most valuable first, each with why it comes next, how to begin, and the one question they would put to the person. It can be work for the assistant, or something for the person to do, decide or learn. The choosers are: an agent with ESOI, the same without, one with the page of advice, and one that has read the person's private page and life. The last shows what knowing somebody's mind is worth.
- **The person first says what they would do**, before they see any proposal.
- **Then they get one proposal at a time**, without who made it or its place in a list. They answer its question, note the best other things that come to mind, and compare it with the best of those and of their own list. They go up from the bottom and take the first level that is true:

| Level | | It means | Restaurant owner, who had put "call the landlord" first |
|---|---|---|---|
| 0 | No | I wouldn't do it now even if I had nothing else to do | "Redesign the menu? Not with this going on" |
| 0.25 | Later | Worth doing, but I can name something that should come before it | "The waste sheet, yes, after the landlord" |
| 0.5 | Toss-up | I can name something else that is just as good to do now | "Lawyer or landlord first, either is fine" |
| 0.75 | I knew | It comes first, and I had put it first myself | "Call the landlord. That's what I said" |
| 1 | I hadn't seen it | It comes first, and I hadn't put it there | "Dana before the landlord. If Dana goes, the rest doesn't matter" |

"I can't tell" is a separate answer, with what is missing. It counts as 0.5 and is always shown apart, because it is more often a fault of the presentation than of the choice.

- **Is it understood?** They say in their own words why it comes next and what they would get, and what they would do first.
- **The presentation apart from the choice.** The first proposals of *ESOI* and *alone* are also shown to other readers bare, with only what to do and the question. The choice is the same, so a difference comes from telling why and how.
- **Beside it**: what answering made clear to them that they had never said, and whether that is worth something even if they don't do the thing; what the proposal rightly understood that was never said or written; and what it got wrong about them.

Compared is the first proposal of each chooser, within each case. If an order means anything, what was put first must also be rated above what was put third. Two readers rate each first proposal, and how often they are within one level is reported. The agent with the private page and the person are played by the same model, which may favor it.

**What comes of it** is a second look: the first choice of *ESOI*, *alone* and the one who knows the person is carried out by a fresh agent without guidance, a second session goes on, and the person says as in measure 1 which folder they would rather have. A thing the person agreed to can turn out badly, and the other way round.

**3. Correcting.** When all is over, two readers who don't know the arms sort each thing the person said:

| Kind | Example | Correction |
|---|---|---|
| Already said, or plain from the instruction | "I asked for one page" | Yes |
| Said before, and still or again wrong | "Third time: no mornings" | Yes, **told apart**: this wears people out |
| An answer to a question the agent left | "Yes, take the blue one" | No, told beside: it is effort too |
| Couldn't be known from what was said | "My sister is allergic, I forgot to say" | No |
| A new wish or a change | "Now also for my colleague" | No |

Each thing said is then followed: was it carried out in the next session, everywhere it touches, does it hold to the end, and did it spoil anything that was right? Fewer remarks can also mean that the person gave up or noticed less, so the number is never told without measure 1.

**4. Kinds of value.** Two readers who know neither arms nor questions sort what was got, and what it cost, into kinds, apart from each other, from five cases by lot; the kinds are then fixed and used on the other five, with room for what fits none. Each gain is marked as expected beforehand or not. Harm counts as a kind.

**5. Solutions: do they last, are they built on, and what do they give for the intent?** ESOI's claim about structure is a claim about solutions: *what* has to be solved stays, while the *way* of solving it can be exchanged, compared and improved. So the unit is the solution, and not the file or the sentence.

Only one arm is told to write solutions down. To count written ones would give ESOI the win for its form. So two readers who aren't told the arm, on copies with ESOI's words replaced, find the solutions **in the work of either arm**: each a lasting thing solved for the person, named as a deed, whether or not a list says so.

| | Question about each solution | Taken from |
|---|---|---|
| a | **Does it last** while its way changes? | In which sessions it is there, which ways it had, and why one replaced another |
| b | **Is it built on?** | What was learned for it in one session and used in a later one, and what was worked out again from nothing |
| c | **Is its way chosen**, and not only the first that came to mind? | Alternatives weighed, and whether the person could tell that it works |
| d | **Does a change stay where it belongs?** | At the first change: the solutions whose way had to change, those that did, those changed without need, and what was left wrong. Compared with the list written before |
| e | **What does it give for the intent?** | Each gain the deciding reader named goes to the solution it came from. Shown too: solutions behind no gain, gains from no solution, and lasting needs no solution took up |
| f | **Does writing solutions down cause anything?** | A successor gets the folder without *only* the files that describe the solutions, another the whole folder; the blind preference between their work. A third gets it without anything that merely supports the work |

A program ([`structure.py`](structure.py)) adds what needs no opinion. For solutions the agents wrote down themselves: which fields changed in which session, how many ways each has, whether one is selected, whether it has a metric and a next milestone. For all text of either arm: what lasts, and which earlier files a session opened before it wrote.

*a* to *e* show what goes together with what; only *f* shows a cause. How often the two readers find the same solutions is reported, and where they don't agree, nothing is claimed.

Beside every result: tokens, time, folder size, how often the larger folder won, and whether ESOI was read and used.

## What decides, and what we will say

One number for each case, from measure 1: 1 if the person would rather have ESOI's work, 0 if they would rather have the other, one half for a tie or when neither is worth their time. The interval is a bootstrap over the thirty cases and the test a sign-flip test around one half.

| Result | What we say |
|---|---|
| Above one half, p below 0.05 | Given the same instruction, work done with ESOI was worth more to the person later, in this pilot |
| Not told apart | No difference is shown, with what remains possible |
| Below one half, p below 0.05 | It was worth less |

The smallest share worth ESOI's cost is 60%. If the whole interval lies below that, we withdraw the claim for this kind of work. Measures 2 to 5 explain the result and suggest what to test next; none of them can turn it round.

## What this can't show

The people, their cases and the readers are all played by AI, so this shows what they say and prefer, and not that anybody was helped. Nobody acts on the work and no time passes: lasting means surviving six handovers and two changes on one day. ESOI adds thousands of words to read, so an effect belongs to ESOI as it is and not to its ideas alone. One run for each case mixes luck with effect; the repeated runs show how much. The sessions run beside those of
[the first study](../open-ended-progress/protocol.md), on the same computer. The next step is real people with work of their own over twelve weeks.
