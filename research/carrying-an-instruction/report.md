# Given the same instruction, does ESOI lead to work that is worth more later?

**No advantage was shown, for ESOI as it was on 24 December 2026.** Thirty people, *played by AI*, gave the same instruction to AI agents with and without ESOI. After six sessions 9 would rather have had the work with ESOI, 14 the work without it, and 7 were undecided.

| What decides | |
|---|---|
| Share of people who would rather have ESOI's work | **0.42** |
| Interval (95%, bootstrap over people) | 0.27 to 0.57 |
| Sign-flip test around one half | p = 0.41 |
| The smallest share worth ESOI's cost, set beforehand | 0.60 |
| Undecided | 7 of 30, each because the two readers of that person disagreed |

The difference could be chance, so this doesn't show that ESOI made the work worse. But the whole interval lies below 0.60. By the rule set before the first session, **the claim is withdrawn for this kind of work and this version of ESOI.** Whoever wants work like this done for a person has no reason in this study to use this version: it cost about 60% more money and 22% more time per session.

**How much is chance?** Ten people got the instruction *alone* done twice, by the same kind of agents. Asked which of the two they would rather have, 8 chose the second and 2 the first (0.80, 0.50 to 1.00, p = 0.11). Nothing differed but the run. A single verdict here says little, and splits like 8 to 2 in ten cases can come from chance.

**An early look.** The first twelve cases were read before the rest were finished, because the author asked. They gave ESOI 3.5 of 12. The other eighteen gave 9 of 18. Nothing in the study was changed after the look, and the thirty together decide.

The plan was [frozen before the first session](protocol.md), and [what went differently](what-happened.md) is told. The numbers are in [results.json](results.json). The report was corrected after two critical reviews by AI ([what they asked for](#reviews-of-this-report)).

## What ESOI is, for this study

ESOI is a way of writing down what a piece of work is for and how it is solved, so that later work can build on it. For a small shop that loses bookings:

| ESOI's word | Example |
|---|---|
| Solution: something that has to be solved well for as long as the work lasts | Remind customers of their booking |
| Implementation, here called a *way*: one way of doing it, which can be exchanged | A text message the day before |
| Metric: how the ways are compared | Share of bookings that are kept |
| Milestone: what comes next for the solution | Three weeks with less than one in ten missed |

## What was done

Each person wrote a short instruction and handed over a folder of rough notes. Six fresh agents then worked on it one after the other, and after each session the person said what they would really say. One side was told to keep using ESOI; the other got nothing more than the instruction. The agents were Claude Sonnet 5.6. The people and the readers were Claude Opus 5.6, another model of the same family. At the end the person used each folder, without knowing whose it was, for three things that had been written down before any work began, and said which folder they would rather have. Two readers did this with the order turned round; where they disagreed it is a tie.

Ten of the thirty were also done with a page of general advice, and ten a second time with the instruction alone.

## The other questions

These explain the result. None of them could have turned it round.

**The page of general advice.** In the ten cases that had it, 6 preferred the work with the advice, 3 the instruction alone, 1 undecided (0.65, 0.35 to 0.90). In a later test with twenty others it was the reverse: 0.33. That is again how far such numbers move.

**With ESOI's words taken out.** The same folders, read again with ESOI's words and file names replaced by plain ones, gave 0.47 (0.32 to 0.63). The change from 0.42 can't be told from chance (p = 0.5).

**What to do next.** Agents proposed next steps and the person rated them.

| Who proposed the first step | Rated "it comes first" (0.75 or 1) | Mean |
|---|---|---|
| An agent with ESOI | 62% | 0.61 |
| An agent without it | 58% | 0.60 |
| An agent with the page of advice | 52% | 0.55 |
| An agent that had read the person's private page and life | 77% | 0.67 |

ESOI's first step can't be told apart from any of the others; the largest difference is to the agent that knew the person (0.06 lower, interval 0.16 lower to 0.03 higher). That agent was also of the model that played the person, which may favour it. What agents put first was rated well above what they put third (p < 0.001 for each), so their order means something. When the chosen step was carried out, ESOI's was preferred to the one of the agent without it in 14 cases of 30, 12 the other way (0.53, 0.37 to 0.70), and to the one of the agent that knew the person in 11, 17 the other way (0.40, 0.23 to 0.57). Showing the reason and the way along with a step didn't change its rating (0.03 higher, interval 0.00 to 0.09).

**Correcting.** The person had to say something again 3.1 times per case with ESOI and 2.3 times without. Of the corrections, 84% and 87% were carried out in full, and 95% and 98% held to the end. The difference in saying things again is 0.7 per case (0.2 fewer to 1.7 more, p = 0.15). Points the person found already done were 7.1 and 7.0 per case. So less correcting with ESOI was not shown.

**Taking over.** A fresh agent went on from the folder, once whole and once without the files that describe the solutions. In the 19 cases that had such files, the person preferred the work done *with* them 5 times and *without* them 9 times, with 5 ties (0.39, interval 0.21 to 0.58). No help from writing solutions down was shown. Against a folder with *all* supporting files taken out, the whole folder was preferred 12 times of 25 with ESOI (0.50) and 11 of 15 without it (0.73, 0.47 to 0.93).

**Solutions in the work.** Two readers looked for the lasting things solved for the person, whether or not anybody had written them down.

| Per case | With ESOI | Without |
|---|---|---|
| Lasting solutions | 9.9 | 10.6 |
| Still there at the end | 98% | 99% |
| Ways each had over time | 2.7 | 2.6 |
| Alternatives weighed | 42% | 36% |
| The person could tell whether it works | 88% | 81% |
| Learned in one session and used in a later one | 18.0 | 18.1 |
| Left wrong after the first change | 2.4 | 2.3 |

The agents without ESOI built things that last too. Two rows favour ESOI by a test of their own, not corrected for the number of rows: alternatives weighed (p = 0.02) and being able to tell whether it works (p = 0.01). One goes the other way, the number of solutions (p = 0.05). They are leads. Building on earlier work and taking up a change show no difference.

**Wrong or made up.** Readers found 1.3 such statements per case with ESOI and 1.7 without (p = 0.25). **Size.** Of the 23 decided cases the larger folder won 12, so size doesn't explain the choices.

**Cost.** A session with ESOI took 0.89 minutes and $0.21 at list price, one without 0.73 minutes and $0.13.

## Was it really ESOI that was tested?

The agents read it: its guidance was opened more than 400 times in 180 sessions (414 or 447, depending on what is counted). But they used little of what makes it ESOI. In the folders of 19 of the thirty cases there was a file that described solutions. Our program could read 32 solutions in ESOI's own form, in 17 cases:

| Of the 32 solutions | |
|---|---|
| Still there after the last session | 30 |
| Specification changed after the first session | 26 |
| With a next milestone | 17 |
| With a metric | 10 |
| With at least one way of doing it named | 5 |
| With two or more ways | 2 |
| **With a way selected** | **0** |

ESOI's main idea is that the solution stays while the best way of doing it can be exchanged. Here the solutions stayed, and hardly anybody named the ways, compared them or chose one. **So ESOI as delivered gave no shown advantage, and whether its central idea helps was not tested. This study gives no evidence for it.** Why there was no advantage isn't known either. It could be the reading ESOI asks for, the files it adds, work too small or sessions too short for structure to pay, readers who dislike files about method, or an idea that doesn't suit this kind of work.

About a third of the words in ESOI's folders stood in files that only support the work, against about a tenth without it. People met these files: "a folder of computer stuff I can't make head or tail of", "a whole folder of machinery I never asked for". The share was the same where ESOI won and where it lost, so it doesn't by itself explain who won.

## What the simulated people said they got, named only afterwards

Two readers sorted what people said about fifteen of the cases into kinds of their own, without knowing which folder was whose. They came to almost the same kinds. Those were merged into [one list](kinds-of-value/kinds.json), and two other readers sorted the other fifteen cases with it. On the first half the readers agreed on 85% of the lines after merging, on the second half on 89% (plain agreement, not corrected for chance). (The plan had five and five of ten cases; all thirty were used.) Mean mentions per person:

| What they got | With ESOI | Without |
|---|---|---|
| Words ready to say or send | 1.62 | 1.91 |
| The right facts at hand | 0.92 | 0.91 |
| What to do, when and by whom | 0.75 | 0.70 |
| The choice is made, with its reason | 0.62 | 0.60 |
| Looks after the people around me | 0.58 | 0.70 |
| Tells me the truth, also the hard part | 0.62 | 0.52 |
| Caught something I would have missed | 0.41 | 0.53 |

| What it cost them | With ESOI | Without | |
|---|---|---|---|
| Something I need isn't there | 1.94 | 2.12 | |
| Too long, or I have to hunt for it | 0.69 | 0.75 | |
| **Stuff I never asked for** | **0.75** | **0.01** | p < 0.001 |
| **Old, wrong or clashing facts still there** | **0.28** | **0.62** | p = 0.013 |
| Goes against what I care about | 0.39 | 0.56 | |

Smaller kinds are left out here; none of them could be told apart. Of 21 kinds compared, only two differ with p below 0.05. The first is far beyond what 21 looks would bring by chance. The second is about what one of 21 looks brings by chance. In the fifteen cases sorted with the fixed list alone it has p = 0.13, and the readers who looked for things left wrong after a change found no difference (2.4 and 2.3). It is a weak lead.

About one gain in five had not been expected by either of the two people who wrote down beforehand what value they foresaw: 43 of 189 with ESOI and 39 of 208 without, counting the gains on which both readers agree, in the fifteen cases where this was sorted. Every kind came out on both
sides, so none is ESOI's alone. Within the unexpected gains, ESOI's were more often about looking after people (13 of 43 against 5 of 39) and facts at hand (9 against 2), the others' more often
words ready to use (10 against 4) and a choice made (7 against 2). These numbers are small and were looked at last, so they are leads and not findings.

## An attempt to repair it

After the early look a new page of guidance was written that answers what people had said: [how to work for somebody](../../docs/how-to/work-for-somebody.md). It was tried on people who had played no part in writing it, against the instruction alone. The agents were also told to read the page first, so page and request changed together.

| Trial | People | Share who would rather have the work with the page | What it allows |
|---|---|---|---|
| First try | 8 | 0.38 | Void: the agents had been kept from reading the page by mistake |
| Development | 8 | 0.81 with ESOI's words, 0.50 with plain words | Nothing. It missed the bar set beforehand (7 of 8) |
| Test, its rule set beforehand | 20 | **0.69** (0.51 to 0.85), p = 0.062 | It missed its rule, which asked for p below 0.05 |
| Second test | 29 | Stopped before anything was read | Nothing |

**So the repair is not shown to help.** The interval leaves out one half while the test doesn't reach 0.05, because the two are worked out in different ways; the test was the rule.

This test counted all four readings of each person, where the study counted two. By the study's own count it would be 0.68 (0.50 to 0.85, p = 0.12), and by this one the study itself would be 0.44 (0.29 to 0.60). Neither changes what is said. The second test was stopped because ESOI's way of adding solutions is being changed, and with it the guidance.

## What others have found

This list is from the reviewers' and authors' general knowledge, not from a systematic search.

- **Writing down reasons and alternatives** has long been hard to get people to do. Conklin and Yakemovic (1991) and Lee (1997) describe it for design rationale: the cost falls on whoever writes, the use on somebody later. Grudin (1988) made the same point about tools for groups. Here agents did as people did: they read the method and left out the alternatives.
- **AI as judge** has known leanings, such as toward what stands first or is longer (Zheng and others, 2023). Hence the two orders and the check of size. A liking for the model's own kind of text isn't ruled out.
- **People played by AI** can resemble groups of people in surveys (Argyle and others, 2023). That doesn't show that they choose as a real person would after using something.

What this study adds is small and practical: the same instruction with and without a method, carried on over several fresh agents, judged by use and not by how well the method was followed.

## What this study can't say

- **The people are played by AI**, and so are the readers. Whether real people would choose alike wasn't tested.
- **Six short sessions** are little time for a structure to pay off.
- **Every person had one project.** Whether solutions made for one save work in the next, which is much of what ESOI is for, wasn't tried.
- **One family of models** did everything. **The author of ESOI ordered the study, and AI working for the author carried it out.** The plan, the programs, the summary numbers and the departures are published. The folders and answers themselves are not in this repository, so the smaller counts can't be traced from here.

**A decisive next study** would need real owners who use the work weeks later, a second similar project for each, a control guide of the same length, a check that ways are really compared and chosen, each side run more than once per person, enough people for the 0.60 threshold, one frozen version, and an analysis by somebody else.

## Reviews of this report

A statistician asked for a major revision and a dissertation committee said "not yet". Both were played by AI. They found that planned results had been left out, among them the 8 to 2 above, and that several explanations went beyond the numbers. All of that was changed. Not done: a chance-corrected agreement for the kinds of value, quotations for each kind, and publishing the answers.

## References

- Argyle, L. P., Busby, E. C., Fulda, N., Gubler, J. R., Rytting, C., & Wingate, D. (2023). Out of one, many: Using language models to simulate human samples. *Political Analysis, 31*(3), 337-351.
- Conklin, E. J., & Yakemovic, K. C. B. (1991). A process-oriented approach to design rationale. *Human-Computer Interaction, 6*(3-4), 357-391.
- Grudin, J. (1988). Why CSCW applications fail: Problems in the design and evaluation of organizational interfaces. *Proceedings of CSCW '88*, 85-93.
- Lee, J. (1997). Design rationale systems: Understanding the issues. *IEEE Expert, 12*(3), 78-85.
- Zheng, L., and others (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems, 36*.
