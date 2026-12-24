# Added analysis: what happens to the structure over the sessions, and what is it worth?

Written on 24 December 2026 at 09:09, after the [protocol](protocol.md) was frozen, while the sessions were running and before any counted program had been scored. It was asked for by the author of ESOI. It is exploratory: it describes and tests nothing, and it can't change the study's answer.

**Why.** The study's score says how good the program is. It doesn't say whether what the agents built around it lasted, was used again, could be changed in part, or had anything to do with the result. That is what ESOI claims to give.

**What is looked at.** Everything an agent made besides `main.cpp`: notes, specifications, test scripts, kept versions, and the commits. Generated inputs, outputs and compiled programs are left out. The unit is a passage: a sentence, list item, table row or line of a script. The copy of the folder after each session and the transcript of each session are the sources.

| Question | How it is counted, for each arm |
|---|---|
| **Made.** What did each session add? | New parts per session, and their kind |
| **Lasting.** Does it survive? | Share of the parts present after session k that are still there after session 4 |
| **Used.** Did a later session work with it? | Share of earlier parts that a later session opened and then ran, cited or acted on, from the transcript |
| **Changed in part.** Could one piece change without the rest? | When a later session changes something, how many parts it touches, and how often it starts a part over from nothing |
| **Right.** Was what it said still true? | Statements in notes and specifications that the folder contradicts, in a sample drawn by lot |
| **Worth.** Did it go with better work? | Whether problems with more use of earlier parts improved more after session 1, within each arm. This is a correlation and shows no cause |

Counting *made*, *lasting*, *used* (opened before a later session wrote) and *changed in part* is done by [the program of the second study](../carrying-an-instruction/structure.py), by sentences and lines and not by files. Whether later work really rests on what was opened, and *right*, are read by an agent that sees one transcript at a time, without the score or the other arm; a second agent reads one in five again, and how often they agree is reported.

**Can't show.** Whether the structure caused anything. The [open work study](../carrying-an-instruction/protocol.md) tests that by giving each folder to a successor who gets no guidance.
