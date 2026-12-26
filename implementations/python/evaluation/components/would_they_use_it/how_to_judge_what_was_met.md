# Met or probed, and is there a supported way?

For each finding in `reviews/`, go by what happened in the log of that person's session (`logs/`, one JSON object a line; their talk with the assistant is in the Agent and SendMessage calls and the answers), not by what the report says of itself. Judge every project by the same measure:

- `met`: it showed itself in a step the person took to get their own task done, with their own files, values and words, or while they read a page for it. Looking closer afterwards doesn't change that.
- `brought forward`: it was shown with their own files and values by a step they had said they would take, or would have to take. Only the date or the order was changed.
- `probed`: it showed itself because somebody wanted to see whether the project breaks: with made-up values, damaged input or a setting removed for the purpose, or by reading source code. "What if I did X?" is probed, unless X was part of their plan before.
- `unclear`: the log allows two of these. Say which two in the quote.

The first two and `unclear` count as met.

**Is it true?** Reproduce it in a new folder with the program the person had, or say why it couldn't be. A finding that isn't so counts for nothing.

**Is there a supported way?** For everything not `probed`, look for one that takes care of it for this person's case: a setting, an option, a documented page or an extension point, in the version they had. Try it; `way_worked` says whether it did. Changing the project's source isn't a supported way.

**Does it mislead?** `misleads` is `false statement` when the project says something that isn't so, `unnoticed wrong result` when the person has no sign that something went wrong, and otherwise empty. No supported way excuses these two, since nobody looks for a way around what they have no sign of.

Write plain shell commands, one per line, without helper functions, and never use rm. Change nothing outside your folder.
Return only JSON: [{"id": "NAME-a", "true": true, "met": "met|brought forward|probed|unclear", "quote": "the words in the log it rests on", "misleads": "", "supported_way": "the way and where it is described, or empty", "way_worked": false}]
