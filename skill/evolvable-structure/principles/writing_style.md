# Style of written values and tool output

One place for how the text of a specification's values, and the text a tool prints, is written. These are rules for whoever writes the value. A tool prints a value as it was written and never restyles it, so a fault in style is fixed in the value, where every reader and every tool sees the fix.

## Values

1. **Sentence case for natural language.** A value that is natural language (a name, a tier's name, a milestone's sentence, a tag's meaning) starts with a capital and is otherwise lower case, apart from proper names. The author, 2026-12-14: "The values should use sentence case if they're natural language text; this is more of a brand guide/style thing for writing values, not something to hide with code".
   - Before: `thirty owners`, `Intent Registry`
   - After: `Thirty owners`, `Intent registry`
2. **Keys and ids are not natural language.** An id or a key (`apply-esoi`, `thirty-owners`) stays lower case with hyphens, and is shown in parentheses after the name it stands for, never in place of it and never on a line of its own: `Parent confirmation (parent-confirmation)`.
3. **After a label and a colon, the text starts with a capital** (lesson 25 in `specification_lessons.md`). This includes a placeholder: `None yet`, `None selected`, `No entry declared`.
4. **No em dashes.** Use two sentences, a comma, a colon or parentheses.
5. **Say specification**, not record, for one filled-in template; "record" is what a metric records.

## Tool output

1. **Labels are capitalized and aligned; values are printed as written.**
2. **Names first, ids once.** Show display names, and the id on one labelled line with its form, for example `Reference: apply-esoi#diverse-simulated-ai (<solution ID>#<milestone key>)`.
3. **No instruction repeated on every run.** The author, 2026-12-14: "instructions can get annoying to human and waste of tokens eventually if repeated every time". An explanation is written once in the documentation; the output carries facts.
4. **A label says what the line is.** A line that names the next tier of a metric to run is labelled as the next measurement, not as the next thing to do: the thing to do is the milestone.
5. **No word for something the framework does not have.** Output does not speak of tasks; work items live in whatever system does the work.
6. **A term before a colon is bold.** In every generated page and tool output, the name or label that leads a one-liner is written `**Term:** text` (the colon inside the bold), whether the term is a spec name, a field label or a list label. Where the term names a specification it is also a link to it: `**[Name](target):** text`. The author, 2026-12-16: bold the term before every colon.
7. **Listed terms are separated by commas.** When a page or tool output lists terms (outputs, names, ids), it separates them with a comma and a space. The semicolon is only the separator of ids inside a CSV cell and is never shown to a reader. The author, 2026-12-16: "when terms are listed a comma is used".
