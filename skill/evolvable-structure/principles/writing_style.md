# Style of written values and tool output

One place for how the text of a specification's values, and the text a tool prints, is written. These are rules for whoever writes the value. A tool prints a value as it was written and never restyles it, so a fault in style is fixed in the value, where every reader and every tool sees the fix.

## Values

1. **Sentence case for natural language.** A value that is natural language (a name, a tier's name, a milestone's sentence, a tag's meaning) starts with a capital and is otherwise lower case, apart from proper names. The author, 2026-12-14: "The values should use sentence case if they're natural language text; this is more of a brand guide/style thing for writing values, not something to hide with code".
   - Before: `thirty owners`, `Intent Registry`
   - After: `Thirty owners`, `Intent registry`
2. **Keys and ids are not natural language.** An id or a key (`apply-framework`, `thirty-owners`) stays lower case with hyphens, and is shown beside the name it stands for, never in place of it. When a key is shown, it is in parentheses after the name: `Parent confirmation (parent-confirmation)`. The author, 2026-12-16, said once.
3. **After a label and a colon, the text starts with a capital** (lesson 25 in `specification_lessons.md`).
4. **No em dashes.** Use two sentences, a comma, a colon or parentheses.
5. **A comma separates listed terms**, not a semicolon: `outputs a, b, c`. The author, 2026-12-16, said once; the style of values and of what tools print follows it.
6. **Say specification**, not record, for one filled-in template; "record" is what a metric records.
7. **Text in parentheses starts in lower case** unless it is a full sentence or starts with a proper name. The author, 2026-12-28.
   - Before: `priority_ability (Who you are when the ability is yours)`
   - After: `priority_ability (who you are when the ability is yours)`
8. **A specification's name in running text is in italics**, so the eye sees where the name begins and ends. In a link, table cell, diagram or heading it stands as it is. The author, 2026-12-30: "it's hard to read otherwise".
   - Before: `Make the bedroom darker gives the darkness that Sleep through the night needs.`
   - After: `*Make the bedroom darker* gives the darkness that *Sleep through the night* needs.`

## Tool output

1. **Labels are capitalized and aligned; values are printed as written.**
   **Every line a person reads starts with a capital**, notes and short remarks beneath a line included: `You said: ...`, `Suggested`.
   Only commands, ids and code keep their own form. The author, 2026-12-24: lines starting with lowercase look unprofessional.
2. **Names first, ids once.** Show display names, and the id on one labelled line with its form, for example `Reference: apply-framework#diverse-simulated-ai (<solution ID>#<milestone key>)`.
3. **No instruction repeated on every run.** The author, 2026-12-14: "instructions can get annoying to human and waste of tokens eventually if repeated every time". An explanation is written once in the documentation; the output carries facts.
4. **A label says what the line is.** A line that names the next tier of a metric to run is labelled as the next measurement, not as the next thing to do: the thing to do is the milestone.
5. **A heading is readable by a person.** A heading for a record that has no name of its own is words, such as `Metric for <solution name>`, and never the raw id and never the same heading as the solution it measures. The author, 2026-12-16 and 2026-12-18, said twice.
6. **No word for something the framework does not have.** Output does not speak of tasks; work items live in whatever system does the work.
