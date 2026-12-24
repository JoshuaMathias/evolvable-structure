# Reviews of the protocol, and what was done

Five AI reviewers read the first draft on 24 December 2026, before any counted run, apart from each other: two as conference peer reviewers (agent evaluation; empirical software engineering), two as members of a dissertation committee (statistics; theory and measurement), and one as the leader of a team that would have to decide. They are simulated. They share a model family with each other and with the
agents of the study, and don't replace review by people.

**Their decisions:** weak reject, weak reject, revise before freezing, pass with conditions, and "a win would get a two-week trial, not adoption".

| Remark | Raised by | Answer |
|---|---|---|
| Taking notes isn't the strongest simple alternative. A good team has an instructions file, and comparing versions and keeping the best is ordinary advice | four of five | Accepted. The arm is now a one-page instructions file with that advice in it, written by an agent that doesn't know ESOI |
| Agents decide when to stop, so more work could pass for better work, and "equal tokens" was not defined | all five | Accepted. The same limit on cost per session, a written rule for comparing at equal cost, and the cost beside every conclusion |
| One run on ten problems finds only very large effects | all five | Accepted. Thirty problems in place of ten; more problems find more than repeated runs do at the same cost. No claims about single problems |
| The agents without ESOI could see it: its skill is installed on the machine | both peer reviewers | Accepted, and checked: it was so in all our earlier comparisons, where none opened it. Agents now start without any of it. The earlier results say so |
| The scorer gave zero where the benchmark gives a partial score, and could take a program's own output for a score | a peer reviewer, the statistician | Fixed, with the benchmark's own list, and limits on processor time and memory |
| By the contest's rule one late answer brings a program to zero, which can decide the study | the statistician | Accepted. The deciding measure now counts single inputs, so one late answer costs one input |
| "Helps progress" could be said without any later progress | the chair, a peer reviewer | Accepted. It needs an advantage that grows between 4 and 12 sessions, on ten problems drawn by lot |
| An objective is given, so the goal isn't open. Finding what is worth doing is part of ESOI's intent | the chair, the practitioner | Accepted. The question and every conclusion are narrowed, and a second study without any given measure is planned |
| Nothing showed whether ESOI was used at all | two of five | Accepted, as description in all arms |
| No result would make the author give up the claim | the chair | Accepted. The smallest gain worth its cost is fixed before freezing, and the claim is withdrawn if the interval lies below it |
| A shorter time limit isn't a changed goal | three of five | Accepted. That part is removed; the study of changing requirements tests it better |
| A generic method of the same length as ESOI would be needed to credit its structure | the chair | Not added. The claim is about ESOI as a person installs it, and the text no longer credits its structure alone |
| A tie or loss on the front page | the practitioner | It would raise trust, they say. We publish in every case, and the front page's words follow the result |
