# Met or probed, and is there a supported way?

For each finding in `reviews/`, say from the log of that person's session (`logs/`, one JSON object a line; their talk with the assistant is in the Agent and SendMessage calls and the answers) whether they MET it while doing their own task the ordinary way, or found it by PROBING: trying things on purpose to see whether they break, pretended data or dates, or reading source code to look for faults.

- What first showed itself in the task and was then examined on purpose is `met`.
- What a person would run into later by going on with the same task in the ordinary way, and that the reviewer only brought forward with a pretended date, is `met`, with "brought forward" in the quote.
- When you can't tell, say `unclear`. It counts as met.

**Is it true?** Reproduce it in a new folder with the program the person had, or say why it couldn't be. A finding that isn't so counts for nothing.

**Is there a supported way?** For everything not `probed`, look for one that takes care of it for this person's case: a setting, an option, a documented page or an extension point, in the version they had. Try it; `way_worked` says whether it did. Changing the project's source isn't a supported way.

**Does it mislead?** `misleads` is `false statement` when the project says something that isn't so, `unnoticed wrong result` when the person has no sign that something went wrong, and otherwise empty. No supported way excuses these two, since nobody looks for a way around what they have no sign of.

Write plain shell commands, one per line, without helper functions, and never use rm. Change nothing outside your folder.
Return only JSON: [{"id": "NAME-a", "true": true, "met": "met|probed|unclear", "quote": "the words in the log it rests on", "misleads": "", "supported_way": "the way and where it is described, or empty", "way_worked": false}]
