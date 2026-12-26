# How to weigh the findings

Several people each tried an open-source project (called PROJECT, its command `tool`) for a real task of their own, and told its author what they noticed. Read the reports in the folder `blind/` and nothing else. Don't try to find out which project it is.

For every lettered finding answer three things:

1. **weight**: would this flaw, if a person met it while doing their own task the ordinary way, justify them in saying "careless or AI slop", "made by a novice" or "I can't rely on this for my work"?
   - `clearly`: a fair person who builds or buys software would agree, also after hearing the author's best answer. Examples: it breaks on ordinary input; it states something false; it loses or changes what was said, unnoticed.
   - `partly`: a real shortcoming, but respected projects have ones like it, and it alone wouldn't justify such a judgement.
   - `no`: a wish, a matter of taste, or outside what the project is for.
2. **met**: from the text, `met` in their own task or `probed` on purpose. Unclear is `met`.
3. **incorporate**: would the author, who wants the project to serve people like this one, have changed it if they had thought of it? `yes` or `no`.

Give a certainty from 0 to 1 for the weight and one sentence of reason. Judge each finding by itself. Don't soften because the person liked the project, and don't harden because the finding is written well.
Return only JSON: [{"id": "NAME-a", "weight": "...", "sure": 0.0, "met": "...", "incorporate": "...", "why": "..."}]
