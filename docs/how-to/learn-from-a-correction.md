# Learn from a correction

When a person changes a field an AI wrote, the change teaches the next writer. ESOI keeps each before and after pair as data and shows the
relevant ones when a field is written.

1. **Make the correction through the tools.** `esoi specs set ID FIELD VALUE --by person`, `esoi specs edit` and `esoi specs apply` (edits made on a
   `SPECS.md` page) write the change and, when it replaces existing text, record the pair in `corrections.csv` (record, type, field, before, after, date, who,
   who wrote the before text, source). Nothing else is needed. An AI's change (`--by ai`) is not a correction, and a field that was empty has no before text.
2. **Recover corrections made before this or outside the tools.** `esoi specs corrections ID --since REV [--until REV]` reads the specification's file at two
   revisions and records each text field that differs; without `--since` it lists the recorded pairs (`esoi specs corrections [ID]`).
3. **Name an example.** The author's confirmed examples are the specifications named under `[examples]` in `esoi.toml` (`records = [...]`, and `corrections = "path"` to keep
   the pairs elsewhere than beside the specifications). Naming a specification adds it to the brief and to `docs/reference/field-examples.md` (`esoi check --write-docs`), where
   each field shows its prompt, the example, and collapsed what it replaced with its lesson.
4. **Write the lesson.** A pattern across corrections becomes a numbered lesson in the skill's `principles/specification_lessons.md`, with a pair that shows it; the brief
   reads the lessons from the project's copy of that file, and lesson `N` has the id `k-specification-writing-lesson-N`, which the pairs that show it carry in `lesson_id`.
   A project's own lessons are knowledge items of kind `lesson` on the `specification-writing` solution, read the same way.
5. **Write with the brief.** `esoi.specification_brief(cfg, spec_id, field="principle")` adds, for the field being written, its template prompt, the author's
   example, the nearest corrections (same type and field first) and the lesson, within a character budget. Without `field` it adds the lessons of the specification's type.
6. **Check the cases offline.** Each pair is a labelled case of the specification quality metric: a rater that does not rate the owner's text above the AI's earlier
   text for that field is miscalibrated. `esoi specs corrections --calibrate` checks that the brief carries the example, a correction and the lesson for every pair, and
   compares stored ratings of the earlier and present text where both exist. It calls no model; a model arm over the cases needs the approval a paid arm always needs.
