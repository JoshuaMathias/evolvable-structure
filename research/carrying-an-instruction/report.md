# Given the same instruction, does ESOI lead to work that is worth more later?

**No, not as ESOI was on 24 December 2026.** Thirty people, played by AI, gave the same instruction to agents with and without ESOI. After six sessions 9 would rather have had the work with ESOI, 14 the work without it, and 7 were ties.

| What decides | |
|---|---|
| Share of people who would rather have ESOI's work | **0.42** |
| Interval (95%, bootstrap over people) | 0.27 to 0.57 |
| Sign-flip test around one half | p = 0.41 |
| The smallest share worth ESOI's cost, set beforehand | 0.60 |

The difference could be chance, so this doesn't show that ESOI made the work worse. But the whole interval lies below 0.60. By the rule set before the first session, **the claim is withdrawn for this kind of work and this version of ESOI.**

The plan was [frozen before the first session](protocol.md), and [everything that went differently](what-happened.md) is told.

## What was done

Each person wrote a short instruction and handed over a folder of rough notes. Six fresh agents then worked on it one after the other, and after each session the person said what they would really say. One side was told to keep using ESOI; the other got nothing more than the instruction. At the end the person used each folder, without knowing whose it was, for three things that had been written down before any work began, and said which folder they would rather have. Two readers did this with the order turned round; where they disagreed it is a tie.

Ten of the thirty were also done with a page of general advice, and ten a second time with the instruction alone.

## The other questions

These explain the result. None of them could have turned it round.

**With ESOI's words taken out.** The same folders, read again with ESOI's words and file names replaced by plain ones, gave 0.47 (0.32 to 0.63). Seeing the method costs something at most; it isn't the whole reason.

**What to do next.** Agents proposed next steps and the person rated them. Knowing the person seems to matter more than the method.

| Who proposed the first step | Rated "it comes first" (0.75 or 1) | Mean |
|---|---|---|
| An agent with ESOI | 62% | 0.61 |
| An agent without it | 58% | 0.60 |
| An agent with the page of advice | 52% | 0.55 |
| An agent that had read the person's private page and life | 77% | 0.67 |

ESOI's first step can't be told from chance against any of the others. What agents put first was rated well above what they put third (p < 0.001 for each), so their order means something.

**Correcting.** The person had to say something again 3.1 times per case with ESOI and 2.3 times without. Of the corrections, 84% and 87% were carried out in full, and 95% and 98% held to the end. ESOI didn't lead to less correcting. These are averages of the readers' counts, without a test.

**Taking over.** A fresh agent went on from the folder, once whole and once without the files that describe the solutions. In the 19 cases that had such files, the person preferred the work done *with* them 5 times and *without* them 9 times, with 5 ties (0.39, interval 0.21 to 0.58). Writing solutions down did not help who came next.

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

The agents without ESOI built things that last too. The last rows show no advantage in building on earlier work or in taking up a change.

**Cost.** A session with ESOI took 0.89 minutes and $0.21 at list price, one without 0.73 minutes and $0.13.

## Was it really ESOI that was tested?

The agents read it: its guidance was opened 414 times in 180 sessions. But they used little of what makes it ESOI. In the folders of 19 of the thirty cases there was a file that described solutions. Our program could read 32 solutions in ESOI's own form, in 17 cases:

| Of the 32 solutions | |
|---|---|
| Still there after the last session | 30 |
| Specification changed after the first session | 26 |
| With a next milestone | 17 |
| With a metric | 10 |
| With at least one way of doing it named | 5 |
| With two or more ways | 2 |
| **With a way selected** | **0** |

ESOI's main idea is that the solution stays while the best way of doing it can be exchanged. Here the solutions stayed, and nobody named the ways, compared them or chose one. So this study says that *telling agents to keep using ESOI* gave no advantage. It can't say what would have happened had they done what ESOI describes. That is a fault of ESOI as it is, not an excuse: guidance that isn't carried out by agents who have read it doesn't work.

Meanwhile 32% of the words in ESOI's folders stood in files that only support the work, against 11% without it. People met these files: "a folder of computer stuff I can't make head or tail of", "a whole folder of machinery I never asked for". The share was the same where ESOI won and where it lost, so it doesn't by itself explain who won.

## What people got, named only afterwards

Two readers sorted what people said about fifteen of the cases into kinds of their own, without knowing which folder was whose. They came to almost the same kinds. Those were merged into [one list](kinds-of-value/kinds.json), and two other readers sorted the other fifteen cases with it. On the first half the readers agreed on 85% of the lines after merging, on the second half on 89%. (The plan had five and five of ten cases; all thirty were used.) Mean mentions per person:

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

Smaller kinds are left out here; none of them differed. Of 21 kinds compared, only two differ with p below 0.05. The first is far beyond what 21 looks would bring by chance. The second is not, and is a lead to test: **with ESOI, fewer outdated facts were left lying in the folder.** That is one of the things ESOI is for, and people paid for it with files they never asked for.

About one gain in five had not been expected by either of the two people who wrote down beforehand what value they foresaw: 43 of 189 with ESOI and 39 of 208 without, counting the gains on which both readers agree. Every kind came out on both
sides, so none is ESOI's alone. Within the unexpected gains, ESOI's were more often about looking after people (13 of 43 against 5 of 39) and facts at hand (9 against 2), the others' more often
words ready to use (10 against 4) and a choice made (7 against 2). These numbers are small and were looked at last, so they are leads and not findings.
