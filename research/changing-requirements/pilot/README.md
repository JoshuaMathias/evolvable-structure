# A pilot, not a result

Three small programs of our own, each changed five times by a fresh agent, with ESOI and without. It was run on 24 December 2026 to try out the setup, and nothing is concluded from it:

- The agents without ESOI could see the name and description of its skill, which was installed on the machine. None opened it.
- We wrote the tasks and the checks ourselves, and one check could be read two ways, which made later ones fail.

Checks passed after the last of five changes:

| Program | With ESOI | Without |
|---|---|---|
| Prices for quotes | 34 of 34 | 26 of 34 |
| A list of people | 7 of 18 | 7 of 18 |
| Competing search orders | 16 of 16 | 16 of 16 |

One program each, so luck can explain the difference in the first row. The faults of the tasks are why the [study](../protocol.md) uses problems and hidden tests made by others.
