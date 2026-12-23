# Judge a screen before anyone is shown it

A screen can follow every rule and still make no sense to the person who meets it. Measure screen quality (`measure-screen-quality`) looks at pictures of it, first as that person and then as an expert
designer, and asks three questions on the five levels every content scale has:

- **Understood:** would a person say correctly what it is, why it is in front of them, what each part asks and what the main action does?
- **Arranged:** does the eye meet what matters first, do things that belong together sit together, does one action lead, at both widths?
- **Worded:** does every label say what it is about, is nothing said twice, is nothing there that the person cannot use?

All three have to reach 0.75 (Sound). A level below it needs a fault that would stop, mislead or tire most people; smaller ones are listed under `mend`. `esoi.named_scale("screen-quality")` holds every level.

## Rate one

The library calls no model, so give it one that can see. `ask_model` takes the prompt and the frames:

```python
from esoi import screen_quality
brief = screen_quality.Brief(person="Someone renewing a library card for the first time.", purpose="They confirm their address.", opened_by="They pressed Renew.")
found = screen_quality.rate(brief, [screen_quality.Frame("phone, 390 wide", "a.png"), screen_quality.Frame("desktop, 1280 wide", "b.png")], ask_model)
found.passed, found.look.cannot_explain, found.look.mend
```

State facts in the brief: who, what for, what happened just before. A brief that explains what a label means hides that the screen does not say it.

## Refuse a change that has no rating

1. Keep one folder of screens, `<id>.json` for each (the brief, the `files` that draw it, how to photograph it) and `settings.json` with `draws`, a pattern for the lines that change what is seen, and
   `redraws`, how many of them may change in a file no screen covers.
2. After a rating, keep it: `screen_quality.records.keep(folder, screen, found.as_dict(), pictures)`.
3. Add the check to a standard, and install the commit hook ([standards by risk tag](navigate-standards-by-risk-tag.md)):
   ```
   **Check:** rated:evaluation/screens => Rate the screen and stage its rating with the change.
   ```

The hook calls no model. It compares the lines that draw with those that were rated, so a change of logic asks for nothing. For work that is not committed yet, `standards_check.unrated_on_disk(files)`
gives the same answer, and `records.between(root, folder, scope, base, "HEAD")` reads everything since a release.

The check warns and never blocks: an unrated or failing screen is tracked, and `records.outstanding(root, folder, scope)` lists every one, derived from the records. Put that list in release results.

## Know how far to trust it

Build a set of your own: screens your owner rejected, sound screens many people use, and sound ones with a single fault planted. Report the poor ones let through and the sound ones refused apart, and keep
some cases unseen until the wording is fixed. A correction from the owner is a new case, and [structure fit](judge-structure-fit.md) is asked of the same change separately.
