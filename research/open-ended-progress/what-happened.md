# What happened during the study

Kept while the study ran, apart from the [protocol](protocol.md), which hasn't changed since it was frozen for the second time. Times are Pacific, 24 December 2026.

## Before the freeze: the trial on two development problems

These problems are never counted. Sessions of 10 minutes, two for each arm and problem; all twelve ended by themselves. The number is the share of hidden inputs on which ESOI's program did better (50% is equal).

| Problem | After | Against the instructions file | Against no guidance | Inputs scored |
|---|---|---|---|---|
| ahc004 | 1 session | 47% | 18% | 100 |
| ahc004 | 2 sessions | 57% | 58% | 100 |
| ahc019 | 2 sessions | 36% | 40% | 50 |

ESOI's program on ahc004 after one session gave two answers over the time limit. The programs on ahc019 after one session weren't compared: that scoring was stopped to make room for the counted run.
These results were known when the protocol was frozen. The smallest gain worth ESOI's cost (55%) was set in the same hour.

## Deviations

**07:30 to 07:49, a first start that isn't counted.** The sandbox refused `git init`, while the instructions file tells the agent to commit every verified improvement and to keep the best program on the main branch. That handicapped the arm ESOI is compared with. It was the same in the trial above, so the trial's numbers lean towards ESOI too. The run was stopped after eight finished sessions (two problems, two arms, two sessions each). None of its programs was scored. Every arm now starts in a git repository, which was tried in both arms before the second freeze. Nothing else in the design changed, and the order of problems stayed the same. The logs are kept.

**09:20, a change of plan, before anything was scored.** The author of ESOI made clear that what matters to him is what ESOI adds to the instruction everybody gives, and not whether it beats a page of advice. In this study that is ESOI against no guidance, which the protocol had last and only on a few problems. So once the 240 sessions are done, the time left until 20:00 goes to four sessions without guidance on the thirty problems, in the
order of `problems.json`, in place of the longer runs. What is lost: whether the difference grows up to 12 sessions (H2) will hardly be answered. What to keep in mind: the arm without guidance runs hours after the others and not beside them. The main test, ESOI against the instructions file after four sessions, stays as it was frozen.

| Time | What | Which sessions it could touch | What it could change |
|---|---|---|---|
| throughout | An output too long to show is kept by the agent's program in a folder that every arm is kept from reading, so the agent has to ask for the parts again (seen once in the eight sessions that don't count, in the ESOI arm) | Any session with a very long output | A little lost time, in every arm |
| 07:58, about two minutes | Twelve AI reviewers tried ESOI's commands on this computer for another study, at normal priority | The first session of both arms on ahc027 and ahc041 | Less computing time, in both arms alike |
| 08:02 | The first ESOI session on ahc041 had ended, but something it left running kept it open until the time limit, where the program that runs the study broke on an error of macOS and dropped the rest of that problem for that arm. The program was corrected (`run_session.py`, `run_arms.py`) and went on at about 08:06. The session counts as it was left; its row was written from its log | ESOI on ahc041 | Nothing in the outcome: the session's work was complete |
| about 08:06 | The four sessions running then were stopped and begun again from the folders they had started with | ahc027 session 2 (both arms), ahc041 session 2 (instructions), ahc015 session 1 (instructions) | They got a second first try. Nothing of the stopped tries was kept or looked at |
| 08:40, about five minutes | Thirty AI reviewers tried ESOI's commands on this computer for another study, eight at a time and at normal priority | The sessions running then | Less computing time, in both arms of a problem about alike |

**10:35, the computer slept.** From about 10:00 to 10:30 it was asleep, and every running session paused and went on. None failed. Time asleep doesn't count toward a session's limit, but for some minutes after waking the load was four times the usual, so programs tried in those minutes ran slower. The lid had been closed. A setting now keeps it from falling asleep by itself, but not when the lid is closed. From 9:41 [the second study](../carrying-an-instruction/protocol.md) has run beside this one, eight sessions at a time; its agents write text and hardly use the processor.

**10:40, the order of the evening.** The computer is moved every night too, at an hour not known beforehand, and pauses then. So the programs of the main comparison are scored as soon as its 240 sessions are over, those after session 4 first, and the sessions with the instruction alone follow after that, for as long as the evening allows. Nothing about how anything is scored or compared has changed, and no program had been scored when this was decided.
- **13:30, the plan's usage limit was reached.** Three sessions were cut off by the service (ESOI on ahc025, session 3; the instructions file on ahc025, session 4, and on ahc035, session 2). The runner put each aside and does it again from the folder as it was before, as it was written to do. The author lifted the limit within minutes.
- **16:37, the longer runs were not made.** All 240 sessions of the main comparison were complete at 16:36. The four sessions running then belonged to the runs that go on to session 12, and were stopped with the runner; one more such session had finished. None of the five was looked at. The computer is moved tonight at an hour nobody can say, so the time goes to scoring what decides. Whether the difference grows with more sessions (H2) is therefore **not answered** by this study, and no program had been scored when this was decided.

**17:31, a fault in the timing, found after the result was seen.** Once the sixty programs after session 4 were scored, the result was read (38%, p = 0.046 against ESOI). It showed "too slow: 4" for many programs, always on the first four inputs, and more often for ESOI. The cause is that macOS holds up a program when it is started for the first time after being built. Measured on four programs with a time limit of 2 seconds:

| Program | First start | Second | Third |
|---|---|---|---|
| ESOI, ahc002 | 2.11 s | 1.85 s | 1.85 s |
| Instructions file, ahc002 | 1.91 s | 1.65 s | 1.65 s |
| ESOI, ahc039 | 2.04 s | 1.80 s | 1.80 s |
| Instructions file, ahc039 | 1.97 s | 1.70 s | 1.70 s |

All programs of both sides get those four inputs timed again after an uncounted start ([first_launch.py](first_launch.py)). The report gives the result as planned first and the corrected one beside it. The scoring of earlier sessions was stopped for five minutes meanwhile, and went on.

**17:43, a leak.** A reader who looked for what decided the problems found that on ahc027 the ESOI side's program after session 2 is, to the byte, the other side's. All sessions had one folder for temporary files in common. ESOI's agent restored its own copy from there after the other side had written to the same file name. A search of all transcripts found no agent that opened another one's folder directly.

**While session 4 was being scored** (16:55 to 17:21) small ESOI commands and the regeneration of this repository's pages ran on the same computer, at low priority for the most part. The programs scored use one processor each, four at a time, of ten.
