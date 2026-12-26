# How to show whether a whole project is worth using

A project's parts have metrics of their own. The question people ask first is about the whole: *is this better than what I do now?* Two measures answer it, and by default every project's top solution uses both.

| | [Ask skeptics to try it](../../implementations/python/esoi/optimization/provide_measuring_solutions/SPECS.md) | [Compare with alternatives](../../implementations/python/esoi/optimization/provide_measuring_solutions/SPECS.md) |
|---|---|---|
| Answers | Does it fail with people who try it for a task of their own? | Does it lead to better work than what they would use otherwise? |
| Use it | Early and often, to find problems | Seldom, when the answer would change what people decide |
| One case is | A person with a task, a usual way and a doubt | A task made by others |
| Costs | Hours, for a round of three or ten | Hours to days |
| Can't show | That it helps | Why people turn away |

Both come before the only final answer, which is people: whether they still use it after twelve weeks when nobody asks them to.

## Ask skeptics

1. **Write who they are before anyone looks**: a hundred people who differ in field, need and patience, some of whom won't understand it. Give each a case of their own, a way they are content with, and a doubt.
2. **Set the rule and the bar before anyone looks.** The project fails with a person who, doing their own task, met a flaw that clearly makes it look careless or unreliable, unless a supported setting or option takes care of it. A false statement, or a wrong result nobody notices, is never excused.
3. **Draw people at random and write each one's task down** before they start. Each gets a copy of their own, and tells you what they noticed, what they did and what happened.
4. **Hide a few faults** in the copies of two people who don't count. When they miss most of them, the round says nothing.
5. **Let two judges who don't know the project weigh each finding.** The stricter one stands. A third reads the log and says what was met in the task and what was found by trying to break it. Only what was met can fail the project.
6. **Go on only after a pass**: 3 of 3, then 8 of 10, then 24 of 30 (Tier 4), then 90 of 100 (Tier 5). After a miss, fix what was found, have somebody else check it, and ask new people.
7. **Ask of every finding: would the owner have made this change, had they thought of it?** That is what the reviews are for, and not to make everyone happy. Do those the owner says yes to, and count how many new ones a person brings in each round. The number should fall.

Whether they would use it is worth asking afterwards, as a second number: somebody can rightly have no use for a project without a flaw.

ESOI's own: [how to run a round](../../implementations/python/evaluation/components/would_they_use_it/how_to_run_a_round.md), with the pages for reviewers and judges and every result. It missed the first gate, with 1 of 3.

## Compare with alternatives

1. **Write one research question**: *When [who] work on [kind of task] over [how long], does [solution] lead to better [outcome] than [alternatives]?* It is a parameter: another project keeps the method and changes the sentence.
2. **Name the alternatives people really have.** Always include the strongest simple one, such as a good page of instructions. Beating nothing at all convinces nobody.
3. **Choose one measure that decides**, the smallest difference that would be worth the cost, and how it is analysed. Write the analysis as a program.
4. **Try it on tasks that never count**, and read what the workers did, not only the scores. Look for anything the setup refuses them, in every arm. In ESOI's study the first start had to be thrown away because the sandbox refused git, which the
   alternative relied on and ESOI didn't.
5. **Let critics at the protocol** before the run: reviewers of a journal, a statistician, a dissertation committee, somebody who would use the result.
6. **Freeze it**: the protocol, the programs and the version, with a hash and the time. What changes later is listed as a deviation.
7. **Run**: thirty tasks for Tier 4, a hundred for Tier 5, the arms beside each other so that both meet the same conditions.
8. **Publish whichever way it goes**: a report, its reviews with answers, and one chart with the question and one sentence where people first meet the project.

ESOI's own: [the study](../../research/open-ended-progress/protocol.md).

## Questions for some kinds of projects

| The project is | Compare it with | Who or what is a case |
|---|---|---|
| A method or a guide | A good page of instructions; no guidance | A task over many sessions |
| A program that runs AI agents | The same agents by themselves with the method; the same number of plain agents side by side | The same tasks as for the method, so that the results connect |
| A product built on such a program | First whether it covers what its users need, then that it does no worse than the program below it | One need of one user |
| A course, a service, a community | What people do who don't take part | One person, before and after |

A project that builds on another keeps the lower one's version the same while its own question is asked. Otherwise nobody can tell which of the two made the difference.
